# smartbear0902/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino (fine-tune) del modelo `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario smartbear0902. El modelo esta especializado en una unica tarea: comprimir sesiones largas de agentes de programacion (hasta 122.880 tokens) en un resumen estructurado de nueve secciones, respetando un presupuesto de tokens y copiando literalmente nombres de ficheros, tipos de excepcion y nombres de funciones. Es, por tanto, un modelo de proposito muy especifico orientado a un entorno de evaluacion concreto (la arena `ctx_compress-3b-120k-dec` de Microtensor, Bittensor SN129), no un modelo de chat general.

La arquitectura de partida es `granitemoehybrid`, un diseno hibrido de IBM que combina atencion con capas de estado recurrente (SSM/Mamba). El modelo resultante tiene 3.191.396.096 parametros en bf16 y un repositorio de 6,4 GB. El ajuste se realizo en tres etapas de supervised fine-tuning, cada una partiendo del resultado fusionado de la anterior, con un total de aproximadamente 576 millones de tokens de entrada repartidos en 9.453 sesiones.

Su relevancia es acotada pero clara: demuestra como un modelo base de 3B puede especializarse mediante SFT por etapas para una tarea de compresion de contexto con requisitos estrictos de fidelidad (recall ~1,0 sobre identificadores y baja tasa de identificadores inventados), algo critico en pipelines de agentes que necesitan compactar historiales largos sin perder informacion operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `granitemoehybrid` (hibrida: atencion + capas de estado recurrente tipo Mamba/SSM) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 122.880 tokens (entrada de sesion segun la arena de entrenamiento) |
| Tipos de cuantizacion | bf16 (entrenado y servido en bf16, sin cuantizacion segun el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del base `ibm-granite/granite-4.0-h-micro` (revision `d5f01a3e`), que combina bloques de atencion con bloques de estado recurrente (SSM/Mamba). El ajuste fino se realizo en tres etapas secuenciales de supervised fine-tuning, cada una partiendo del resultado fusionado de la anterior:

| Etapa | Sesiones | Tokens de entrada | Fuente de objetivos |
|---|---|---|---|
| r1 | 5.671 | 317 M | `mt129/oracle3.py` |
| r3 | 2.249 | 150 M | `mt129/oracle4x.py` |
| r4 | 1.533 | 109 M | `mt129/oracle4x.py` |

Los datos provienen del dataset `microtensor-io/ctx-compress-3b-120k` y los objetivos (resumenes de referencia) se generan por codigo, no por anotacion humana. En la etapa final se entrena la atencion q/k/v/o en su totalidad, se aplica LoRA r64 (alpha 128) sobre las lineales `in_proj` de Mamba y las lineales del MLP, y se entrenan por completo el peso `out_proj` de Mamba y los parametros `A_log`, `D` y `dt_bias` del SSM. El resultado se fusiona a bf16 y se promedia un unico checkpoint. Los detalles estan en `training/recipe.json`, `training/data/data_card.md` y `training/runs/`.

## Capacidades

- Compresion de sesiones de agentes de programacion de hasta 122.880 tokens en un resumen con nueve secciones.
- Copia literal de identificadores: nombres de ficheros, tipos de excepcion y nombres de funciones.
- Respeto de un presupuesto de tokens en la salida del resumen.
- Generacion de texto y razonamiento limitados al dominio de compresion de contexto para el que fue ajustado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; su uso es como componente de un pipeline de agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales: ninguna declarada mas alla de la tarea de compresion.

## Casos de uso

- Compactacion de historiales de agentes de codigo: el modelo recibe una sesion larga (hasta 122.880 tokens) y devuelve un resumen de nueve secciones, permitiendo continuar la conversacion sin agotar la ventana de contexto del modelo principal.
- Pipelines de memoria a largo plazo en asistentes de programacion: se usa como etapa de resumen entre turnos para conservar nombres de ficheros, funciones y excepciones de forma fiel.
- Generacion de informes de sesion: a partir de un log de agente se obtiene un resumen estructurado apto para revision posterior por un humano.
- Reduccion de coste en inferencia: al comprimir el contexto antes de pasarlo a un modelo mayor, se reduce el numero de tokens procesados por este.
- Evaluacion y benchmarking en Microtensor (SN129): el modelo esta disenado para la arena `ctx_compress-3b-120k-dec` y puede usarse como referencia en esa competicion.
- Auditoria de sesiones de agentes: la copia literal de identificadores facilita la trazabilidad de errores y ficheros tocados durante una sesion.
- Prototipado de tecnicas de compresion de contexto: sirve como punto de partida para experimentar con SFT multi-etapa sobre un modelo hibrido de 3B.

## Benchmarks y rendimiento

El autor reporta resultados sobre 100 sesiones largas servidas como el validador:

| Metrica | Valor |
|---|---|
| Recall limpio | 0,99916 |
| Recall | 1,0 |
| Identificadores inventados | 0,00084 |
| Sesiones con bucles | 0 |
| Sesiones con encabezados incorrectos | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 6,4 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB para servir con comodidad.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para despliegue en bf16 con vLLM.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080, etc.) en bf16; en GPUs con menos VRAM seria necesario cuantizar, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: el autor indica vLLM en bf16; llama.cpp, Ollama o TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mt_slm_ctx_compress-3b-120k-dec` | 3,19 B | 122.880 tokens (entrada de sesion) | Compresion de contexto de agentes | Apache-2.0 | Hugging Face |
| `ibm-granite/granite-4.0-h-micro` (base) | no disponible | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Otros especialistas en compresion de contexto | no disponible | no disponible | Compresion de contexto | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de compresion de sesiones de agentes de codigo no esta validado y probablemente sea deficiente.
- Sesgos conocidos: no disponibles; al entrenarse sobre sesiones de un dataset concreto, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: el autor reporta una tasa de identificadores inventados de 0,00084, es decir, no es cero; en produccion conviene validar los identificadores extraidos.
- Limitaciones de contexto: el modelo esta ajustado para sesiones de hasta 122.880 tokens; entradas mayores no estan cubiertas.
- Idiomas: no se declaran idiomas soportados; el entrenamiento parece orientado a sesiones de codigo, presumiblemente en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe respetar la atribucion de los datos de entrenamiento indicada en `training/data/data_card.md`.
- Caveat de produccion: el modelo se publico con 0 descargas y 0 likes, sin validacion externa; los resultados reportados proceden unicamente del autor.
- Formato: solo se ofrecen pesos en bf16/safetensors; no hay GGUF ni cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/smartbear0902/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: `microtensor-io/ctx-compress-3b-120k` (referenciado en la model card)
- Detalles de entrenamiento: `training/recipe.json`, `training/data/data_card.md`, `training/runs/` (incluidos en el repositorio)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
