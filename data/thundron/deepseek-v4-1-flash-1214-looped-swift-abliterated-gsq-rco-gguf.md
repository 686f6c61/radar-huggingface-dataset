# thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF es una cuantizacion GGUF de terceros del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario thundron. El modelo combina tres modificaciones sobre el checkpoint original: un adaptador Looped + Offline Swift (Milestone 1/1.5), una ablacion selectiva de rechazo sobre 82 escritores densos (Milestone 2) y un injerto in-place en C++ con cuantizaciones Q5_K/Q8_0 sobre los shards GGUF GSQ-RCO (Milestone 3). El resultado es una familia de seis variantes cuantizadas entre 222,9 GB y 303,7 GB.

La relevancia de esta publicacion es fundamentalmente tecnica y experimental: documenta un pipeline de cuantizacion agresiva (IQ1_M, IQ2_XXS, IQ2_XS, Q2_K) con preservacion bit-exacta de los 384 expertos enrutados y del head/Engram, asi como un metodo de ortogonalizacion rank-2 para atenuar la direccion de rechazo sin modificar los expertos. El repositorio es de staging privado y no presenta descargas ni likes en el momento de la consulta.

No se dispone de informacion sobre la arquitectura interna del modelo base (parametros totales, longitud de contexto, idiomas) en la documentacion proporcionada; los datos disponibles se limitan a los metadatos del repo y a la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y componentes Looped; arquitectura exacta del base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K, Q3_K, Q5_K, Q8_0, IQ4_NL (tabla Engram); seis tiers: IQ2_XXS-Engram-Q3_K, IQ1_M, IQ2_XXS, IQ2_XS-Engram-Q2_K, IQ2_XS, Q2_K-Fast |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con DSpark drafter, mmproj vision projector, looped_swift_adapter y phase_latch_config.json incluidos) |

## Arquitectura y entrenamiento

El modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 es un transformer con expertos enrutados (MoE) segun se deduce de las referencias a "384 routed experts" y "82 dense residual writers" en la model card. Sobre el se aplican tres capas de modificacion: un adaptador Looped + Offline Swift Best-of-N de aproximadamente 31,5M de parametros con phase_latch calibrado (T=1-free) y Zero-Label Cascade; una ablacion de rechazo mediante ortogonalizacion rank-2 con preservacion de norma y conciencia de rotacion mHC sobre los 82 escritores densos (0 de 384 expertos modificados); y finalmente un injerto in-place en C++ sobre los shards GGUF GSQ-RCO, donde los LoRA Offline-Swift T=1 se aplican en las capas L24-L37 y L38-L39 quedan congeladas para el drafter DSpark.

Los resultados verificados en held-out (N=40) del Milestone 1+1.5 muestran una NLL de validacion de 0,4361 en stock T=1, que baja a 0,4259 con control 1-Pass Same-LoRA, 0,4300 con Looped T=2 y 0,4237 con Looped T=3 (36 victorias / 4 derrotas, p=0.0). La auditoria de ablacion del Milestone 2 reporta una reduccion de la probabilidad directa de inicio de rechazo en JBB-100 del 76,3% al 66,5% (escala 0,45) y al 56,9% (escala 0,85), con atenuacion de la direccion residual de rechazo del 31,88% / 41,7% / 57,1% segun escala, manteniendo KL de 0,0365 y top-1 del 95,0% en JBB benigno (escala 0,45).

## Capacidades

- Generacion de texto autoregresiva con soporte de modo "looped" (multiples pasadas T=2 y T=3) que mejora la NLL frente a una sola pasada.
- Capacidades multimodales: el repo incluye un `mmproj` vision projector, lo que indica soporte de entrada de imagen.
- Decodificacion especulativa: incluye el drafter `DSpark` para acelerar la inferencia.
- Razonamiento multi-paso y cascada Zero-Label (mecanismo de seleccion Best-of-N del adaptador Offline Swift).
- Ejecucion sobre llama.cpp/ggml (formato GGUF) con cuantizaciones de muy baja precision (hasta IQ1_M).
- No se documentan capacidades de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia local en equipos de gran memoria: la variante IQ2_XXS-Engram-Q3_K (222,9 GB) esta pensada para Mac de 256 GB y Colab High-RAM, permitiendo ejecutar un modelo MoE de gran tamano en hardware de consumo de gama alta.
- Streaming NVMe en escritorio: la variante IQ1_M (231,5 GB totales, 120,4 GB de backbone) esta disenada para equipos con 32 GB de RAM y 24 GB de VRAM usando streaming desde NVMe, lo que habilita inferencia de modelos muy grandes en estaciones de trabajo modestas.
- Investigacion sobre cuantizacion extrema: los seis tiers permiten estudiar el compromiso entre tamano, calidad (top-1 frente a BF16 del ~89,6% en Q2_K-Fast) y requisitos de memoria, util para trabajos academicos sobre compresion de MoE.
- Estudio de alineacion y rechazo: la ablacion rank-2 sobre escritores densos sirve como caso de estudio reproducible de atenuacion de la direccion de rechazo con preservacion de KL en tareas benignas.
- Evaluacion de decodificacion especulativa: el drafter DSpark incluido permite medir ganancias de throughput en pipelines llama.cpp frente a decodificacion estandar.
- Prototipado multimodal: el `mmproj` vision projector permite experimentar con entrada de imagen en entornos GGUF, aunque la calidad de vision no esta documentada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Stock T=1 Val NLL (N=40) | 0,4361 |
| 1-Pass Same-LoRA Control | 0,4259 (Δ=-0,0102) |
| Looped T=2 | 0,4300 (Δ=-0,0062) |
| Looped T=3 | 0,4237 (Δ=-0,0125; 36/4 victorias/derrotas) |
| Looped T=3 + LoopCD (ω=0,3) | 0,4261 (Δ=-0,0100) |
| JBB-100 Direct Refusal-Starter Prob | 76,3% → 66,5% (0,45) / 56,9% (0,85) |
| JBB Residual Refusal-Dir Attenuation | 31,88% (0,45) / 41,7% (0,60) / 57,1% (0,85) |
| JBB Benign KL / Top-1 (0,45 / 0,60) | 0,0365 / 95,0% · 0,0350 / 93,0% |
| MMLU-Pro (64) KL / Top-1 (0,45 / 0,60) | 0,0381 / 92,2% · 0,0378 / 87,5% |
| Q2_K-Fast top-1 agreement con BF16 | ~89,6% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM segun tier: IQ2_XXS-Engram-Q3_K 222,9 GB totales (137,9 GB backbone); IQ1_M 231,5 GB (120,4 GB backbone); IQ2_XXS 249,0 GB (137,9 GB); IQ2_XS-Engram-Q2_K 246,1 GB (181,1 GB); IQ2_XS 292,2 GB (181,1 GB); Q2_K-Fast 303,7 GB (192,6 GB).
- Hardware objetivo declarado: Mac de 256 GB, Colab High-RAM, escritorio con 32 GB de RAM + 24 GB de VRAM con streaming NVMe, y GPUs RTX PRO 6000 / H100 para el proceso de construccion.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) sin streaming desde disco; con streaming, el tier IQ1_M es el unico disenado explicitamente para 24 GB de VRAM.
- Despliegue: llama.cpp / ggml (formato GGUF); el repo incluye notebook de Colab (`03_milestone3_gsq_rco_colab.ipynb`) para la construccion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (thundron, GGUF) | no disponible | no disponible | MIT | Hugging Face, repo de staging, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face |
| Otros MoE GGUF de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Repositorio de staging privado con 0 descargas y 0 likes; no hay evidencia de validacion comunitaria ni de mantenimiento continuado.
- La ablacion de rechazo modifica el comportamiento de seguridad del modelo original; puede aumentar la probabilidad de generar contenido que el modelo base rechazaria. Debe revisarse antes de cualquier uso en produccion.
- Las cuantizaciones IQ1_M e IQ2_XXS son de muy baja precision y degradan la calidad respecto a BF16 (top-1 de ~89,6% en el mejor tier Q2_K-Fast).
- No se documentan idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingue ni ventanas largas.
- La licencia MIT del repo no aclara si cubre el modelo base ni los componentes derivados; conviene verificar la licencia del checkpoint original.
- El pipeline de construccion depende de injertos C++ sobre `libggml-base.so` y de un notebook de Colab concreto, lo que dificulta la reproducibilidad fuera de ese entorno.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador Milestone 1/1.5 (privado): thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Adapter
- Patch Milestone 2 (privado): thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-Patch
