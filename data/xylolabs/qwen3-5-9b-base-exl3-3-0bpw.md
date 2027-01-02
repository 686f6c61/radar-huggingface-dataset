# Xylolabs/Qwen3.5-9B-Base-EXL3-3.0bpw

## Resumen

Xylolabs/Qwen3.5-9B-Base-EXL3-3.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. El checkpoint reduce el peso original a 3,0 bits por peso (bpw) de media, manteniendo las capas de visión en 6 bpw, lo que comprime el modelo hasta un único fichero `model.safetensors` de 6,098 GB. Está pensado para servir con TabbyAPI y el motor ExLlamaV3 sobre GPUs NVIDIA.

El modelo base Qwen3.5-9B-Base pertenece a la familia Qwen3.5 de Alibaba y está orientado a generación de texto y tareas conversacionales, con soporte de capas de visión (según la nota del autor sobre "capas de visión"). La cuantización de 3 bpw permite ejecutar un modelo de ~9B parámetros en hardware de consumo, a cambio de una pérdida medible de fidelidad frente a BF16 (KL media de 0,0507 y 89,80 % de acuerdo top-1).

La ficha es relevante ahora porque muestra el estado del arte en cuantización extrema con EXL3 y porque incluye una evaluación reproducible de divergencia KL frente a BF16, algo poco habitual en cuantizaciones de terceros. La licencia Apache-2.0 facilita su uso comercial, aunque depende de las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (del modelo base Qwen3.5-9B-Base); cuantización EXL3 de ExLlamaV3 |
| Parametros totales | 3.048.918.400 (metadatos del Hub; el nombre del modelo indica ~9B, discrepancia no aclarada por el autor) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 3,0 bpw medio (capas de visión a 6 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.5-9B-Base (commit `68c46c4b34`). No se ha realizado entrenamiento adicional: el autor emplea EXL3, el esquema de cuantizacion del motor ExLlamaV3, que comprime los pesos a una media de 3,0 bits por peso y reserva 6 bpw para las capas de vision del modelo base. El resultado es un unico `model.safetensors` de 6,098 GB, cargable por TabbyAPI.

La model card no documenta datos de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de decodificacion del modelo base. La unica informacion de evaluacion es el estudio de fidelidad frente a BF16 ejecutado con ExLlamaV3 1.7.5 en una NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out.

## Capacidades

- Generacion de texto autoregresiva y uso conversacional (segun pipeline `text-generation` y tag `conversational`).
- Soporte de capas de vision en el modelo base (el autor cuantiza esas capas a 6 bpw), aunque la model card no detalla las tareas visuales concretas.
- Capacidades especificas de Qwen3.5-9B-Base (razonamiento, codigo, matematicas, tool calling): no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo para generacion de texto en produccion: el checkpoint de 6,098 GB cabe en tarjetas de 8-12 GB con contenedores de contexto moderados, y la licencia Apache-2.0 no restringe el uso comercial.
- Servidor de inferencia con TabbyAPI en un entorno de investigacion que ya use ExLlamaV3: la instalacion se reduce a descargar el repositorio en `models/` y arrancar con `./start.sh --model-name Qwen3.5-9B-Base-EXL3-3.0bpw`.
- Evaluacion comparativa de cuantizaciones: el autor publica divergencia KL y acuerdo top-1 frente a BF16 (KL media 0,0507, top-1 89,80 %), lo que permite decidir si 3 bpw es aceptable para una tarea dada antes de comprometer un despliegue.
- Experimentos de destilacion o fine-tuning ligero sobre un presupuesto de memoria reducido: al ocupar ~6 GB en disco, el modelo se carga junto con herramientas de entrenamiento o evaluacion en una sola GPU.
- Prototipado de aplicaciones conversacionales con un modelo base de ~9B en entornos sin acceso a infraestructura en la nube.
- Analisis de sensibilidad a la cuantizacion por capas: la mezcla 3 bpw / 6 bpw en capas de vision sirve como caso de estudio para politicas de precision mixta en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica una evaluacion de fidelidad frente a BF16 con ExLlamaV3 1.7.5 en NVIDIA H200:

| Metric | Valor |
|---|---:|
| Tamano del fichero | 6,098090 GB |
| WikiText-2 KL (80 ventanas) | 0,039157858 |
| Chat KL (40 ventanas) | 0,055935715 |
| Held-out KL (40 ventanas) | 0,057114965 |
| KL media | 0,050736180 |
| Acuerdo top-1 medio | 89,7974 % |

## Requisitos de hardware

- VRAM estimada: ~6,1 GB solo para pesos; con cache KV y buffers de ejecucion, entre 7 y 12 GB segun longitud de contexto y batch (estimacion, no facilitada por el autor).
- GPU recomendadas: NVIDIA H200 para reproduccion de la evaluacion publicada; compatible con GPUs NVIDIA Ampere/Ada/Hopper con soporte de ExLlamaV3.
- GPU de consumo: el tamano de pesos (~6,1 GB) permite ejecutarlo en tarjetas de 8 GB o superiores (p. ej. RTX 3060 Ti/4060 Ti 8 GB, RTX 4070 12 GB, RTX 4090 24 GB), con margen dependiente del contexto.
- Opciones de despliegue: TabbyAPI sobre ExLlamaV3 (ruta oficial indicada por el autor). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-EXL3-3.0bpw | 3.048.918.400 (metadatos Hub) | No disponible | KL media 0,0507 frente a BF16; top-1 89,80 % | Apache-2.0 | EXL3 / safetensors (TabbyAPI) |
| Qwen/Qwen3.5-9B-Base (BF16) | No disponible en la informacion | No disponible | Referencia de fidelidad (BF16) | No disponible en la informacion (base del modelo) | Safetensors / Hub |
| Otras cuantizaciones de Qwen3.5-9B-Base | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card enlaza un CSV (`accuracy-by-size.csv`) con resultados por tamano de pesos, pero no se han incluido en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad medible: la cuantizacion a 3,0 bpw implica una KL media de 0,0507 y un acuerdo top-1 del 89,80 % frente a BF16; no es recomendable para tareas sensibles a la precision sin validacion previa.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- La longitud de contexto no esta especificada; la cache KV puede limitar el contexto efectivo en GPUs pequeñas.
- No se indica cuantizacion GGUF ni soporte para llama.cpp/Ollama, por lo que el despliegue queda atado a ExLlamaV3/TabbyAPI.
- Divergencia entre el nombre del modelo (~9B) y los parametros reportados en el Hub (3.048.918.400): conviene verificar el config antes de asumir el tamano real.
- Licencia Apache-2.0 aplicada al checkpoint de cuantizacion; las condiciones del modelo base no se detallan en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3.5-9B-Base-EXL3-3.0bpw](https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-EXL3-3.0bpw)
- [Modelo base: Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base/tree/68c46c4b3498877f3ef123c856ecfde50c39f404)
- [TabbyAPI](https://github.com/theroyallab/tabbyAPI)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- Benchmark detallado: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio de Hugging Face del modelo.
