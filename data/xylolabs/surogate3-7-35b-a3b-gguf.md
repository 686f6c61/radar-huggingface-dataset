# Xylolabs/Surogate3.7-35B-A3B-GGUF

## Resumen

Surogate3.7-35B-A3B GGUF es la version cuantizada en formato GGUF del modelo Surogate3.7-35B-A3B, publicado por Xylolabs. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.505.251.456 parametros totales, de los cuales aproximadamente 3.000 millones estarian activos por token segun la nomenclatura A3B. El modelo base esta orientado a tareas de agente, uso de herramientas y razonamiento multimodal (pipeline image-text-to-text), y esta optimizado para su ejecucion con llama.cpp en CUDA, Metal o CPU.

La relevancia de esta publicacion radica en que ofrece cuantizaciones listas para produccion con metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) publicadas para cada variante, ademas de un sidecar de proyeccion multimodal (mmproj) para las capacidades de vision. El repositorio incluye un imatrix para cuantizacion guiada por importancia, lo que suele mejorar la calidad de las cuantizaciones de baja precision. Con licencia Apache 2.0 y soporte de tool calling, es una opcion practica para despliegues locales de agentes con requisitos moderados de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | hasta 128K (segun tabla de hardware; configuracion de ejemplo a 32K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 35.505.251.456 parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento computacional cercano al de un modelo denso de 3B manteniendo la capacidad de representacion de un modelo de 35B. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal (entrada de imagen y texto), habilitado mediante sidecars mmproj en cuantizaciones Q8_0 (610,66 MB) y F16 (899,28 MB).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card proporcionada se centra en las cuantizaciones GGUF y no en el proceso de entrenamiento del modelo base. La publicacion incluye un imatrix (384,36 MB) que se utiliza para guiar la cuantizacion por importancia de pesos, una tecnica que reduce la perdida de calidad en cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multimodal: procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Modo de razonamiento activado por defecto ("thinking mode"), desactivable mediante `enable_thinking:false` en el chat template.
- Soporte de tool calling y function calling, segun las etiquetas del repositorio.
- Capacidades orientadas a agentes y razonamiento multi-paso.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU.

## Casos de uso

- Agentes de codigo locales: el modelo puede integrarse en flujos de agentes que ejecutan herramientas y razonan en varios pasos, aprovechando el soporte de tool calling y el modo thinking para tareas de planificacion y edicion de codigo.
- Asistentes conversacionales con contexto largo: con ventanas de hasta 64K-128K segun la cuantizacion, es adecuado para conversaciones multi-turno con historial extenso o documentos largos.
- Analisis de imagenes con descripcion textual: mediante los sidecars mmproj, el modelo puede recibir imagenes y texto para tareas de descripcion, extraccion de informacion o preguntas sobre contenido visual.
- Despliegue en estaciones de trabajo con GPU consumer: las cuantizaciones Q3_K_M (17,15 GB) y Q4_K_M (21,71 GB) caben en GPUs de 24 GB como la RTX 4090, permitiendo inferencia local de un modelo MoE de 35B.
- Pipelines de automatizacion con function calling: el modelo puede orquestar llamadas a APIs y herramientas en entornos de CI/CD o flujos de datos, dado su soporte de tool use.
- Prototipado e investigacion en entornos sin acceso a la nube: la disponibilidad en GGUF con llama.cpp facilita la evaluacion local en CPU o Metal sin depender de servicios externos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de las cuantizaciones frente a BF16 (divergencia KL y acuerdo top-1 en WikiText-2, Chat y Held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 37,74 GB | 0,008751 | 96,27% | 0,004981 | 98,01% | 0,009760 | 96,43% |
| Q6_K | 29,21 GB | 0,012814 | 95,147% | 0,007485 | 97,519% | 0,014325 | 95,627% |
| Q5_K_M | 25,35 GB | 0,017372 | 94,181% | 0,010720 | 97,009% | 0,020506 | 94,775% |
| Q4_K_M | 21,71 GB | 0,036291 | 91,868% | 0,021849 | 95,066% | 0,044122 | 91,941% |
| IQ4_XS | 19,18 GB | 0,042241 | 91,049% | 0,025082 | 94,966% | 0,051119 | 91,667% |
| Q3_K_M | 17,15 GB | 0,061865 | 89,37% | 0,036577 | 93,92% | 0,078382 | 89,64% |
| IQ3_M | 15,81 GB | 0,101532 | 86,010% | 0,058655 | 92,038% | 0,123596 | 86,961% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q3_K_M 17,15 GB; IQ3_M 15,81 GB; IQ4_XS 19,18 GB; Q4_K_M 21,71 GB; Q5_K_M 25,35 GB; Q6_K 29,21 GB; Q8_0 37,74 GB (tamanos de archivo, a los que hay que sumar overhead de contexto y KV cache).
- Configuraciones recomendadas por el autor: 24 GB de VRAM con Q3_K_M a 64K de contexto; 32 GB con Q5_K_M a 64K; 48 GB con Q8_0 a 128K.
- GPU consumer: cabe en una RTX 4090 (24 GB) con cuantizaciones Q3_K_M o Q4_K_M; para Q5_K_M o superiores se recomienda al menos 32 GB (por ejemplo, dos GPUs de 24 GB o una GPU profesional de 32-48 GB).
- GPU profesionales: A100, H100 u otras con 40-80 GB permiten ejecutar Q8_0 con contextos de hasta 128K.
- Opciones de despliegue: llama.cpp (llama-server), con soporte CUDA, Metal y CPU; el repositorio es compatible con endpoints. No se mencionan otras herramientas como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. No obstante, por categoria (MoE de ~35B con ~3B activos en GGUF), podria compararse con familias como Qwen3-30B-A3B o Mixtral, pero no hay datos de rendimiento de este modelo frente a ellas en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Surogate3.7-35B-A3B GGUF | 35,5B (MoE, ~3B activos) | hasta 128K | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El modo thinking esta activado por defecto, lo que aumenta la latencia y el consumo de tokens; debe desactivarse explicitamente si no se requiere.
- Las cuantizaciones de baja precision (IQ3_M, Q3_K_M) muestran una perdida notable de fidelidad frente a BF16 (KL de 0,10 en IQ3_M), por lo que no son recomendables para tareas sensibles a la precision.
- No se han publicado benchmarks estandar de capacidades (razonamiento, codigo, matematicas), lo que dificulta evaluar su rendimiento frente a alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de los sidecars.
- El repositorio ocupa 168 GB en total, por lo que conviene descargar solo la cuantizacion necesaria.
- Requiere una version reciente de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior) para funcionar correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-GGUF
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
