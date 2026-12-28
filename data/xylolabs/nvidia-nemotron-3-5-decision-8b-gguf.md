# Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-GGUF es la cuantizacion en formato GGUF, con calibracion por matriz de importancia (imatrix), del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16 original de NVIDIA. La publica el usuario Xylolabs y esta pensada para ejecutarse con llama.cpp en hardware de consumo o inferencia local, sin necesidad de GPU de datacenter. El modelo base es un transformer denso de 8,49 mil millones de parametros con atencion bidireccional, derivado de la arquitectura Ministral 3, y con una ventana de entrada maxima de 131.072 tokens (128K).

El modelo no es un generador de texto generalista: esta disenado para "puntuar decisiones" (decision scoring) sobre un estado o contexto textual, expuesto entre otros mediante un endpoint propio en llama.cpp (`/v1/systemone`) al que se le envia un estado y un conjunto de preguntas tipificadas a evaluar. El repositorio incluye ademas cuantizaciones con calidad medida frente al BF16 de referencia (divergencia KL por cuantizacion) y tamanaos de 4,24 GB a 9,03 GB. Con 2.888 descargas desde el 20 de diciembre de 2026, su relevancia inmediata es practica: permite ejecutar localmente un modelo de 8B orientado a decidir en una GTX/RTX de 16 GB o menos con 32K de contexto en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Ministral 3 con atencion bidireccional |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (repo de 47,7 GB en total) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 8,49B parametros basado en la arquitectura Ministral 3, con atencion bidireccional, lo que implica que el modelo "lee" el estado/contexto completo antes de evaluar las preguntas que se le presentan. El formato original de NVIDIA es BFloat16 y tiene una longitud maxima de entrada de 131.072 tokens por lectura del modelo para todo el layout de atencion. No se extraen de la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF/DPO.

Esta version concreta es una cuantizacion post-entrenamiento mediante imatrix, realizada por Xylolabs sobre el commit `cb83b363e8` del modelo BF16. El repositorio publica tablas de divergencia KL frente al BF16 en WikiText-2, chat y texto held-out, lo que permite elegir cuantizacion segun presupuesto de memoria. La tarea especializada ("decision") se expone mediante los tags `decision-model` y `conversational` y se ejemplifica con un endpoint propio en llama.cpp.

## Capacidades

- Evaluacion de decisiones: el modelo puntua/evalua un estado textual (`state`) frente a preguntas tipificadas (`questions`) mediante el endpoint `/v1/systemone`.
- Comprension de contexto largo: hasta 131.072 tokens de entrada con atencion bidireccional.
- Generacion conversacional: etiquetado como `conversational` y `text-generation`.
- Uso via llama-server (llama.cpp), compatible con endpoints estandarizados del repositorio (`endpoints_compatible`).
- Capacidades multilingues: no disponible en la informacion suministrada.
- No se documentan capacidades de vision, audio, tool calling o agentes multietapa en la informacion disponible.

## Casos de uso

- Enrutado y clasificacion de peticiones: dado un texto de estado (por ejemplo, un mensaje de usuario), pedirle que evalue preguntas tipificadas para decidir a que flujo o intencion pertenece; la atencion bidireccional permite ver el texto completo antes de decidir.
- Triaje de incidencias: con hasta 128K tokens de contexto se puede cargar un historial de tickets o un documento extenso y evaluar decisiones sobre el estado descrito.
- Integracion en pipeline de agentes como capa de razonamiento previo: llama-server expone el modelo por HTTP y se puede consultar desde un orquestador para puntuar opciones antes de ejecutar acciones.
- Prototipado offline en portatil con GPU de consumo: Q4_K_M (5,21 GB) o IQ4_XS (4,95 GB) caben en GPUs de 8 GB y permiten pruebas de concepto sin cloud.
- Evaluacion comparativa de cuantizaciones: las tablas de KL/Top-1 del repo permiten decidir calidad frente a memoria en despliegues reales.
- Servicio local de bajo coste en una workstation: Q8_0 (9,03 GB) con 32K de contexto cabe en 16 GB de VRAM, util para servicios internos de scoring sin dependencia de API.

## Benchmarks y rendimiento

No se han publicado resultados estandar de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente al BF16, medidas con llama.cpp (b13270, `-ngl 99`):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,03 GB | 0,00216 | 0,00087 | 0,00333 | 0,00212 | 99,38% |
| Q6_K | 6,97 GB | 0,00388 | 0,00305 | 0,01372 | 0,00689 | 98,69% |
| Q5_K_M | 6,24 GB | 0,00743 | 0,00695 | 0,01599 | 0,01013 | 98,66% |
| Q5_K_S | 5,92 GB | 0,00979 | 0,00981 | 0,02226 | 0,01396 | 98,08% |
| Q4_K_M | 5,21 GB | 0,01285 | 0,01332 | 0,02496 | 0,01704 | 97,68% |
| Q4_K_S | 5,17 GB | 0,01529 | 0,01471 | 0,02729 | 0,01910 | 97,68% |
| IQ4_XS (<4,5 bpw) | 4,95 GB | 0,02511 | 0,03225 | 0,06525 | 0,04087 | 96,43% |
| Q3_K_M (<4,5 bpw) | 4,24 GB | 0,08824 | 0,06312 | 0,14716 | 0,09951 | 94,87% |

## Requisitos de hardware

- VRAM estimada en inferencia: las cuantizaciones ocupan entre 4,24 GB (Q3_K_M) y 9,03 GB (Q8_0) de pesos; hay que anadir KV cache para el contexto. El repo indica que Q8_0 cabe en una GPU de 16 GB con 32K de contexto.
- GPU recomendadas: el autor no las enumera; por tamano, Q8_0 encaja en una RTX 4080/4090 (16-24 GB) o similar; Q4_K_M encaja en tarjetas de 8 GB (RTX 4060/3060 Ti, etc.).
- Ejecucion en GPU de consumo: si, las cuantizaciones de ~5 GB caben en tarjetas de 8 GB sin contexto muy prolongado; las de <4,5 bpw (IQ4_XS, Q3_K_M) son las sugeridas por el autor para configuraciones limitadas de memoria.
- Opciones de despliegue: llama.cpp (llama-server v1.2.0 y build b13270 usada en las mediciones); tambien es posible usarlo con herramientas GGUF compatibles, pero no se documentan otras en el repo.
- Latencia y throughput estimados: no disponibles en la informacion suministrada.
- Nota de repositorio: el repo completo ocupa 47,7 GB porque aloja todas las cuantizaciones a la vez; no hace falta descargarlas todas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (MLU, etc.) de modelos alternativos en la informacion registrada, por lo que la comparativa se limita a parametros y disponibilidad:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B (BF16) | 8,49B | 128K | OpenMDW-1.1 | safetensors/BF16 | Modelo original de NVIDIA; variante NVFP4 disponible en el Hub |
| Nemotron 3.5 Decision 8B GGUF (este) | 8,49B | 128K | OpenMDW-1.1 | GGUF (Q3_K_M a Q8_0) | Cuantizado por Xylolabs con imatrix; ejecucion local |
| Nemotron 3.5 Decision 8B NVFP4 | 8,49B | 128K | OpenMDW-1.1 | FP4 | Orientado a GPU con soporte FP4 de NVIDIA |

No se han localizado alternativas de la misma tarea (modelos de "decision scoring") con metricas comparables en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo cuantizado derivado: el rendimiento puede variar frente al BF16 segun cuantizacion; las cuantizaciones <4,5 bpw (IQ4_XS, Q3_K_M) tienen KL medio de 0,041 y 0,100 respectivamente.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue sin validacion adicional.
- Sesgos conocidos y riesgo de alucinacion: no hay informacion publicada en el repo sobre estos puntos.
- Restricciones de licencia: OpenMDW-1.1, heredada del modelo base de NVIDIA; conviene revisar los terminos completos antes de uso comercial.
- El modelo esta orientado a una tarea especifica (decision scoring) y a un formato de entrada concreto (estado + preguntas); no debe tratarse como sustituto de un LLM general.
- El endpoint `/v1/systemone` es una convencion de llama.cpp; la integracion en plataformas de terceros puede requerir adaptador.
- El repo pesa 47,7 GB en total: descargar solo el fichero GGUF necesario.
- La model card no documenta versionado de cambios ni tokens de escuela, y los enlaces a modelos comparables o de examen externo transversal no estan disponibles.

## Enlaces

- [Hugging Face: Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF](https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF)
- [Modelo base: nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16)
- [Variante NVFP4](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4)
- [Guia del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-decision-8b-gguf/)
- [llama.cpp releases (v1.2.0)](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0)
- [OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- [NVIDIA API Catalog](https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b)
- [Pagina de desarrollador de Nemotron](https://developer.nvidia.com/nemotron)
- [BENCHMARKS.md del repo](https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF/blob/main/accuracy-by-size.csv)
