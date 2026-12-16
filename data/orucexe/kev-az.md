# orucexe/kev-az

## Resumen

Kev-AZ es un modelo de decisión en azerbaiyano desarrollado por el usuario orucexe (repositorio `orucexe/kev-az`), obtenido mediante ajuste fino del modelo base Kev-0.8B de jaredpalmer, que a su vez se apoya en el backbone Qwen3.5 de 0.8B parámetros. En lugar de generar texto libre, el modelo recibe un estado textual y una pregunta con opciones permitidas, y devuelve una distribución de probabilidad sobre cada respuesta posible. El repositorio publica el adaptador LoRA entrenado y la cabeza de decisión Kev que el runtime carga sobre el backbone de 0.8B.

El modelo resuelve tareas de clasificación y decisión estructurada en azerbaiyano: enrutamiento de mensajes a categorías (`choice`), verificación de afirmaciones con respuesta sí/no (`noul`) y puntuación ordinal sobre escalas definidas (`score`). Es relevante porque ofrece una alternativa compacta (0.8B) para decisiones deterministas en un idioma con pocos recursos como el azerbaiyano, con una licencia permisiva Apache 2.0 y un benchmark propio que lo compara frente a modelos de hasta 4.54B.

Se trata de una versión experimental de investigación, según advierte el propio autor, pensada para pruebas y exploración más que para producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5) con adaptador LoRA y cabeza de decisión Kev |
| Parametros totales | 0.8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Azerbaiyano (az) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX (adaptador LoRA y cabeza de decisión; el backbone Qwen3.5 se descarga aparte) |

## Arquitectura y entrenamiento

Kev-AZ no es un modelo generativo en sentido estricto: sobre el backbone Qwen3.5 de 0.8B parámetros se aplica un adaptador LoRA y una cabeza de decisión Kev que transforma la representación del estado y la pregunta en una distribución de probabilidad sobre las opciones permitidas. El runtime de Kev (repositorio `jaredpalmer/kev`) carga el adaptador y la cabeza sobre el backbone fijado, y expone un endpoint HTTP compatible con peticiones JSON que especifican el estado, la pregunta y los criterios.

El ajuste fino se realizó sobre 49.200 registros del split de entrenamiento del dataset `orucexe/azerbaijani-decision`, que supone el 40,3% de los 121.965 registros totales de ese split. Los registros de las dos ejecuciones de entrenamiento (27.037 en la inicial y 22.163 en la continuación) tenían identificadores distintos. No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Clasificación por elección (`choice`): devuelve probabilidades sobre opciones con nombre, útil para enrutamiento y categorización.
- Decisión binaria (`noul`): probabilidades para sí y no, orientada a verificación de afirmaciones.
- Puntuación ordinal (`score`): probabilidades sobre niveles ordenados, por ejemplo escalas de urgencia.
- Salida calibrada como distribución de probabilidad, no texto libre.
- Procesamiento de estado textual y pregunta en azerbaiyano.
- Integración mediante endpoint HTTP local con el runtime de Kev.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de atención al cliente: el modelo recibe el mensaje del usuario y devuelve una distribución sobre departamentos (envíos, facturación, acceso), como muestra el ejemplo de la model card, permitiendo asignar el ticket al equipo adecuado.
- Verificación de afirmaciones en azerbaiyano: con el tipo `noul`, se comprueba si un pasaje respalda una afirmación, útil en pipelines de control de calidad documental.
- Priorización de solicitudes: con el tipo `score`, se puntúa una petición en una escala de urgencia definida para ordenar colas de soporte.
- Moderación y filtrado de contenido: clasificación binaria o por categorías sobre textos de entrada antes de su publicación.
- Anotación asistida de datasets: generar etiquetas probabilísticas sobre registros en azerbaiyano para preetiquetado y revisión humana.
- Investigación en modelos de decisión compactos: el release sirve como referencia reproducible para comparar arquitecturas de decisión frente a modelos generativos de mayor tamaño.
- Clasificación de documentos administrativos: asignación de formularios o comunicaciones a categorías predefinidas mediante `choice`.

## Benchmarks y rendimiento

El autor publica resultados en su benchmark propio de decisiones en azerbaiyano (554 preguntas: 200 de elección, 200 de sí/no y 154 ordinales). Todos los modelos recibieron las mismas preguntas, textos y orden de opciones, con clave de respuestas separada.

| Modelo | Parametros | Choice (200) | Yes/No (200) | Ordinal (154) | Overall (554) |
|---|---:|---:|---:|---:|---:|
| Kev-AZ | 0.8B | 59,50% | 62,00% | 57,14% | 59,75% |
| THX-02 | 4,54B | 66,00% | 69,50% | 32,47% | 57,94% |
| Perplexity Decider Flash | 4,54B | 65,00% | 68,50% | 34,42% | 57,76% |
| Kev-4B | 4B | 61,50% | 65,00% | 30,52% | 54,15% |
| Strands Decider 2B | 2B | 56,00% | 64,50% | 31,82% | 52,35% |
| Mapika Decider 2B | 1,88B | 55,00% | 60,50% | 29,22% | 49,82% |
| THX-01 | 322M | 38,50% | 54,50% | 16,88% | 38,27% |
| Laya Multilingual | 322M | 38,00% | 52,00% | 13,64% | 36,28% |

Kev-AZ obtiene la mejor precisión global (59,75%) y destaca especialmente en decisiones ordinales (57,14%, 22,73 puntos por delante del siguiente), aunque THX-02 y Perplexity Decider Flash lo superan en elección y sí/no. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: al tratarse de un backbone de 0.8B más adaptador LoRA y cabeza de decisión, la inferencia cabe en memoria de CPU; en GPU se estima un uso inferior a 2 GB en precisión de 16 bits, aunque no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; también funciona en CPU, como indica el ejemplo oficial con `--device cpu`.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: runtime de Kev (`python -m kev.serve`), con soporte de endpoint HTTP compatible con peticiones JSON; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-AZ | 0.8B | No disponible | 59,75% | Apache 2.0 | Hugging Face y playground web |
| Kev-4B | 4B | No disponible | 54,15% | No disponible | Referenciado en el benchmark |
| Strands Decider 2B | 2B | No disponible | 52,35% | No disponible | Referenciado en el benchmark |
| THX-02 | 4,54B | No disponible | 57,94% | No disponible | Referenciado en el benchmark |

Kev-AZ es el modelo más pequeño del grupo con mejor resultado global, aunque THX-02 y Perplexity Decider Flash, con más de cinco veces sus parámetros, lideran en las tareas de elección y sí/no.

## Limitaciones y advertencias

- Versión experimental de investigación: el autor recomienda validar sobre datos propios antes de usar las decisiones en producción.
- Precisión global moderada (59,75%), insuficiente para decisiones críticas sin supervisión humana.
- Solo soporta azerbaiyano; no se documenta cobertura multilingüe.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido generativo (el modelo no genera texto libre) ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el backbone Qwen3.5 y el runtime de Kev tienen sus propias condiciones que deben revisarse.
- El modelo depende del runtime de Kev y de una versión fijada del backbone, lo que limita la portabilidad a otros frameworks de inferencia.
- No se documentan cuantizaciones oficiales ni métricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orucexe/kev-az
- Modelo base Kev-0.8B: https://huggingface.co/jaredpalmer/kev-0.8b
- Backbone Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Runtime de Kev: https://github.com/jaredpalmer/kev
- Dataset de entrenamiento: https://huggingface.co/datasets/orucexe/azerbaijani-decision
- Playground web: https://kev-az.orucs.net
- Manifiesto de evaluación: benchmark/manifest.json (en el repositorio del modelo)
- Desglose de puntuaciones: benchmark/scores.csv (en el repositorio del modelo)
