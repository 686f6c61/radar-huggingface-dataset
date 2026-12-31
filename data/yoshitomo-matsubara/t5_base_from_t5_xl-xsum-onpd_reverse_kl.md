# yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_reverse_kl

## Resumen

`t5_base_from_t5_xl-xsum-onpd_reverse_kl` es un modelo T5-base (encoder-decoder, 250 millones de parametros) destilado para resumen abstractivo de noticias en ingles sobre el corpus XSum. Lo publica el investigador yoshitomo-matsubara y reproduce, con la libreria torchdistill, los experimentos de XSum del metodo GKD (Agarwal et al., ICLR 2024) en su variante on-policy con divergencia KL inversa y sin termino de entropia cruzada.

El modelo parte del estudiante ya ajustado `t5_base-xsum` y se destila a partir de un profesor T5-XL de aproximadamente 3.000 millones de parametros (`t5_xl-xsum`), congelado y en bf16. La relevancia practica radica en que demuestra que un modelo de 250 millones de parametros puede acercarse al rendimiento de un profesor casi doce veces mayor en una tarea de generacion abstractiva, reduciendo drasticamente el coste de despliegue frente a alternativas de mayor tamano.

El checkpoint se publica con pesos en float32, licencia Apache 2.0 y una ventana de entrada de 1.024 tokens con resumenes de hasta 64 tokens generados. Esta pensado unicamente para resumen de noticias en ingles y no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (transformer) |
| Parametros totales | 247.577.856 (~250 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada en entrenamiento; 512 en `model_max_length` del tokenizador; salida de hasta 64 tokens |
| Tipos de cuantizacion | no disponible oficialmente; pesos publicados en float32, recomendado bf16 o fp32 (fp16 desborda en T5) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32) |

## Arquitectura y entrenamiento

Se trata de un T5 v1.1 encoder-decoder de 250 millones de parametros derivado de `google/t5-base-lm-adapt`. El estudiante se inicializa desde `yoshitomo-matsubara/t5_base-xsum`, ya ajustado de forma supervisada sobre XSum, y se destila con GKD on-policy usando divergencia KL inversa y sin termino de entropia cruzada. El profesor es `yoshitomo-matsubara/t5_xl-xsum`, un T5-XL de unos 3.000 millones de parametros, congelado y evaluado en bf16.

El entrenamiento usa `EdinburghNLP/xsum`: el primer 99 % del split `train` (204.045 ejemplos en total) para la destilacion, y el 1 % restante como split de monitorizacion de perplejidad. Antes de cada forward pass, el estudiante muestrea su propio resumen (temperatura 1, sin filtrado top-k ni top-p, hasta 64 tokens nuevos), lo que define el caracter on-policy del metodo; la perdida KL inversa se normaliza por token en este checkpoint (`_token`), dando el mismo peso a cada token puntuado de un micro-lote local. Las entradas se formatean con el prefijo `summarize: ` y hasta 1.024 tokens, y el dropout de destilacion se guarda en 0.0. La seleccion de checkpoint es la ultima (`ckpt_selection: 'last'`), coherente con el articulo, que no selecciona checkpoint alguno.

## Capacidades

- Generacion de resumenes abstractivos de noticias en ingles, con entrada de hasta 1.024 tokens y salida de hasta 64 tokens.
- Entrada condicionada por prefijo de tarea (`summarize: <documento>`), tipica de T5.
- Decodificacion greedy evaluada con `num_beams=1`, `max_new_tokens=64` y `do_sample=False`.
- Procesamiento por lotes con `padding=True`; al ser un encoder-decoder no requiere padding por la izquierda.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento: es un modelo especializado de una sola tarea.
- Solo ingles; no hay soporte multilingue declarado.

## Casos de uso

- Resumen automatico de articulos de prensa en ingles: el modelo recibe el texto completo con el prefijo `summarize: ` y devuelve un resumen de hasta 64 tokens, adecuado para generar titulares o entradillas en un CMS.
- Enriquecimiento de agregadores de noticias: puede procesar lotes de documentos con `padding=True` para producir resumenes por articulo dentro de un pipeline de ingesta, con coste de inferencia muy bajo por su tamano de 250 M.
- Investigacion sobre destilacion de conocimiento: sirve como punto de comparacion reproducible frente a `t5_base_from_t5_xl-xsum-onpd_token` (GKD on-policy con KL directa) y `t5_base_from_t5_xl-xsum-offpd_token` (KD supervisada) para estudiar el efecto de la KL inversa.
- Prototipado y docencia: permite experimentar con tecnicas de on-policy distillation en un entorno de una sola GPU consumer, reproduciendo los resultados del articulo de GKD en XSum.
- Generacion de boletines y resumenes internos: para corpus propios de noticias o informes en ingles, se puede integrar en un servicio de resumen con vLLM o Text Generation Inference y una ventana de 1.024 tokens.
- Filtrado y triaje de contenido: resumir documentos largos antes de pasarlos a un modelo mayor o a un sistema de busqueda, reduciendo coste de tokens en etapas posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por un tercero; proceden de una evaluacion distribuida original que incluia duplicados por padding y cuyas puntuaciones corregidas estan pendientes):

| Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|
| XSum test | 42,39 | 18,99 | 34,32 |
| XSum validation | 42,33 | 18,93 | 34,24 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB en float32 (250 M de parametros) mas la memoria de activaciones y KV cache para entradas de 1.024 tokens; en bf16 el peso baja a unos 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva; cabe con holgura en RTX 3060, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: transformers, Text Generation Inference (el modelo tiene endpoints compatibles), torchdistill para reproducir el entrenamiento y conversiones a GGUF o ONNX no disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de precision: usar bf16 o fp32; T5 desborda en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE en XSum | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t5_base_from_t5_xl-xsum-onpd_reverse_kl (este) | 247,6 M | 1.024 entrada / 64 salida | R1 42,39 / R2 18,99 / RL 34,32 (test) | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_token | ~250 M | 1.024 / 64 | no disponible | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_base_from_t5_xl-xsum-offpd_token | ~250 M | 1.024 / 64 | no disponible | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_xl-xsum (profesor) | ~3.000 M | no disponible | no disponible | no disponible | Hugging Face |
| yoshitomo-matsubara/t5_base-xsum (estudiante inicial) | ~250 M | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos: al entrenarse solo con noticias britanicas de XSum en ingles, hereda los sesgos de ese corpus y no debe usarse como generador de resumen generalista en otros dominios.
- Alucinacion: es un modelo abstractivo de 250 M; los resumenes pueden contener informacion no presente en el documento, un riesgo conocido en XSum.
- Contexto e idioma: ventana de entrada de 1.024 tokens en entrenamiento (el tokenizador declara 512 como `model_max_length`), salida limitada a 64 tokens y soporte exclusivo de ingles.
- Configuracion de generacion: el `generation_config.json` incluido no fija longitud, por lo que `generate` se detiene en los 20 tokens por defecto si no se pasa `max_new_tokens=64`; ademas hay que anadir manualmente el prefijo `summarize: `.
- Precisión: no usar fp16; emplear bf16 o fp32.
- Reentrenamiento: el dropout guardado es 0.0; si se reajusta el modelo, conviene restaurarlo a 0.1.
- Reproducibilidad: la ejecucion de entrenamiento no fijo la revision del dataset, lo que puede introducir diferencias al reproducirla.
- Evaluacion: las puntuaciones ROUGE publicadas no estan verificadas y proceden de una evaluacion con duplicados por padding; las cifras corregidas estan pendientes.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el profesor tienen sus propias condiciones que conviene revisar antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_reverse_kl
- Estudiante inicial: https://huggingface.co/yoshitomo-matsubara/t5_base-xsum
- Profesor T5-XL: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante off-policy (KD supervisada): https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-offpd_token
- Variante on-policy con KL directa: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_token
- Modelo base original: https://huggingface.co/google/t5-base-lm-adapt
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Articulo GKD (arXiv:2306.13649): https://arxiv.org/abs/2306.13649
- Repositorio torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
