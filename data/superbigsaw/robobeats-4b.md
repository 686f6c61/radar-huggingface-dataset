# superbigsaw/RoboBeats-4B

## Resumen

RoboBeats-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el autor superbigsaw en el contexto del trabajo "Learning to Live: A Step Toward Lifelong Embodied Intelligence" (arXiv:2611.00180). No es un modelo de lenguaje generalista, sino una compuerta VLM (vision-language model) estrictamente causal disenada para robótica: observa un flujo de vídeo a 1 fps y asigna a cada fotograma una probabilidad de que acabe de ocurrir un evento nuevo. Solo los fotogramas alrededor de los eventos detectados se escriben en memoria, lo que reduce drásticamente el coste de almacenamiento en sistemas de memoria a largo plazo para agentes encarnados.

El modelo resuelve el problema de la seleccion de informacion relevante en streams de video continuos, un cuello de botella habitual en robotica de larga duracion. Con 4B parametros en el modelo base y un adaptador LoRA de aproximadamente 0,1 GB, se posiciona como una alternativa ligera frente a VLMs de mayor tamano para tareas de deteccion de eventos en tiempo real.

Es relevante ahora porque forma parte de una familia (RoboBeats-0.8B, RoboBeats-2B y RoboBeats-4B) que cubre distintos compromisos de coste y precision, y porque su enfoque causal permite procesar streams en chunks de 100 fotogramas con 10 de solapamiento sin filtrar informacion futura. La licencia cc-by-nc-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM causal sobre transformer (Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | 4B (modelo base) + adaptador LoRA (~0,1 GB en repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (adaptador PEFT), requiere modelo base |
| Entrada | video a 1 fps (video-text-to-text) |
| Salida | probabilidad de evento por fotograma |
| Umbrales de evento | apertura p > 0.5, cierre p < 0.3 |

## Arquitectura y entrenamiento

RoboBeats-4B es un adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B, un VLM de 4B parametros. La innovacion principal no esta en el backbone sino en el diseno de la tarea: el modelo actua como una compuerta estrictamente causal que puntua cada fotograma de un stream de video a 1 fps con la probabilidad de que haya ocurrido un evento nuevo. La causalidad estricta implica que la puntuacion en el segundo t usa solo fotogramas hasta t, lo que permite procesar streams en tiempo real sin fuga de informacion futura.

El procesamiento se realiza en chunks de 100 fotogramas con 10 fotogramas de solapamiento para manejar streams largos. La seleccion de eventos usa una histeresis de dos umbrales: un evento se abre cuando la probabilidad supera 0,5 y se cierra cuando cae por debajo de 0,3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; el paper asociado (arXiv:2611.00180) es la referencia para esos detalles.

## Capacidades

- Deteccion de eventos en streams de video: puntua cada fotograma a 1 fps con la probabilidad de que haya ocurrido un evento nuevo.
- Procesamiento estrictamente causal: la puntuacion en t solo usa fotogramas hasta t, apto para streaming en tiempo real.
- Seleccion de memoria: filtra que fotogramas se escriben en memoria mediante umbrales de apertura y cierre de evento.
- Procesamiento de streams largos: chunks de 100 fotogramas con 10 de solapamiento.
- Integracion con pipeline de robotica: se usa a traves del repositorio LIFE (github.com/AgibotTech/LIFE) con CLI y API Python.
- Comprension video-texto: pipeline video-text-to-text heredado del modelo base Qwen3.5-4B.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingue, thinking mode, audio ni vision generalista mas alla de la tarea de gate.

## Casos de uso

- Memoria a largo plazo en robots de servicio: el modelo decide que segmentos de video merecen almacenarse, reduciendo el coste de memoria en despliegues de larga duracion. Es adecuado por su naturaleza de compuerta causal y su bajo coste (4B).
- Deteccion de eventos en vigilancia: procesar un feed de camara a 1 fps y emitir alertas cuando ocurre un cambio relevante, usando los umbrales de histeresis para evitar falsos positivos.
- Resumen de video para agentes encarnados: alimentar solo los fotogramas de evento a un VLM mayor o a un modulo de planificacion, reduciendo el contexto necesario.
- Indexacion de grabaciones roboticas: generar marcas temporales de eventos para busqueda posterior en datasets de robotica.
- Monitorizacion de procesos industriales: detectar transiciones de estado en lineas de produccion a partir de video a baja frecuencia.
- Preprocesado en pipelines de aprendizaje por imitacion: seleccionar segmentos relevantes de demostraciones antes de entrenar politicas.
- Filtrado en tiempo real en edge: al ser un adaptador sobre un modelo de 4B, puede desplegarse en hardware con recursos moderados, aunque no se publican requisitos exactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo base de 4B en precision completa requiere del orden de 8 GB solo para pesos, mas overhead de activaciones y del procesador de vision.
- GPU recomendadas: no disponible. Por tamano, cabria esperar GPUs de 16-24 GB o superiores, pero no se confirma.
- Cabe en consumer GPU: no confirmado; un modelo de 4B suele caber en GPUs consumer de 16 GB o mas con cuantizacion, pero no se documenta.
- Opciones de despliegue: repositorio LIFE (github.com/AgibotTech/LIFE) con CLI `python -m robobeats` y API Python (`robobeats.gate.Gate`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El procesamiento es a 1 fps por diseno, en chunks de 100 fotogramas con 10 de solapamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboBeats-4B | 4B (base) + LoRA | no disponible | Gate de eventos en video | cc-by-nc-4.0 | Hugging Face |
| RoboBeats-2B | 2B (base) + LoRA | no disponible | Gate de eventos en video | no disponible | Hugging Face |
| RoboBeats-0.8B | 0.8B (base) + LoRA | no disponible | Gate de eventos en video | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible | VLM generalista | no disponible | Hugging Face |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada. Las alternativas mas directas son los otros miembros de la familia RoboBeats, que ofrecen distintos compromisos de tamano y coste para la misma tarea de deteccion de eventos.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion expresa.
- El modelo es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar Qwen/Qwen3.5-4B.
- Disenado exclusivamente para deteccion de eventos en video a 1 fps; no es un VLM generalista ni un modelo de chat.
- La resolucion temporal esta limitada a 1 fps, lo que puede perder eventos de duracion inferior a un segundo.
- Los umbrales de apertura (0,5) y cierre (0,3) son fijos en la API de ejemplo; su calibracion en dominios distintos al de entrenamiento no esta documentada.
- No se dispone de informacion sobre sesgos, tasa de alucinacion ni idiomas soportados.
- El procesamiento en chunks con solapamiento puede introducir artefactos en los bordes de chunk si los eventos caen en la zona de solape.
- La libreria de inferencia (LIFE) es necesaria; no hay soporte documentado para runtimes estandar como vLLM o llama.cpp.
- Solo 89 descargas y 4 likes en el momento de la consulta: ecosistema y validacion externa limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbigsaw/RoboBeats-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo hermano RoboBeats-0.8B: https://huggingface.co/superbigsaw/RoboBeats-0.8B
- Modelo hermano RoboBeats-2B: https://huggingface.co/superbigsaw/RoboBeats-2B
- Paper: https://arxiv.org/abs/2611.00180
- Repositorio de codigo: https://github.com/AgibotTech/LIFE
