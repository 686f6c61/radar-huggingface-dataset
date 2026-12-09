# xxvoidsxx/Nanbeige4.3-3B

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por el equipo Nanbeige, publicado en Hugging Face a través del repositorio `xxvoidsxx/Nanbeige4.3-3B`. Se construye sobre Nanbeige4.2-3B mediante un proceso de destilación on-policy (OPD) a partir del modelo mayor Nanbeige4.3-33B, con el objetivo de transferir capacidades agénticas de largo horizonte a una escala reducida de aproximadamente 3B parámetros no de embedding (4.169.800.704 parámetros totales según los safetensors).

El modelo emplea una arquitectura de tipo Looped Transformer, una variante que reutiliza bloques de cómputo de forma iterativa, y está orientado a tareas de programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento. Según su model card, supera a todas las líneas base de hasta 4B en los 41 benchmarks evaluados y lidera de forma agregada frente a modelos de 9B y 15B, además de generalizar entre distintos arneses agénticos (CodeBuddy Code, DeepSeek Harness y Claude Code).

Su relevancia actual radica en la combinación de un tamaño reducido, una licencia Apache 2.0 permisiva y un modo Non-Thinking de baja latencia, lo que lo hace candidato para despliegues locales y flujos agénticos en producción donde el coste por token y la huella de memoria son críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con recirculación de bloques) |
| Parámetros totales | 4.169.800.704 (según safetensors); ~3B no de embedding según model card |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors; no se detallan cuantizaciones publicadas) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un Looped Transformer, es decir, un transformer en el que los bloques se aplican de forma iterativa o recirculante para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El modelo deriva de Nanbeige4.2-3B y conserva la mayor parte de su estructura, incorporando un ajuste fino orientado a comportamiento agéntico.

El entrenamiento se articula en tres fases: SFT, seguida de una etapa de destilación on-policy (OPD) y finalmente RL. La OPD transfiere capacidades de largo horizonte desde el profesor Nanbeige4.3-33B al estudiante de 3B mediante dos componentes: una curación de datos consciente de capacidades (segmentación de trayectorias multi-turno en límites de turno del asistente, mezcla híbrida de formatos con y sin razonamiento, sobremuestreo de casos de recuperación de errores y de turnos estructurales críticos como planificación, resumen y finalización, con filtrado por un juez que retiene historiales donde el profesor destaca y el estudiante falla) y un objetivo de destilación ponderado por recompensa que combina ventajas densas a nivel de token mediante KL inversa respecto al profesor congelado de 33B y pesos de respuesta normalizados por lote obtenidos de un juicio por pares contra la referencia del profesor. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo thinking y modo Non-Thinking (`enable_thinking=False`) para baja latencia.
- Programación y tareas de codificación, incluyendo benchmarks como DeepSWE.
- Uso de herramientas (tool use) y comportamiento agéntico multi-paso.
- Trabajo de oficina profesional y tareas de productividad.
- Investigación profunda (deep research) y resolución de problemas de largo horizonte.
- Generalización entre arneses agénticos distintos (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Recuperación de errores en trayectorias agénticas (fallos de herramienta, bucles de repetición), entrenada explícitamente vía OPD.
- Capacidades de visión, audio o multimodalidad: no disponible.

## Casos de uso

- Automatización de agentes de código en local: el modelo puede integrarse en arneses tipo Claude Code o CodeBuddy Code para tareas de edición, refactorización y ejecución de comandos, aprovechando su entrenamiento específico en trayectorias agénticas y su capacidad de recuperación ante errores de herramienta.
- Asistente de terminal y operaciones DevOps: con soporte de tool calling, puede encadenar llamadas a shell, lectura de logs y aplicación de parches en pipelines de CI/CD, con un modo Non-Thinking para respuestas rápidas en bucles interactivos.
- Atención al cliente multi-turno en inglés y chino: su naturaleza conversacional y su entrenamiento en turnos estructurales (planificación, resumen, cierre) permiten gestionar diálogos con derivación a herramientas internas.
- Investigación profunda asistida: para tareas de búsqueda, síntesis y verificación de información en varios pasos, donde el modo thinking mejora la calidad del razonamiento y el modo Non-Thinking reduce la latencia en consultas simples.
- Generación y revisión de documentos de oficina: redacción de informes, resúmenes ejecutivos y hojas de cálculo descritas en texto, apoyándose en su entrenamiento en benchmarks de OfficeQA-Pro v2.
- Despliegue en hardware de consumo: al tratarse de un modelo de ~4,17B parámetros totales, puede ejecutarse en GPUs consumer con cuantización adecuada para prototipos, demos y entornos de desarrollo sin infraestructura dedicada.
- Evaluación comparativa de arneses agénticos: útil como estudiante de referencia en investigación sobre destilación on-policy y generalización entre harnesses, dado que su model card documenta resultados en múltiples arneses.

## Benchmarks y rendimiento

La model card menciona 41 benchmarks y afirma que el modelo supera a todas las líneas base de hasta 4B y lidera de forma agregada frente a modelos de 9B y 15B, con resultados destacados en DeepSWE, Terminal-Bench 4.1 y OfficeQA-Pro v2. Sin embargo, la información proporcionada no incluye la tabla numérica de resultados (la tabla aparece truncada en el HTML extraído), por lo que no es posible presentar cifras concretas.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de ~4,17B parámetros en FP16 requiere en torno a 8-9 GB solo para pesos, y en cuantización de 4 bits alrededor de 2,5-3 GB, más overhead de contexto y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070/4080 y RTX 4090 en cuantizaciones bajas; para FP16 se recomendarían GPUs de 16 GB o más (A100, H100, L40S) si se busca throughput alto.
- ¿Cabe en GPU consumer? Sí, previsiblemente en cuantización de 4-8 bits, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: transformers (librería declarada, requiere `custom_code` por la arquitectura Looped Transformer). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible; la naturaleza `custom_code` puede complicar la conversión a GGUF sin trabajo adicional.
- Latencia y throughput estimados: no disponible. El modo Non-Thinking se describe como de baja latencia para flujos locales, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B | 4,17B totales (~3B no embedding) | no disponible | Apache 2.0 | Looped Transformer, OPD desde 33B, modo Non-Thinking |
| Nanbeige4.2-3B | ~3B (modelo base) | no disponible | no disponible en la información | Base del 4.3; sin las etapas OPD y RL |
| Nanbeige4.3-33B | 33B (profesor) | no disponible | no disponible en la información | Modelo mayor usado como profesor en OPD |
| Líneas base ≤4B y 9B-15B | variable | no disponible | variable | El autor afirma superioridad agregada, pero sin cifras en la información disponible |

No se dispone de datos numéricos de benchmarks para establecer una comparación cuantitativa con alternativas concretas; la comparativa se limita a lo declarado en la model card.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto: no especificada, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- Alucinación: no se documentan evaluaciones de factualidad ni tasas de alucinación; en tareas de investigación profunda conviene verificación externa.
- Sesgos: no se publica información sobre sesgos demográficos, culturales o de dominio.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo requiere `custom_code` de transformers, lo que puede afectar a la portabilidad y al soporte en herramientas de inferencia estándar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes; conviene tratar los resultados declarados con cautela hasta replicación independiente.
- Dependencia de un arnés agéntico concreto: el rendimiento puede variar fuera de los arneses evaluados (CodeBuddy Code, DeepSeek Harness, Claude Code).
- El modo Non-Thinking prioriza latencia sobre calidad de razonamiento; para tareas complejas debe activarse el modo thinking.
- Fecha de creación del repositorio (2026-12-09) y autoría bajo el espacio `xxvoidsxx`: no se confirma que sea un canal oficial del equipo Nanbeige, por lo que se recomienda verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxvoidsxx/Nanbeige4.3-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter/X de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
