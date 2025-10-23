inputs = [4, 2, 6, 2.4]

weights = [
    [0.4, 0.8, -0.5, 1.2],
    [0.8, -0.93, 0.26, -0.1],
    [-0.16, -0.21, 0.17, 0.87]
]

biases = [2, 3, 0.4]

layer_outputs = []  # Output of the current layer

for neuron_weights, neuron_bias in zip(weights, biases):
    neuron_output = 0  # Output of a single neuron
    for n_input, weight in zip(inputs, neuron_weights):
        neuron_output += n_input * weight  # Weighted sum
    neuron_output += neuron_bias           # Add bias
    layer_outputs.append(neuron_output)

print(layer_outputs)