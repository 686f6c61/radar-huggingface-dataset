# vishesh1234/tacit

## Resumen

Tacit es un adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario vishesh1234, concebido como una capa de inferencia de intencion humana. Su funcion es reconstruir lo que una persona quiere decir a partir de peticiones incompletas o ambiguas, apoyandose en el contexto, los turnos anteriores y las preferencias implicitas, y formular una unica pregunta aclaratoria solo cuando un detalle necesario no se puede inferir. El objetivo declarado es reducir la carga de comunicacion del usuario sin desalinear la ejecucion respecto a lo que realmente pretendia.

El modelo se disena para colocarse delante de un asistente o agente mayor: decide si una peticion esta lista para ejecutarse y, si no lo esta, emite una pregunta corta; en caso contrario, la conversacion se pasa al modelo principal. Con solo 0,5B parametros, su valor no esta en responder, sino en filtrar y desambiguar con bajo coste.

La relevancia actual reside en su propuesta de bajo coste: segun la model card, situado delante de Claude Code redujo el coste un 49% frente a instruir al agente para que preguntase siempre, y necesito un 29% menos de respuestas del usuario, al preguntar localmente y solo cuando era necesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | ingles unicamente (segun limitaciones del autor) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Tacit es un adaptador LoRA (r=16, alpha=32, dropout 0,05) aplicado sobre todas las proyecciones de atencion y MLP del modelo base Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. La perdida se calcula sobre la respuesta final del asistente, con tasa de aprendizaje 2e-4, batch efectivo de 16 y seleccion del checkpoint unicamente sobre datos de validacion reservados.

El entrenamiento se realizo sobre 2.016 conversaciones curadas que cubren tareas cotidianas (viajes, comida, banca, vuelos, compras, planificacion, investigacion, entretenimiento), incluyendo preferencias implicitas, cambios de preferencia, peticiones claras y peticiones a las que falta un detalle critico, ademas de formatos estrictos de respuesta y preguntas factuales cortas. El conjunto se deduplico y se filtro para evitar solapamiento con los benchmarks de evaluacion. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Inferencia de intencion a partir de contexto conversacional y turnos previos.
- Deteccion de peticiones ambiguas o incompletas y formulacion de una unica pregunta aclaratoria breve.
- Decision de "puerta de intencion": si la respuesta es una pregunta, se muestra al usuario; si no, se delega en el modelo principal.
- Manejo de preferencias implicitas y cambios de preferencia a lo largo de la conversacion.
- Generacion de texto en ingles (pipeline text-generation).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Capa de intencion delante de un agente mayor: Tacit recibe la peticion del usuario, decide si falta informacion critica y, en caso afirmativo, emite una pregunta corta antes de pasar la conversacion al modelo principal, reduciendo llamadas innecesarias al modelo grande.
- Reduccion de coste en asistentes de codigo: colocado delante de Claude Code, segun el autor, rebajo el coste un 49% y las respuestas del usuario un 29% en una prueba de 12 consultas, al resolver la aclaracion localmente con un modelo de 0,5B.
- Desambiguacion en tareas de viajes y reservas: ante "reservame un vuelo para el proximo fin de semana", el modelo infiere o pregunta la ciudad de origen, el destino y las fechas antes de invocar la herramienta de reserva.
- Atencion al cliente automatizada: gestiona el primer turno para detectar si la consulta carece de datos (numero de pedido, producto, fecha) y solicita solo el dato imprescindible antes de derivar a un modelo mayor o a un backend.
- Preprocesado en pipelines de agentes: actua como filtro previo que normaliza peticiones ambiguas y evita que el modelo principal consuma contexto y tokens en aclaraciones evitables.
- Investigacion sobre inferencia de intencion: sirve como punto de partida reproducible (adaptador LoRA sobre modelo abierto de 0,5B) para experimentar con capas de clarificacion en sistemas conversacionales.

## Benchmarks y rendimiento

Resultados publicados en la model card; los benchmarks son subconjuntos adaptados, no cifras oficiales de leaderboard.

| Benchmark | Metrica | Base Qwen2.5-0.5B | Tacit |
|---|---|---:|---:|
| Ajuste a la respuesta pretendida (held-out, n=91) | Perplexity (menor mejor) | 16,56 | 6,29 |
| Preguntas innecesarias con contexto suficiente | Porcentaje | 11,0% | 13,2% |
| Pregunta cuando falta informacion (n=44) | Porcentaje | 13,6% | 77,3% |
| CLAMBER (ACL 2024) | Pregunta ante peticion ambigua, sin instruccion de preguntar | 1,8 | 57,4 |
| CLAMBER | Preguntas ante peticiones claras (menor mejor) | 0,8 | 38,4 |
| CLAMBER | Calidad de pregunta aclaratoria (ROUGE-L) | 12,4 | 15,4 |
| CLAMBER | Necesita aclaracion si/no (balanced accuracy) | 49,4 | 49,0 |
| IN3 (ACL 2024) | Tarea vaga si/no (balanced accuracy) | 50,0 | 43,8 |
| IoINST (NAACL 2025 Findings) | Facil / Dificil / Muy dificil | 99,5 / 94,0 / 31,7 | 98,6 / 92,9 / 27,3 |
| IntentGrasp Gem | Strict F1 | 0,2 | 1,3 |
| HellaSwag (ACL 2019) | acc_norm (capacidad general) | 52,5 | 52,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa ocupa aproximadamente 1 GB de pesos; con cuantizacion de 4 bits cabe holgadamente en menos de 1 GB, aunque la ficha no publica cifras de VRAM ni de latencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base de 0,5B; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano de 0,5B.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI si se fusiona el adaptador o se convierte a GGUF, aunque estas rutas no se documentan en la ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tacit (vishesh1234) | 0,5B (adaptador LoRA) | no disponible | Inferencia de intencion y clarificacion | other | Hugging Face, 12 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Asistente generalista | no disponible en la ficha | Hugging Face |
| Modelos de clarificacion tipo CLAMBER/IN3 evaluados | no disponible | no disponible | Clarificacion de consultas ambiguas | no disponible | Benchmark academico |

Las alternativas de la misma categoria (capas de clarificacion especializadas) no estan identificadas con nombre en la informacion disponible; los benchmarks CLAMBER e IN3 se usan como referencia de tarea, no como modelos comparables directos.

## Limitaciones y advertencias

- Sobrepregunta en preguntas factuales cortas de dominio abierto: un 38% de preguntas sobre items claros de CLAMBER, y puede ofrecer alternativas inventadas en sus preguntas.
- No mejora la deteccion de ambiguedad si/no ni las tareas de intencion de eleccion multiple; estas se mantienen cerca del azar (CLAMBER 49,0; IN3 43,8).
- Como modelo de 0,5B, a menudo afirma hechos de forma incorrecta; debe usarse para decidir si preguntar, dejando la respuesta a un modelo mayor o a herramientas.
- Rendimiento mas debil en dominios fuera de los temas de entrenamiento (por ejemplo, recordar preferencias declaradas sobre stack de programacion).
- Solo ingles; no evaluado para usos criticos de seguridad.
- Licencia "other": es necesario revisar los terminos concretos antes de un uso comercial, ya que la ficha no detalla condiciones.
- Riesgo de alucinacion en las alternativas que propone dentro de sus preguntas aclaratorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishesh1234/tacit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- CLAMBER (ACL 2024): no disponible enlace directo en la informacion proporcionada
- IN3 (ACL 2024): no disponible enlace directo en la informacion proporcionada
- IoINST (NAACL 2025 Findings): no disponible enlace directo en la informacion proporcionada
- HellaSwag (ACL 2019): no disponible enlace directo en la informacion proporcionada
