# QUASAR-QAT/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la coleccion de cuantizaciones GGUF de alta fidelidad del modelo Qwen4-35B-A3B, publicada por QUASAR-QAT bajo licencia Apache 2.0. Se trata de un modelo de lenguaje multimodal (texto e imagen) con arquitectura MoE y 56.376.690.560 parametros totales segun los metadatos del Hub, del que el autor declara 35B de parametros y 3B activos (denominacion A3B). La version base, Qwen/Qwen4-35B-A3B, esta orientada a razonamiento con modo thinking, generacion de codigo, conversacion multi-turno y comprension de imagenes.

La relevancia de esta ficha reside en que el repositorio distribuye 12 niveles de cuantizacion, desde IQ1_S (9,74 GB) hasta Q8_0 (38,61 GB), todos con tipos GGML estandar y sin kernels personalizados, lo que permite ejecutarlos en llama.cpp, Ollama, LM Studio y servidores compatibles en Apple Silicon (Metal), NVIDIA CUDA, Vulkan y CPU. Ademas, incluye un cabezal de decodificacion especulativa MTP (multi-token prediction) incorporado en cada cuantizacion y un proyector multimodal mmproj separado para las capacidades de vision.

El objetivo practico es permitir el despliegue local y en servidor de un MoE de 56,4B parametros en GPUs de consumo (desde 12 GB de VRAM con IQ1_S hasta 24 GB con cuantizaciones de 2 a 4 bits) manteniendo una divergencia KL reducida frente al modelo base en BF16, segun las mediciones publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer con cabezal MTP de decodificacion especulativa; multimodal (texto e imagen) mediante proyector mmproj |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el autor declara 35B en el nombre del modelo |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 12 niveles GGML estandar: IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K y Q8_0; mas mmproj en BF16 (903 MB) y Q8_0 (614 MB), y tablas n-gram opcionales en BF16, Q8_0 e IQ4_NL |
| Idiomas soportados | ingles y multilingue (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, dividido en dos ficheros por tier (-00001-of-00002.gguf y -00002-of-00002.gguf) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 56,38B parametros totales con 3B activos por token, orientado a generacion de texto e imagen a texto (pipeline image-text-to-text). Incorpora un modo de razonamiento con etiquetas think y un cabezal MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa; el autor indica que la version actualizada del cabezal MTP, fechada el 7 de diciembre, alcanza un 83,1% de aceptacion de borrador y una media de 3,46 tokens por paso con los parametros `--spec-type draft-mtp --spec-draft-n-max 3`.

Las cuantizaciones se han producido mediante entrenamiento consciente de la cuantizacion (QAT, quantization-aware training) con el metodo QUASAR de QUASAR-QAT, documentado en arXiv:2608.13966, y con tablas imatrix. El autor afirma que la revision v2 reduce la divergencia KL hasta un 10,8% y el error de cola p99.9 hasta un 17,0% respecto a la primera publicacion, manteniendo identico el diseno de los ficheros y la velocidad. No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento original del modelo base, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think para separar el razonamiento de la respuesta final.
- Generacion de codigo y resolucion de problemas matematicos; el autor reporta resultados en AIME 2025 y GPQA-Diamond.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj suministrado, que LM Studio y `llama-server -hf` detectan automaticamente.
- Conversacion multi-turno y generacion de texto en ingles y multilingue.
- Decodificacion especulativa integrada mediante el cabezal MTP, sin necesidad de modelo borrador externo.
- Compatibilidad con los formatos de prompt y plantillas de Qwen4 en llama.cpp, Ollama y LM Studio.
- Soporte de vision en Apple Silicon (Metal), CUDA, Vulkan y CPU al usar tipos GGML estandar.
- El autor no documenta explicitamente tool calling ni function calling en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido en local: con Q2_K_XL o Q4_K_M en una GPU de 16 a 24 GB se puede resolver problemas tipo AIME o GPQA manteniendo el modo thinking y una precision cercana al BF16, segun las metricas del autor.
- Asistente de codigo en estaciones de trabajo sin conexion: usar Q5_K_M o Q6_K en llama.cpp con `--spec-type draft-mtp` para obtener velocidades de decodificacion de 128 a 170 tok/s en una RTX 6000 Ada y acelerar iteraciones de edicion sobre repositorios privados.
- Analisis de documentos e imagenes: desplegar el modelo con el proyector mmproj en LM Studio u Ollama para describir capturas, diagramas o graficos dentro de un flujo conversacional, sin depender de APIs externas.
- Servicio de chat multi-usuario autoalojado: con Q4_K_M (21,54 GB) en una GPU de 24 GB o Q2_K_XL (14,00 GB) en 16 GB, servir una API compatible con OpenAI mediante `llama-server` y procesar prefill a 2.506-5.770 tok/s.
- Evaluacion por lotes de conjuntos de datos: usar IQ2_S (13,38 GB) en una Mac con 24 GB de memoria unificada para clasificar o resumir lotes de textos y comparar resultados con el modelo BF16 usando la divergencia KL como criterio de calidad.
- Prototipado en Apple Silicon: ejecutar IQ2_XXS o IQ2_S en equipos M-series para pruebas de concejo de agentes multi-paso con contexto conversacional, aprovechando la compatibilidad con MLX (variante separada en el repositorio) y Metal.
- Investigacion sobre cuantizacion: reproducir las comparaciones de KLD, p99.9 y top-1 frente a Unsloth Dynamic v3.1 e ISTA-DASLab GSQ-RCO con los scripts mencionados en el paper y el repositorio de codigo.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| AIME 2025 avg@4 | 75,8% (Q4_K_M) frente a 75,0% BF16 y 73,3% UD-IQ4_NL | Autor |
| GPQA-Diamond | 82,3% (Q5_K_M) frente a 81,8% BF16 (67,4 GB) | Autor |
| GPQA-Diamond | 80,8% (Q2_K_XL, 14,00 GB) = 98,8% del BF16; empata con UD-Q8_0 | Autor |
| GPQA-Diamond | 63,6% (IQ1_S, 9,74 GB) | Autor |
| Wiki-2048 KLD | 0,2742 (IQ1_S), 0,1887 (IQ2_XXS), 0,139 (IQ2_S) | Autor, frente a BF16 |
| Chat KLD | 0,2273 (IQ1_S), 0,1588 (IQ2_XXS) | Autor, frente a BF16 |
| Reduccion de KLD vs Unsloth UD v3.1 | -13,7% Wiki / -14,6% Chat (Q4_K_M); -10,1% / -12,2% (Q5_K_M); -18,7% / -20,2% (Q6_K); -19,6% / -19,8% (Q8_0) | Autor |
| Reduccion de p99.9 vs Unsloth | -22,4% (Q4_K_M), -21,3% (Q5_K_M), -22,9% (Q6_K), -22,2% (Q8_0) | Autor |
| Reduccion frente a ISTA-DASLab GSQ-RCO en niveles 2-3 bits | -9,4% a -29,2% Wiki KLD; -7,3% a -28,5% Chat KLD; -23,3% a -41,6% p99.9 | Autor |
| Decodificacion (RTX 6000 Ada) | 128,6-170,7 tok/s | llama-bench, `-p 512 -n 128 -ngl 99` |
| Prefill (RTX 6000 Ada) | 2.506-5.770 tok/s | llama-bench |
| Servicio con MTP | 176,3 tok/s; aceptacion de borrador 83,1%; 3,46 tokens/paso | Autor |

Las cifras de KLD son divergencias de vocabulario completo con `llama-perplexity --kl-divergence --chunks 40 -c 2048` frente al BF16 base, segun la model card. No se han publicado resultados de MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 8,94 GB en GPU (tier IQ1_S, 9,74 GB en disco) hasta 38,61 GB para Q8_0; Q2_XXS ocupa 11,06 GB en GPU, Q2_S 12,58 GB, Q4_K_M 21,54 GB y Q5_K_M 25,78 GB.
- Compatibilidad en GPU de consumo: IQ1_S cabe en una GPU de 12 GB; IQ2_XXS, IQ2_S y Q2_K_XL en una de 16 GB; Q4_K_M y Q5_K_M requieren 24 GB (RTX 3090/4090) o memoria unificada equivalente en Mac (24 GB para 2 bits, 16 GB para IQ1_S).
- GPU profesionales: NVIDIA RTX 6000 Ada es la plataforma de referencia del autor para las metricas de velocidad; A100 y H100 no aparecen en la informacion disponible, aunque son compatibles por usar GGML estandar con CUDA.
- Opciones de despliegue: llama.cpp, `llama-server` (incluido `llama-server -hf`), Ollama, LM Studio y Strata; existe ademas una variante NVFP4 para Blackwell, W4A16-G128 para vLLM y MLX 4-bit para Mac.
- Latencia y throughput: 128,6-170,7 tok/s de decodificacion y 2.506-5.770 tok/s de prefill en RTX 6000 Ada con llama-bench; 176,3 tok/s en servicio con MTP y 3,46 tokens por paso.
- El repositorio ocupa 556,9 GB en total por la suma de todos los tiers y ficheros auxiliares; conviene descargar solo la variante deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (QUASAR-QAT) | 56,38B totales / 3B activos | no disponible | GPQA-Diamond 80,8% en Q2_K_XL; KLD inferior a Unsloth e ISTA en todos los niveles comparados | Apache 2.0 | Hugging Face (GGUF), Ollama, LM Studio |
| Qwen4-35B-A3B-GGUF (Unsloth Dynamic v3.1) | mismos parametros base | no disponible | Referencia de comparacion; peor KLD y p99.9 segun el autor | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B GSQ-RCO (ISTA-DASLab) | mismos parametros base | no disponible | -9,4% a -29,2% Wiki KLD peor que QUASAR en 2-3 bits | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 original) | 56,38B / 3B activos | no disponible | GPQA-Diamond 81,8%; AIME 2025 avg@4 75,0%; 67,4 GB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los datos de calidad y velocidad proceden del propio autor; conviene reproducir la evaluacion con el propio conjunto de evaluación antes de comprometerlo en producción.
- El modelo base puede alucinar en tareas de razonamiento prolongado; el modo thinking no elimina este riesgo y aumenta el consumo de tokens.
- Los idiomas documentados son ingles y multilingue, sin garantia de rendimiento uniforme fuera de ingles.
- La cuantizacion IQ1_S (9,74 GB) presenta la mayor divergencia frente al BF16 (KLD 0,2742 en Wiki-2048) y un GPQA-Diamond de 63,6%: no es recomendable para tareas sensibles a la precision.
- La decodificacion especulativa MTP requiere invocar explicitamente `--spec-type draft-mtp`; sin ese flag la velocidad es la de decodificacion estandar.
- La vision depende de cargar el proyector mmproj; no todos los clientes lo detectan automaticamente fuera de LM Studio y `llama-server -hf`.
- El repositorio completo ocupa 556,9 GB; descargar todos los tiers puede agotar el espacio en disco.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y revisarse la licencia del modelo base Qwen4-35B-A3B antes de su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper: https://arxiv.org/abs/2608.13966
- Pagina del proyecto: https://quasar-qat.github.io/
- Codigo: https://github.com/vincentcounathe/quasar-qat
- Variante Swift-Qwen4 GGUF: https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
- NVFP4 (Blackwell): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-NVFP4
- W4A16-G128 (vLLM): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-W4A16-G128
- MLX 4-bit (Mac): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-MLX-4bit
- Coleccion: https://huggingface.co/collections/QUASAR-QAT/qwen4-35b-a3b-gguf-quasar-qat-6b1c74d3317a016b75dc527d
