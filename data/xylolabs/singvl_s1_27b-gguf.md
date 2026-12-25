# Xylolabs/SingVL_S1_27B-GGUF

## Resumen

SingVL S1 27B es un modelo multimodal de decisión desarrollado por inclusionAI, construido sobre el backbone Qwen3.5-27B. A diferencia de un modelo generativo convencional, formula cada pregunta como una elección entre etiquetas candidatas y puntúa esas etiquetas en la última posición de entrada, devolviendo probabilidades calibradas. Cubre tres modos de evaluación: Choice (selección de opción con probabilidad por candidato), Noul (probabilidad de que una proposición sí/no sea cierta) y Score (valoración en 2-10 niveles ordenados con nivel esperado).

La ficha que nos ocupa es la cuantización GGUF publicada por Xylolabs, que empaqueta el decodificador y el proyector de visión en formatos Q4_K_M, Q6_K y Q8_0 listos para llama.cpp, junto a un sidecar `mmproj` y una matriz de importancia (`imatrix`). La decisión de indexación propietaria (Decision Index) no está incluida en el GGUF y requiere el checkpoint original.

La relevancia práctica es doble: por un lado, ofrece una alternativa de 27B parámetros (26.896 millones de parámetros según metadatos del Hub) ejecutable en GPU de 24-32 GB con cuantización; por otro, su naturaleza de "modelo de decisión" lo hace apto para tareas de clasificación, enrutado, moderación y evaluación estructurada, con puntuaciones públicas de 74.50 en el panel de texto y 84.496 en el panel de visión del Decision Index 0.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3.5-27B; atención bidireccional completa y causal Gated DeltaNet (GDN) en la lectura de candidatos |
| Parametros totales | 26.895.998.464 (~26.9B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 65.536 tokens en evaluación de texto; soporte de llama.cpp indicado para 8K, 16K y 32K según memoria; máximo de 10.000 tokens en evaluación de visión |
| Tipos de cuantizacion | Q4_K_M (16.817 GB), Q6_K (22.083 GB), Q8_0 (28.596 GB); proyector de visión en Q8_0 o F16; imatrix incluida (27.341 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, llama.cpp) |

## Arquitectura y entrenamiento

SingVL S1 27B se construye sobre el decodificador Qwen3.5-27B. El mecanismo de decisión codifica cada pregunta como un prompt completo y puntúa las etiquetas candidatas en la última posición de entrada combinando atención bidireccional completa con Gated DeltaNet (GDN) causal. El modelo devuelve, para Choice, una probabilidad por cada opción candidata; para Noul una probabilidad de verdad sobre una proposición sí/no; y para Score la probabilidad de cada uno de los 2-10 niveles ordenados más el nivel esperado indexado desde cero.

La evaluación pública del Decision Index 0.3 se realizó con el adaptador Scheme1 v2, BF16 y SDPA, un único forward pass por pregunta, orden nativo de candidatos y temperatura 1, con paneles de 140.178 solicitudes de texto (índice 74.50) y 12.210 de visión (índice 84.496), sin errores de inferencia. La cuantización Xylolabs se generó con llama.cpp empleando una imatrix y se valida frente al decodificador BF16 de SingVL mediante KL y concordancia top-1 sobre WikiText-2, chat y conjuntos held-out. No se dispone de detalles sobre los datos de entrenamiento (número de tokens, composición del dataset o si hubo RLHF/DPO) en la información disponible.

## Capacidades

- Decisión sobre texto o JSON con hasta cuatro imágenes por petición.
- Modo Choice: selección entre etiquetas candidatas con distribución de probabilidad.
- Modo Noul: estimación de probabilidad de verdad para proposiciones sí/no.
- Modo Score: evaluación en escala ordinal de 2 a 10 niveles con nivel esperado.
- Predicción de estado y respuesta en simuladores de interacción (100.00 de exactitud de caso en simulador de electrodomésticos).
- Tool calling y enrutado: BFCL con 97.40 de exactitud de caso exacta y ToolRet con nDCG@10 de 73.01.
- Clasificación de intenciones: BANKING77 con 94.79 macro-F1 y CLINC150+OOS con 96.93 macro-F1.
- Razonamiento multimodal: CV-Bench 90.09, BLINK 89.18, RealWorldQA 88.62, InfographicVQA 99.18.
- Comprensión de documentos e infografía: CharXiv 88.91, KIE (CORD+FUNSD) 96.47.
- Moderación de contenido visual: Hateful Memes con 85.08.
- Evaluación de indicaciones e inferencia: ContractNLI 86.67 macro-F1, ANLI 81.98 macro-F1.
- No soporta generación de texto libre ni decodificación autoregresiva. La inferencia de decisión (Decision Index) requiere el checkpoint original y su código.

## Casos de uso

- Agente de enrutado de herramientas en producción: con BFCL de 97.40 y ToolRet nDCG@10 de 73.01, el modelo permite elegir la herramienta o candidato correcto en pipelines de function calling. Se integraría como un paso de scoring sobre el prompt completo y el conjunto de herramientas disponibles.
- Moderación de contenido visual: con Hateful Memes en 85.08 y comprobación visual sobre hasta cuatro imágenes, puede clasificar imágenes y capturas como apropiadas o no, devolviendo la probabilidad para umbralizar la revisión humana.
- Atención al cliente con enrutado de intenciones: BANKING77 (94.79 macro-F1) y CLINC150+OOS (96.93 macro-F1) lo sitúan como candidato para clasificación de tickets y consultas con soporte multilingüe en caso de estar el backbone Qwen3.5 adaptado.
- Verificación documental y KIE: con KIE (CORD+FUNSD) en 96.47 y CharXiv en 88.91, sirve para extraer y validar campos de facturas, recibos y gráficos, devolviendo probabilidades por etiqueta o nivel de confianza.
- Evaluación de calidad de respuestas con escala ordinal: el modo Score con 2-10 niveles permite puntuar respuestas de otro LLM en rangos ordenados y obtener el nivel esperado, útil en pipelines de evaluación automática y anotación.
- Simulación y decisión secuencial de estado: en el simulador de electrodomésticos obtiene 100.00 de exactitud de caso, lo que permite decidir acciones en entornos controlados con estado discreto, en conjunción con un agente de entorno.
- Puntuación de relevancia y ranking: con ToolRet y SGD/SGD-X se puede emplear como rernanker de candidatos (preguntas, documentos o herramientas) puntuando cada opción con el modo Choice.
- Razonamiento visual para QA de producto: CV-Bench 90.09 y RealWorldQA 88.62 permiten responder preguntas estructuradas sobre escenas, objetos y escenas reales en aplicaciones como revisión de calidad o inventario.

## Benchmarks y rendimiento

Panel público Decision Index 0.3 (texto y visión):

| Panel | Public Index | Solicitudes completadas | Errores de inferencia |
|---|---:|---:|---:|
| Texto | 74.50 | 140.178 | 0 |
| Visión | 84.496 | 12.210 | 0 |

Visión (11 benchmarks):

| Benchmark | Accuracy | Skill |
|---|---:|---:|
| CV-Bench | 90.09 | 83.65 |
| BLINK | 89.18 | 83.25 |
| RealWorldQA | 88.62 | 81.41 |
| CharXiv | 88.91 | 85.21 |
| InfographicVQA | 99.18 | 98.91 |
| Mind2Web | 95.68 | 94.24 |
| Winoground | 95.50 | 91.00 |
| KIE (CORD+FUNSD) | 96.47 | 94.19 |
| Moderation (Hateful Memes) | 85.08 | 70.16 |
| R-Bench-M | 63.16 | 55.78 |
| MMMU-Pro vision | 61.39 | 55.71 |

Texto (selección de los 43 benchmarks reportados):

| Benchmark | Metrica | Raw | Skill |
|---|---|---:|---:|
| BFCL | exact case accuracy | 97.40 | 96.49 |
| ToolRet | nDCG@10 | 73.01 | 68.84 |
| API-Bank | accuracy | 86.81 | 86.56 |
| BANKING77 | macro-F1 | 94.79 | 94.72 |
| CLINC150+OOS | macro-F1 | 96.93 | 96.91 |
| RouterBench † | selected quality | 79.64 | 52.26 |
| Simulador de electrodomesticos | exact case accuracy | 100.00 | 100.00 |
| SGD/SGD-X † | macro-F1 | 60.41 | 34.13 |
| ContractNLI | macro-F1 | 86.67 | 80.72 |
| ANLI | macro-F1 | 81.98 | 73.01 |
| BPoMP | accuracy | 99.50 | 99.01 |
| Humicroedit | accuracy | 68.84 | 37.67 |
| POP909-CL | accuracy | 84.83 | 84.71 |
| cfcolor | accuracy | 74.10 | 48.21 |
| MMLU † | accuracy | 89.80 | 86.40 |
| GPQA Diamond | accuracy | 64.29 | 52.38 |
| ARC-Easy † | accuracy | 99.41 | 99.21 |
| ARC-Challenge † | accuracy | 97.35 | 96.47 |
| WinoGrande | accuracy | 95.74 | 91.48 |
| HellaSwag | accuracy | no disponible (truncado en el original) | no disponible |

Verificación de cuantización frente al decodificador BF16 de SingVL (llama.cpp stock):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 16.817 GB | 0.036781 | 94.407% | 0.020147 | 93.618% | 0.018942 | 95.343% | 2/2 |
| Q6_K | 22.083 GB | 0.011689 | 97.436% | 0.003349 | 97.775% | 0.002990 | 98.137% | 2/2 |
| Q8_0 | 28.596 GB | 0.007702 | 98.490% | 0.001606 | 98.716% | 0.001278 | 98.843% | 2/2 |

## Requisitos de hardware

- VRAM recomendada por cuantización (tamaño de archivo más proyector de visión de 0.626 GB): Q4_K_M en 24 GB con contexto 16K; Q6_K en 32 GB con contexto 32K; Q8_0 en 48 GB con contexto 32K.
- GPUs orientativas: RTX 4090 (24 GB) para Q4_K_M con 16K; A6000/L40S (48 GB) o A100 40 GB para Q8_0; H100 para Q8_0 con contexto extendido hasta 32K.
- Sí cabe en consumer de gama alta: Q4_K_M require 24 GB y Q6_K require 32 GB (por ejemplo dos RTX 4090 con offload).
- Despliegue con llama.cpp a partir de b7990 (`llama-cli` para texto, `llama-mtmd-cli` para imagen). Los sidecars `mmproj-SingVL_S1_27B-Q8_0.gguf` y `SingVL_S1_27B.imatrix` están disponibles en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado publico | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SingVL S1 27B (GGUF) | ~26.9B | 65.536 (eval) / 32K llama.cpp | Decision Index 74.50 texto, 84.496 vision | Apache 2.0 | GGUF en HF + checkpoint base inclusionAI |
| Modelos generativos de ~27B (Qwen3.5-27B y derivados) | ~27B | Según variante | No evaluados en Decision Index 0.3 | Según variante | HF |
| Clasificadores dedicados de texto (fine-tunes tipo DeBERTa/RoBERTa) | <1B | 512-4K | No comparables a Decision Index | MIT/Apache según | HF |

La comparación rigurosa solo es posible en el espacio de "modelos de decisión" evaluados con el Decision Index 0.3, para el que no hay datos de terceros en la información entregada. Frente a clasificadores dedicados, SingVL ofrece capacidad multimodal y contexto de 65K a cambio de un coste computacional mucho mayor. Frente a modelos generativos de su tamaño, la ventaja es la devolución de probabilidades calibradas y el ahorro de decodificación (un solo forward pass).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, sino probabilidades sobre etiquetas candidatas. No sirve para chat abierto ni redacción.
- La inferencia de decisión (Decision Index, Noul, Score, enrutado de agentes) no está empaquetada en el GGUF: requiere el checkpoint original y su código de inferencia.
- La cuantización introduce degradación medible: Q4_K_M baja al 94.41% de concordancia top-1 en WikiText-2 frente al BF16, con KL 0.0368; para tareas sensibles conviene Q6_K o Q8_0.
- No se publican idiomas soportados; la información multilingüe es heredada del backbone Qwen3.5 y debe validarse.
- Limitación de contexto en visión: la evaluación usó 10.000 tokens como máximo, por debajo del máximo de texto (65.536).
- Riesgo de calibración: las probabilidades dependen de la implementación del lector de candidatos (atención bidireccional + GDN); reproducir otros adaptadores de evaluación puede alterar el resultado.
- El repositorio ocupa 69.1 GB por contener varias cuantizaciones; desplegar una sola variante reduce a 16.8-28.6 GB.
- Sin información sobre sesgos; se recomienda auditoría en productos de moderación (Hateful Memes 85.08, skill 70.16 indica margen).
- Licencia Apache 2.0 permite uso comercial con atribución y notificación de modificaciones según LICENSE y NOTICE.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/singvl_s1_27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release llama.cpp b7990: https://github.com/ggml-org/llama.cpp/releases/tag/b7990
- Checkpoint y código de inferencia del modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/d8282123fdb9a345767477a676bd1e53faded594/inference
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/SingVL_S1_27B-GGUF/blob/main/NOTICE
