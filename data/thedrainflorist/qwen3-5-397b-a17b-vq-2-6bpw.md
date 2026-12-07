# TheDrainFlorist/Qwen3.5-397B-A17B-VQ-2.6bpw

## Resumen

Qwen3.5-397B-A17B-VQ-2.6bpw es una cuantización vectorial (vector quantization, VQ) del modelo Qwen3.5-397B-A17B de Alibaba Qwen, publicada por el usuario TheDrainFlorist. El objetivo es hacer correr un modelo MoE de gran escala en Apple Silicon mediante MLX, reduciendo el peso de texto a 105,5 GiB con una tasa nominal de 2,6 bits por peso. No es un modelo nuevo: es un checkpoint derivado que conserva la arquitectura, el tokenizador y el comportamiento del modelo base, pero sustituye los pesos bf16 por códigos y escalas de un codebook vectorial de 64 elementos.

La relevancia de esta build está en su posición dentro de una escalera de cuantizaciones VQ publicada por el mismo autor: se sitúa entre la VQ-2.4bpw (95,7 GiB, uso diario) y la VQ-3.1bpw (125,3 GiB, calidad). Frente al comparador affine de la comunidad en 2,6 bits (120,6 GiB), esta versión ocupa menos espacio y obtiene una divergencia KL media de 94,2 millinats por token frente a 223,8, siempre según las mediciones del propio autor.

El checkpoint incluye además la torre de visión en bf16 (+0,85 GiB) y una cabeza MTP opcional para decodificación especulativa (+5,4 GiB), con una descarga total de 111,8 GiB. El runtime VQ viaja dentro del repositorio como `model.py`, por lo que funciona con `mlx-lm` estándar sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe en MLX), con torre de vision y cabeza MTP opcional |
| Parametros totales | 59.163.500.216 (~59,2 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization (VQ) a 2,6 bits por peso, grupos de 64 elementos, con formato vq-skipzero; torre de vision en bf16; cabeza MTP en q6 |
| Idiomas soportados | en (segun metadatos del repo y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con `model.py` embebido como runtime |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-397B-A17B es un transformer de mezcla de expertos. Esta build no reentrena nada: aplica cuantización vectorial sobre los pesos del profesor bf16, agrupando pesos en grupos de 64 elementos y sustituyéndolos por códigos de un codebook más escalas. Los módulos de expertos de las 60 capas están ajustados a la geometría propia de esta tasa, tras una corrección publicada el 2026-09-20 que reajustó las capas 57, 58 y 59 (9 de 180 módulos de expertos) que habían caído por error a affine 3 bits con grupo 64. La corrección hace la build uniforme y ligeramente más pequeña y peor, algo esperado al retirar bits de las capas finales.

La revisión vq-skipzero del 2026-10-01 elimina del disco y de memoria las filas de pesos cuyo valor ronda 1e-29 (el 12,43% de los grupos), que producen ceros exactos; las filas vivas quedan idénticas byte a byte. El runtime embebido incluye kernels de expertos VQ, un kernel de codebook en dispositivo para geometrías de codebook grande (hasta 1,46x en prefill en las tasas afectadas), una relajación de subvectores irregulares (hasta 1,34x), una rama d8 fusionada y una memoización de routing (aproximadamente un 2%). Los cambios de kernel son bit-idénticos o equivalentes a 1 ULP. La decodificación especulativa se apoya en una cabeza MTP servida como sidecar, que requiere el fork `mtp-stage1` de exo.

## Capacidades

- Generación de texto conversacional en inglés, con el comportamiento del modelo base Qwen3.5-397B-A17B.
- Generación de imágenes descrita en la model card: la torre de visión bf16 se distribuye junto al checkpoint y se verificó la generación de texto e imagen en un pipeline exo de 2 nodos.
- Razonamiento y código: la escalera VQ reporta KL sobre corpus de prosa, código público y literatura, lo que indica que el modelo conserva capacidades de código y texto literario, aunque degradadas respecto al profesor.
- Decodificación especulativa mediante cabeza MTP opcional (sidecar `mtp-head-q6.safetensors`).
- Ejecución multi-Mac mediante pipeline exo (verificado en 2 nodos).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de gran escala en Apple Silicon: un estudio o desarrollador con varios Macs unidos por exo puede servir un MoE de 59,2 mil millones de parámetros en 105,5 GiB de pesos de texto, algo inviable con el checkpoint bf16 completo.
- Experimentación con cuantización vectorial: el repositorio sirve como referencia práctica de un pipeline VQ completo (codebook, skipzero, kernels MLX) para investigadores que estudien compresión de modelos.
- Evaluación comparativa de tasas de bits: la escalera publicada (2.2, 2.4, 2.6, 3.1 bpw) permite medir el compromiso entre tamaño y KL con un instrumento común, útil para decidir qué build desplegar.
- Generación de texto asistida por imagen en local: con la torre de visión bf16 incluida, se pueden procesar entradas visuales y producir descripciones o respuestas textuales sin salir del entorno Apple.
- Servicio de chat de un solo flujo con baja concurrencia: con MTP activado en exo, las peticiones se sirven secuencialmente, adecuado para uso interactivo individual y no para cargas concurrentes.
- Docencia y demostraciones: el tamaño de descarga (111,8 GiB) y el requisito de hardware lo hacen apto para laboratorios con equipos de gama alta, no para portátiles convencionales.
- Reproducción de mediciones KL: los corpus y el instrumento descritos permiten replicar la comparación entre builds y verificar la corrección de las capas 57-59.

## Benchmarks y rendimiento

La model card publica divergencia KL (millinats por token) frente al profesor bf16, con caché top-64, 12288 tokens y tres corpus, además de top-1. No hay datos de MMLU, HumanEval ni GSM8K.

| Build | GiB (texto) | Prosa | Codigo | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-2.2bpw (v2, mixta) | 88,7 | 276,4 | 98,6 | 183,1 | 186,0 | 84,8% |
| VQ-2.4bpw | 95,7 | 230,4 | 87,7 | 134,1 | 150,7 | 86,2% |
| VQ-2.6bpw (esta) | 105,5 | 164,1 | 58,1 | 60,5 | 94,2 | 88,5% |
| spicyneuron 2.6bit (affine) | 120,6 | 332,1 | 98,4 | 241,0 | 223,8 | 83,5% |
| VQ-3.1bpw | 125,3 | 91,4 | 32,3 | 16,3 | 46,7 | 91,7% |

El autor advierte que estas filas son solo de la escalera VQ y no son comparables con la tabla de comparadores affine medida en prosa con 2048 tokens en un instrumento anterior. También señala que la perplejidad no es monótona en calidad en esta familia y que debe priorizarse el KL.

## Requisitos de hardware

- Peso de texto: 105,5 GiB; con torre de visión, 106,35 GiB; con cabeza MTP, 111,75 GiB. La descarga completa es de 111,8 GiB.
- Memoria residente: el autor indica que la revisión skipzero reduce la memoria residente en aproximadamente la misma cantidad que el ahorro en disco (13,67 GiB respecto a la revisión anterior de 119,21 GiB).
- Hardware objetivo: Apple Silicon con memoria unificada; el autor indica que necesita la misma clase de hardware que la build VQ-3.1bpw (125,3 GiB de texto), lo que implica configuraciones de memoria unificada muy alta o agregación multi-Mac.
- Multi-nodo: pipeline exo verificado en 2 nodos para texto e imagen.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; el formato es MLX y no se documenta soporte CUDA.
- Despliegue: `mlx-lm` estándar sin parches, con el runtime `model.py` embebido; exo (fork `mtp-stage1`) para multi-nodo y MTP. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Aceleración de prefill: hasta 1,46x en geometrías de codebook grande y hasta 1,34x en la relajación de subvectores, solo en las tasas afectadas; no se reclama una aceleración global.
- Latencia y throughput absolutos: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad (KL medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-VQ-2.6bpw | 59,2 mil millones (safetensors) | no disponible | 105,5 GiB texto | 94,2 millinats/token | apache-2.0 | MLX, Apple Silicon |
| Qwen3.5-397B-A17B-VQ-2.4bpw | no disponible | no disponible | 95,7 GiB texto | 150,7 millinats/token | apache-2.0 | MLX, Apple Silicon |
| Qwen3.5-397B-A17B-VQ-3.1bpw | no disponible | no disponible | 125,3 GiB texto | 46,7 millinats/token | apache-2.0 | MLX, Apple Silicon |
| spicyneuron 2.6bit (affine) | no disponible | no disponible | 120,6 GiB texto | 223,8 millinats/token (medición distinta) | no disponible | no disponible |
| Qwen/Qwen3.5-397B-A17B (base bf16) | no disponible | no disponible | no disponible | referencia (profesor) | apache-2.0 | Hugging Face |

La comparación con el checkpoint base en bf16 no es posible en tamaño ni requisitos a partir de la información disponible; el profesor se usa únicamente como referencia de KL.

## Limitaciones y advertencias

- Degradación medible respecto al profesor bf16: 94,2 millinats por token de KL medio, con peor comportamiento en prosa (164,1) que en código (58,1) y literatura (60,5).
- La corrección del 2026-09-20 implica que las cifras publicadas antes de esa fecha eran ligeramente optimistas; conviene usar solo las métricas re-medidas.
- La perplejidad no es un indicador fiable de calidad en esta familia; el autor recomienda KL sobre logits cacheados.
- Idiomas: solo inglés según los metadatos; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto: no disponible en la información proporcionada.
- Concurrencia: con MTP activado, exo sirve peticiones de forma secuencial, por lo que no es apto para cargas concurrentes o multiagente en esa configuración.
- Dependencia de hardware Apple Silicon y de MLX; no hay evidencia de funcionamiento en CUDA ni en otros runtimes.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta build; heredados del modelo base, sobre el que no se aportan evaluaciones de seguridad.
- Licencia apache-2.0 permite uso comercial, pero el modelo derivado conserva las obligaciones y avisos del modelo base; conviene revisar la licencia de Qwen3.5-397B-A17B.
- Repositorio con 49 descargas y 0 likes: validación comunitaria muy escasa; el autor es un particular, no el equipo de Qwen.
- El runtime viaja como código Python dentro del checkpoint (`model.py`); conviene auditar ese archivo antes de ejecutarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.5-397B-A17B-VQ-2.6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Runtime y utilidades Knurlogic: https://github.com/noahzelezny/Knurlogic
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
