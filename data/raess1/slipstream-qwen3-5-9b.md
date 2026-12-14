# raess1/Slipstream-Qwen3.5-9B

## Resumen

Slipstream-Qwen3.5-9B es un paquete de pesos del modelo Qwen/Qwen3.5-9B recodificado en el formato propietario del motor de inferencia Slipstream, desarrollado por el usuario raess1 (con el motor alojado en el repositorio robinandreeklund-collab/Slipstreams). No se trata de un modelo nuevo ni de un fine-tune: es una conversión de los pesos originales a un formato optimizado para lectura secuencial en GPU, con matrices codificadas en trellis a 3,5 bits por peso y almacenadas en el orden exacto en que un paso de decodificación las consume.

El problema que resuelve es el cuello de botella de ancho de banda de memoria en inferencia de un solo stream: como cada token decodificado exige leer todos los pesos, reducir el tamaño del formato se traduce directamente en velocidad. El paquete ocupa 3,48 GB en su fichero de matrices trellis (frente a los 5,04 GB del fichero auxiliar con la copia a 4 bits), y el motor mide 4,97 GB de memoria en tarjeta, lo que permite ejecutar un modelo de 9B en una GPU de 8 GB.

La relevancia es doble: por un lado demuestra una técnica de cuantización (trellis coding a 3,5 bits) con pérdida de calidad medida (KL de 0,188 frente al original en float, mejor que el 0,249 de la cuantización MLX a 4 bits de la que se parte); por otro, el formato es cerrado y no cargable por transformers, MLX, llama.cpp ni ningún otro runtime, lo que limita su uso al motor Slipstream compilado específicamente para esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B); 32 capas, 4.096 de dimensión oculta, cabeza de salida propia |
| Parametros totales | 9B (según el modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis coding a 3,5 bits por peso (formato q-s3p5h); copia auxiliar a 4 bits en weights.bin |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Formato propietario Slipstream: weights.bin, manifest.txt, q-s3p5h.bin, q-s3p5h.txt, tok.bin, dims.txt. No compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-9B, un transformer decoder-only de 32 capas y 4.096 de dimensión oculta, según los flags de compilación indicados en dims.txt. No se proporciona información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) en la información disponible.

La innovación técnica de este paquete no está en el entrenamiento sino en la codificación de pesos: las matrices se codifican en trellis a 3,5 bits por peso, se almacenan transpuestas y en el orden en que un paso de decodificación las lee, de modo que los hilos de un warp leen direcciones adyacentes y el stream completo se lee exactamente una vez por token. El motor usa instrucciones Ampere (mma.m16n8k32 para matrices cuantizadas, mma.m16n8k16.bf16 para atención), requiere 96 KB de memoria compartida por bloque y exige sm_80 o superior (Turing sm_75 no compila). El paquete no incluye cabeza de salida coarse (chead-*.bin) ni cabeza draft (mtp.bin), que son opcionales y sí existen en el paquete del modelo 2B de la misma familia.

## Capacidades

- Generación de texto autoregresiva mediante el motor Slipstream, con decodificación token a token sobre los pesos trellis.
- Las capacidades funcionales heredadas del modelo base Qwen3.5-9B (razonamiento, código, matemáticas, multilingüismo) no se detallan en la información disponible.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso en la model card.
- No se documenta capacidad de visión ni audio.
- El paquete incluye tok.bin con las tablas del tokenizer para el servidor HTTP del motor.
- Verificación de integridad reproducible: el test bench/portable-check.txt debe producir 42 filas de 248.320 float32 con SHA-256 338DE218F1C1CBA84F35DD88694D964677BFAA2A7E327D95D6E26393315790C5.

## Casos de uso

- Inferencia de un modelo de 9B en GPU de consumo de 8 GB: el motor mide 4,97 GB de memoria en tarjeta desde el commit f33baf3, por lo que una RTX 3060 Ti, 4060 Ti o 3070 puede ejecutar el modelo con margen. Es el caso de uso central del paquete.
- Despliegue de baja latencia en un solo stream: al leer cada peso exactamente una vez por token y usar un solo CUDA graph por paso de decodificación, el formato está pensado para escenarios interactivos donde el throughput por lotes importa menos que el tiempo hasta el primer token y la latencia por token.
- Servicio HTTP ligero: tok.bin contiene las tablas del tokenizer para el servidor HTTP del motor, lo que permite exponer el modelo como endpoint sin dependencias de frameworks de Python.
- Verificación de hardware y portabilidad: el test portable-check.txt con SHA-256 fijo permite comprobar que una GPU nueva (sm_80 o superior) calcula exactamente lo mismo que la tarjeta de referencia, útil en validación de clústeres heterogéneos.
- Investigación en cuantización: el paquete documenta KL de 0,188 y acuerdo del 84,2 % en el siguiente token frente al modelo en float, lo que lo convierte en un punto de comparación reproducible para estudiar trellis coding a 3,5 bits frente a cuantizaciones a 4 bits.
- Evaluación de motores de inferencia alternativos: sirve para comparar el rendimiento de Slipstream (kernels CUDA directos, sin framework en la ruta crítica) frente a vLLM, llama.cpp o MLX en la misma tarea y el mismo hardware.
- Pruebas de regresión numérica en GPUs Ampere y posteriores: la naturaleza entera de los productos y el orden fijo de suma en el epílogo hacen que la salida deba ser bit-idéntica entre tarjetas que ejecuten los mismos kernels.

## Benchmarks y rendimiento

| Metrica | Slipstream 3,5 bits | MLX 4 bits (origen de la codificacion) |
|---|---|---|
| Divergencia KL frente al float (5.120 posiciones held out) | 0,188 | 0,249 |
| Acuerdo con el siguiente token del modelo float | 84,2 % | 84,0 % |
| Tamano relativo | 12,5 % menor que 4 bits por peso | referencia |
| Memoria en tarjeta medida | 4,97 GB (desde commit f33baf3) | no disponible |
| Memoria en tarjeta en builds anteriores | 9,3 GB | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,97 GB medidos en tarjeta con el motor desde el commit f33baf3; builds anteriores del motor subían también la copia a 4 bits de weights.bin y requerían 9,3 GB.
- GPU recomendadas: cualquier tarjeta con sm_80 o superior (Ampere en adelante): A100, H100, RTX 3090, RTX 4090, RTX 3060 Ti, RTX 4060 Ti, RTX 3070. Turing (sm_75) no puede compilar el motor.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante con el motor actualizado.
- Opciones de despliegue: exclusivamente el motor Slipstream (github.com/robinandreeklund-collab/Slipstreams), compilado con nvcc -O3 -std=c++17 -arch=sm_86 y los flags de dims.txt. No es cargable por transformers, MLX, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada, más allá de la afirmación cualitativa de que el formato está optimizado para velocidad de lectura en decodificación de un solo stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria en tarjeta | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Slipstream-Qwen3.5-9B | 9B | no disponible | Trellis 3,5 bits | 4,97 GB | apache-2.0 | Slipstream (exclusivo) |
| Qwen/Qwen3.5-9B (original) | 9B | no disponible | Float / bf16 | no disponible | no disponible | transformers y otros |
| raess1/Slipstream-Qwen3.5-2B | 2B | no disponible | Trellis 3,5 bits | no disponible | apache-2.0 | Slipstream (exclusivo) |

No se dispone de datos de rendimiento en tareas para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Formato cerrado: los pesos no son cargables por transformers, MLX, llama.cpp ni ningún otro runtime; el uso queda atado al motor Slipstream y a su compilación específica.
- Requiere compilación manual con nvcc y los flags exactos de dims.txt; compilar sin ellos falla con un mensaje que nombra el primer flag detectado como incorrecto.
- Solo funciona en sm_80 o superior; Turing y arquitecturas anteriores quedan excluidas.
- El paquete no incluye cabeza de salida coarse (chead-*.bin) ni cabeza draft (mtp.bin), lo que puede limitar optimizaciones de decodificación especulativa disponibles en el paquete del 2B.
- Pérdida de calidad respecto al modelo en float: KL de 0,188 y acuerdo del 84,2 % en el siguiente token, medidos sobre 5.120 posiciones held out de los textos de calibración; el comportamiento fuera de esa distribución no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas del modelo base en la información disponible.
- La licencia apache-2.0 del paquete no aclara si cubre los pesos derivados del modelo base; conviene verificar la licencia de Qwen/Qwen3.5-9B antes de uso comercial.
- Los datos de memoria y calidad corresponden a una tarjeta concreta no identificada en la model card; el repositorio incluye RUNNING-ON-ANOTHER-CARD.md para replicar las mediciones en otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raess1/Slipstream-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paquete del modelo 2B en el mismo formato: https://huggingface.co/raess1/Slipstream-Qwen3.5-2B
- Motor Slipstream: https://github.com/robinandreeklund-collab/Slipstreams
