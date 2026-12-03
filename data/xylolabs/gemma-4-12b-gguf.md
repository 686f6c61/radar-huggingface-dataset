# Xylolabs/gemma-4-12B-GGUF

## Resumen

`Xylolabs/gemma-4-12B-GGUF` es un conjunto de cuantizaciones en formato GGUF del modelo base `google/gemma-4-12B`, publicadas por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer denso de aproximadamente 11.900 millones de parametros (11.907.350.576 segun los pesos en safetensors) desarrollado por Google, del que esta publicacion elimina las torres de vision y audio, conservando unicamente la parte de generacion de texto.

La relevancia de esta ficha es practica: el repositorio ofrece ocho niveles de cuantizacion (desde Q8_0 de 12,67 GB hasta Q2_K de 4,83 GB) acompanados de una matriz de importancia (`.imatrix`) y de una tabla de fidelidad frente a los pesos BF16 medida con divergencia KL y acuerdo top-1 sobre WikiText-2 y texto reservado. Esto permite elegir el fichero segun la VRAM disponible sin renunciar a criterios cuantitativos de perdida de calidad.

El modelo esta publicado bajo licencia Apache 2.0 y declara soporte de idiomas ingles y coreano. La ventana de contexto no se especifica en la informacion disponible; los ejemplos de la model card utilizan `-c 8192` y la tabla de hardware recomienda 32K de contexto, pero no se confirma un valor oficial de longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `google/gemma-4-12B`); esta publicacion es una cuantizacion GGUF sin torres de vision ni audio |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma oficial; los ejemplos usan 8192 tokens y la guia de hardware recomienda 32K |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con matriz de importancia `.imatrix`) |
| Idiomas soportados | en (ingles), ko (coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original se distribuye en safetensors |
| Tamano del repositorio | 63,0 GB |
| Version minima de llama.cpp | b8730 o superior |
| Fecha de publicacion | 2026-11-27 (actualizado 2026-12-03) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-12B`, un transformer denso de 11,9 mil millones de parametros. Esta publicacion concreta no entrena ningun modelo: aplica cuantizacion post-entrenamiento con llama.cpp sobre los pesos BF16 del modelo base, descartando las torres de vision y audio para producir un artefacto puramente de generacion de texto. La cuantizacion de los niveles K-quant se ha realizado con una matriz de importancia (`gemma-4-12B.imatrix`, 15 MB) generada a partir de datos de calibracion, lo que mejora la preservacion de pesos relevantes en niveles agresivos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni innovaciones arquitectonicas especificas del modelo base en la informacion proporcionada. La model card se limita a documentar el proceso de cuantizacion y sus resultados de fidelidad.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y respuesta a instrucciones heredados del modelo base `google/gemma-4-12B`.
- Ejecucion local en llama.cpp sobre CUDA, Metal o CPU, sin dependencia de servicios en la nube.
- Inferencia determinista con `--temp 0`, util para tareas de evaluacion y extraccion.
- Compatible con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue detras de APIs compatibles.
- Al eliminar las torres de vision y audio, no ofrece capacidades multimodales en esta version.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de cuantizaciones: la tabla de KL y acuerdo top-1 permite seleccionar el nivel adecuado para un experimento midiendo la perdida real frente a BF16 antes de comprometerse con un despliegue.
- Inferencia local en estaciones de trabajo con GPU de consumo: el fichero Q4_K_M (7,38 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, lo que permite prototipar asistentes de texto sin infraestructura cloud.
- Despliegue en equipos Apple Silicon: los ficheros Q8_0 (12,67 GB) se ejecutan en Mac Studio con memoria unificada de 128 GB o superior, segun la guia del autor, aprovechando Metal.
- Servicio de generacion de texto en CPU: el Q2_K (4,83 GB) o el Q3_K_M (6,09 GB) permiten servir el modelo en servidores sin GPU, aceptando la perdida de calidad documentada (acuerdo top-1 del 76,7% y 86,9% respectivamente).
- Generacion de texto en coreano e ingles: util para pipelines bilingues de resumen, redaccion o clasificacion en esos dos idiomas, que son los declarados por el autor.
- Integracion en pipelines de CI/CD para pruebas de regresion de prompts: el binario `llama-completion` con `--temp 0` y `-n 64` permite ejecutar comprobaciones deterministas y baratas sobre el modelo cuantizado.
- Experimentacion con llama.cpp y la API compatible de endpoints: el tag `endpoints_compatible` sugiere su uso como backend local de servicios que hablan el protocolo de endpoints estandar.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Lo que si se publica es una tabla de fidelidad de cada cuantizacion frente a los pesos BF16, medida con divergencia KL y acuerdo top-1 sobre WikiText-2 y texto reservado, ademas de una comprobacion de respuesta (Answer check, sobre 7 preguntas):

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 23,832 GB | - | - | - | - | 4/7 |
| Q8_0 | 12,670 GB | 0,002641 | 98,196% | 0,004226 | 98,078% | 5/7 |
| Q6_K | 9,786 GB | 0,006105 | 97,069% | 0,008533 | 96,569% | 4/7 |
| Q5_K_M | 8,547 GB | 0,012492 | 95,824% | 0,017216 | 95,412% | 5/7 |
| Q4_K_M | 7,381 GB | 0,036705 | 93,363% | 0,048709 | 92,451% | 5/7 |
| Q4_K_S | 7,024 GB | 0,042997 | 92,794% | 0,057802 | 91,490% | 5/7 |
| IQ4_XS | 6,635 GB | 0,051350 | 92,078% | 0,069030 | 89,000% | 4/7 |
| Q3_K_M | 6,087 GB | 0,127171 | 86,873% | 0,174189 | 83,843% | 5/7 |
| Q2_K | 4,830 GB | 0,436462 | 76,696% | 0,607151 | 69,804% | 6/7 |

El autor compara ademas sus cuantizaciones con las de ggml-org y DhruvalLabs. En Q8_0, Xylolabs y ggml-org son identicos (KL 0,002641, top-1 98,196%); DhruvalLabs obtiene un top-1 ligeramente superior (98,245%) pero peor KL (0,002755). En Q4_K_M la diferencia es mas marcada: Xylolabs logra KL 0,036705 y top-1 93,363% frente a KL 0,080468 y top-1 89,549% de DhruvalLabs. En Q2_K, DhruvalLabs se degrada severamente (KL 4,351662, top-1 20,588%), mientras que Xylolabs mantiene KL 0,436462 y top-1 76,696%.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion: Q8_0 12,67 GB, Q6_K 9,79 GB, Q5_K_M 8,55 GB, Q4_K_M 7,38 GB, Q4_K_S 7,02 GB, IQ4_XS 6,64 GB, Q3_K_M 6,09 GB, Q2_K 4,83 GB. Hay que anadir el espacio del contexto KV cache.
- GPU recomendadas por el autor: RTX 4090 y RTX 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell GDDR7 (96 GB); H200 HBM3e (141 GB); B200 (192 GB); B300 HBM3e (288 GB).
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q8_0 y contexto 32K, y con mayor holgura usando Q4_K_M o inferiores.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB), todos con Q8_0 y contexto 32K segun el autor.
- Opciones de despliegue: llama.cpp version b8730 o superior, con soporte CUDA, Metal y CPU. El tag `endpoints_compatible` sugiere compatibilidad con APIs de endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base `google/gemma-4-12B` en la informacion proporcionada, por lo que la comparativa se limita a las alternativas de cuantizacion del mismo modelo publicadas por otros autores, usando las metricas de fidelidad del propio repositorio:

| Publicacion | Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs (este repo) | Q8_0 | 12,670 GB | 0,002641 | 98,196% | apache-2.0 |
| ggml-org | Q8_0 | 12,670 GB | 0,002641 | 98,196% | no disponible |
| DhruvalLabs | Q8_0 | 12,670 GB | 0,002755 | 98,245% | no disponible |
| Xylolabs (este repo) | Q4_K_M | 7,381 GB | 0,036705 | 93,363% | apache-2.0 |
| DhruvalLabs | Q4_K_M | 7,381 GB | 0,080468 | 89,549% | no disponible |
| Xylolabs (este repo) | Q2_K | 4,830 GB | 0,436462 | 76,696% | apache-2.0 |
| DhruvalLabs | Q2_K | 4,830 GB | 4,351662 | 20,588% | no disponible |

No se han publicado en la informacion disponible comparaciones con modelos de otros desarrolladores (Llama, Mistral, Qwen, etc.) del mismo tamano.

## Limitaciones y advertencias

- Esta publicacion no incluye las torres de vision ni audio del modelo base; no es apta para tareas multimodales.
- Solo declara soporte de ingles y coreano; el rendimiento en castellano no esta documentado y no deberia asumirse.
- La longitud de contexto oficial no se especifica; los 32K de la guia de hardware son una recomendacion operativa, no una especificacion confirmada.
- Las cuantizaciones agresivas degradan la calidad de forma notable: Q2_K cae a un acuerdo top-1 del 76,7% en WikiText-2 y del 69,8% en held-out, y Q3_K_M al 86,9% y 83,8%. Para produccion conviene Q5_K_M o superior.
- La comprobacion de respuesta (Answer check) se realiza sobre solo 7 preguntas, una muestra demasiado pequena para extraer conclusiones robustas.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de veracidad ni de sesgos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el fichero `NOTICE` del repositorio para conocer las condiciones heredadas del modelo base de Google.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar correctamente estos GGUF.
- El repositorio ocupa 63,0 GB, por lo que la descarga completa de todos los ficheros exige espacio en disco considerable; conviene descargar solo el nivel necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Organizacion Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp (requerido, version b8730 o superior): no se proporciona enlace en la informacion disponible
- Paper, blog o demo del modelo base: no disponible en la informacion proporcionada
