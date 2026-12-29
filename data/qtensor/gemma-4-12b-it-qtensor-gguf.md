# Qtensor/gemma-4-12b-it-qtensor-GGUF

## Resumen
QTensor/gemma-4-12b-it-qtensor-GGUF es un conjunto de cuantizaciones GGUF de tipo post-training quantization (PTQ) generadas por el autor Qtensor a partir del modelo base google/gemma-4-12B-it, orientadas a ejecucion local en portatiles con 6 GB de VRAM y GPU de escritorio con 8 GB. La propuesta tecnica es una asignacion mixta de precision por capas mediante un problema de mochila 0-1 ponderado por la informacion de Fisher (Fisher-weighted 0-1 Knapsack PTQ), junto con un proyector de vision empaquetado en `mmproj-Q8_0.gguf` que conserva `v.patch_embd.weight` en F32 para evitar la saturacion del canal de imagen.

El modelo resultante es multimodal (pipeline image-text-to-text) y se distribuye en dos variantes principales: `QTensor-6G-IQ3_XXS`, de 4,2997 GiB en disco, pensada como opcion por defecto para GPU de 6 GB, y `QTensor-8G-IQ3_S`, de 4,5997 GiB, con menor distorsion de la distribucion de tokens (KLD 1,0392 frente a 1,2570) para GPU de 8 GB. Ambas caben en el rango de 5,0 a 5,9 GiB de VRAM pico con contexto de 8K y permiten descargar las 49 capas en GPU sin desbordamiento a CPU.

La relevancia actual reside en que el artefacto ofrece alternativas cuantizadas de 4,3 a 4,6 GiB para un modelo de 11,9 mil millones de parametros, con trazas de evaluacion verificadas publicadas en un dataset companion, y evita el uso de capas FFN en 2 bits, un compromiso habitual en cuantizaciones IQ3 agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) del modelo base google/gemma-4-12B-it; detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 11.907.350.576 (11,9 mil millones) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en las configuraciones de referencia publicadas; longitud maxima nativa no disponible |
| Tipos de cuantizacion | IQ3_XXS y IQ3_S con asignacion mixta de precision por capas (Q6_K/Q8_0 en claves globales, Q3_K en embeddings atados), sin FFN en 2 bits; proyector de vision `mmproj-Q8_0.gguf` |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas `mmproj-Q8_0.gguf` para vision |

## Arquitectura y entrenamiento
El conjunto se compone de cuantizaciones PTQ sin entrenamiento adicional (*training-free*) del modelo google/gemma-4-12B-it, ejecutadas con llama.cpp y orientadas a inferencia en el borde. La asignacion de precision se resuelve como un problema de mochila 0-1 con pesos derivados de la informacion de Fisher, de modo que las capas mas sensibles conservan precision (Q6_K/Q8_0 en claves globales, Q3_K en los embeddings atados) mientras que el resto se comprime a IQ3. La model card destaca que ninguna capa FFN se degrada a 2 bits.

El componente multimodal se separa en un proyector GGUF independiente de 0,1481 GiB (`mmproj-Q8_0.gguf`) que mantiene `v.patch_embd.weight` en F32 exacto, con cero valores NaN en pruebas de vision con azul, rojo y multicombinacion de colores. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de RLHF o DPO, ya que estos datos corresponden al modelo base y no se aportan en la informacion disponible. La modalidad de audio nativa de Gemma 4 (`gemma4ua`) se describe como experimental en llama.cpp y no forma parte del alcance de esta publicacion, que cubre texto y vision.

## Capacidades
- Generacion de texto conversacional y razonamiento con cadena de pensamiento (etiquetas think en modelo instruct), con cierres correctos de 4K CoT medidos en 3/5 casos (variante 6G) y 2/5 (variante 8G).
- Comprension imagen-texto mediante el proyector `mmproj-Q8_0.gguf`, con inferencia de vision sobre GPU o CPU.
- Rendimiento de codigo medido con HumanEval: 96,0% (48/50) en la variante 6G y 94,0% (47/50) en la 8G.
- Aritmetica y matematicas de nivel intermedio: 67% estricto y 70% con evaluacion SymPy en MATH-500 para la 6G; 67% estricto y 71% SymPy para la 8G.
- Compatibilidad con `llama-server`, LM Studio y Ollama, incluyendo plantilla Jinja (`--jinja`) para prompt conversacional y tool calling heredado del modelo base.
- Ejecucion con descarga completa en GPU de 49/49 capas y KV cache cuantizado en Q8_0 o F16.
- Multilingue: no especificado en la informacion proporcionada; los idiomas del modelo base no se enumeran.

## Casos de uso
- Asistente conversacional en portatil de 6 GB: con `-c 8192`, KV en Q8_0 y `--no-mmproj-offload`, el pico de VRAM baja a 5,0312 GiB, lo que permite mantener conversaciones multi-turno sin swap ni desbordamiento a CPU.
- Generacion de codigo asistida en local: el 96,0% en HumanEval (48/50) de la variante IQ3_XXS respalda autocompletado, explicacion de funciones y generacion de pruebas unitarias integradas en editores, usando el servidor compatible con la API de llama.cpp.
- Analisis de capturas y diagramas en equipos sin GPU dedicada de gama alta: `mmproj-Q8_0.gguf` permite procesar imagenes en CPU (`--no-mmproj-offload`) manteniendo vision exacta en F32 y un pico de 5,03 a 5,33 GiB.
- Despliegue en escritorio Windows con GPU de 8 GB: la variante IQ3_S con KV F16 alcanza 5,8947 GiB de pico a 8K y 109,3 tok/s, adecuada para aplicaciones de escritorio con vision y contexto largo sin spillover a CPU.
- Prototipacion de agentes con razonamiento multi-paso: los cierres de cadena de pensamiento de 4K registrados (3/5 y 4/5 salidas limpias segun configuracion) permiten cadenas de herramientas y prompts en bucle con `--jinja`.
- Evaluacion offline de calidad de cuantizaciones: las trazas de 2.945 filas publicadas en `Qtensor/gemma-4-edge-benchmarks` permiten reproducir comparativas frente a cuantizaciones UD-IQ3_XXS con decodificacion greedy determinista.
- Inferencia en contenedores o entornos con `llama.cpp` y Ollama: la carga directa con `ollama run hf.co/Qtensor/gemma-4-12b-it-qtensor-GGUF:IQ3_XXS` simplifica el despliegue en equipos de desarrollo sin instalacion manual de pesos.

## Benchmarks y rendimiento
Evaluaciones publicadas por el autor (decodificacion greedy, `temperature=0.0`, `top_k=1`, `seed=42`, `cache_prompt=false`, `llama-server` con CUDA 13.5 y `--ubatch-size 512`, proyector `mmproj-Q8_0.gguf`):

| Metrica | QTensor-6G-IQ3_XXS | QTensor-8G-IQ3_S |
|---|---|---|
| Tamano en disco (GiB / GB) | 4,2997 / 4,6168 | 4,5997 / 4,9389 |
| KLD frente a BF16 | 1,2570 | 1,0392 |
| Perplejidad | no disponible | 75,81 |
| Top-1 agreement | no disponible | 68,13% |
| MATH-500 (estricto / SymPy) | 67% / 70% | 67% / 71% |
| HumanEval (50) | 96,0% (48/50) | 94,0% (47/50) |
| Cierre de CoT 4K | 3/5 (4/5 salida limpia) | 2/5 (4/5 salida limpia) |
| VRAM pico 8K, q8_0 KV + vision | 5,3378 GiB | no disponible en la tabla principal |
| VRAM pico 8K, sin offload de mmproj | 5,0312 GiB | 5,3317 GiB |
| VRAM pico 8K, F16 KV + vision | 5,5934 GiB | 5,8947 GiB |
| Velocidad de decodificacion 8K | 110,0 tok/s (q8_0 KV), 114,2 tok/s (F16 KV) | 109,3 tok/s (F16 KV), 105,5 tok/s |

La model card afirma mejoras de entre +5% y +6% en MATH-500 y de entre +6% y +8% en HumanEval frente a Unsloth UD-IQ3_XXS, aunque la tabla comparativa completa con el modelo de referencia no se incluye en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: 5,0312 GiB (6G, q8_0 KV y vision en CPU) a 5,5934 GiB (6G, F16 KV y vision en GPU) en contexto de 8192 tokens; en la variante 8G, de 5,3317 GiB a 5,8947 GiB.
- GPU objetivo segun el autor: portatiles con 6 GB de VRAM y GPU de escritorio Windows con 8 GB. Las pruebas detalladas se realizaron en una RTX 5080 con Windows 11 y CUDA 13.5.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB y 8 GB con descarga completa de 49/49 capas y sin desbordamiento a CPU.
- Opciones de despliegue: `llama-server`, LM Studio, Ollama y el resto del ecosistema llama.cpp compatible con GGUF. Requiere `--ubatch-size 512` (el valor por defecto) para evitar 0,4073 GiB extra de buffer de computo CUDA0 en tarjetas de 6 GB.
- Throughput y latencia: 110,0 tok/s con KV q8_0 y 114,2 tok/s con KV F16 en la variante 6G; 109,3 tok/s (F16 KV) y 105,5 tok/s (q8_0 KV, sin offload de vision) en la 8G, medidos a contexto de 8K en la configuracion de referencia.

## Comparativa con modelos similares

| Aspecto | QTensor-6G-IQ3_XXS | QTensor-8G-IQ3_S | Unsloth UD-IQ3_XXS |
|---|---|---|---|
| Tamano en disco | 4,2997 GiB | 4,5997 GiB | 4,3211 GiB |
| KLD frente a BF16 | 1,2570 | 1,0392 | no disponible |
| Perplejidad | no disponible | 75,81 | no disponible |
| MATH-500 (estricto / SymPy) | 67% / 70% | 67% / 71% | entre 5 y 6 puntos inferior segun el autor |
| HumanEval (50) | 96,0% | 94,0% | entre 6 y 8 puntos inferior segun el autor |
| Proyector de vision | `mmproj-Q8_0.gguf` (F32 en `v.patch_embd.weight`) | idem | no disponible |
| Licencia | apache-2.0 | apache-2.0 | no disponible |

Alternativa de mayor tamano en el mismo catalogo del autor: `Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF`, un MoE de 26B con 4B activos orientado a entornos con 16 GB de VRAM. El resto de comparativas con modelos de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Alucinacion y sesgos: no se publican evaluaciones de sesgo ni tasas de alucinacion; al ser una cuantizacion agresiva de 3 bits con KLD de 1,0392 a 1,2570 frente a BF16, la deriva distribucional es medible y afecta especialmente a tareas de razonamiento largo.
- Idioma: los idiomas soportados figuran como no disponibles; el rendimiento fuera de ingles y de los idiomas del modelo base no esta verificado.
- Audio: la modalidad de audio nativa de Gemma 4 (`gemma4ua`) es experimental en llama.cpp y no esta cubierta por esta publicacion, que solo cubre texto y vision.
- Vision: es obligatorio usar el `mmproj-Q8_0.gguf` empaquetado; los proyectores F16 de upstream cuantizan `v.patch_embd.weight` a F16 y provocan saturacion de vision (salidas como "white" o tokens `<unused32>`).
- CoT: en contexto de 4K la tasa de cierre correcto es baja (3/5 en la variante 6G y 2/5 en la 8G), por lo que no es recomendable para tareas que dependan de razonamiento encadenado largo sin validacion.
- Rendimiento de hardware: los datos de velocidad y VRAM se midieron en una RTX 5080 con Windows 11 y CUDA 13.5; el rendimiento en otras GPU puede diferir. Usar `--ubatch-size 2048` anade 0,4073 GiB de buffer en tarjetas de 6 GB sin ganancia.
- Licencia: apache-2.0 declarada en el repositorio de la cuantizacion; conviene verificar las condiciones del modelo base google/gemma-4-12B-it antes de un uso comercial, ya que la informacion disponible no detalla terminos adicionales.
- La comparativa frente a Unsloth UD-IQ3_XXS procede del propio autor; las cifras concretas de ese modelo de referencia no se han publicado en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de trazas de evaluacion: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Variante MoE de 26B del mismo autor: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Coleccion QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
