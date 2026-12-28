import warnings
import numpy as np
import pandas as pd
from arch import arch_model

# Fit models 
def fit_candidate_models(resid):
    returns = (100 * resid.dropna().astype(float)).replace([np.inf, -np.inf], np.nan).dropna()
    distributions = ["normal", "t", "ged", "skewt"]
    
    # Define candidate model orders
    garch_orders = [(1, 1), (1, 2), (2, 1), (2, 2)]
    asymmetric_orders = [(1, 0, 1), (1, 1, 1), (2, 0, 1), (2, 1, 1), (1, 0, 2), (1, 1, 2), (2, 0, 2), (2, 1, 2)]
    figarch_orders = [(1, 1)]
    
    # Create specifications
    specifications = []
    
    # GARCH
    for p, q in garch_orders:
        for dist in distributions:
            specifications.append({"family": "GARCH", "name": f"GARCH({p},{q})-{dist}", "vol": "GARCH", "p": p, "o": 0, "q": q, 
                                   "power": 2.0, "dist": dist})
    
    # EGARCH
    for p, o, q in asymmetric_orders:
        for dist in distributions:
            specifications.append({"family": "EGARCH", "name": f"EGARCH({p},{o},{q})-{dist}", "vol": "EGARCH", "p": p, "o": o, "q": q,
                                   "power": 2.0, "dist": dist})
    
    # GJR-GARCH
    for p, o, q in asymmetric_orders:
        for dist in distributions:
            specifications.append({"family": "GJR-GARCH", "name": f"GJR-GARCH({p},{o},{q})-{dist}", "vol": "GARCH", "p": p, "o": o, "q": q,
                                   "power": 2.0, "dist": dist})
    
    # TGARCH
    for p, o, q in asymmetric_orders:
        for dist in distributions:
            specifications.append({"family": "TGARCH", "name": f"TGARCH({p},{o},{q})-{dist}", "vol": "GARCH", "p": p, "o": o, "q": q,
                                   "power": 1.0, "dist": dist})
    
    # APARCH
    for p, o, q in asymmetric_orders:
        for dist in distributions:
            specifications.append({"family": "APARCH", "name": f"APARCH({p},{o},{q})-{dist}", "vol": "APARCH", "p": p, "o": o, "q": q,
                                   "power": None, "dist": dist})
    
    # FIGARCH
    for p, q in figarch_orders:
        for dist in distributions:
            specifications.append({"family": "FIGARCH", "name": f"FIGARCH({p},{q})-{dist}", "vol": "FIGARCH", "p": p, "o": 0, "q": q,
                                   "power": 2.0, "dist": dist})
    
    #  Estimate candidate models 
    fits, results = {}, []
    
    print(f"Number of candidate models: {len(specifications)}")
    print(f"Number of observations: {len(returns)}")
    
    for i, spec in enumerate(specifications, start=1):
        name = spec["name"]
        print(f"\n[{i}/{len(specifications)}] Estimating {name}")
    
        try:
            model = arch_model(returns, mean="Constant", vol=spec["vol"], p=spec["p"], o=spec["o"], q=spec["q"], power=spec["power"], 
                               dist=spec["dist"])
    
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                fitted = model.fit(disp="off", show_warning=False)
    
            fits[name] = fitted
            convergence = fitted.convergence_flag
            message = fitted.optimization_result.message
    
            results.append({"Model": name, "Family": spec["family"], "Distribution": spec["dist"], "Log-Likelihood": fitted.loglikelihood, 
                            "AIC": fitted.aic, "BIC": fitted.bic, "Observations": fitted.nobs, "Parameters": len(fitted.params), 
                            "Convergence": convergence, "Status": "Converged" if convergence == 0 else "Failed", "Message": str(message)})
    
            if convergence == 0:
                print(f"LL: {fitted.loglikelihood:.4f} | AIC: {fitted.aic:.4f} | BIC: {fitted.bic:.4f}")
            else:
                print(f"WARNING: Optimisation did not converge: {message}")
    
        except Exception as e:
            print(f"ERROR: {e}")
            results.append({"Model": name, "Family": spec["family"], "Distribution": spec["dist"], "Log-Likelihood": np.nan, 
                            "AIC": np.nan, "BIC": np.nan, "Observations": len(returns), "Parameters": np.nan, "Convergence": np.nan,
                            "Status": "Error", "Message": str(e)})
    
    # COMPARISON TABLE
    results_df = pd.DataFrame(results)
    converge = results_df[results_df["Status"] == "Converged"].copy()
    
    converge["LL Rank"] = converge["Log-Likelihood"].rank(ascending=False, method="min")
    converge["AIC Rank"] = converge["AIC"].rank(ascending=True, method="min")
    converge["BIC Rank"] = converge["BIC"].rank(ascending=True, method="min")
    
    return fits, results_df, converge