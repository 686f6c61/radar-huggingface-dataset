# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF es una coleccion de cuantizaciones GGUF de precision mixta del modelo Qwen/Qwen4-35B-A3B, un transformer MoE desarrollado por el equipo Qwen de Alibaba. El autor Yanyun233 parte del modelo base y le fusiona el LoRA jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA (v3.0, revision 08c9142) en BF16 con un factor alfa de 1.0 antes de cuantizar, generando dos variantes: Standard y Uncensored (esta ultima con abliteracion en el espacio de pesos). El objetivo es ofrecer pesos ejecutables en llama.cpp de escritorio con perdida de fidelidad medida y controlada.

La relevancia de esta publicacion reside en la metodologia de cuantizacion: el autor selecciona las recetas midiendo la divergencia KL del modelo completo sobre texto retenido, en lugar de predecirla a partir de escaneos por tensor. Ademas, la imatrix de calibracion cubre los 256 expertos enrutados de cada capa, algo que la version v3 no hacia. Se publican cuatro niveles de cuantizacion (IQ3, Q4K, Q4 y Q6) con tamanos entre 15,43 y 26,15 GiB.

El modelo esta pensado para function calling, agentes y generacion de codigo, con soporte de modo thinking de hasta 64K tokens durante la evaluacion. Los pesos son compatibles con llama.cpp estandar y con el motor Strata, y requieren un sidecar PLE adicional para funcionar. La licencia es Apache 2.0. El repositorio tiene 44 descargas y 0 likes en el momento de la consulta, y el estado declarado por el autor es "preview".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos enrutados por capa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); el campo safetensors del repo indica 97.310.637, correspondiente a los tensores auxiliares publicados, no al modelo completo |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion GPQA usa un presupuesto de thinking de 64K tokens |
| Tipos de cuantizacion | IQ3, Q4K, Q4 y Q6 en precision mixta (mixed-precision), con imatrix de calibracion |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes Standard y Uncensored) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35B parametros totales con 3B activos por token y 256 expertos enrutados en cada capa. Sobre el se aplica el LoRA Pi-Agent v3.0, orientado a function calling y comportamiento de agente, fusionado en BF16 con alfa 1.0 antes de la cuantizacion. La variante Uncensored anade abliteracion en el espacio de pesos: eliminacion de la direccion de rechazo con preservacion de norma, donde las capas afectadas se eligen mediante Optuna contra un objetivo combinado de rechazo y KL.

La innovacion tecnica principal esta en el proceso de cuantizacion. La imatrix de calibracion (v4_golden_final.imatrix.gguf) cubre los 256 expertos enrutados de todas las capas, corrigiendo la cobertura parcial de v3. Cada receta candidata se cuantiza y se mide su KL de modelo completo sobre texto retenido, en lugar de estimarla con escaneos por tensor. Segun el autor, el Q4K publicado tiene un 32% menos de KL que la receta basada en escaneo por tensor (MCKP) con un tamano similar. Los ficheros son GGUF estandar con las opciones --no-ple --no-nextn y requieren un sidecar PLE (Q4 para equipos de consumo, Q8_0 para 48 GB o mas). Los drafters MTP y DFlash2 de v3 siguen siendo compatibles.

## Capacidades

- Generacion de texto y razonamiento con modo thinking de hasta 64K tokens de presupuesto (segun la configuracion de evaluacion GPQA).
- Function calling y tool calling: evaluado con BFCL v3 en las categorias parallel y parallel_multiple.
- Generacion de codigo: evaluado con HumanEval y HumanEval+.
- Razonamiento cientifico de nivel avanzado: evaluado con GPQA-Diamond en fisica, quimica y biologia.
- Comportamiento de agente multi-paso, heredado del LoRA Pi-Agent.
- Capacidades multilingues limitadas a chino e ingles.
- Variante Uncensored con la direccion de rechazo eliminada, pensada para escenarios donde el filtrado por defecto es un obstaculo.
- Compatibilidad con llama.cpp estandar y con el motor Strata, incluyendo decodificacion especulativa mediante los drafters MTP y DFlash2.

## Casos de uso

- Function calling en produccion: el modelo obtiene 363/400 en BFCL v3 (parallel + parallel_multiple) en cuantizacion Q4K, por lo que puede integrarse como capa de invocacion de herramientas en pipelines de agentes con llamadas paralelas a APIs.
- Agente de codigo en CI/CD: con 89,63% en HumanEval+ en Q4K, es adecuado para generar y completar funciones, escribir tests y resolver tareas de refactorizacion dentro de un flujo automatizado.
- Asistente de razonamiento cientifico: el 88,38% ajustado en GPQA-Diamond lo hace util para responder preguntas de fisica, quimica y biologia con cadenas de razonamiento largas, por ejemplo en herramientas de estudio o revision tecnica.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion IQ3 (15,43 GiB) permite ejecutar el modelo en equipos con 16-24 GB de VRAM usando el sidecar PLE Q4, sin necesidad de infraestructura de centro de datos.
- Atencion al cliente automatizada en chino e ingles: el modelo gestiona conversaciones multi-turno y puede invocar funciones de consulta de estado o creacion de tickets mediante tool calling.
- Generacion de codigo asistida en IDE: con Q4 (20,58 GiB) o Q6 (26,15 GiB) en equipos con 24-32 GB de VRAM, se obtiene una fidelidad cercana al BF16 (KL ponderada de 0,01328 y 0,00623 respectivamente) para autocompletado y explicacion de codigo.
- Escenarios sin filtrado por defecto: la variante Uncensored, con el mismo rendimiento en BFCL v3 que la Standard, sirve para investigacion sobre comportamiento de modelos y para aplicaciones donde las negativas del modelo base interfieren con la tarea.

## Benchmarks y rendimiento

Divergencia KL frente al BF16 Standard de v4 (contexto 512, 12 chunks por dominio, PLE Q8; ponderada 0,25 wiki + 0,35 code + 0,40 STEM):

| Nivel | Ponderada Standard | code | STEM | wiki | Ponderada Uncensored |
|---|---:|---:|---:|---:|---:|
| Q6 | 0,00623 | 0,00226 | 0,00675 | 0,01095 | 0,00789 |
| Q4 | 0,01328 | 0,00476 | 0,01343 | 0,02498 | 0,01474 |
| Q4K | 0,02041 | 0,00669 | 0,02003 | 0,04021 | 0,02191 |
| IQ3 | 0,03733 | 0,01341 | 0,03534 | 0,07400 | 0,03793 |

BFCL v3 (parallel + parallel_multiple, 400 items, thinking off, temperatura 0):

| Modelo | parallel | parallel_multiple | Total |
|---|---:|---:|---:|
| v4-Standard Q4K | 185/200 | 178/200 | 363/400 (90,75%) |
| v4-Uncensored Q4K | 185/200 | 178/200 | 363/400 (90,75%) |
| v4 merged BF16 (referencia) | — | — | 365/400 (91,25%) |

HumanEval / HumanEval+ (164 items, thinking off, temperatura 0, semilla 31415):

| Modelo | HumanEval | HumanEval+ |
|---|---:|---:|
| v4-Standard Q4K | 153/164 (93,29%) | 147/164 (89,63%) |
| v4-Uncensored BF16 (referencia) | 152/164 | 146/164 (89,02%) |

GPQA-Diamond (198 preguntas, modo xhigh, v4-Standard Q4K, temperatura 1.0, top_p 0.95, top_k 20, min_p 0, semilla 42, presupuesto de thinking 64K, max 81.920 tokens):

| Puntuacion | Fisica | Quimica | Biologia | Global |
|---|---:|---:|---:|---:|
| Ajustada tras recheck (principal) | 81/86 | 81/93 | 13/19 | 175/198 (88,38%) |
| Presupuesto estricto de 64K | 81/86 | 77/93 | 13/19 | 171/198 (86,36%) |
| v3 Q4K (limite 48K, referencia) | 82/86 | 75/93 | 10/19 | 167/198 (84,34%) |

## Requisitos de hardware

- VRAM estimada segun el fichero: IQ3 15,43 GiB, Q4K 18,22 GiB, Q4 20,58 GiB, Q6 26,15 GiB, mas el sidecar PLE Q4 (equipos de consumo) o Q8_0 (48 GB o mas).
- GPU recomendadas: para Q6, GPUs de 32 GB o mas (A100 40 GB, H100, RTX 5090); para Q4 y Q4K, GPUs de 24 GB (RTX 4090, RTX 3090); para IQ3, GPUs de 16-24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 o 3090 con IQ3, Q4K y Q4; Q6 requiere 32 GB o mas.
- Opciones de despliegue: llama.cpp estandar (con --ple <sidecar PLE> -lzm on) y motor Strata (qwen4_split_gguf.py + iq_pack.py --compat-bf16). Los drafters MTP y DFlash2 de v3 son compatibles para decodificacion especulativa.
- Latencia y throughput: el autor indica que las tablas de velocidad en RTX 4060 siguen en ejecucion y no se han publicado; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4 (Q4K) | 35B totales, 3B activos | No disponible | BFCL v3 90,75%; HumanEval+ 89,63%; GPQA-D 88,38% ajustado | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B base (BF16) | 35B totales, 3B activos | No disponible | BFCL v3 91,25% (referencia del autor) | Apache 2.0 | Pesos originales de Qwen |
| v3 Q4K (version anterior) | 35B totales, 3B activos | No disponible | GPQA-D 84,34% con limite de 48K | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Estado "preview": el autor indica que parte de los resultados (tabla de velocidad en RTX 4060, comparacion con otras cuantizaciones publicas, test de rechazo de la variante Uncensored) siguen en ejecucion.
- Solo chino e ingles: no hay soporte declarado de castellano ni de otros idiomas.
- La puntuacion principal de GPQA (88,38%) es la ajustada tras recheck; la puntuacion con presupuesto estricto de 64K es 86,36%, y 13 preguntas consumieron casi todo el presupuesto de thinking.
- Las cifras de KL de esta version no son comparables con la tabla de v3 porque usan un conjunto de texto distinto.
- La columna Uncensored de la tabla KL se mide contra el BF16 Standard, por lo que incluye el efecto de la abliteracion y no solo la perdida de cuantizacion.
- La abliteracion elimina la direccion de rechazo: la variante Uncensored puede producir contenido que el modelo base rechazaria; el autor no la publica en ModelScope.
- Requiere un sidecar PLE adicional para funcionar; no es un GGUF autonomo.
- Riesgo de alucinacion inherente al modelo base y no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento de la variante Uncensored en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Sidecar PLE Q4: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q4.gguf
- Sidecar PLE Q8_0: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata/resolve/be0314cb8e869650794a139c336a62af475ec561/Qwen4-35B-A3B-PLE-Q8_0.gguf
- Checksums: SHA256SUMS (en el repositorio)
- Recetas de cuantizacion: recipes/v4/ (en el repositorio)
- Imatrix: imatrix/v4_golden_final.imatrix.gguf (en el repositorio)
- Logs y scripts del pipeline: pipeline/ (en el repositorio)
