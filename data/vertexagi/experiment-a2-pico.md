# VertexAGI/experiment-a2-pico

## Resumen

Experiment A2 Pico es un transformer decoder-only de 1.009.920 parámetros entrenado desde cero por VertexAGI sobre el dataset tinyshakespeare. Se trata de un experimento de investigación sin ánimo de producción, cuyo único propósito declarado es replicar la arquitectura de Experiment A1 Pico pero entrenando cuatro veces más pasos (12.000 iteraciones frente a 3.000) para observar el efecto del entrenamiento prolongado en un modelo y dataset diminutos.

El modelo emplea una tokenización a nivel de carácter con un vocabulario de 65 símbolos y una ventana de contexto de 128 tokens. La arquitectura es un transformer clásico estilo nanoGPT con 3 capas, dimensión oculta de 160, 4 cabezas de atención y una capa intermedia SwiGLU de 480. Los pesos se distribuyen en fp32 dentro de un único fichero `pico.safetensors` de 4 MB, empaquetado para el runtime MLX de Apple Silicon.

Su relevancia es puramente didáctica: la model card documenta con detalle el fenómeno de sobreajuste que aparece al entrenar un modelo de ~1M de parámetros durante más de 6.500 iteraciones sobre un corpus de ~1M de caracteres. El resultado es una val loss de 1,63 en el checkpoint final, pero con una brecha train/val de 0,37 que delata memorización en lugar de generalización. No forma parte de la línea de modelos de producción de VertexAGI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo nanoGPT) |
| Parámetros totales | 1.009.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | no disponible (solo se publica fp32) |
| Idiomas soportados | no disponible (entrenado solo con texto en inglés de tinyshakespeare) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, fp32, 4 MB); no se proporciona GGUF |
| Dimensión oculta | 160 |
| Capas | 3 |
| Cabezas de atención | 4 |
| Tamaño intermedio (SwiGLU) | 480 |
| Vocabulario | 65 (nivel de carácter) |
| Librería | MLX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 3 capas con atención multi-cabeza de 4 cabezas y una capa feed-forward SwiGLU de tamaño intermedio 480. La dimensión oculta es 160 y el vocabulario es de 65 caracteres, lo que implica una tokenización puramente a nivel de carácter. La ventana de contexto es de 128 tokens. No se documentan innovaciones técnicas adicionales (ni decodificación especulativa, ni atención lineal, ni mezcla de expertos); se trata de una implementación canónica de nanoGPT adaptada a MLX.

El entrenamiento consistió en 12.000 iteraciones con batch size 64 y longitud de secuencia 128, usando AdamW con learning rate 3e-3. El tiempo total de entrenamiento fue de 727 segundos. El dataset es tinyshakespeare, un corpus de dominio público de aproximadamente 1 millón de caracteres. Con 12.000 × 64 × 128 ≈ 98 millones de tokens procesados, el modelo vio el corpus completo unas 90 veces, lo que provocó un sobreajuste documentado: la val loss mejoró hasta la iteración ~6.500 (1,68 → 1,62) y después se estancó y osciló en la banda 1,60-1,63 durante las 5.500 iteraciones restantes, mientras la train loss seguía bajando de 1,37 a 1,25. No se guardaron checkpoints intermedios, por lo que solo se publican los pesos finales (iteración 12.000), ya superado el punto de mejor generalización. No se documenta RLHF, DPO ni ningún tipo de ajuste fino posterior al preentrenamiento.

## Capacidades

- Generación de texto a nivel de carácter en el estilo del teatro isabelino (Shakespeare), con coherencia local limitada a pocas palabras.
- Continuación de diálogos con formato de personaje (`ROMEO:`, `JULIET:`, `KING RICHARD:`), imitando la estructura de obra teatral del corpus.
- Generación de texto con temperatura ajustable (la model card muestra ejemplos entre 0,6 y 0,9).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades multilingües: el vocabulario de 65 caracteres cubre únicamente el subconjunto de caracteres presente en tinyshakespeare.
- No dispone de modo de razonamiento (thinking), visión, audio ni ninguna modalidad adicional.
- No dispone de etiquetas think ni de ningún mecanismo de cadena de pensamiento.

## Casos de uso

- Docencia sobre sobreajuste en modelos de lenguaje: el modelo y su model card constituyen un caso de estudio reproducible de la brecha train/val y del estancamiento de la val loss al repetir un corpus pequeño durante decenas de épocas. Adecuado porque los datos de entrenamiento completos están documentados iteración a iteración.
- Experimentación con el runtime MLX en Apple Silicon: sirve para validar pipelines de carga, inferencia y muestreo con `mlx-lm` en un fichero de solo 4 MB, sin necesidad de GPU dedicada ni de descargas grandes.
- Pruebas de integración de extremo a extremo en CI: al ser un modelo de 4 MB con licencia MIT, se puede incluir en tests automatizados que verifiquen que un pipeline de inferencia arranca, genera tokens y devuelve resultados deterministas con una semilla fija.
- Reproducción de experimentos de preentrenamiento desde cero: el modelo sirve como línea base para comparar variantes de arquitectura, learning rate o número de iteraciones manteniendo constante el resto de hiperparámetros, tal como hace la comparación A1 vs A2.
- Generación de texto creativo de juguete en demos: puede producir continuaciones con sabor shakespeariano para prototipos de interfaz o demostraciones educativas, siempre que no se espere coherencia semántica más allá de una frase.
- Estudio de tokenización a nivel de carácter: permite analizar cómo un vocabulario de 65 símbolos afecta a la longitud efectiva de secuencia y a la calidad de la generación en comparación con tokenizadores BPE, en un entorno de cómputo mínimo.
- Benchmark de latencia en hardware modesto: con 1M de parámetros y contexto de 128, se puede medir el throughput de MLX en distintos chips Apple como referencia de coste base antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta curvas de pérdida de entrenamiento y validación:

| Iteración | Train loss | Val loss |
|---|---|---|
| 1 | 4,9641 | 4,0178 |
| 1.000 | 2,0818 | 2,1416 |
| 3.000 | 1,6464 | 1,8299 |
| 6.500 | 1,3710 | 1,6245 |
| 11.500 | 1,2842 | 1,5994 |
| 12.000 (final) | 1,2538 | 1,6284 |

Comparación con el experimento previo A1 Pico (3.000 iteraciones): train 1,4751 / val 1,6818, con una brecha train/val de 0,21 frente a la de 0,37 del checkpoint final de A2.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB en fp32 (pesos de 4 MB más activaciones y buffers de contexto de 128 tokens).
- GPU recomendadas: no requiere GPU dedicada; está diseñado para ejecutarse en Apple Silicon mediante MLX. Cualquier chip de la serie M de Apple es más que suficiente.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU, aunque el formato publicado es específico de MLX.
- Opciones de despliegue: `mlx-lm` sobre Apple Silicon. No hay build GGUF, por lo que no es directamente compatible con llama.cpp u Ollama sin conversión previa. Tampoco se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada, aunque por el tamaño del modelo se espera generación prácticamente instantánea en hardware Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| Experiment A2 Pico | 1.009.920 | 128 | 65 (carácter) | MIT | safetensors (MLX) | Experimental, no producción |
| Experiment A1 Pico | 1.009.920 (misma arquitectura) | 128 | 65 (carácter) | MIT | safetensors (MLX) | Experimental, no producción |
| nanoGPT (referencia de Karpathy) | ~10M-124M según configuración | variable | BPE (GPT-2) | MIT | PyTorch | Referencia educativa |
| Modelos de producción de VertexAGI | no disponible | no disponible | no disponible | no disponible | no disponible | Producción |

La comparación más directa es con Experiment A1 Pico, del mismo autor y con arquitectura idéntica; la única diferencia es la duración del entrenamiento (3.000 vs 12.000 iteraciones). A2 obtiene una val loss absoluta ligeramente mejor (1,63 vs 1,68) pero con mayor sobreajuste. Frente a nanoGPT, A2 Pico es un orden de magnitud menor y usa tokenización por carácter en lugar de BPE, lo que limita severamente su calidad de generación. No se dispone de información sobre los modelos de producción de VertexAGI para una comparación cuantitativa.

## Limitaciones y advertencias

- Sobreajuste documentado: el checkpoint publicado corresponde a la iteración 12.000, ya superado el plateau de val loss (~6.500), por lo que los pesos disponibles no son los de mejor generalización. No se guardaron checkpoints intermedios.
- Corpus extremadamente limitado: entrenado solo con tinyshakespeare (~1M de caracteres), lo que restringe el dominio a texto teatral isabelino y produce vocabulario y sintaxis incoherentes fuera de ese registro.
- Contexto de 128 tokens: insuficiente para cualquier tarea que requiera mantener estado conversacional o documental más allá de una frase.
- Tokenización por carácter con vocabulario de 65 símbolos: no cubre caracteres acentuados, signos no presentes en el corpus ni texto en otros idiomas; cualquier entrada fuera del conjunto de 65 caracteres queda fuera del vocabulario.
- Riesgo de alucinación total: el modelo genera texto plausible a nivel ortográfico pero sin coherencia semántica; no debe usarse para responder preguntas ni para tareas factuales.
- Sin ajuste de instrucciones: no ha pasado por RLHF, DPO ni SFT, por lo que no sigue instrucciones ni responde a preguntas de forma fiable.
- No es un modelo de producción: el propio autor lo declara fuera de la línea de modelos de producción y con fines recreativos.
- Licencia MIT: permite uso comercial y modificación, pero dada la calidad del modelo no tiene aplicación comercial realista.
- Sin build GGUF ni soporte documentado para llama.cpp, Ollama, vLLM o TGI; el uso queda prácticamente restringido a MLX en Apple Silicon.
- Sesgos: no documentados explícitamente, pero el corpus de Shakespeare contiene representaciones de género, clase y etnia propias de la época isabelina que el modelo puede reproducir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VertexAGI/experiment-a2-pico
- Modelo predecesor (Experiment A1 Pico): https://huggingface.co/VertexAGI/experiment-a1-pico
- Dataset tinyshakespeare (Karpathy, char-rnn): https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
- Repositorio de referencia nanoGPT: https://github.com/karpathy/nanoGPT
- Runtime MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
