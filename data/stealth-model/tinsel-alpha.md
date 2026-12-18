# stealth-model/tinsel-alpha

## Resumen

Tinsel Alpha es el nombre en clave de un modelo de lenguaje de tipo stealth (anonimizado) que, segun la propia model card, corresponde a Muse Ember 1.1 de Meta, revelado el 8 de diciembre de 2026. Se trata de un modelo multimodal de razonamiento con una ventana de contexto de 1.048.576 tokens (1M), pensado para tareas de planificacion a largo plazo, razonamiento visual y uso de herramientas.

El modelo destaca por su modo de razonamiento siempre activo (sin niveles intermedios en la version stealth; en Muse Ember 1.1 hay seis niveles y arranca en el maximo) y por aceptar entradas de texto, imagenes, video, archivos y audio, con salida exclusivamente de texto. Su relevancia actual radica en que compite en benchmarks propietarios de StealthMark con modelos como GPT-6.2 Sol o GPT-5.6 Sol, y en que se distribuye unicamente como API, sin pesos publicados.

La informacion disponible proviene de la model card del repositorio de Hugging Face y de los enlaces al sitio de Stealth Models; no hay pesos, configuracion de arquitectura ni datos de entrenamiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (solo API, sin pesos publicados) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (según la model card; el acceso es solo vía API) |
| Formato de pesos | no disponible (no se distribuyen pesos; solo API) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, uso de MoE, atencion lineal u otras innovaciones). La model card unicamente indica que el razonamiento esta siempre activo, que el pensamiento aparece cifrado en la API y que las piezas selladas tienen tamanos coherentes con los de Muse Ember de Meta (por ejemplo, 1.426, 2.791 o 5.522 caracteres), lo que se usa como indicio de autoria.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica referencia tecnica concreta es la latencia observada en pruebas de terceros: entre 11 y 17 segundos de pensamiento oculto antes de la primera palabra, seguido de unos 131 tokens por segundo.

## Capacidades

- Generacion de texto con razonamiento siempre activo (modo "maximum" en la version stealth).
- Entrada multimodal: texto, imagenes, video, archivos y audio; salida solo de texto.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos y conversaciones muy largas.
- Soporte de tool calling / function calling.
- Capacidades de planificacion a largo plazo y razonamiento multi-paso (evaluadas en benchmarks como Stitchlight y Foresight).
- Razonamiento fisico y visual (Ground Truth, Newton's Mirror, Mona Lisa).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de proyectos a largo plazo: con 1M tokens de contexto, el modelo puede mantener el estado de un plan extenso con muchos hitos y dependencias, y reevaluarlo en cada paso; los benchmarks de planificacion (Stitchlight, 65.0) indican buen desempeno en este tipo de tareas.
- Analisis de documentos extensos: contratos, informes o bases de codigo completas que caben en la ventana de 1M tokens, con entrada de archivos y salida de texto estructurado.
- Razonamiento visual sobre imagenes y video: interpretacion de escenas complejas, seguimiento de objetos y verificacion de detalles fisicos (benchmarks Beach 77.1, Raccoon 70.4).
- Agentes con tool calling: integracion en pipelines donde el modelo decide que herramienta invocar y encadena varios pasos, gracias al soporte explicito de tool calls.
- Asistencia en tareas de diseno y creacion de personajes: generacion de descripciones originales a partir de un brief (benchmark Selfie, 52.7).
- Analisis de audio y transcripcion con razonamiento posterior: al aceptar audio como entrada, puede resumir o razonar sobre grabaciones combinadas con texto.
- Atencion al cliente multi-turno: conversaciones largas con historial extenso dentro de la ventana de 1M tokens, aunque la latencia inicial de 11-17 s de pensamiento oculto debe tenerse en cuenta.

## Benchmarks y rendimiento

Resultados publicados en la model card (benchmarks propietarios de StealthMark):

| Benchmark | Habilidad evaluada | Puntuacion |
|---|---|---|
| Beach | composicion de escenas con luz sobre el agua | 77.1 |
| Raccoon | personajes que se tocan e interactuan | 70.4 |
| Ground Truth | razonamiento fisico con dependencias encadenadas | 66.6 |
| Stitchlight | planificacion a largo plazo en un mundo que se descubre paso a paso | 65.0 |
| Selfie | convertir un brief en un personaje original | 52.7 |
| Mona Lisa | recuerdo visual preciso | 52.1 |
| Foresight | planificacion anticipando fantasmas con reglas fijas | 48.0 |
| Last Hour | comprender una imagen grande solo a partir de su codigo | 44.0 |
| Latch | mejor plan para dos robots, nivel a nivel | 39.9 |
| Newton's Mirror | trazar luz a traves de una sala de espejos | 37.1 |

Puntuacion global StealthMark 1.10.1: 53.7 (General Intelligence 51.3, Visual Intelligence 59.8). Segun la model card, supera a GPT-5.6 Sol (52.7) y Claude Haiku 5.5 (45.3), y empata con GPT-6.2 Sol en Stitchlight (65.0). Frente a Crouton Alpha, mejora en siete de los nueve benchmarks compartidos y queda por detras en Selfie y Latch.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia local: el modelo se sirve exclusivamente como API de Meta, sin pesos publicados ni posibilidad de generar archivos GGUF.
- VRAM estimada: no disponible (no hay pesos que cargar).
- GPU recomendadas: no disponibles; el computo lo gestiona el proveedor de la API.
- Despliegue: unicamente mediante la API de Meta (solicitando Muse Ember 1.1). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput observados en pruebas de terceros: 11-17 s de pensamiento oculto antes de la primera palabra y aproximadamente 131 tokens por segundo.
- Precio de la API: 0,07 USD por millon de tokens de entrada y 0,35 USD por millon de tokens de salida (gratuito hasta el 15 de diciembre de 2026).

## Comparativa con modelos similares

| Modelo | Contexto | StealthMark | Licencia / acceso | Notas |
|---|---|---|---|---|
| Tinsel Alpha (Muse Ember 1.1) | 1.048.576 tokens | 53.7 | CC BY 4.0 en la model card; acceso solo API | Razonamiento siempre activo; multimodal |
| GPT-5.6 Sol | no disponible | 52.7 | propietario, API | Segun la model card, por detras de Tinsel Alpha |
| GPT-6.2 Sol | no disponible | no disponible (empate en Stitchlight, 65.0) | propietario, API | Comparado solo en Stitchlight |
| Claude Haiku 5.5 | no disponible | 45.3 | propietario, API | Por detras de Tinsel Alpha en StealthMark |
| Crouton Alpha | mismo contexto segun la model card | no disponible | propietario, API | Version temprana de Muse Ember; Tinsel Alpha gana en 7 de 9 benchmarks compartidos |

Los datos de comparacion provienen exclusivamente de la model card y de los enlaces de Stealth Models; no hay cifras independientes verificables.

## Limitaciones y advertencias

- El modelo se distribuye solo como API: no hay pesos, por lo que no es posible inspeccionar la arquitectura, auditar el entrenamiento ni ejecutarlo en infraestructura propia.
- El razonamiento esta cifrado y siempre activo en la version stealth, lo que anade 11-17 s de latencia antes de la primera palabra y dificulta el control del coste por consulta.
- La autoria (Meta / Muse Ember 1.1) se basa en indicios de la model card (tamanos de bloques de pensamiento, contexto y tipos de entrada coincidentes con Crouton Alpha, rechazo de peticiones desde Europa), no en una confirmacion tecnica independiente.
- Los benchmarks son propietarios de StealthMark y no equivalen a evaluaciones estandar como MMLU o HumanEval; no hay datos de rendimiento en tareas generales de codigo o matematicas.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion.
- Restricciones geograficas: la model card indica que el modelo rechazaba peticiones desde Europa durante la fase stealth; conviene verificar la disponibilidad regional antes de integrarlo en produccion.
- La licencia CC BY 4.0 figura en la model card, pero al tratarse de un servicio API propietario de Meta, las condiciones reales de uso vendran determinadas por los terminos del proveedor.
- Los precios indicados (0,07/0,35 USD por millon de tokens) son los de la fase stealth y pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/stealth-model/tinsel-alpha
- Sitio del modelo: https://tinsel-alpha.com/
- Acceso y servicios: https://tinsel-alpha.com/#access
- Benchmarks y replays: https://stealthmodels.com/benchmarks/models/tinsel-alpha
- Comparativa con Crouton Alpha: https://stealthmodels.com/compare/crouton-alpha-vs-tinsel-alpha
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Stealth Models: https://stealthmodels.com/
