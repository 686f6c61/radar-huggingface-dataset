# vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30

## Resumen

Dream-v0-Instruct-7B-SliceGPT-30 es un checkpoint podado estructuralmente del modelo Dream-org/Dream-v0-Instruct-7B, un modelo de difusion para generacion de texto de 7.000 millones de parametros. Lo publica el usuario vanshnawander dentro de una coleccion de checkpoints SliceGPT aplicados a modelos de difusion (LLaDA y Dream). El objetivo es reducir el coste computacional y de memoria del modelo base mediante poda estructurada del 30 % de las dimensiones, manteniendo la arquitectura de difusion original.

La relevancia de este checkpoint es metodologica: demuestra que las tecnicas de poda tipo SliceGPT, disenadas originalmente para transformers autoregresivos, se pueden aplicar a modelos de difusion de texto, una familia emergente que genera tokens de forma iterativa y no causal. El repo ocupa 11,7 GB e incluye un loader propio (`load_checkpoint.py`) para cargar la arquitectura recortada, ya que no es compatible con los cargadores estandar sin adaptacion.

No hay informacion publicada sobre licencia, idiomas, benchmarks ni configuracion de cuantizacion en la model card; toda la informacion disponible se limita a la metodologia de poda y al procedimiento de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (base: Dream-v0-Instruct-7B) |
| Parametros totales | 7B nominales en el modelo base; reduccion estructural del 30 % de dimensiones tras poda SliceGPT |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 11,7 GB) con `load_checkpoint.py` incluido |

## Arquitectura y entrenamiento

El modelo base, Dream-v0-Instruct-7B, emplea una arquitectura de difusion discreta para generacion de texto: en lugar de predecir el siguiente token de forma autoregresiva, desenruida una secuencia completa mediante pasos iterativos. Sobre ese modelo se aplica poda estructurada SliceGPT con un objetivo del 30 % y patron de dimensiones, lo que recorta dimensiones internas de las matrices de pesos en lugar de eliminar neuronas individuales.

La calibracion de la poda se realizo con WikiText-2, 128 secuencias de 2048 tokens y semilla 42, la misma configuracion usada en los checkpoints LLaDA y Dream Base de la misma coleccion. Segun la model card, los pesos y el tokenizer se guardaron y verificaron con un forward pass tras la recarga. Ademas, existe un checkpoint con adaptadores LoRA fusionados con orden de entrenamiento wikitext2 → c4 → alpaca, lo que sugiere un proceso de recuperacion de capacidad tras la poda. Las estadisticas medidas de la poda estan en `pruning_statistics.json` dentro del repo.

## Capacidades

- Generacion de texto mediante difusion iterativa (no autoregresiva), heredada del modelo base Dream-v0-Instruct-7B.
- Instrucciones en formato instruct, ya que el modelo base es la variante Instruct.
- Razonamiento y generacion de codigo: capacidades esperadas del modelo base, aunque no verificadas en este checkpoint podado.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Recuperacion parcial de calidad tras poda mediante el checkpoint LoRA asociado (wikitext2 → c4 → alpaca).

## Casos de uso

- Investigacion en compresion de modelos de difusion: el checkpoint sirve como referencia reproducible para estudiar como afecta una poda estructurada del 30 % a un modelo de difusion de texto, comparando con los checkpoints LLaDA y Dream Base de la misma coleccion.
- Despliegue con restricciones de memoria: al reducir dimensiones internas un 30 %, el modelo ocupa menos VRAM que el Dream-v0-Instruct-7B original, lo que facilita su ejecucion en GPUs con 16-24 GB.
- Evaluacion de tecnicas de recuperacion tras poda: combinado con el checkpoint LoRA fusionado, permite medir la eficacia del pipeline wikitext2 → c4 → alpaca para restaurar capacidad perdida.
- Experimentos de generacion no autoregresiva: util para comparar latencia y calidad frente a modelos autoregresivos del mismo tamano en tareas de generacion de texto.
- Base para fine-tuning ligero: al ser un checkpoint podado y con loader propio, puede servir de punto de partida para adaptaciones con LoRA en dominios concretos.
- Validacion de pipelines de poda: el repo incluye `pruning_statistics.json` y un forward pass de verificacion, lo que lo hace util como caso de prueba para herramientas de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 11,7 GB en safetensors, lo que sugiere que en FP16/BF16 la inferencia requiere del orden de 14-16 GB de VRAM, y menos con cuantizacion (no confirmada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: probable en GPUs de 16-24 GB (por ejemplo, RTX 4090) si se confirma la carga en FP16, aunque no esta verificado en la model card.
- Opciones de despliegue: la model card indica explicitamente que se debe usar `huggingface_hub.snapshot_download` y el loader incluido `load_checkpoint.py`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SliceGPT-30 (este) | 7B (30 % podado) | no disponible | SliceGPT 30 % | no disponible | Hugging Face, 36 descargas |
| Dream-org/Dream-v0-Instruct-7B | 7B | no disponible | ninguna | no disponible | Hugging Face (modelo base) |
| Checkpoints LLaDA SliceGPT de la misma coleccion | no disponible | no disponible | SliceGPT | no disponible | Hugging Face (misma coleccion) |
| Dream Base SliceGPT de la misma coleccion | no disponible | no disponible | SliceGPT | no disponible | Hugging Face (misma coleccion) |

## Limitaciones y advertencias

- La poda del 30 % puede degradar la calidad de generacion respecto al modelo base; no hay benchmarks publicados que cuantifiquen la perdida.
- Requiere un loader personalizado (`load_checkpoint.py`); no funciona con cargadores estandar sin adaptacion.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido.
- No se indican idiomas soportados ni longitud de contexto; hay que remitirse al modelo base Dream-org/Dream-v0-Instruct-7B para esos datos.
- El modelo es un experimento de investigacion con 36 descargas y 0 likes; no hay evidencia de uso en produccion.
- Al ser un modelo de difusion, el comportamiento de generacion difiere del de transformers autoregresivos y puede requerir ajustes en pipelines existentes.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30
- Checkpoint LoRA asociado: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-30-LoRA
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B (referenciado en la model card)
- Commit del modelo base citado: 05334cb9faaf763692dcf9d8737c642be2b2a6ae
