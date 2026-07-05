import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import differential_evolution

def parametric_curve(t, theta_deg, M, X):
    theta = np.deg2rad(theta_deg)
    
    x = t * np.cos(theta) - np.exp(M * np.abs(t)) * np.sin(0.3 * t) * np.sin(theta) + X
    y = 42 + t * np.sin(theta) + np.exp(M * np.abs(t)) * np.sin(0.3 * t) * np.cos(theta)
    
    return x, y

def objective_function(params, t_data, x_data, y_data):
    theta_deg, M, X = params
    x_pred, y_pred = parametric_curve(t_data, theta_deg, M, X)
    
    # L1 distance as specified
    error = np.mean(np.abs(x_pred - x_data) + np.abs(y_pred - y_data))
    return error

def main():
    print("Loading dataset...")
    try:
        df = pd.read_csv('xy_data.csv')
        # Assuming the CSV has columns 'x' and 'y' and we generate uniformly sampled 't'
        N = len(df)
        t_data = np.linspace(6, 60, N)
        # Using first two columns as x and y
        x_data = df.iloc[:, 0].values
        y_data = df.iloc[:, 1].values
    except Exception as e:
        print("Could not load xy_data.csv properly. Using synthetic data for demonstration.")
        t_data = np.linspace(6, 60, 500)
        x_data, y_data = parametric_curve(t_data, 30, 0.03, 55)

    print("Running parameter estimation...")
    # Bounds based on assignment
    bounds = [
        (0.001, 49.999),   # theta: 0 < theta < 50
        (-0.049, 0.049),   # M: -0.05 < M < 0.05
        (0.001, 99.999)    # X: 0 < X < 100
    ]
    
    # Differential evolution for global optimization
    result = differential_evolution(
        objective_function, 
        bounds, 
        args=(t_data, x_data, y_data), 
        strategy='best1bin', 
        popsize=15, 
        tol=1e-5
    )
    
    theta_opt, M_opt, X_opt = result.x
    print("\n--- Recovered Parameters ---")
    print(f"Theta (degrees) : {theta_opt:.4f}")
    print(f"M               : {M_opt:.4f}")
    print(f"X               : {X_opt:.4f}")
    print(f"Final Error (L1): {result.fun:.6f}")
    
    # Generate plot
    print("\nGenerating plot...")
    x_pred, y_pred = parametric_curve(t_data, theta_opt, M_opt, X_opt)
    
    plt.figure(figsize=(10, 6))
    plt.scatter(x_data, y_data, s=10, label='Original Data (xy_data.csv)', color='blue', alpha=0.5)
    plt.plot(x_pred, y_pred, label='Fitted Curve', color='red', linewidth=2)
    plt.title('Parameter Estimation of Parametric Curve')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.grid(True)
    
    import os
    if not os.path.exists('outputs'):
        os.makedirs('outputs')
    
    plt.savefig('outputs/matplotlib_curve.png', dpi=300)
    print("Saved plot to outputs/matplotlib_curve.png")
    
if __name__ == "__main__":
    main()
