# netprojects/Nemotron-Dory-1.0-4B-MLX-nvfp4

## Resumen

Nemotron-Dory-1.0-4B-MLX-nvfp4 es una conversión a formato MLX de 4 bits (NVFP4) del modelo de razonamiento Dory 1.0 4B de NVIDIA, publicada por NetProjects (Internet Projects Ltd), una entidad no afiliada a NVIDIA. El modelo original es un "looped language model": un bloque compartido de capas se ejecuta entre 1 y 4 veces (2 por defecto), de modo que un mismo conjunto de pesos ofrece un dial entre velocidad y precision. El objetivo de esta build es ejecutar el modelo en Apple Silicon con la máxima eficiencia de memoria y velocidad.

La build reutiliza los pesos NVFP4 originales de NVIDIA sin recuantizar: cada valor de 4 bits y cada escala de bloque se copian literalmente al formato `nvfp4` nativo de MLX, y solo los embeddings y la cabeza de salida (que NVIDIA mantiene en bf16) se almacenan en 8 bits. El resultado ocupa 2.6 GB en disco, funciona en Macs de 8 GB de RAM y, segun las mediciones del autor en un M5 Max, es aproximadamente 1.4 veces más rápido que la build de 8 bits con una perplejidad equivalente a bf16.

Es relevante por su enfoque de bajo nivel: demuestra que los pesos calibrados en NVFP4 por NVIDIA pueden migrarse a MLX conservando las escalas originales, con menos deriva de cuantización que una recuantización desde bf16 (KL 0.07 frente a 0.13). El modelo razona antes de responder mediante etiquetas think, y su uso principal es la generación de texto y conversación en inglés sobre hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque de capas compartido y repetido (looped language model), 1 a 4 bucles, 2 por defecto |
| Parametros totales | 4B (segun el nombre del modelo; alcance del recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; las pruebas del autor usan prompts de 16K tokens y caches de ventana deslizante |
| Tipos de cuantizacion | NVFP4 de 4 bits (bloques de 16 con escala E4M3 de 8 bits y escala extra por matriz); embeddings y cabeza de salida en 8 bits |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 (etiquetada como "other") |
| Formato de pesos | safetensors en formato MLX (layout fusionado: Q, K, V y gate en una matriz; gate y up de MLP en una matriz) |

## Arquitectura y entrenamiento

Dory 1.0 4B es un modelo de lenguaje del tipo "looped": en lugar de apilar capas distintas, comparte un bloque de capas y lo ejecuta un número configurable de veces (de 1 a 4), con 2 como valor por defecto. Este diseño permite ajustar en inferencia el compromiso entre precisión y coste computacional sin cambiar los pesos. Segun las mediciones del autor, la perplejidad en WikiText-2 mejora al aumentar los bucles (12.01 con 1 bucle, 11.59 con 2 y 11.52 con 4 en la build NVFP4), con la contrapartida de latencia.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta build concreta está en la conversión: MLX `nvfp4` usa los mismos bloques de 16 y escalas de bloque que el checkpoint NVFP4 de NVIDIA, así que se copian byte a byte. Como Dory normaliza la salida de casi todas las matrices (lo que cancela la escala por matriz), para las dos matrices donde la escala sí importa (la gate de salida de atención y la gate del MLP) esa escala se pliega en las escalas por canal existentes. El script de conversión es `scripts/convert_nvfp4.py` del repositorio `dory-mlx`.

## Capacidades

- Generación de texto y conversación en inglés, con modo de razonamiento previo a la respuesta mediante etiquetas think (las respuestas incluyen la cadena de razonamiento y son más largas que las de un modelo de chat convencional).
- Razonamiento matemático básico y de varios pasos: el ejemplo de la model card verifica 17 × 23 = 391.
- Ajuste de esfuerzo computacional en inferencia mediante el número de bucles (1 a 4).
- Caches de ventana deslizante verificadas: prefill por trozos y decodificación token a token coinciden con una pasada completa (top-1 >= 99.3%, KL <= 0.0007).
- No hay información sobre tool calling, function calling, uso de agentes, capacidades multilingües (solo inglés declarado), visión ni audio.

## Casos de uso

- Asistente de razonamiento local en un Mac de 8 GB: la build NVFP4 ocupa 2.6 GB y deja espacio para el sistema operativo y un prompt largo; permite razonamiento en varios pasos sin GPU dedicada.
- Procesamiento de documentos largos en Apple Silicon: con bucles de 2, el autor mide 2,600 tokens/s leyendo un prompt de 16K tokens y 7.3 GB de memoria pico, lo que hace viable el análisis de informes extensos.
- Generación de texto en inglés en etapa de exploración: 2.6 GB de descarga y un script de Python de pocas líneas mediante `dory_mlx` permiten probar un modelo de razonamiento sin infraestructura de servidor.
- Comparación de compromiso precisión/velocidad: el dial de bucles permite ejecutar el mismo modelo en modo rápido (1 bucle, 149 tokens/s) o más preciso (4 bucles, 59 tokens/s en el M5 Max) segun la tarea.
- Aplicaciones embebidas en portatiles Apple con memoria limitada: la perplejidad de WikiText-2 (11.59) es casi idéntica a la de la build bf16 (11.62) con un tercio del tamaño (2.6 GB frente a 8.0 GB).
- Pipelines de texto en inglés que toleren salida con cadena de razonamiento, como resúmenes con justificación o preguntas de respuesta corta con verificación, aprovechando la concordancia del 89% en top-1 con bf16.
- Desarrollo y evaluación de arquitecturas looped: el código y la build permiten experimentar con el número de bucles por defecto y medir el efecto en perplejidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K en la model card). Los únicos datos son internos del autor:

| Metrica | NVFP4 (2.6 GB) | 8-bit (4.2 GB) | bf16 (8.0 GB) |
|---|---|---|---|
| Perplejidad WikiText-2, 1 bucle | 12.01 | 12.05 | 12.04 |
| Perplejidad WikiText-2, 2 bucles | 11.59 | 11.64 | 11.62 |
| Perplejidad WikiText-2, 4 bucles | 11.52 | 11.58 | 11.56 |
| Generación a 2 bucles (tokens/s) | 99 | 69 | 39 |
| Coincidencia top-1 con bf16 (2 bucles) | 89% | 97% | referencia |

| Medición en M5 Max (128 GB, MLX 0.32, greedy) | 1 bucle | 2 bucles | 4 bucles |
|---|---|---|---|
| Generación, prompt corto (tokens/s) | 149 | 99 | 59 |
| Generación tras prompt de 16K (tokens/s) | 124 | 82 | 49 |
| Lectura de prompt de 16K (tokens/s) | 4,130 | 2,600 | 1,500 |
| Memoria pico con prompt de 16K (GB) | 6.1 | 7.3 | 9.8 |

## Requisitos de hardware

- Memoria: descarga de 2.6 GB; el autor recomienda Macs de 8 GB o más y señala que la descarga debe ser como máximo el 60% de la memoria del equipo.
- Memoria pico medida en M5 Max (128 GB): 6.1 GB (1 bucle), 7.3 GB (2 bucles) y 9.8 GB (4 bucles) con un prompt de 16K tokens.
- Hardware objetivo: Apple Silicon; construido y probado en un MacBook Pro M5 Max con MLX 0.32.4 y mlx-lm 0.32.2. No hay datos para GPUs NVIDIA ª AMD en esta build.
- Despliegue: paquete `dory_mlx` installable desde GitHub (`pip install "git+https://github.com/internet-projects/dory-mlx"`), con interfaz de línea de comandos y API de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: hasta 149 tokens/s con 1 bucle y prompts cortos, 99 tokens/s con 2 bucles y 59 tokens/s con 4 bucles en el M5 Max; la velocidad cae aproximadamente un 17% con prompts de 16K tokens.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoría en la información proporcionada. La comparación más directa es con las otras builds del mismo modelo publicadas por NetProjects:

| Build | Tamano | Generación a 2 bucles | Perplejidad WikiText-2 (2 bucles) | Coincidencia top-1 con bf16 |
|---|---|---|---|---|
| NVFP4 4-bit (esta) | 2.6 GB | 99 tokens/s | 11.59 | 89% |
| 8-bit | 4.2 GB | 69 tokens/s | 11.64 | 97% |
| bf16 | 8.0 GB | 39 tokens/s | 11.62 | referencia |

La build NVFP4 es la más rápida y ligera; la de 8 bits ofrece mayor fidelidad de salida.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; no hay garantía de calidad multilingüe.
- Las respuestas incluyen la cadena de razonamiento (etiquetas think), por lo que son más largas que las de un modelo de chat convencional y consumen más tokens de salida.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la model card; las cifras disponibles son perplejidad y coincidencia top-1 frente a la build bf16.
- La cuantización a 4 bits introduce deriva respecto a bf16: 89% de coincidencia top-1 y KL 0.061 a 2 bucles; el autor recomienda la build de 8 bits cuando se busca máxima fidelidad.
- No está afiliada a NVIDIA; la publicación corre a cargo de NetProjects (Internet Projects Ltd).
- Licencia OpenMDW-1.1, etiquetada como "other": conviene revisar el texto de la licencia antes de un uso comercial en producción.
- El alcance del recuento de parámetros está sin verificar; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La inferencia está limitada al ecosistema MLX y Apple Silicon; no hay soporte documentado para GPUs NVIDIA ni para otros runtimes como vLLM o llama.cpp.
- Los datos de rendimiento proceden de un único equipo (M5 Max de 128 GB) y de mediciones en decodificación greedy; el rendimiento en otros chips no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-nvfp4
- Modelo base NVFP4 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-NVFP4
- Model card bf16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Repositorio dory-mlx: https://github.com/internet-projects/dory-mlx
- MLX: https://github.com/ml-explore/mlx
- Build de 8 bits: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-bf16
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
