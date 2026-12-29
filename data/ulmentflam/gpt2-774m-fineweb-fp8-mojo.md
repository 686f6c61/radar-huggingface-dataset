# ulmentflam/gpt2-774m-fineweb-fp8-mojo

## Resumen

GPT-2 774M (fp8) es un modelo de lenguaje de tipo GPT-2 con 774 millones de parámetros, entrenado desde cero (inicialización aleatoria, sin warm-start de GPT-2) durante una época sobre la muestra clásica de 10.000 millones de tokens del dataset FineWeb. Lo desarrolla el usuario ulmentflam como artefacto de una ejecución de entrenamiento y como referencia de reproducibilidad, utilizando llm.mojo, un port en Mojo/MAX del proyecto llm.c de Andrej Karpathy.

El modelo emplea la arquitectura GPT-2 estándar de 36 capas, 20 cabezas y 1280 canales (configuración d36), con el tokenizador BPE de GPT-2 y una ventana de contexto correspondiente a la de GPT-2 (1024 tokens en la arquitectura de referencia). Su relevancia es fundamentalmente técnica: documenta el entrenamiento en precisión fp8 (e4m3) de un transformer a escala de 774M parámetros y sirve como caso de estudio de depuración de un fallo silencioso en el kernel de gradiente de sesgos en un artículo público.

No es un modelo de última generación ni compite con modelos actuales; el propio autor lo describe como un artefacto de entrenamiento que produce texto localmente coherente pero de capacidad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, 36 capas, 20 cabezas, 1280 canales, d36) |
| Parametros totales | 774.030.080 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (arquitectura GPT-2: 1024 tokens) |
| Tipos de cuantizacion | pesos publicados en formato fp8 (e4m3) para los GEMM por bloque; entrenamiento con parametros bf16 y optimizador fp32; cuantizaciones adicionales (GGUF, AWQ, etc.) no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | MIT + NO CLAUDE License (MITNC-1.0), source-available con exclusion explicita de Anthropic |
| Formato de pesos | safetensors (model.safetensors, compatible con GPT2LMHeadModel) y model_22345.bin (formato nativo llm.mojo/llm.c) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clásica (transformer decoder-only con atención causal) en su configuración de 774M parámetros: 36 capas, 20 cabezas de atención y 1280 canales. El tokenizador es el BPE de GPT-2. No incorpora innovaciones arquitectónicas como MoE, atención lineal o decodificación especulativa.

El entrenamiento se realizó desde cero durante una época sobre FineWeb classic `sample-10BT`, lo que equivale a 22.345 pasos de optimizador con un batch de 458.752 tokens por paso (7 réplicas con acumulación de gradiente). La precisión usada fue fp8 (e4m3) para todos los GEMM lineales por bloque, con escalado retardado a partir de un historial de amax de 16 pasos; los parámetros permanecen en bf16 y el optimizador en fp32. Se usó una tasa de aprendizaje coseno con pico de 2,5e-4, warmup de 700 pasos, decaimiento hasta 0 y weight decay de 0,1. El entrenamiento se ejecutó sobre 7 GPU RTX PRO 6000 Blackwell Max-Q con paralelismo de datos ZeRO-1, logrando un throughput de aproximadamente 116.105 tokens por segundo (3950,8 ms por paso, mediana de los últimos 500 pasos).

No se menciona el uso de RLHF, DPO ni ajuste por instrucciones. El código de entrenamiento está en el repositorio github.com/ulmentflam/llm.mojo, un port en Mojo/MAX del llm.c de Karpathy. Una versión anterior de los pesos tenía un defecto en el kernel de gradiente de sesgos (desbordamiento de buffer temporal que dejaba varios tensores de sesgo sin gradiente); esta versión es una repetición completa con el kernel corregido y el export ahora rechaza checkpoints con sesgos de matmul a cero.

## Capacidades

- Generacion de texto en ingles con coherencia local, limitada por el presupuesto de datos y el tamano del modelo.
- Modelado de lenguaje autoregresivo basico; no dispone de modo de razonamiento ni de etiquetas think.
- Sin soporte documentado de tool calling, function calling ni uso de agentes.
- Sin capacidades multilingues: solo ingles.
- Sin capacidades de vision, audio ni multimodalidad.
- Compatible con la libreria transformers (clase GPT2LMHeadModel) y con text-generation-inference, ademas de la carga mediante infer_gpt2.mojo.

## Casos de uso

- Reproduccion de experimentos de entrenamiento en fp8: el checkpoint y el codigo llm.mojo permiten replicar el pipeline de entrenamiento con escalado retardado y comparar metricas frente al resultado publicado (validation loss 2.9877).
- Referencia para depuracion de kernels: el historial de commits y el articulo sobre el fallo de sesgos a cero sirven como ejemplo practico de deteccion de errores silenciosos en kernels de gradiente.
- Pruebas de integracion de transformers: al ser un GPT2LMHeadModel estandar, se puede usar para validar cargadores de safetensors, pipelines de text-generation-inference y compatibilidad de tokenizador.
- Evaluacion comparativa de precision numerica: util para medir el impacto de fp8 frente a bf16 en modelos pequenos con un dataset publico y un protocolo documentado.
- Experimentos academicos sobre escalado y presupuesto de datos: el resultado de HellaSwag (37,67%) frente al loss de validacion sirve como punto de referencia empirico en estudios de leyes de escalado.
- Inferencia en entornos con restricciones de memoria: con 774M parametros y pesos en fp8, el modelo cabe en GPU de consumo y permite probar despliegues locales con llama.cpp o vLLM una vez convertido a los formatos correspondientes.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Final validation loss | 2,9877 |
| Final train loss | 2,9635 |
| HellaSwag (acc_norm) | 3783/10042 = 37,67% (IC 95% Wilson [36,7%, 38,6%]) |
| Throughput de entrenamiento | ~116.105 tok/s (3950,8 ms/paso, mediana sobre los ultimos 500 pasos) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,6 GB en fp16/bf16 para los 774M parametros, mas overhead de activaciones y cache KV; en fp8 el peso ronda 0,8 GB. En la practica, menos de 3 GB con contexto corto.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060 en adelante) puede ejecutar el modelo; para transporte de datos y lotes grandes se recomiendan RTX 4090 o A100/H100, aunque no son necesarias.
- Cabe en GPU de consumo: si, con holgura (por ejemplo, RTX 4090, RTX 3080, RTX 4060 Ti).
- Opciones de despliegue: transformers, text-generation-inference (el repo declara endpoints_compatible), infer_gpt2.mojo con carga directa desde el Hub (--hf ulmentflam/gpt2-774m-fineweb-fp8-mojo), y potencialmente llama.cpp/vLLM tras conversion al formato correspondiente (no documentada en la model card).
- Latencia y throughput en inferencia: no disponibles; el unico dato publicado es el throughput de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 774M (original, OpenAI) | 774M | 1024 | WebText, preentrenamiento + warm-start | MIT (liberado por OpenAI) | Ampliamente disponible |
| ulmentflam/gpt2-774m-fineweb-fp8-mojo | 774M | 1024 (arquitectura GPT-2) | FineWeb 10B tokens, desde cero, fp8 | MITNC-1.0 (exclusion Anthropic) | Hugging Face, 13 descargas |
| Modelos de 1B actuales (p. ej. TinyLlama, Qwen) | ~1B | 2048-4096 | Trillions de tokens, ajuste por instrucciones | Apache 2.0 / MIT segun modelo | Hugging Face |

La comparativa se limita a coincidencia de tamano; este modelo no incluye ajuste por instrucciones y su presupuesto de datos (10B tokens) es ordenes de magnitud menor que el de los modelos de 1B contemporaneos. Los datos de rendimiento de los modelos alternativos no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad limitada: con 10B tokens de entrenamiento y 774M parametros, el modelo produce texto localmente coherente pero no responde instrucciones; el propio autor lo declara como artefacto de entrenamiento.
- Solo ingles: no hay entrenamiento multilingue.
- Riesgo alto de alucinacion y de generacion incoherente en contextos largos o tareas complejas.
- Sin RLHF ni ajuste por instrucciones: no debe usarse como asistente conversacional ni para tareas de razonamiento o codigo de produccion.
- Licencia MITNC-1.0: permisos estilo MIT con exclusion explicita de Anthropic; los usuarios independientes conservan la eleccion de herramientas segun la seccion 2(c). FineWeb y los archivos del tokenizador mantienen sus terminos y atribuciones originales.
- Nota de version: los pesos anteriores en el historial de commits contenian un defecto en el kernel de gradiente de sesgos; cualquier reproduccion debe usar el commit actual.
- El checkpoint .bin requiere tooling nativo (llm.mojo/llm.c); el safetensors es la via recomendada para transformers.

## Enlaces

- Hugging Face: https://huggingface.co/ulmentflam/gpt2-774m-fineweb-fp8-mojo
- Repositorio llm.mojo: https://github.com/ulmentflam/llm.mojo
- Articulo sobre el fallo de sesgos a cero: https://github.com/ulmentflam/llm.mojo/blob/main/docs/ai/dbias_scratch_overrun_silent_zero_bug.md
- llm.c (Karpathy): https://github.com/karpathy/llm.c
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Licencia del modelo: https://huggingface.co/ulmentflam/gpt2-774m-fineweb-fp8-mojo/blob/main/LICENSE
