# XulongZhao/DuoEmbed

## Resumen

DuoEmbed es un modelo de extraccion de embeddings de hablante disenado especificamente para escenarios con solapamiento de voz (overlapping speech). Desarrollado por XulongZhao, procesa un segundo de audio mono a 16 kHz y devuelve dos embeddings de 192 dimensiones normalizados (unit embeddings) junto con dos conjuntos de cinco probabilidades de actividad para los ultimos 250 ms. No requiere enrollamiento (enrollment) para la extraccion y las ranuras (slots) son locales, no identificadores persistentes de hablante.

El modelo aborda un problema critico en diarizacion y verificacion de hablante: cuando dos voces se superponen, los sistemas clasicos de speaker embedding se degradan. DuoEmbed propone una salida dual que captura simultaneamente dos hablantes activos en la ventana analizada. El repositorio incluye dos checkpoints: una etapa base entrenada con mezclas sinteticas de 3D-Speaker y una etapa adaptada a AliMeeting con replay sintetico.

Su relevancia actual reside en que ofrece una alternativa ligera (repositorio de 0,2 GB) y de licencia MIT para investigacion en diarizacion y verificacion con solapamiento, un area donde la mayoria de los modelos disponibles asumen habla no solapada. Las exportaciones son solo de inferencia, no checkpoints reanudables ni modelos compatibles con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de extraccion de embeddings de hablante con salida dual) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 1 segundo de audio mono a 16 kHz; salidas cada 250 ms |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF declaradas) |
| Idiomas soportados | no disponible (independiente del idioma a nivel acustico; entrenado con 3D-Speaker y AliMeeting) |
| Licencia | MIT (pesos de inferencia Stage 1 y Stage 2) |
| Formato de pesos | safetensors (inference-only, no Transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de backbone, capas, atencion o mecanismos de fusion), por lo que este dato queda como no disponible. Lo que si se especifica es la interfaz funcional: entrada de audio mono PCM16 WAV a 16 kHz con al menos un segundo de duracion, y salida consistente en dos embeddings de 192 dimensiones con norma unitaria mas dos conjuntos de cinco probabilidades de actividad referidas al ultimo bloque de 250 ms. Las ranuras de salida son locales a la ventana, no identidades persistentes entre ventanas.

El entrenamiento se estructura en dos etapas. La etapa 1 (`duoembed-stage1-3dspeaker.safetensors`) se entrena con mezclas sinteticas generadas a partir de 3D-Speaker y esta pensada como modelo base de verificacion. La etapa 2 (`duoembed-stage2-alimeeting.safetensors`) parte de la etapa 1 y aplica adaptacion a AliMeeting con replay sintetico, orientada a embeddings de reunion. No se especifican el numero de tokens, la composicion exacta del dataset, ni el uso de RLHF o DPO (no disponible). Tampoco se incluyen datasets, etiquetas ni estados de optimizador en el repositorio.

## Capacidades

- Extraccion de dos embeddings de hablante de 192 dimensiones a partir de un segundo de audio mono a 16 kHz, sin enrollment.
- Estimacion de actividad de hablante mediante dos conjuntos de cinco probabilidades para los ultimos 250 ms de la ventana.
- Manejo explicito de habla solapada (overlapping speech), con salida dual disenada para dos hablantes simultaneos.
- Verificacion de hablante en conjuntos cerrados (closed-set pair verification), segun las metricas reportadas.
- Adaptacion a dominio de reuniones (AliMeeting) mediante la etapa 2.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generation; es un extractor de representaciones, no un modelo generativo.
- Capacidades multilingues: no disponibles como dato declarado; el comportamiento depende del dominio acustico de los datos de entrenamiento.

## Casos de uso

- Verificacion de hablante en llamadas con solapamiento: el modelo devuelve dos embeddings por ventana de 250 ms, lo que permite comparar ambos candidatos contra referencias conocidas en escenarios donde dos interlocutores hablan a la vez, algo que los extractores de un solo embedding no pueden resolver.
- Preprocesado para diarizacion offline: integrado en un pipeline por ventanas de 1 segundo con paso de 250 ms, los embeddings duales y las probabilidades de actividad sirven como features para un clusterizador posterior en grabaciones de reunion.
- Analisis de reuniones grabadas (AliMeeting y dominios similares): la etapa 2 esta adaptada a este dominio y puede emplearse para extraer representaciones de participantes en actas automaticas o analisis post-reunion.
- Investigacion en separacion y atribucion de habla: como extractor ligero (0,2 GB) permite generar embeddings de referencia en experimentos de atribucion de segmentos solapados sin necesidad de enrollment previo.
- Control de calidad en datasets de audio: las cinco probabilidades de actividad por ranura permiten detectar ventanas con solapamiento o actividad ambigua antes de etiquetar o entrenar otros modelos.
- Filtrado de segmentos en pipelines de ASR: usar las probabilidades de actividad para marcar tramos con dos hablantes activos y derivarlos a un modulo de separacion o a revision manual.
- Prototipado rapido en local: al ser un export de inferencia en safetensors con licencia MIT y tamano reducido, se puede desplegar en una estacion de trabajo para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son de precision de pares en conjunto cerrado con solapamiento continuo, antes y despues de la adaptacion:

| Conjunto | Antes de adaptacion | Despues de adaptacion |
|---|---|---|
| AliMeeting Near | 68,42 % | 72,49 % |
| AISHELL-4 | 59,70 % | 59,41 % |

Advertencias del autor sobre estas cifras: los conteos se proporcionan y las referencias de la misma reunion pueden provenir de habla posterior; no son resultados de diarizacion online. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, por lo que el peso en memoria de los pesos es reducido y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamano del artefacto, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente en la practica, aunque el autor no publica requisitos.
- Cabe en GPU consumer: si, por el tamano del repositorio (0,2 GB); no se especifican modelos concretos.
- Opciones de despliegue: el autor proporciona un CLI propio (`python -m duoembed infer`) y un script de descarga (`tools/hub.py`) desde el repositorio de GitHub; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI, y los pesos no son modelos Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la propuesta de DuoEmbed (dos embeddings de 192 dimensiones por ventana con probabilidades de actividad) no tiene equivalentes documentados aqui frente a extractores de un solo embedding; no se aportan numeros comparativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuoEmbed (Stage 2) | no disponible | ventana de 1 s, salida cada 250 ms | 72,49 % AliMeeting Near (pares, closed-set) | MIT | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las ranuras de salida son locales a cada ventana y no identificadores persistentes de hablante; no deben interpretarse como identidades estables entre ventanas.
- Los resultados reportados corresponden a verificacion de pares en conjunto cerrado con solapamiento continuo y conteos dados; no equivalen a diarizacion online.
- Las referencias de la misma reunion pueden proceder de habla posterior, lo que introduce una ventaja no disponible en escenarios en tiempo real.
- El dominio, el habla corta y las interferencias pueden degradar la fiabilidad; la adaptacion a AliMeeting mejora Near (68,42 % a 72,49 %) pero no a AISHELL-4 (59,70 % a 59,41 %).
- Solo se deben procesar voces autorizadas.
- El autor advierte explicitamente de no usar estos embeddings para decisiones de identidad con consecuencias.
- Los pesos son exports de solo inferencia: no son checkpoints reanudables ni modelos Transformers, lo que limita su integracion con ecosistemas estandar.
- La licencia MIT cubre los pesos de inferencia de Stage 1 y Stage 2; los datos de entrenamiento, los pesos del modelo profesor y el manuscrito no forman parte de esa concesion.
- No se incluyen datasets, etiquetas ni estados de optimizador en el repositorio.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de atribuciones erroneas en condiciones de solapamiento o dominios no vistos.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/XulongZhao/DuoEmbed
- Codigo y entrenamiento (GitHub): https://github.com/Ap01lo/DuoEmbed
- Demo interactiva: https://ap01lo.github.io/DuoEmbed/
- Licencia MIT: https://huggingface.co/XulongZhao/DuoEmbed/blob/main/LICENSE
