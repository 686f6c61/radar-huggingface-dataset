# rautaditya/iris-gpt-tinystories

## Resumen

iris-gpt-tinystories es un modelo de lenguaje de tipo GPT moderno, con 15,7 millones de parametros, entrenado desde cero por el desarrollador independiente rautaditya sobre el conjunto de datos TinyStories. Se trata de un experimento de preentrenamiento educativo cuyo principal interes no es la capacidad del modelo en si, sino la demostracion de que es posible entrenar un transformer completo en FP16 sobre una GPU integrada Intel Iris Xe Graphics mediante el backend OpenCL de `torch-iris`, sin necesidad de hardware dedicado.

El modelo emplea una arquitectura transformer decoder-only con 8 capas, 6 cabezas de atencion, dimension de embedding de 384 y una ventana de contexto de 256 tokens. Incorpora innovaciones propias de modelos mucho mayores, como RoPE para la codificacion posicional, SwiGLU en la FFN, RMSNorm con QK-Norm y embeddings de tokens atados. El tokenizador es un ByteLevel BPE propio con un vocabulario de 4096 tokens.

Es relevante ahora como referencia practica para quienes investigan entrenamiento de bajo coste y despliegue en hardware modesto: documenta de forma transparente hiperparametros, curvas de perdida y metricas finales (perdida de validacion de 1,6989 y perplejidad de 5,47). No obstante, su alcance es deliberadamente limitado: genera historias infantiles cortas en ingles y no esta pensado como asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`modern`) |
| Parametros totales | 15.736.192 (~15,7 M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en FP16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, checkpoint autocontenido con pesos, config y tokenizador embebido) |

Otros datos de arquitectura: 8 capas (`n_layer`), 6 cabezas (`n_head`) con dimension de cabeza 64, dimension de embedding 384 (`n_embd`), FFN oculta de 1024 (`mlp_hidden`), RMSNorm + QK-Norm, RoPE con theta 10000.0, sin sesgo lineal (`linear_bias = False`), tokenizador ByteLevel BPE con `vocab_size = 4096`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con atencion multi-cabeza (6 cabezas de dimension 64), normalizacion RMSNorm y QK-Norm aplicada a las consultas y claves antes del producto escalar, lo que estabiliza el entrenamiento en precision reducida. La codificacion posicional usa RoPE con theta 10000.0 y la red feed-forward emplea SwiGLU con dimension oculta de 1024. Los embeddings de tokens estan atados a la capa de salida, lo que reduce el recuento de parametros hasta los 15,7 M.

El entrenamiento se realizo sobre una porcion de 150 MB de TinyStoriesV2-GPT4 (39,0 M tokens de entrenamiento y 3,1 M de validacion) durante 2000 iteraciones, con un tamano de lote efectivo de 64 secuencias de 256 tokens (16.384 tokens por iteracion), lo que supone aproximadamente 32,8 M de tokens vistos. Se uso precision mixta FP16 con `torch.autocast("iris", float16)` y `GradScaler`, optimizador AdamW con tasa de aprendizaje de 6e-4 con decaimiento coseno hasta 6e-5, calentamiento de 150 pasos, weight decay 0.1 y betas (0.9, 0.95). El entrenamiento completo duro unas 3,7 horas a unos 2470 tokens por segundo sobre la GPU integrada. No se documenta ninguna fase de RLHF, DPO ni ajuste fino por instrucciones.

## Capacidades

- Generacion de texto narrativo corto en ingles, orientado a historias infantiles con vocabulario sencillo.
- Continuacion de prompts con coherencia local dentro de la ventana de 256 tokens.
- Generacion autoregresiva con decodificacion por muestreo (el ejemplo de la model card usa `seed=42`).
- Inferencia en CPU (unos 92 tokens por segundo en decodificacion, segun el autor) y en GPU integrada Intel Iris Xe mediante `torch-iris`.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).
- Capacidad multilingue practicamente nula: solo ingles.

## Casos de uso

- Docencia y experimentacion sobre preentrenamiento desde cero: sirve para ilustrar el ciclo completo (tokenizador, arquitectura, bucle de entrenamiento, evaluacion) con un coste computacional minimo y sobre hardware integrado.
- Prototipado de pipelines de generacion de texto: al ser un checkpoint autocontenido en `best.pt`, permite montar un servicio de inferencia de prueba en CPU en minutos para validar integraciones antes de escalar a modelos mayores.
- Generacion de microcuentos y contenido infantil de relleno: el modelo produce narraciones breves y gramaticalmente correctas en ingles, adecuadas para demos o datasets sinteticos de juguete.
- Pruebas de herramientas de despliegue en hardware modesto: util para medir latencia y throughput en CPU o en GPU integrada Intel y comparar con alternativas como llama.cpp en escenarios sin GPU dedicada.
- Benchmark de referencia para `torch-iris`: permite verificar que el backend OpenCL funciona correctamente en una maquina concreta comparando la perplejidad de validacion con el valor publicado (5,47).
- Reproduccion de experimentos de investigacion: la publicacion de `train_log.jsonl`, `config.json` y la curva de perdida facilita replicar el entrenamiento y estudiar el efecto de cambios en hiperparametros sobre un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas por el autor son de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 1,6484 |
| Mejor perdida de validacion | 1,6989 |
| Mejor perplejidad de validacion | 5,47 |
| Tokens vistos | ~32,8 M |
| Velocidad de entrenamiento | ~2470 tok/s (Intel Iris Xe) |
| Velocidad de decodificacion en CPU | ~92 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP16 para los 15,7 M de parametros, mas el overhead del runtime; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU integrada o dedicada es suficiente; el autor lo entreno y ejecuta en Intel Iris Xe Graphics (`iris:0`).
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU sin GPU.
- Opciones de despliegue: el repositorio `iris-gpt` con `chat.py` sobre CPU o `iris:0`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos en GGUF no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput: unos 92 tokens por segundo en decodificacion sobre CPU segun el autor; no se reporta throughput para GPU integrada en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-gpt-tinystories | 15,7 M | 256 | TinyStoriesV2-GPT4, 32,8 M tokens, desde cero | MIT | Hugging Face (`best.pt`) |
| Modelos TinyStories de referencia (p. ej. variantes GPT-Neo pequenas) | ~10-30 M | 256-512 | TinyStories | variable | Hugging Face |
| GPT-2 small | 124 M | 1024 | WebText | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para este modelo frente a alternativas de la misma categoria en la informacion proporcionada; la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente con cuentos infantiles cortos de TinyStories; el dominio y el registro son muy restringidos.
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Vocabulario de 4096 tokens: cobertura lexica muy limitada, con riesgo alto de tokenizacion deficiente fuera del dominio infantil.
- Solo ingles; no hay capacidad multilingue.
- Riesgo elevado de alucinacion y de incoherencia a partir de pocas decenas de tokens generados.
- No esta alineado con instrucciones ni con valores de seguridad; no debe usarse como asistente conversacional.
- Sesgos potenciales derivados del corpus TinyStories (sesgos de genero y de representacion propios de la literatura infantil sintetica).
- Licencia MIT: permite uso comercial, pero el modelo carece de la calidad y las garantias necesarias para produccion real.
- No se documentan variantes cuantizadas ni formatos alternativos a `best.pt`; el despliegue requiere el repositorio `iris-gpt` o una implementacion compatible con la arquitectura y el tokenizador embebido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rautaditya/iris-gpt-tinystories
- Codigo de entrenamiento e inferencia: https://github.com/adityaanilraut/llm-training-scripts/tree/main/iris-gpt
- Backend `torch-iris` (Intel): https://github.com/intel/torch-iris
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
