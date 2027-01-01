# Xylolabs/Qwen3.5-4B-Base-EXL3-7.0bpw

## Resumen

Xylolabs/Qwen3.5-4B-Base-EXL3-7.0bpw es una cuantizacion EXL3 en precision mixta de 7,0 bits por peso del modelo base Qwen/Qwen3.5-4B-Base (commit 1001bb4d82). El modelo lo publica Xylolabs y se distribuye en formato nativo de ExLlamaV3 (exllamav3), con un unico fichero `model.safetensors` de 5,35 GB. Las capas con vision elegibles se cuantizan a 6 bpw en lugar de 7 bpw.

El objetivo de la ficha es el despliegue de inferencia en GPU con el runtime ExLlamaV3 (por ejemplo, via TabbyAPI), reduciendo el peso respecto al checkpoint BF16 original a cambio de una perdida de fidelidad muy medida: divergencia KL media de 0,000676 frente a BF16 y una tasa de acuerdo top-1 del 98,4473% en la bateria de evaluacion del autor. La licencia del modelo base y de la cuantizacion es Apache-2.0.

Es relevante ahora porque permite ejecutar un modelo de la familia Qwen3.5 de tamano 4B en GPUs con menos VRAM que el checkpoint BF16 completo, manteniendo la fidelidad de salida documentada numericamente. No se han publicado datos sobre la arquitectura interna ni sobre los idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B-Base; la cuantizacion es EXL3, precision mixta de ExLlamaV3) |
| Parametros totales | 2.674.879.488 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 7,0 bpw; capas de vision elegibles a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para exllamav3) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura del modelo base Qwen/Qwen3.5-4B-Base ni los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF/DPO o tecnicas de atendicion lineal, decodificacion especulativa, etc.). Lo que si se documenta es el procedimiento de cuantizacion: pesos en formato EXL3 de precision mixta, con una tasa objetivo de 7,0 bits por peso y un ajuste de 6 bpw para las capas de vision elegibles.

La evaluacion de fidelidad se realizo con ExLlamaV3 1.7.5 sobre NVIDIA H200, usando 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out. Las metricas reportadas son divergencia KL y tasa de acuerdo top-1 frente a BF16. No se han publicado datos sobre la composicion del dataset de calibracion ni detalles del procedimiento de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation` del Hub).
- Capacidad conversacional declarada en las etiquetas del Hub (`conversational`).
- Compatible con capas de vision: la cuantizacion aplica 6 bpw a capas de vision elegibles, lo que indica que el modelo base o la variante cuantizada soporta procesamiento multimodal, aunque no se documentan detalles.
- El runtime ExLlamaV3 (TabbyAPI) soporta tool calling y function calling en funcion de la configuracion del servidor; la model card no lo detalla.
- No se documentan capacidades de razonamiento multiple, agentes, thinking mode ni audio en la informacion disponible.

## Casos de uso

- Despliegue local en GPU consumer o de gama media: el checkpoint EXL3 de 5,35 GB cabe en GPUs con 8-12 GB de VRAM, mas que el BF16 original, permitiendo inferencia local de un Qwen3.5-4B.
- Servidor de inferencia de baja latencia con TabbyAPI: el ejemplo de la model card encaja el modelo en un directorio `models` de TabbyAPI y lo arranca con `./start.sh --model-name`, integrable en un flujo de asistente conversacional.
- Evaluacion de calidad de cuantizacion: investigadores que comparan EXL3 a 7,0 bpw frente a otras precisiones pueden reproducir la metrica de KL y acuerdo top-1 con BF16 usando el script de benchmark documentado.
- Prototipado de aplicaciones conversacionales: el pipeline `text-generation` y la licencia Apache-2.0 permiten integrar el modelo en prototipos de chat y asistentes sin restricciones de uso comercial.
- Generacion de codigo en entornos con VRAM limitada: al ser un modelo de la familia Qwen de 4B con pesos cuantizados, puede usarse en pipelines de autocompletado o generacion en modo local, aunque la model card no documenta benchmarks de codigo.
- Punto de partida para cuantizaciones adicionales: el checkpoint EXL3 sirve como referencia de fidelidad y tamano para comparar futuras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

La model card publica una unica tabla de fidelidad de cuantizacion frente a BF16, medida con ExLlamaV3 1.7.5 en NVIDIA H200:

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 media |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 7.0 bpw | model.safetensors | 5,350001 GB | 0,000563816 | 0,000755280 | 0,000709525 | 0,000676207 | 98,4473% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se han publicado datos de latencia ni de throughput en la informacion disponible.

## Requisitos de hardware

- Tamano del fichero de pesos: 5,35 GB (`model.safetensors`), segun la tabla de accuracy y los metadatos del Hub (5.4 GB por tamanos de repositorio).
- VRAM estimada para inferencia: no disponible numericamente, pero los pesos de 5,35 GB permiten inferencia con margen en GPUs de 8 GB o superiores, segun la cuantizacion (EXL3 7,0 bpw, capas de vision a 6 bpw).
- GPU de referencia usada para evaluar: NVIDIA H200 con ExLlamaV3 1.7.5.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas de VRAM, si se anaden los overheads de KV cache y contexto; la model card no documenta modelos concretos.
- Opciones de despliegue: ExLlamaV3 mediante TabbyAPI, con el comando `hf download Xylolabs/Qwen3.5-4B-Base-EXL3-7.0bpw --local-dir models/Qwen3.5-4B-Base-EXL3-7.0bpw` y `./start.sh --model-name Qwen3.5-4B-Base-EXL3-7.0bpw`.
- No se debell que sea compatible con vLLM, llama.cpp, Ollama o TGI: el formato EXL3 es nativo de exllamav3 y no se documenta conversion a otros formatos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-EXL3-7.0bpw | 2.674.879.488 | no disponible | Apache-2.0 | exllamav3 | Cuantizacion EXL3 7,0 bpw, 5,35 GB |
| Qwen/Qwen3.5-4B-Base | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Modelo base BF16 original; tamano y contexto no documentados aqui |

No se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no documentado; el modelo es una cuantizacion de un modelo base conversacional y conserva el comportamiento del modelo base, pero no se especifica.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0, que permite uso comercial, con las obligaciones de atribucion y aviso correspondientes.
- Requisito de runtime: los pesos EXL3 solo estan soportados por ExLlamaV3 (TabbyAPI); no hay conversiones documentadas a GGUF u otros formatos.
- Precision mixta: las capas de vision se cuantizan a 6 bpw en lugar de 7,0 bpw, lo que introduce una ligera perdida adicional en esas capas; no se cuantifica por separado en la tabla.
- Fidelidad: la evaluacion reporta KL media de 0,000676 y top-1 del 98,4473% frente a BF16; no se documenta el impacto en tareas especificas ni en prompts fuera del conjunto de evaluacion.
- La cuantizacion se evaluo en H200; no se documenta el rendimiento en otras GPUs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-EXL3-7.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/tree/1001bb4d826a52d1f399e183466143f4da7b741b
- Documentacion de benchmarks de la model card: `BENCHMARKS.md` (relativo al repositorio del modelo)
- CSV de accuracy: `accuracy-by-size.csv` (relativo al repositorio del modelo)
- Repositorio de TabbyAPI: https://github.com/theroyallab/tabbyAPI
