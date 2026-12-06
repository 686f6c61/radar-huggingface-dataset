# StillDeadcode/qwen4-35b-a3b-iqr-v4

## Resumen

Qwen4-35B-A3B IQR-V4 es una cuantización del modelo multimodal Qwen4-35B-A3B (arquitectura MoE con 35B parámetros totales y 3B activos, 40 capas, 256 expertos enrutados con top-8 y 1M de contexto) realizada por StillDeadcode con el formato propietario IQR-V4 de radiance, basado en trellis. El paquete incluye además el drafter RadixArk/Qwen4-35B-A3B-Dflash2 cuantizado para decodificación especulativa, la torre de visión completa en BF16 y una tabla n-gram PLE transmitida desde disco.

El interés técnico reside en la agresividad controlada de la cuantización: cada capa lineal del tronco y cada experto enrutado se rota mediante una transformada de Hadamard de 128 puntos y se ajusta con GPTQ sobre 12,32M tokens de calibración en BF16, incluyendo cuatro trazas agénticas multi-turno de ~1M de longitud. Los contenedores publicados van de IQ4R a IQ8R con deltas de perplejidad entre +0,008% y +0,037% respecto al modelo en BF16.

La relevancia práctica es que permite servir un modelo multimodal de 35B con contexto de 1M tokens en una sola GPU de 32 GB (rungs hasta IQ5R) usando ROCm sobre AMD RDNA4, con decodificación especulativa integrada y sin sacrificar la torre de visión. Requiere radiance 2.6.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, 256 expertos enrutados top-8, torre de visión BF16 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (top-8 sobre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | IQR-V4 (trellis de radiance): IQ4R, IQ5R, IQ6R, IQ8R; drafter en OCP-MXFP4 con cabeza draft de 2 bits; KV cache i8 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .rad (contenedor radiance 2.6.0+) |
| Tamano del repositorio | 199,8 GB |
| Tamano de contenedores | 40,52 GiB (IQ4R) a 54,50 GiB (IQ8R), incluyendo tabla PLE de 19,07 GiB en disco |
| VRAM estimada | ~21,5 GiB (IQ4R) a ~35,4 GiB (IQ8R) |
| Modelo base | Qwen/Qwen4-35B-A3B y RadixArk/Qwen4-35B-A3B-Dflash2 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 256 expertos enrutados y activación top-8, lo que resulta en 35B parámetros totales y 3B activos por token. La cuantización IQR-V4 aplica una rotación Hadamard de 128 puntos a cada lineal del tronco y a cada experto enrutado antes del ajuste GPTQ, técnica que reduce outliers y mejora la fidelidad en cuantizaciones de baja precisión. La calibración se realizó contra Hessianas en BF16 exacto sobre 12,32M tokens, incluyendo cuatro trazas agénticas multi-turno de ~1M de longitud dentro de la distribución.

Cada contenedor preserva íntegra la torre de visión (333 tensores en BF16), los mixers de hiperconexión (`*_hc_down.weight`, `*_hc_up.weight`) y las proyecciones PLE (`blk.*.ple_key.weight`, `blk.*.ple_value.weight`) en BF16 puro. Se conservan además 32 expertos enrutados super-outlier medidos en BF16 (top-4 en 8 capas de alta energía, con porcentajes como L36 98,9%, L37 97,7%, L22 80,3% y L38 63,0%), compatibles con TP1, TP2 y TP4. La tabla n-gram PLE se sirve desde disco con una escala E4M3 de ajuste exacto (0,005126953125, 1,00x absmax sobre el stream de 19,07 GiB) y no ocupa VRAM. El drafter Dflash2 se cuantiza a MXFP4 con cabeza draft de 2 bits para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multi-step sobre ventanas de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de visión completa en BF16.
- Decodificación especulativa integrada mediante el drafter Dflash2, con control del número de tokens especulativos (`num-speculative-tokens`).
- Soporte de trazas agénticas largas: el conjunto de calibración incluye trazas multi-turno de ~1M tokens, lo que indica ajuste para uso agéntico prolongado.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes agénticos de contexto largo: con 1M tokens de ventana y calibración sobre trazas multi-turno de esa longitud, el modelo puede mantener estado de conversación y herramientas a lo largo de sesiones extensas sin truncar.
- Análisis de documentos extensos con imágenes: la torre de visión en BF16 permite procesar PDFs escaneados, capturas o diagramas junto con texto largo en una sola pasada.
- Despliegue en estaciones AMD RDNA4: los rungs IQ4R e IQ5R caben en una GPU de 32 GB con `tp: 1` y `ngram-placement: disk`, lo que habilita inferencia local de un modelo de 35B en hardware de consumo profesional.
- Servicio con alta concurrencia: el uso de `tp: 2` en configuraciones multi-GPU (por ejemplo 2x R9700) y `num-speculative-tokens: 3` evita el fan-out del MoE de 256 expertos y el límite de tile M=8, mejorando el throughput.
- Generación de código y razonamiento técnico: el modelo base Qwen4 está orientado a tareas de código y matemáticas; la cuantización preserva el tronco con deltas de perplejidad inferiores al 0,04%.
- Investigación en cuantización: los contenedores IQ4R a IQ8R con métricas KL, top-1 y PPL delta publicadas permiten estudiar la relación entre precisión y calidad en MoE multimodales.
- Pipelines de visión-lenguaje en producción: al mantener la torre de visión íntegra en BF16, es adecuado para tareas de captioning, VQA o extracción estructurada de imágenes sin recalibrar el encoder visual.

## Benchmarks y rendimiento

Métricas de fidelidad frente al modelo en BF16 (`tp-wire: exact`, `kv-cache-dtype: bf16`, `kld-top: 512`) sobre 5,50M posiciones no enmascaradas generadas por el modelo (3.029 documentos held-out del split privado del radiance quantisation challenge, incluyendo 2 trazas agénticas de ~1M):

| Contenedor | Tamano (GiB) | VRAM est. (GiB) | KL mean | KL p99 | Top-1 | PPL delta |
|---|---:|---:|---:|---:|---:|---:|
| IQ4R-V4 | 40,52 | ~21,5 | 0,02164 | 0,2844 | 95,12% | +0,035% |
| IQ5R-V4 | 44,26 | ~25,2 | 0,01498 | 0,1929 | 95,94% | +0,008% |
| IQ6R-V4 | 46,75 | ~27,7 | 0,01389 | 0,1781 | 96,11% | +0,015% |
| IQ8R-V4 | 54,50 | ~35,4 | 0,01219 | 0,1550 | 96,35% | +0,037% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~21,5 GiB (IQ4R), ~25,2 GiB (IQ5R), ~27,7 GiB (IQ6R), ~35,4 GiB (IQ8R). La tabla PLE de 19,07 GiB se sirve desde disco y no cuenta en VRAM.
- GPU recomendadas: Radeon R9700 (RDNA4) en configuraciones de 1 o 2 unidades según el rung; el stack es ROCm. Para rungs superiores a IQ5R o máxima concurrencia se recomienda `tp: 2`.
- Cabe en GPU de consumo profesional de 32 GB: sí, los rungs IQ4R, IQ5R e IQ6R-s con `tp: 1` y `ngram-placement: disk`.
- Opciones de despliegue: exclusivamente radiance 2.6.0 o superior (formato .rad). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuración de referencia: `max-model-len: 1048576`, `kv-cache-dtype: i8`, `ngram-placement: disk`, `checkpoint-slots: 32`, `num-speculative-tokens: 3` (en 2x R9700 evita el fan-out del MoE de 256 expertos y el límite de tile M=8 frente a `auto`=7).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B IQR-V4 (este) | 35B totales / 3B activos | 1M | IQ4R a IQ8R, drafter MXFP4 | Apache 2.0 | .rad (radiance) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | BF16 | Apache 2.0 | safetensors |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo frente a otras cuantizaciones del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva del runtime radiance 2.6.0 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El formato .rad es propietario y no estándar; la integración en pipelines existentes requiere adaptación.
- Deltas de perplejidad medidos exclusivamente sobre el split privado del radiance quantisation challenge; el comportamiento fuera de esa distribución no está caracterizado.
- El rung IQ8R (+0,037% PPL) tiene un delta de perplejidad mayor que IQ5R (+0,008%) e IQ6R (+0,015%), por lo que mayor tamaño no implica necesariamente mejor fidelidad.
- La tabla PLE de 19,07 GiB se sirve desde disco: requiere almacenamiento local rápido y puede introducir latencia en el primer acceso.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad específicas para esta cuantización.
- Uso comercial permitido por Apache 2.0, pero sujeto a las condiciones del modelo base Qwen4-35B-A3B y del drafter Dflash2.
- El repositorio ocupa 199,8 GB, lo que exige planificación de almacenamiento incluso si solo se descarga un contenedor.

## Enlaces

- Hugging Face: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Referencia de formato previa del autor: https://huggingface.co/StillDeadcode/qwen3.8-27b-iqr-v4
