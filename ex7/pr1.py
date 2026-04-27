def bipolar_step(yin):
    # Activation function for bipolar input (-1 or 1)
    return 1 if yin >= 0 else -1

def train_perceptron():
    print("--- Perceptron Training Program ---")
    
    # Initial Configuration
    w1 = float(input("Enter initial weight w1: "))
    w2 = float(input("Enter initial weight w2: "))
    bias = float(input("Enter initial bias: "))
    lr = float(input("Enter learning rate: "))
    num_samples = int(input("How many training samples will you enter? "))
    epochs = int(input("Enter number of epochs: "))

    # User enters custom training data
    dataset = []
    print(f"\nEnter {num_samples} samples in the format: x1 x2 target")
    print("(Example: 1 -1 -1)")
    for i in range(num_samples):
        row = list(map(int, input(f"Sample {i+1}: ").split()))
        dataset.append(row)

    # Table Header
    header = f"{'Epoch':<6} {'x1':<4} {'x2':<4} {'t':<4} {'yin':<8} {'y':<6} {'w1':<8} {'w2':<8} {'bias':<8}"
    print("\n" + "="*70)
    print(header)
    print("-" * 70)

    # Training Logic
    for epoch in range(1, epochs + 1):
        for x1, x2, target in dataset:
            # Calculate net input
            yin = (x1 * w1) + (x2 * w2) + bias
            
            # Activation output
            y = bipolar_step(yin)
            
            # Update weights and bias ONLY if prediction is wrong
            if y != target:
                w1 = w1 + (lr * target * x1)
                w2 = w2 + (lr * target * x2)
                bias = bias + (lr * target)
            
            # Display row results
            print(f"{epoch:<6} {x1:<4} {x2:<4} {target:<4} {yin:<8.2f} {y:<6} {w1:<8.2f} {w2:<8.2f} {bias:<8.2f}")
        print("-" * 70)

    # Final Testing Phase
    print("\n--- Training Finished ---")
    while True:
        test = input("Test a case (x1 x2) or 'q' to quit: ")
        if test.lower() == 'q': break
        try:
            tx1, tx2 = map(int, test.split())
            final_yin = (tx1 * w1) + (tx2 * w2) + bias
            print(f"Prediction: {bipolar_step(final_yin)} (yin: {final_yin:.2f})")
        except ValueError:
            print("Format error. Use '1 1'.")

if __name__ == "__main__":
    train_perceptron()

