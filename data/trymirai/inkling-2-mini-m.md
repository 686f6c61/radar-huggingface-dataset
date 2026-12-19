# trymirai/Inkling-2-Mini-M

## Resumen

Inkling-2-Mini-M es una cuantización de tamano medio del modelo base thinkingmachines/Inkling-2-Mini, publicada por Mirai Labs (usuario trymirai) bajo licencia Apache 2.0. El modelo esta disenado para inferencia local, en particular en Apple silicon, y emplea una mezcla de cuantización NVFP4 e INT4 con atencion en INT8, ademas de incluir un especulador de bloque de tamano 8 para decodificacion especulativa.

El checkpoint cuenta con 14.801.160.152 parametros en los metadatos del Hub y un repositorio de 45,4 GB. La model card indica que el modelo se situa en la frontera de Pareto tamano-divergencia KL frente a otros checkpoints comparados, medido con la herramienta romakl sobre el dataset KL-mixture. La carga se realiza mediante la libreria uzu (Lalamo 0.20), no mediante transformers ni llama.cpp.

Es relevante porque propone una alternativa de cuantizacion agresiva pero de baja perdida para ejecutar un modelo de ~14,8 mil millones de parametros en hardware local, con soporte de vision encoder cuantizado en INT8 simetrico. No obstante, la informacion publicada sobre el modelo base (contexto, idiomas, benchmarks) no esta disponible en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: thinkingmachines/Inkling-2-Mini; incluye vision encoder) |
| Parametros totales | 14.801.160.152 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta NVFP4 + INT4; atencion INT8; vision encoder INT8 simetrico (grupos de 64, Hadamard-32 en ambos ejes); patch projection en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria uzu) |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna del modelo base, mas alla de que es un modelo de generacion de texto con componente de vision (la model card menciona un vision encoder y una patch projection). El checkpoint es una cuantizacion del modelo original, no un entrenamiento nuevo: emplea cuantizacion mixta NVFP4 e INT4 con atencion en INT8, y el vision encoder usa INT8 simetrico con grupos de 64 y Hadamard-32 en ambos ejes, mientras que la patch projection se mantiene en BF16.

Se incluye un especulador de bloque de tamano 8 (block-size-8 speculator), lo que habilita decodificacion especulativa para acelerar la generacion. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada; se remite a la model card del modelo original thinkingmachines/Inkling-2-Mini.

## Capacidades

- Generacion de texto autoregresiva (pipeline: text-generation).
- Capacidades de vision: el checkpoint incluye un vision encoder cuantizado en INT8, lo que indica soporte de entrada de imagenes.
- Decodificacion especulativa mediante un especulador de bloque de tamano 8 incluido en el checkpoint.
- Inferencia local optimizada para Apple silicon, segun el titulo de la publicacion de Mirai Quantization.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple silicon: el modelo esta disenado explicitamente para ejecutarse en hardware local de Apple, con cuantizacion NVFP4/INT4 que reduce el peso de los 14,8 mil millones de parametros y un especulador que acelera la generacion en equipos con memoria unificada.
- Asistentes de escritorio con entrada de imagen: al incluir un vision encoder cuantizado, puede integrarse en aplicaciones de escritorio que reciben capturas de pantalla o imagenes y generan descripciones o respuestas de texto sin depender de la nube.
- Prototipado de pipelines de generacion de texto con uzu/Lalamo: la libreria uzu (Lalamo 0.20) permite cargar el modelo con `LanguageModel.load` y `ShardingConfig.replicated()`, util para experimentar con configuraciones de sharding y cuantizacion en entornos de investigacion.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia en la frontera tamano-KL para comparar metodos de cuantizacion (NVFP4, INT4, INT8) usando romakl y KL-mixture sobre modelos de ~14,8 mil millones de parametros.
- Generacion de texto en entornos con memoria limitada: la reduccion de precision permite ejecutar un modelo de este tamano en GPUs de consumo o equipos con 16-24 GB de memoria unificada, aunque el requisito exacto no esta publicado.
- Despliegue experimental con decodificacion especulativa: el especulador de bloque de tamano 8 incluido permite medir ganancias de latencia en tareas de generacion larga, comparando con el modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica mencionada es la posicion en la frontera de Pareto tamano-divergencia KL frente a otros checkpoints, estimada con romakl sobre KL-mixture, pero sin valores numericos en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 45,4 GB en disco, pero con cuantizacion NVFP4/INT4 el peso efectivo en memoria es menor (no se indica la cifra exacta).
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo esta orientado a Apple silicon segun la publicacion de Mirai Quantization.
- Compatibilidad con GPU de consumo: no confirmada en la ficha; el diseno para inferencia local sugiere que cabe en equipos con memoria unificada de gama alta, pero no se especifica el minimo.
- Opciones de despliegue: libreria uzu / Lalamo 0.20 (unico runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; se incluye un especulador de bloque de tamano 8 para decodificacion especulativa, pero sin cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos de parametros, contexto, rendimiento o licencia. Como referencia, el unico modelo relacionado citado es el modelo base thinkingmachines/Inkling-2-Mini, del que este checkpoint es una cuantizacion.

## Limitaciones y advertencias

- Al ser una cuantizacion mixta NVFP4/INT4, es esperable cierta perdida de calidad frente al modelo base; la ficha no cuantifica esa perdida mas alla de la posicion en la frontera tamano-KL.
- La longitud de contexto, los idiomas soportados y las capacidades de tool calling o agentes no estan documentados en la informacion disponible, lo que impide garantizar su comportamiento en produccion.
- El runtime documentado es uzu/Lalamo 0.20; no hay soporte confirmado en ecosistemas habituales como transformers, vLLM o llama.cpp, lo que limita la portabilidad.
- El modelo base es de terceros (thinkingmachines); las limitaciones, sesgos y riesgos de alucinacion del modelo original deben consultarse en su model card, que no se incluye en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes incluidos (especulador, vision encoder).
- No hay datos publicados de benchmarks que permitan validar el rendimiento en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Inkling-2-Mini-M
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model card del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/README.md
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Repositorio romakl: https://github.com/trymirai/romakl
- Dataset KL-mixture: https://huggingface.co/datasets/trymirai/kl-mixture
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
