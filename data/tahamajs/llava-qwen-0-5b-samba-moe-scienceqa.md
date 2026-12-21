# tahamajs/llava-qwen-0.5b-samba-moe-scienceqa

## Resumen

`llava-qwen-0.5b-samba-moe-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante la tecnica de "attention surgery" del framework NeuralOps. El autor, tahamajs, sustituye las capas de atencion cuadratica de 18 de las 24 capas del decoder Qwen2 por bloques hibridos `SambaMoEBlock` (combinacion de SSM tipo Samba/Mamba y mezcla de expertos con copia de pesos preentrenados), manteniendo congelados el vision tower SigLIP, el proyector MLP y seis capas de atencion cuadratica como anclas.

El modelo esta especializado en razonamiento visual sobre ScienceQA (subconjunto STEM con imagenes) y se distribuye como un delta quirurgico de solo 910,19 MB en safetensors FP16, un 46,5 % menos que el checkpoint base completo (1,66 GB). Su relevancia radica en que demuestra que es posible comprimir y modularizar un VLM de 0,5B parametros con arquitecturas hibridas SSM+MoE y recuperar el rendimiento mediante destilacion de conocimiento en apenas 44 pasos de optimizacion sobre una RTX 3090.

El modelo esta pensado como pieza de investigacion reproducible dentro del "Attention Surgery Zoo" de NeuralOps, no como un asistente multimodal de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (SigLIP vision tower + MLP projector + decoder Qwen2) con 18/24 capas sustituidas por bloques `SambaMoEBlock` (SSM + MoE hibrido, patron `hybrid_3_1`) |
| Parametros totales | No disponible (el checkpoint es un delta quirurgico de 910,19 MB en FP16; el modelo base es de 0,5B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (formato de pesos del checkpoint); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 910,19 MB) + `surgical_manifest.json` (schema `neuralops.surgery/v2`, 1074 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un vision tower SigLIP de 27 capas congelado, un proyector MLP de 2 capas y un decoder Qwen2 de 24 capas con dimension oculta D=1024, 16 cabezas y head_dim=64. Sobre esa base, NeuralOps aplica una cirugia selectiva: 18 de las 24 capas del decoder reemplazan su `self_attn` por `SambaMoEBlock`, un bloque hibrido que combina capas de espacio de estados (SSM) con mezcla de expertos (REAP-MoE) y copia de pesos preentrenados. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan atencion cuadratica como anclas, siguiendo el patron `hybrid_3_1`. Los MLPs del decoder, los embeddings, el proyector y el vision tower permanecen congelados y no se guardan en el delta.

El entrenamiento se realizo con destilacion de conocimiento sobre el dataset `derek-thomas/ScienceQA` (subconjunto STEM con imagenes, split de validacion) en una NVIDIA GeForce RTX 3090 de 24 GB. Se ejecutaron 44 pasos de optimizacion en dos etapas (15 en la etapa 1 y 29 en la etapa 2), con una duracion total de 120,5 segundos y un pico de VRAM de 20.312 MB. El resultado pasa de una perplejidad de 1.158,13 en zero-shot a 3,99 tras la destilacion, y la precision sube del 42,50 % al 43,75 %, frente al 63,75 % del profesor original.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) con formato conversacional.
- Razonamiento visual sobre preguntas de ciencia con soporte de imagen (ScienceQA, subconjunto STEM).
- Respuesta a preguntas de opcion multiple con formato de letra de opcion.
- Procesamiento de imagenes mediante el vision tower SigLIP congelado y el proyector MLP.
- Plantilla de chat incluida (`chat_template.json`) para formateo de conversaciones.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni otras modalidades (audio, video).

## Casos de uso

- Evaluacion reproducible de tecnicas de attention surgery: el checkpoint sirve como punto de partida para comparar bloques SSM+MoE frente a atencion cuadratica en un VLM de 0,5B, gracias al manifiesto `surgical_manifest.json` que registra la topologia exacta de las capas modificadas.
- Investigacion en destilacion de conocimiento multimodal: el par (profesor, estudiante) con metricas de perplejidad antes y despues permite estudiar cuantos pasos de KD son necesarios para recuperar el rendimiento tras la cirugia.
- Prototipado de VLM compactos en entornos con VRAM limitada: el delta de 910 MB en FP16 puede cargarse en GPUs de consumo (RTX 3090 o inferiores) para experimentar con arquitecturas hibridas sin necesidad de infraestructura de datacenter.
- Benchmarking de compresion arquitectonica: la reduccion del 46,5 % en tamano de artefacto frente al modelo base permite medir el compromiso entre ahorro de almacenamiento y precision en tareas STEM.
- Educacion e investigacion academica sobre SSM y MoE: el bloque `SambaMoEBlock` es un ejemplo concreto de como integrar capas de espacio de estados y mezcla de expertos en un decoder transformer existente.
- Validacion de pipelines NeuralOps: el modelo se carga con `neuralops.hub.load_surgeried_model` y sirve como test de integracion para el framework y su formato de manifiestos quirurgicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Profesor (baseline) | Zero-shot (pre-KD) | Final (post-KD) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 42,50 | 43,75 | +1,25 |
| Perplexity | 2,45 | 1.158,13 | 3,99 | -1.154,14 |

Evaluacion sobre ScienceQA (subconjunto STEM con imagenes, split de validacion). El autor no publica comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el delta de pesos ocupa 910,19 MB en FP16; con el vision tower y el proyector del modelo base cargados, el consumo total ronda los 2-3 GB en FP16.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 20.312 MB, por lo que para la fase de destilacion se necesita al menos una GPU de 24 GB. Para inferencia basta una GPU de consumo con 4 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: la model card documenta exclusivamente la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el checkpoint es un delta quirurgico que requiere el modelo base y el runtime NeuralOps.
- Latencia y throughput: no disponibles. El autor solo reporta tiempos de entrenamiento (120,5 s para 44 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA acc. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-samba-moe-scienceqa` | 0,5B (base) | No disponible | 43,75 % | MIT | Hugging Face (delta NeuralOps) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % | No disponible | Hugging Face |
| Otros VLM de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico punto de comparacion documentado es el modelo base, que supera al checkpoint quirurgico en 20 puntos de accuracy a costa de un artefacto un 46,5 % mas grande (1,66 GB frente a 910,19 MB).

## Limitaciones y advertencias

- El modelo es un delta quirurgico: no puede cargarse de forma autonoma, requiere el checkpoint base `llava-hf/llava-interleave-qwen-0.5b-hf` y el runtime NeuralOps.
- La precision cae 20 puntos respecto al profesor (43,75 % frente a 63,75 %), por lo que no es adecuado para tareas STEM en produccion sin validacion adicional.
- Entrenado y evaluado unicamente sobre ScienceQA en ingles; no hay evidencia de generalizacion a otros dominios ni idiomas.
- El autor marca las metricas como `verified: false`; no han sido reproducidas por terceros.
- El numero de descargas (54) y likes (0) indica un modelo de investigacion sin adopcion comunitaria.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 0,5B con una cirugia agresiva, la fidelidad factual puede degradarse fuera del dominio de entrenamiento.
- La licencia MIT se aplica al codigo de NeuralOps; conviene revisar la licencia del modelo base antes de uso comercial.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-samba-moe-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `SambaMoEBlock`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/samba_moe.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
