# wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-K6 es una cuantizacion del modelo multimodal Muse-Glimmer-1.5-30B (meta-models), un transformer causal denso con codificador de percepcion de imagen y video integrado, orientado a tareas de image-text-to-text y conversacion. La cuantizacion la firma el usuario wrldsuksgo2mars y aplica el esquema FITQ 2.0 en modo `fq6` sobre las 416 matrices lineales del modelo de lenguaje (52 capas: proyecciones `q`/`k`/`v`/`gate`/`o` de atencion y `gate`/`up`/`down` del MLP), dejando intactos en BF16 los embeddings, `lm_head`, las normas de capa y el codificador de vision.

El resultado es un paquete de 28,11 GB (7 ficheros safetensors) con una anchura efectiva media de 6,004357 bits por peso sobre los 25,16B parametros lineales cuantizados. La relevancia practica es que reduce a menos de la mitad el peso del modelo base en BF16 manteniendo una fidelidad medida muy alta frente a la referencia en FP32: 98,575% de top-1 generado y 0,002503 nat de KL en la configuracion de decodificacion con prefill exacto.

La advertencia principal es de interoperabilidad: el formato FITQ 2.0 no lo cargan Transformers, vLLM ni otros runtimes habituales; requiere el loader FITQ 2.0 de CuteAFD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion de imagen y video integrado (`vision_tower`, `vision_adapter`, `vision_projection`) |
| Parametros totales | 9.334.583.616 segun metadatos del Hub; 25,16B parametros lineales cuantizados y 30B nominales en el nombre del modelo base (discrepancia no resuelta en la informacion) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 `fq6` (contenedor v2, `input_major`, rotacion de ancho 128, escalas de fila `s_row` en FP32, signos de entrada ±1); media de 6,004357 bpw efectivos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | Safetensors empaquetados con manifiesto FITQ (`fitq_manifest.json`, `cuteafd.json`); no compatible con Transformers ni vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con proyecciones de atencion `q`, `k`, `v`, `gate` y `o`, y MLP con `gate`, `up` y `down`. Incluye un codificador de percepcion multimodal (`vision_tower`, `vision_adapter`, `vision_projection`, 809 tensores) que procesa imagen y video. En esta cuantizacion solo se codifican las 416 matrices lineales del modelo de lenguaje (25,16B parametros); embeddings (`embed_tokens`), `lm_head`, normas (211 tensores) y el codificador de vision permanecen en BF16 tal como en el original.

El proceso de cuantizacion se hizo con la herramienta MCQ de cuteafd (commit `7e603e8c`) y el codificador FITQ 2.0 de tpurtell/GPTQModel (commit `bc982122`), calibrando cada capa con las activaciones del modelo original. El conjunto de calibracion es `wrldsuksgo2mars/agentic-quant-panel-v3` (commit `e3ac6ee6`): 1.426 registros agenticos (1.260.388 tokens), 250 registros del paquete estandar (512.000 tokens) y 12 documentos largos completos (241.241 tokens), en total 2.013.629 tokens. El contrato de covarianza es `fp32-products-k128-fp64-sum-fp32-storage-v1`. El digest de pesos base es `1a0ba2421cbe91a2af45fd399407203a65b9f4a10d9240872d1e615084825146`. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multiturno en el modelo base, con la fidelidad de cuantizacion verificada por KL y top-1.
- Procesamiento de imagen y video mediante el codificador de percepcion en BF16 (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la informacion disponible, aunque el conjunto de calibracion es de caracter agentico.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: inferido solo por la naturaleza agentica del dataset de calibracion; no hay documentacion explicita.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, audio): no documentadas.

## Casos de uso

- Despliegue de un asistente multimodal conversacional en entornos con memoria limitada: la cuantizacion a 6 bpw efectivos reduce el peso a 28,11 GB, lo que permite servir el modelo en una unica GPU de 40-48 GB cuando la version BF16 exigiria mas memoria.
- Analisis de imagen y video en pipelines de documentacion tecnica: el codificador de vision permanece en BF16, de modo que la calidad perceptiva no se degrada por la cuantizacion y el modelo puede describir o resumir contenido visual con el mismo comportamiento que el original.
- Evaluacion comparativa de cuantizaciones: el repositorio publica `per-module-errors.csv` y las metricas de KL y top-1 frente a la referencia FP32, lo que lo convierte en un caso de estudio reproducible para investigar tecnicas de cuantizacion de 6 bits.
- Investigacion en formatos de pesos alternativos: sirve como ejemplo de contenedor safetensors con manifiesto externo (`fitq_manifest.json`) y metadatos de procedencia (`cuteafd.json`) para experimentar con loaders propios.
- Prototipado de agentes con contexto largo: el dataset de calibracion incluye 12 documentos largos completos, lo que sugiere que el modelo se ha calibrado para entradas extensas, aunque la longitud de contexto no esta documentada.
- Uso interno en entornos de desarrollo con CuteAFD: al requerir un loader especifico, encaja en flujos de trabajo de investigacion controlados donde se puede instalar la libreria y no se necesita compatibilidad con servidores de inferencia estandar.

## Benchmarks y rendimiento

Evaluacion frente a una referencia golden en IEEE F32 estricta sobre 64 ventanas (22.882 posiciones generadas, KL sobre vocabulario completo):

| Configuracion | Gen Top-1 | Gen KL (nat) | Confident Top-1 | Top-3 Contained | Peor ventana | Veredicto estricto | No inferioridad emparejada |
|---|---:|---:|---:|---:|---|---|---|
| BF16 baseline (`bf16/bf16` KV) | 98,820% | 0,001521 | 99,774% | 99,978% | `b01` (96,48%) | PASS | Baseline |
| FITQ2-K6 (`EXL3_PREFILL=exact`, forma de decodificacion) | 98,575% | 0,002503 | 99,702% | 99,974% | `b11` (96,88%) | PASS | PASS vs BF16 (+0,245% / +0,00098 nat KL) |
| FITQ2-K6 (`EXL3_PREFILL=int8`, forma de decodificacion) | 98,457% | 0,002789 | 99,586% | 99,965% | `b11` (95,70%) | PASS | PASS vs `exact` (+0,118% / +0,00029) y BF16 (+0,363% / +0,00127) |
| FITQ2-K6 (`EXL3_PREFILL=int8`, forma de prefill) | 98,348% | 0,002888 | 99,567% | 99,961% | `b11` (95,51%) | PASS | PASS vs `exact` (+0,227% / +0,00038) e `int8` decode (+0,109% / +0,00010); frente a BF16, cota superior al 95% de +0,627% en top-1 (delta +0,472%; KL +0,00137, cota superior +0,00156) |

Error relativo ponderado por Hessiana por modulo sobre las 416 matrices cuantizadas: minimo `1,76e-06`, mediana `2,72e-05`, maximo `1,49e-04`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 28,11 GB en disco; en carga completa en GPU se necesita al menos ese espacio mas margen para activaciones y cache KV. Con cuantizacion adicional o descarga parcial de capas a CPU, el requisito puede bajar de 28 GB.
- GPU recomendadas: una GPU de 40-48 GB (A100 40GB, A100 80GB, H100, L40S 48GB) permite cargar el modelo completo. En GPUs de 24 GB (RTX 4090) no cabe entero y requeriria offload.
- Cabe en consumer GPU: no de forma completa en RTX 4090 (24 GB). Seria posible con offload a RAM del sistema o en configuraciones multi-GPU.
- Opciones de despliegue: exclusivamente el loader FITQ 2.0 de CuteAFD (https://github.com/tpurtell/cuteafd). Transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-K6 (este) | 30B nominales (25,16B lineales cuantizados) | No disponible | FITQ 2.0, solo CuteAFD | Apache 2.0 | Hugging Face, 17 descargas |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | BF16, safetensors estandar | Apache 2.0 | Hugging Face (meta-models) |
| Otras cuantizaciones del mismo base (INT4/GGUF/AWQ) | 30B | No disponible | GGUF, GPTQ, AWQ, etc. | Apache 2.0 | No disponible en la informacion |

No se dispone de datos de rendimiento de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato FITQ 2.0 solo lo carga CuteAFD; no funciona con Transformers, vLLM, llama.cpp, Ollama ni TGI. Esto limita su uso en produccion a entornos que puedan instalar y mantener la libreria.
- Discrepancia de parametros: el nombre del modelo indica 30B, los metadatos del Hub registran 9,33B y la model card menciona 25,16B lineales cuantizados; conviene verificar antes de planificar recursos.
- Sesgos conocidos: no documentados en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no documentado; la cuantizacion introduce un error adicional medido de 0,00098-0,00137 nat de KL frente a BF16, lo que puede aumentar ligeramente las desviaciones en generaciones largas.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base debe respetarse; el repositorio solo cambia la codificacion de pesos.
- Repositorio con muy poca traccion (17 descargas, 0 likes) y creado en diciembre de 2026: sin validacion externa ni mantenimiento conocido.
- El proceso de cuantizacion depende de commits concretos (`7e603e8c`, `bc982122`) y de un dataset de calibracion especifico; la reproducibilidad exige esas versiones exactas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Muse-Glimmer-1.5-30B-FITQ2-K6
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Libreria CuteAFD: https://github.com/tpurtell/cuteafd
- Codificador FITQ 2.0: https://github.com/tpurtell/GPTQModel
