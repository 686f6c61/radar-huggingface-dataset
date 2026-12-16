# wrldsuksgo2mars/Qwen4-35B-A3B-FITQp-K4-MC

## Resumen

Qwen4-35B-A3B-FITQp-K4-MC es una cuantizacion multi-core (MC) del modelo Qwen4-35B-A3B, publicada por el usuario wrldsuksgo2mars. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado que conserva la arquitectura de mezcla de expertos (MoE) del modelo base y reduce el peso de sus matrices mediante la familia de codigos FITQ (format 2) y el motor cuteafd. El paquete expone tres vistas que comparten los expertos enrutados en K4, los routers, los embeddings, la tabla PLE, la torre de vision, las normas y las hyper-connections: `original` (core en BF16, 41,97 GiB de payload indexado), `k8-compact` (core en K8, 39,06 GiB) y `k6-compact` (core en K6, 38,61 GiB).

Su relevancia es practica: permite ejecutar un modelo MoE de la familia Qwen4 en GPUs profesionales con menor huella de memoria que el BF16 original, con una fidelidad medida frente al modelo fuente (KL de 0,01736 en decode sobre 13.663 posiciones). El proceso de cuantizacion se documento con trazabilidad completa (SHA-256 del run, calibracion con 1.898.800 tokens de prompts agenticos, documentos largos y filas estandar) y errores por matriz en `per-module-errors.csv`.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con gated DeltaNet, atencion, expertos compartidos, torre de vision y capa MTP (segun la model card) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | No disponible (el nombre del modelo sugiere 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ format 2: expertos `fitq_t4` (codigo split con 2 bits finos sobre el conjunto Q3), core K6 `fitq_q4k6`, core K8 `fitq_plain8`; escalas FP16 por fila (`fitq_srow`); rotacion de entradas con anchos por matriz (2.048; 128 en entradas divididas por tensor-parallel) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout MC de cuteafd; repo de 49,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes de gated DeltaNet, atencion, expertos compartidos, torre de vision, tabla PLE por capa, hyper-connections y una capa MTP (multi-token prediction). Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento con un unico encode sobre el checkpoint fuente `Qwen/Qwen4-35B-A3B@c93e56b88723044caa5fb44d752795e41f7a0cc8`. Todo lo que no es matriz cuantizada se almacena tal cual en el fuente.

La calibracion uso activaciones reales del modelo fuente: 1.426 prompts agenticos (1.135.459 tokens), 250 filas estandar (512.000 tokens) y 12 documentos largos procesados completos (251.341 tokens), en total 1.898.800 tokens del dataset `wrldsuksgo2mars/agentic-quant-panel-v3`. El encode empleo un fork de GPTQModel (`da74eacc1c`), busqueda con semilla 787, sigma_reg 0,025 y beam keep 1.024 para expertos y para el core K6; las Hessianas se calcularon en productos FP32 sobre hasta 128 filas, suma externa FP64 y almacenamiento FP32. Los expertos con menos de 1.024 filas de calibracion se rellenaron con rangos de router 9 a 16 y, en 48 matrices, con filas identidad. Las escalas por fila se reajustaron tras la busqueda solo cuando reducian el error. El error NMSE en retencion fue de 4,65e-03 en el peor experto muestreado (limite 0,01), 3,17e-04 en K6 (limite 0,001) y 7,58e-05 en K8 (limite 0,0001).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (las capacidades especificas no se detallan en la informacion disponible).
- Procesamiento de vision mediante la torre de vision conservada sin cuantizar en las tres vistas.
- Soporte de mezcla de expertos con enrutado y expertos compartidos; los expertos del MTP son BF16 en la vista `original` y K4 en las vistas compactas.
- Capacidades agenticas esperables por la calibracion con prompts agenticos, aunque la model card no enumera explicitamente tool calling, function calling ni razonamiento multi-paso.
- Idiomas soportados: no disponible.
- Modo de pensamiento (thinking) o audio: no disponible.

## Casos de uso

- Despliegue en GPU profesional con memoria limitada: las vistas `k8-compact` (39,06 GiB) y `k6-compact` (38,61 GiB) reducen el payload indexado frente a `original` (41,97 GiB), lo que permite servir el MoE en una RTX PRO 6000 o GPUs de 48 GB con KV cache FP8, tal como se midio en la fidelidad.
- Evaluacion de fidelidad de cuantizacion en pipelines internos: el paquete incluye `per-module-errors.csv` y `meta.provenance` en `quantize_config*.json`, utiles para auditar que matrices concentran el error antes de promover un checkpoint a produccion.
- Servicio de inferencia con motor cuteafd: seleccionando el repo y fijando `CORE_VIEW` a `original`, `k8-compact` o `k6-compact` se elige el compromiso entre memoria y fidelidad sin cambiar el resto del stack.
- Investigacion en cuantizacion MoE: la combinacion de codigos FITQ (`fitq_t4`, `fitq_q4k6`, `fitq_plain8`), rotacion por matriz y reajuste de escalas por fila sirve como referencia reproducible para comparar esquemas de cuantizacion en expertos enrutados.
- Razonamiento agentico de contexto largo: la calibracion con 12 documentos completos (251.341 tokens) y 1.426 prompts agenticos indica que el checkpoint esta ajustado para cargas de ese perfil, aunque la longitud de contexto del modelo base no se publica aqui.
- Analisis multimodal con torre de vision: al conservarse la torre de vision sin cuantizar, el modelo mantiene las capacidades visuales del base para tareas de descripcion o extraccion de informacion de imagenes.

## Benchmarks y rendimiento

Panel de fidelidad Standard-v2 frente al modelo fuente, medido en una RTX PRO 6000 sin drafter y con KV cache FP8 (13.663 posiciones en decode, 12.981 en prefill; KL en nats, menor es mejor):

| Core | Prefill | KL decode | KL prefill | Top-1 match decode | Top-1 match prefill |
|---|---|---:|---:|---:|---:|
| K6 | exact | 0,01736 | 0,01725 | 0,9540 | 0,9559 |
| K6 | int8 | 0,01745 | 0,01772 | 0,9564 | 0,9575 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo ocupa 49,1 GB y el payload indexado de pesos es de 41,97 GiB (`original`), 39,06 GiB (`k8-compact`) y 38,61 GiB (`k6-compact`), a lo que hay que sumar KV cache y overhead del motor.
- GPU recomendadas: RTX PRO 6000 (usada para las mediciones de fidelidad); no se detallan otras GPU en la informacion disponible.
- GPU de consumo: no disponible; con un payload de pesos de ~39-42 GiB no cabe en GPUs de 24 GB sin estrategias adicionales no documentadas.
- Opciones de despliegue: motor cuteafd (https://github.com/tpurtell/cuteafd), que debe soportar FITQ format 2 y los codigos `fitq_t4`, `fitq_q4k6` y `fitq_plain8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQp-K4-MC (este) | No disponible (payload 41,97 / 39,06 / 38,61 GiB) | No disponible | KL 0,01736 en decode (K6 exact) | Apache-2.0 | Hugging Face, motor cuteafd |
| Qwen/Qwen4-35B-A3B (fuente BF16) | No disponible | No disponible | Referencia de fidelidad | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Apache-2.0 (heredada) | No disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint cuantizado: introduce divergencia respecto al BF16 (KL de 0,01736 en decode y 0,01725 en prefill con core K6 exact), por lo que no es equivalente bit a bit al modelo fuente.
- Requiere un motor especifico (cuteafd) con soporte de FITQ format 2 y de los codigos empleados; no es directamente cargable en stacks estandar sin ese soporte.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Los expertos con menos de 1.024 filas de calibracion se completaron con rangos de router 9 a 16 y filas identidad (48 matrices), lo que puede afectar a expertos poco activados.
- El NMSE en retencion del peor experto muestreado es 4,65e-03, dentro del limite de 0,01 pero no despreciable.
- Sesgos conocidos, riesgo de alucinacion, idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- El uso comercial esta permitido por la licencia Apache-2.0, que acompana al checkpoint; el codigo FITQ se usa bajo Apache-2.0 y su especificacion `FORMAT.md` bajo CC BY 4.0.
- La model card no documenta benchmarks de tareas ni latencias, por lo que la idoneidad en produccion debe validarse con evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQp-K4-MC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Motor cuteafd: https://github.com/tpurtell/cuteafd
- Familia de codigos FITQ: https://github.com/Morrowmake/fitq
