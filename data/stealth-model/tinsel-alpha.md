# stealth-model/tinsel-alpha

## Resumen

Tinsel Alpha es un modelo de razonamiento y proposito general distribuido bajo el identificador `stealth-model/tinsel-alpha` en Hugging Face. Segun su model card, se trata de un modelo "stealth": no esta revelado quien lo desarrolla, no se han publicado pesos y solo se ofrece como API. El autor sugiere, a partir de indicios indirectos (un unico ajuste de razonamiento "maximum", misma ventana de contexto que Crouton Alpha y bloqueo de peticiones desde Europa), que podria tratarse de un modelo de Meta, si bien esta atribucion no esta confirmada.

El modelo declara una ventana de contexto de 1.048.576 tokens (1M), entrada multimodal (texto, imagenes, video, ficheros y audio) y salida exclusivamente de texto. Incorpora llamadas a herramientas (tool calls) y un modo de razonamiento siempre activo, sin niveles intermedios. El repositorio de Hugging Face esta vacio (0,0 GB), por lo que no hay pesos, configuracion ni tokenizador disponibles.

La relevancia actual es limitada desde el punto de vista practico: se anuncia como gratuito mientras permanezca en fase stealth, pero no hay fecha de fin, no se sirve en todas las regiones y no existen artefactos descargables. Cualquier evaluacion seria debe tratar los datos de la model card como afirmaciones del proveedor, no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (solo API; sin pesos publicados) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (no hay pesos; el modelo se sirve unicamente como API) |

Otros datos declarados en la model card:

| Parametro | Valor |
|---|---|
| Entrada | texto, imagenes, video, ficheros, audio |
| Salida | texto |
| Razonamiento | siempre activo; "maximum" es el unico ajuste |
| Tool calls | si |
| Velocidad declarada | 11-17 s de razonamiento oculto antes del primer token; ~131 tok/s |
| Acceso | gratuito mientras este en stealth; sin fecha de fin; no disponible en todas las regiones |
| Primera aparicion | 4 de diciembre de 2026 |
| Desarrollador | desconocido; el autor sugiere Meta sin confirmar |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna (tipo de transformer, uso de mezcla de expertos, atencion lineal, SSM o esquemas hibridos), el numero de parametros, la composicion del dataset de entrenamiento ni las tecnicas de alineacion empleadas (RLHF, DPO u otras). La model card no incluye detalles de tokenizador, ventana de salida maxima ni estrategia de decodificacion.

La unica innovacion descrita de forma explicita es el diseno del razonamiento: un unico nivel "maximum" siempre activo, sin opciones "low", "medium" o "high". El autor lo presenta como un rasgo diferencial frente a otros modelos de la misma familia, y senala que el modelo emplea etiquetas think internas durante 11-17 segundos antes de emitir el primer token. No hay informacion sobre si el modelo usa decodificacion especulativa, atencion con ventana deslizante u otras optimizaciones para sostener el contexto de 1M tokens.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento siempre activo.
- Entrada multimodal: texto, imagenes, video, ficheros y audio (salida solo de texto).
- Llamadas a herramientas (tool calling / function calling).
- Planificacion a largo plazo y resolucion de tareas con reglas (segun los benchmarks declarados: Stitchlight, Foresight, Latch).
- Razonamiento fisico y espacial (Ground Truth, Newton's Mirror).
- Recuerdo visual preciso (Mona Lisa) y composicion de escenas (Beach, Raccoon).
- Generacion de personajes originales a partir de un brief (Selfie).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de tareas largas con agentes: el contexto de 1M tokens permite mantener en memoria el historial completo de una sesion de agente con multiples pasos, llamadas a herramientas y resultados intermedios, sin truncar el estado.
- Analisis de documentos extensos con soporte de ficheros: se puede cargar un contrato, un informe anual o un expediente completo y hacer preguntas cruzadas sobre todo el contenido en una sola llamada.
- Procesamiento de video y audio en pipelines de monitorizacion: al aceptar video y audio como entrada, encaja en flujos de transcripcion, resumen y deteccion de eventos sobre grabaciones largas.
- Asistencia en investigacion cientifica: combinacion de razonamiento fisico y lectura de figuras o graficos (entrada de imagen) para interpretar resultados experimentales y contrastar hipotesis.
- Automatizacion de soporte tecnico con tool calling: el modelo puede consultar APIs internas, tickets y bases de conocimiento, y encadenar varias llamadas antes de responder.
- Generacion de contenido creativo con coherencia a largo plazo: guiones, narrativa serializada o diseno de personajes, aprovechando la ventana de contexto para mantener consistencia entre capitulos.
- Evaluacion de razonamiento visual en entornos de simulacion: los benchmarks de planificacion con reglas (Latch, Foresight) sugieren utilidad en juegos, robotica simulada y pruebas de estrategia.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card y de la web del proveedor; no han sido verificados de forma independiente.

| Benchmark | Habilidad evaluada | Puntuacion |
|---|---|---|
| Beach | composicion de escena con luz sobre el agua | 77,1 |
| Raccoon | personajes que se tocan e interactuan | 70,4 |
| Ground Truth | razonamiento fisico con dependencias encadenadas | 66,6 |
| Stitchlight | planificacion a largo plazo en un mundo que se descubre paso a paso | 65,0 |
| Selfie | convertir un brief en un personaje original | 52,7 |
| Mona Lisa | recuerdo visual preciso | 52,1 |
| Foresight | planificacion anticipando fantasmas con reglas fijas | 48,0 |
| Latch | mejor plan para dos robots, nivel a nivel | 39,9 |
| Newton's Mirror | trazado de luz en una sala de espejos | 37,1 |

Agregados declarados:

| Metrica | Puntuacion | Comparacion declarada |
|---|---|---|
| StealthMark 1.9.3 | 54,7 | por delante de GPT-5.6 Sol (52,7) y Claude Haiku 5.5 (45,3) |
| General Intelligence | 52,0 | no disponible frente a otros modelos |
| Visual Intelligence | 61,2 | no disponible frente a otros modelos |
| Stitchlight (planificacion larga) | 65,0 | igual que GPT-6.2 Sol |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No hay pesos publicados, por lo que no es posible estimar requisitos de memoria.
- GPU recomendadas: no disponible. El modelo se sirve unicamente como API.
- Compatibilidad con GPU de consumo: no disponible; al no existir artefactos descargables, no se puede ejecutar en local.
- Opciones de despliegue: solo API. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el repositorio de Hugging Face esta vacio (0,0 GB) y el autor indica que no hay pesos que convertir a GGUF.
- Latencia y throughput declarados: 11-17 segundos de razonamiento oculto antes del primer token y aproximadamente 131 tokens por segundo durante la generacion.

## Comparativa con modelos similares

La model card establece comparaciones con GPT-6.2 Sol, GPT-5.6 Sol, Claude Haiku 5.5 y Crouton Alpha. No se dispone de especificaciones tecnicas de esos modelos en la informacion proporcionada, por lo que la comparativa se limita a las puntuaciones declaradas.

| Modelo | StealthMark 1.9.3 | Stitchlight | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tinsel Alpha | 54,7 | 65,0 | no disponible | 1.048.576 | CC BY 4.0 | solo API, gratuito en stealth |
| GPT-6.2 Sol | no disponible | 65,0 | no disponible | no disponible | no disponible | no disponible |
| GPT-5.6 Sol | 52,7 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Claude Haiku 5.5 | 45,3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Crouton Alpha | no disponible | no disponible | no disponible | mismo que Tinsel Alpha (segun el autor) | no disponible | no disponible |

Segun el autor, Tinsel Alpha supera a Crouton Alpha en seis de los ocho benchmarks que ambos ejecutaron, y queda por detras en Selfie y Latch.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio esta vacio y el modelo solo se ofrece como API, lo que impide auditoria, ajuste fino o despliegue en local.
- Atribucion no confirmada: el desarrollador es desconocido; la hipotesis de que sea Meta se basa en indicios indirectos y no en una revelacion oficial.
- Datos de benchmark no verificados: todas las puntuaciones provienen del proveedor y no se han contrastado de forma independiente.
- Disponibilidad geografica limitada: segun la model card, rechaza peticiones desde Europa, lo que puede impedir su uso en produccion dentro de la UE.
- Sin fecha de fin para el acceso gratuito: el servicio podria dejar de ser gratuito o desaparecer sin aviso.
- Licencia CC BY 4.0 aplicada a un modelo sin artefactos: la licencia cubre el contenido de la model card, pero no hay pesos sobre los que ejercer derechos de uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinacion.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- Modo de razonamiento unico: la ausencia de niveles bajos puede encarecer y ralentizar tareas simples, con 11-17 segundos de latencia antes del primer token.
- Arquitectura y tamano desconocidos: imposible estimar coste, huella de memoria o idoneidad para hardware concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stealth-model/tinsel-alpha
- Web del modelo y acceso: https://tinsel-alpha.com/
- Pagina de acceso: https://tinsel-alpha.com/#access
- Benchmarks y replays: https://stealthmodels.com/benchmarks/models/tinsel-alpha
- Comparativa con Crouton Alpha: https://stealthmodels.com/compare/crouton-alpha-vs-tinsel-alpha
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio del proveedor: https://stealthmodels.com/
- Imagen de portada: https://huggingface.co/stealth-model/tinsel-alpha/resolve/main/panels/social-card.png
