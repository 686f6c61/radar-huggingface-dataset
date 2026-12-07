# nexaaii/gemma-4-tfd-swe-agent

## Resumen

`nexaaii/gemma-4-tfd-swe-agent` es un adaptador LoRA (PEFT) publicado por el usuario nexaaii sobre el modelo base `google/gemma-4-31b-it`. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con las librerías TRL y Unsloth, y está orientado a tareas de agente de ingeniería de software (SWE, software engineering), según indica el propio nombre del repositorio. No se trata de un modelo completo, sino de un conjunto de pesos delta que debe cargarse junto al modelo base para su uso.

El modelo base es Gemma 4 31B en su variante instruct (`gemma-4-31b-it`), un transformer denso de 31.000 millones de parámetros desarrollado por Google. El adaptador se ha entrenado sobre una versión cuantizada del base (referenciada en los tags como `gemma-4-31b-it-qat-w4a16-ct`, es decir, cuantización de 4 bits con activaciones de 16 bits y quantisation-aware training), lo que condiciona el formato y las condiciones de carga del adaptador.

La relevancia de esta ficha es limitada por la escasez de documentación: la model card es una plantilla sin rellenar y el autor no ha publicado datos de entrenamiento, hiperparámetros, benchmarks ni licencia. El repositorio tiene 50 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 9,8 GB, lo que sugiere que contiene los pesos del adaptador (y posiblemente artefactos adicionales) pero no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 31B); adaptador LoRA sobre el base |
| Parametros totales | 31.000 millones (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Gemma 4 31B) |
| Tipos de cuantizacion | El base referenciado usa QAT w4a16 (4 bits pesos, 16 bits activaciones); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en transformers |

## Arquitectura y entrenamiento

El adaptador se construye sobre Gemma 4 31B instruct, un transformer denso de 31.000 millones de parámetros. El adaptador en sí es un LoRA (low-rank adaptation) entrenado con PEFT 0.20.0, TRL y Unsloth, según los metadatos del repositorio. La presencia de Unsloth sugiere un entrenamiento optimizado en memoria, probablemente con cuantización del base durante el fine-tuning.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, la existencia de RLHF/DPO posterior, ni los hiperparámetros (rango del LoRA, alpha, learning rate, épocas). La model card no rellena ninguna de las secciones de detalles de entrenamiento. El tag `base_model:adapter:/kaggle/input/models/thomasplocher/gemma-4-31b-w4a16-ct-mirror/...` indica que el adaptador se entrenó contra una copia espejo del base cuantizado alojada en Kaggle, lo que puede afectar a la compatibilidad exacta al cargarlo sobre otras versiones del base.

## Capacidades

- Generación de texto conversacional, heredada del base instruct.
- Razonamiento y resolución de tareas de ingeniería de software (el nombre del repo indica SWE agent), presumiblemente con formato de tool calling o edición de código, aunque no se documenta el esquema exacto.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; depende de las capacidades del base y del formato de entrenamiento del adaptador.
- Razonamiento multi-paso y uso como agente: el nombre del repositorio lo sugiere, pero no hay ejemplos ni documentación que lo verifiquen.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Agente de resolución de issues en repositorios: el adaptador está orientado a tareas SWE y podría emplearse para leer un issue, localizar los ficheros relevantes y proponer un parche, siempre que se valide contra el base y se documente el prompt de entrenamiento.
- Asistente de revisión de código en CI: integrado en un pipeline que reciba el diff y devuelva comentarios o correcciones, aprovechando el fine-tuning sobre tareas de ingeniería.
- Generación de tests unitarios a partir de una función o de un issue, como paso previo a la ejecución en el pipeline.
- Explicación y refactorización de fragmentos de código en un IDE o chat interno, apoyándose en la ventana de contexto del base.
- Automatización de tareas de mantenimiento (actualización de dependencias, migraciones de API) mediante un agente que planifica y ejecuta pasos con herramientas.
- Evaluación comparativa de adaptadores SWE en investigación: útil como punto de partida para reproducir o comparar fine-tunings LoRA sobre Gemma 4 31B.
- Prototipado de asistentes de documentación técnica que combinen recuperación de contexto y generación de parches.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es ligero en comparación con el base, pero requiere cargar Gemma 4 31B para inferencia.
- VRAM estimada para el base en bf16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits (w4a16) baja a unos 16-20 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPUs para bf16; una RTX 4090 (24 GB) puede ser suficiente con cuantización de 4 bits y contexto moderado, pero el margen es ajustado.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) solo con cuantización agresiva y contextos cortos.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI si se fusiona el adaptador con el base y se sirve el modelo resultante; llama.cpp/Ollama solo si se convierte a GGUF, lo que requiere fusionar previamente el LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nexaaii/gemma-4-tfd-swe-agent | 31B (base) + LoRA | no disponible | Adaptador LoRA SWE | no disponible | Hugging Face (50 descargas) |
| google/gemma-4-31b-it | 31B | no disponible en esta ficha | Modelo base instruct | licencia Gemma (no verificada aquí) | Hugging Face |
| Adaptadores SWE sobre bases abiertos (p. ej. variantes Qwen-Coder) | variable | variable | LoRA/full fine-tune | variable | Hugging Face |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card está sin rellenar: no hay información sobre datos, sesgos, riesgos ni uso previsto.
- No se declara licencia; el uso comercial queda sin aclarar y debe verificarse contra la licencia del modelo base Gemma.
- El adaptador se entrenó contra una copia espejo cuantizada del base en Kaggle; cargarlo sobre otras versiones o cuantizaciones puede degradar el comportamiento.
- Riesgo de alucinación y de parches de código incorrectos: no hay evaluación publicada que lo mitigue.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- El repositorio tiene muy poca tracción (50 descargas, 0 likes) y no hay demos ni issues que permitan validar su calidad.
- Para producción se recomienda fusionar el adaptador, evaluar en un conjunto propio de tareas SWE y servir con vLLM o TGI.

## Enlaces

- [Hugging Face: nexaaii/gemma-4-tfd-swe-agent](https://huggingface.co/nexaaii/gemma-4-tfd-swe-agent)
- [Modelo base: google/gemma-4-31b-it](https://huggingface.co/google/gemma-4-31b-it)
- [Paper de PEFT (Lacoste et al., 2019, citado en la model card)](https://arxiv.org/abs/1910.09700)
