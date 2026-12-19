# vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40

## Resumen

Dream-v0-Instruct-7B-SliceGPT-40 es una variante podada del modelo Dream-v0-Instruct-7B de Dream-org, un modelo de lenguaje de difusion (diffusion language model) de 7.000 millones de parametros orientado a generacion de texto e instrucciones. El checkpoint ha sido publicado por el usuario vanshnawander y aplica una poda estructurada del 40 % sobre las dimensiones del modelo original mediante la tecnica SliceGPT, con calibracion sobre WikiText-2 (128 secuencias de 2048 tokens, semilla 42).

La relevancia de esta ficha radica en que Dream-v0-Instruct-7B es uno de los pocos modelos de difusion para lenguaje de codigo abierto con tamano de 7B, y esta version podada permite evaluar el impacto de SliceGPT en arquitecturas de difusion, reduciendo el coste computacional y de memoria respecto al modelo completo. El repositorio ocupa 10,1 GB e incluye codigo personalizado (custom_code) y un cargador especifico (`load_checkpoint.py`) necesario para instanciar la arquitectura recortada.

No se dispone de informacion publicada sobre licencia, idiomas soportados ni pipeline de inferencia en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para lenguaje (Dream), podado estructuradamente con SliceGPT (patron: dimensiones) |
| Parametros totales | 7B en el modelo base; valor exacto tras poda del 40 % no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Dream-v0-Instruct-7B no especifica valor en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 10,1 GB con cargador personalizado `load_checkpoint.py`) |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Instruct-7B emplea una arquitectura de difusion para generacion de lenguaje, en la que el texto se genera mediante un proceso de denoising iterativo en lugar de la decodificacion autoregresiva clasica. Sobre esa base, esta variante aplica SliceGPT, una tecnica de poda estructurada que elimina dimensiones completas de las matrices de pesos (no pesos individuales), lo que permite obtener un modelo mas pequeno y rapido sin necesidad de kernels dispersos.

La poda se realizo con un objetivo del 40 % sobre el patron de dimensiones, usando WikiText-2 como conjunto de calibracion (128 secuencias de 2048 tokens, semilla 42). Segun la model card, los pesos y el tokenizer se guardaron y verificaron mediante una pasada forward tras la recarga, y las metricas medidas estan en `pruning_statistics.json`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto mediante difusion iterativa (denoising), no autoregresiva.
- Modelo ajustado a instrucciones (variante Instruct del modelo base), por lo que se espera soporte de seguimiento de instrucciones, aunque no se documentan capacidades concretas en la informacion disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion de tecnicas de poda en modelos de difusion: este checkpoint permite medir la degradacion de calidad tras una poda estructurada del 40 % con SliceGPT frente al Dream-v0-Instruct-7B original, comparando perplejidad y generaciones en tareas de instrucciones.
- Investigacion academica sobre modelos de lenguaje no autoregresivos: sirve como punto de partida para estudiar como afecta la poda a la dinamica de denoising y al numero de pasos necesarios para converger.
- Prototipado de generacion de texto en entornos con VRAM limitada: al reducir dimensiones respecto al 7B completo, puede ejecutarse en GPUs con menos memoria que el modelo original, aunque no se especifican requisitos exactos.
- Benchmarking de infraestructura de inferencia para modelos de difusion: permite comparar latencia y throughput entre el modelo podado y el completo en frameworks que soporten arquitecturas Dream con codigo personalizado.
- Base para fine-tuning ligero en dominios especificos: al ser un checkpoint mas pequeno, reduce el coste de adaptacion (LoRA, QLoRA) en tareas concretas, siempre que se respete la licencia del modelo base.
- Educacion y demostraciones tecnicas: util para explicar de forma practica el funcionamiento de SliceGPT y de los modelos de difusion para lenguaje en entornos docentes o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el modelo base es de 7B y el repositorio ocupa 10,1 GB, por lo que en precision completa (fp16/bf16) se espera un consumo en torno a 14-16 GB, y en cuantizacion de 4 bits podria reducirse a unos 4-6 GB, aunque estos valores son estimaciones no confirmadas por la documentacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar ejecucion en GPUs consumer de gama alta (RTX 3090, RTX 4090) en cuantizacion, y en A100/H100 para precision completa.
- Compatibilidad con GPU consumer: probable en cuantizacion, no confirmada.
- Opciones de despliegue: la model card indica explicitamente el uso de `huggingface_hub.snapshot_download` y del cargador personalizado `load_checkpoint.py` para instanciar la arquitectura podada. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SliceGPT-40 (este) | 7B base, podado 40 % | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Dream-org/Dream-v0-Instruct-7B (base) | 7B | no disponible | no disponible | no disponible | Hugging Face |
| LLaDA (mencionado en la model card como checkpoint de la misma coleccion) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Dream Base (mencionado en la model card como checkpoint de la misma coleccion) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La model card indica que esta configuracion de poda es la misma que la usada en los checkpoints LLaDA y Dream Base de la misma coleccion, lo que permite comparaciones controladas entre arquitecturas de difusion podadas con SliceGPT.

## Limitaciones y advertencias

- La poda estructurada del 40 % puede degradar la calidad de generacion respecto al modelo original; no se publican metricas de la degradacion en la informacion disponible.
- La licencia no esta especificada en la ficha de Hugging Face, por lo que no se puede confirmar si el uso comercial esta permitido; es necesario consultar la licencia del modelo base Dream-org/Dream-v0-Instruct-7B antes de usarlo en produccion.
- Requiere codigo personalizado (`custom_code` y `load_checkpoint.py`) para cargar la arquitectura recortada; no es compatible directamente con cargadores estandar sin ese paso.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de lenguaje, existe riesgo, especialmente en tareas factuales.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que no ha sido validado por la comunidad.
- No se especifica el pipeline de inferencia ni la longitud de contexto efectiva tras la poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Repositorio de Dream-org (referencia del modelo base): no disponible en la informacion proporcionada
- Paper de SliceGPT: no disponible en la informacion proporcionada
- Paper de Dream: no disponible en la informacion proporcionada
