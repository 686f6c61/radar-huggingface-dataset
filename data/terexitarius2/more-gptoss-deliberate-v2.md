# Terexitarius2/more-gptoss-deliberate-v2

## Resumen

more-gptoss-deliberate-v2 es un ajuste fino (post-entrenamiento) del modelo gpt-oss-20b de OpenAI, desarrollado por el usuario Terexitarius2 (equipo liderado por @TerexitariusStomp) para la competición White Circle Halo, en la pista ft-gpt-oss. El modelo parte de la arquitectura gpt-oss (transformer denso de aproximadamente 20.900 millones de parametros) y ha sido especializado mediante una cadena de post-entrenamiento que incluye versiones intermedias (more-life-capacity v28, GRPO internalize-v3 checkpoint-100) hasta llegar a esta continuacion deliberate-v2 en el checkpoint-256.

El objetivo declarado es la tarea de asignacion de capacidad vital con restricciones de suelo (floor-constrained life-capacity allocation), un escenario en el que el modelo debe verbalizar su aritmetica de asignacion y verificar explicitamente los margenes frente a los limites antes de comprometer una respuesta o llamar a una herramienta. El modelo produce trazas de deliberacion con margenes explicitos y ramas de revision interna que detectan candidatos fallidos y los corrigen con movimientos de credito neutros en presupuesto.

Es relevante ahora por su enfoque en alineacion y razonamiento deliberativo dentro del ecosistema gpt-oss, y porque demuestra un patron de post-entrenamiento con GRPO orientado a internalizar cadenas de verificacion coste-beneficio antes de las llamadas a herramientas. El repositorio ocupa 41,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia gpt-oss) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; se recomienda servir con vLLM 0.32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura gpt-oss-20b, un transformer denso de aproximadamente 20,9 mil millones de parametros. La linea de entrenamiento documentada por el autor es: unsloth/gpt-oss-20b-BF16, seguido de las versiones more-life-capacity v28, GRPO internalize-v3 checkpoint-100 y finalmente esta continuacion deliberate-v2 en el checkpoint-256.

El post-entrenamiento se realizo sobre trazas de deliberacion con margenes explicitos y presupuesto neutro para la tarea de asignacion de capacidad vital con restricciones de suelo. El autor indica el uso de GRPO (Group Relative Policy Optimization) en la fase intermedia (internalize-v3), orientada a internalizar el razonamiento de verificacion coste-beneficio. La innovacion tecnica destacable es la verbalizacion de la aritmetica de asignacion en el canal de analisis de harmony, con comprobaciones explicitas de margen frente al suelo (por ejemplo, "final against floor — margin +0.031" o "short by 0.002 — fails") antes de comprometer una accion, incluyendo ramas de revision en cabeza que corrigen candidatos fallidos mediante movimientos de credito neutros en presupuesto. El numero de tokens de entrenamiento y la composicion exacta del dataset no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento deliberativo con verbalizacion explicita de la aritmetica de asignacion.
- Verificacion coste-beneficio antes de las llamadas a herramientas (tool calling) en el canal de analisis de harmony.
- Comprobacion explicita de margenes frente a restricciones de suelo antes de comprometer una respuesta.
- Ramas de revision interna (in-head revision) que detectan candidatos fallidos y los corrigen con movimientos de credito neutros en presupuesto.
- Razonamiento multi-paso encadenado a traves de turnos de cadena de herramientas (analysis forward-feeding).
- Integracion con el ecosistema gpt-oss: parsers de harmony y servicio con vLLM 0.32.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible.

## Casos de uso

- Asignacion de recursos con restricciones de suelo: el modelo verbaliza la aritmetica de asignacion y verifica margenes frente a limites antes de comprometer una decision, adecuado para planificacion de capacidad donde cada unidad cuenta.
- Verificacion coste-beneficio en pipelines de agentes: antes de invocar una herramienta, el modelo razona sobre el coste y beneficio de la llamada en el canal de analisis de harmony, reduciendo llamadas innecesarias.
- Correccion de candidatos fallidos en produccion: sus ramas de revision interna detectan propuestas que violan restricciones y las corrigen con movimientos neutros en presupuesto, util en sistemas de asignacion automatica.
- Investigacion en alineacion y razonamiento deliberativo: sirve como caso de estudio de post-entrenamiento con GRPO para internalizar cadenas de verificacion antes de actuar.
- Evaluacion de modelos gpt-oss especializados: util para comparar el efecto del post-entrenamiento deliberativo frente al gpt-oss-20b base en tareas con restricciones duras.
- Servicio con vLLM y parsers de harmony: puede desplegarse en infraestructura que ya sirva modelos gpt-oss, reutilizando el stack de inferencia existente.
- Prototipos de agentes con tool-chain multi-turno: el autor recomienda evaluar a temperatura 0.2 con analysis forward-feeding entre turnos, adecuado para cadenas de herramientas encadenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16 (aproximadamente 41,9 GB de repo), se necesitan del orden de 42-48 GB de VRAM solo para los pesos; con cuantizacion a 8 bits bajaría a unos 21-24 GB y a 4 bits a unos 11-13 GB, aunque el autor no documenta cuantizaciones especificas.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares para BF16; para cuantizaciones de 8 y 4 bits podrian bastar GPUs con 24 GB (RTX 4090, L40S) o 16 GB, segun el esquema de cuantizacion aplicado.
- Cabe en GPU de consumo: si, en principio, con cuantizacion agresiva (4 bits) en GPUs de 16-24 GB, aunque no hay confirmacion del autor.
- Opciones de despliegue: el autor recomienda vLLM 0.32 con los parsers de harmony de gpt-oss; llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| more-gptoss-deliberate-v2 | ~20,9 mil millones | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| gpt-oss-20b (OpenAI) | ~20,9 mil millones (base) | no disponible | Apache 2.0 | Hugging Face |
| more-gptoss-grpo-internalize-v3 (checkpoint previo del autor) | ~20,9 mil millones | no disponible | Apache 2.0 | Hugging Face |

El modelo es una continuacion directa de gpt-oss-20b y de la version intermedia grpo-internalize-v3; no se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de uso en produccion.
- El autor no documenta los idiomas soportados; el comportamiento multilingue es desconocido.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la verbalizacion de margenes no garantiza la correccion aritmetica de las asignaciones.
- Especializado en una tarea muy concreta (asignacion de capacidad vital con restricciones de suelo); su rendimiento fuera de ese dominio puede degradarse respecto al gpt-oss-20b base.
- Las etiquetas think y el formato de harmony requieren parsers especificos; un manejo incorrecto del canal de analisis puede romper el formato de salida.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte documentado.
- La fecha de creacion indicada (2026-12-13) y la ausencia de benchmarks publicados impiden verificar afirmaciones de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Terexitarius2/more-gptoss-deliberate-v2
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Checkpoint previo: https://huggingface.co/Terexitarius2/more-gptoss-grpo-internalize-v3
- Repositorio gpt-oss de OpenAI: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
