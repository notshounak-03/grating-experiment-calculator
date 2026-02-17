import math

def dms_to_seconds(d, m, s):
    return d * 3600 + m * 60 + s

def seconds_to_dms(seconds):
    d = int(seconds // 3600)
    remainder = seconds % 3600
    m = int(remainder // 60)
    s = remainder % 60
    return d, m, s

def dms_to_decimal(d, m, s):
    return d + m/60 + s/3600

def calculate_dms(vc):
    print("\n--- DMS Conversion with Mean Calculation ---")
    
    n = int(input("Enter number of readings: "))
    
    # Lists to store all readings
    all_d = []
    all_m = []
    all_s = []
    
    for i in range(n):
        print(f"\nReading {i+1}:")
        d = int(input("Enter deg: "))
        m = int(input("Enter mins: "))
        vr = int(input("Enter vr: "))

        s = vr * vc
        if s >= 60:
            m = m + (s // 60)
            s = s % 60
        if m >= 60:
            d = d + (m // 60)
            m = m % 60
        
        print(f"Converted: {d}° {m}' {s}\"")
        
        all_d.append(d)
        all_m.append(m)
        all_s.append(s)
    
    # Calculate mean
    total_seconds = 0
    for i in range(n):
        total_seconds += dms_to_seconds(all_d[i], all_m[i], all_s[i])
    
    mean_seconds = total_seconds / n
    
    # Convert back to dms
    mean_d, mean_m, mean_s = seconds_to_dms(mean_seconds)
    
    print(f"\n--- MEAN of {n} readings ---")
    print(f"{mean_d}° {mean_m}' {mean_s:.2f}\"")

def calculate_2theta():
    print("\n--- Calculate R1-R2 (2θ) ---")
    print("Enter readings for R1 and R2:")
    
    r1_d = int(input("R1 - Enter degrees: "))
    r1_m = int(input("R1 - Enter minutes: "))
    r1_s = int(input("R1 - Enter seconds: "))
    
    r2_d = int(input("R2 - Enter degrees: "))
    r2_m = int(input("R2 - Enter minutes: "))
    r2_s = int(input("R2 - Enter seconds: "))
    
    # Convert to seconds
    r1_sec = dms_to_seconds(r1_d, r1_m, r1_s)
    r2_sec = dms_to_seconds(r2_d, r2_m, r2_s)
    
    # Calculate 2θ = R1 - R2
    theta_2_sec = abs(r1_sec - r2_sec)
    
    # Convert back to dms
    theta2_d, theta2_m, theta2_s = seconds_to_dms(theta_2_sec)
    
    print(f"\nR1 = {r1_d}° {r1_m}' {r1_s}\"")
    print(f"R2 = {r2_d}° {r2_m}' {r2_s}\"")
    print(f"2θ = {theta2_d}° {theta2_m}' {theta2_s:.2f}\"")
    
    return theta_2_sec

def calculate_theta_mean():
    print("\n--- Calculate mean of two 2θ values and then θ ---")
    
    print("Enter first 2θ reading:")
    t1_d = int(input("Degrees: "))
    t1_m = int(input("Minutes: "))
    t1_s = int(input("Seconds: "))
    
    print("Enter second 2θ reading:")
    t2_d = int(input("Degrees: "))
    t2_m = int(input("Minutes: "))
    t2_s = int(input("Seconds: "))
    
    # Convert to seconds
    t1_sec = dms_to_seconds(t1_d, t1_m, t1_s)
    t2_sec = dms_to_seconds(t2_d, t2_m, t2_s)
    
    # Calculate mean of 2θ
    mean_2theta_sec = (t1_sec + t2_sec) / 2
    
    # Calculate θ = mean_2θ / 2
    theta_sec = mean_2theta_sec / 2
    
    # Convert back to dms
    mean2t_d, mean2t_m, mean2t_s = seconds_to_dms(mean_2theta_sec)
    theta_d, theta_m, theta_s = seconds_to_dms(theta_sec)
    
    print(f"\nFirst 2θ: {t1_d}° {t1_m}' {t1_s}\"")
    print(f"Second 2θ: {t2_d}° {t2_m}' {t2_s}\"")
    print(f"Mean 2θ = {mean2t_d}° {mean2t_m}' {mean2t_s:.2f}\"")
    print(f"θ = {theta_d}° {theta_m}' {theta_s:.2f}\"")
    
    return theta_sec

def calculate_sin_theta():
    print("\n--- Calculate sin θ from degrees, minutes, seconds ---")
    
    d = int(input("Enter degrees: "))
    m = int(input("Enter minutes: "))
    s = float(input("Enter seconds: "))
    
    # Convert to decimal degrees
    decimal_deg = dms_to_decimal(d, m, s)
    
    # Convert to radians for sin calculation
    radians = math.radians(decimal_deg)
    
    # Calculate sin
    sin_val = math.sin(radians)
    
    print(f"\nθ = {d}° {m}' {s}\"")
    print(f"θ in decimal degrees = {decimal_deg:.6f}°")
    print(f"sin θ = {sin_val:.6f}")
    
    return sin_val

# Main program loop
while True:
    print("\n" + "="*50)
    print("GRATING EXPERIMENT CALCULATOR")
    print("="*50)
    
    # Ask for VC at the beginning of each session
    vc = float(input("Enter Vernier Constant (VC)in seconds: "))
    print(f"Vernier Constant set to: {vc} seconds")
    print("="*50)
    
    print("1. Calculate DMS conversion with mean (enter number of readings)")
    print("2. Calculate R1-R2 (2θ)")
    print("3. Calculate mean of two 2θ values and then θ")
    print("4. Calculate sin θ from degrees, minutes, seconds")
    print("5. Change Vernier Constant")
    print("6. Exit")
    print("="*50)
    
    choice = input("Enter your choice (1-6): ")
    
    if choice == '1':
        calculate_dms(vc)
    elif choice == '2':
        calculate_2theta()
    elif choice == '3':
        calculate_theta_mean()
    elif choice == '4':
        calculate_sin_theta()
    elif choice == '5':
        # This will just loop back and ask for VC again
        continue
    elif choice == '6':
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Please enter 1-6.")
    
    input("\nPress Enter to return to main menu...")
