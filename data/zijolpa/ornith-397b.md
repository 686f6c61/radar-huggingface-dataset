# Zijolpa/ornith-397b

## Resumen

Ornith-1.5-397B es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 397.000 millones de parámetros totales, publicado en Hugging Face bajo el identificador `Zijolpa/ornith-397b`. Según la model card, se trata del miembro insignia de la familia Ornith-1.5, desarrollada por Ornith AI, y se presenta como una evolución de Ornith-1.0 (construido sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales).

La propuesta técnica central es un bucle de auto-mejora extremo a extremo: en lugar de depender de un conjunto fijo de tareas curadas por humanos y de harnesses diseñados manualmente, el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias para resolverlas y mejora la política mediante aprendizaje por refuerzo. El modelo está orientado a tareas de ingeniería de software y uso agéntico en terminal, con resultados declarados de 86,1 en Terminal-Bench 2.1 y 56,0 en DeepSWE.

Su relevancia radica en que, según los datos de la model card, compite con modelos propietarios de primer nivel (Claude Opus 4.8) y supera a modelos abiertos de escala similar como GLM-5.2 y DeepSeek-V4-Flash-0731, todo bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), familia transformer; detalles de capas y atención no disponibles |
| Parámetros totales | 397B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la model card menciona evaluación en SWE-bench Multilingual, sin listar idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible (librería declarada: transformers) |

## Arquitectura y entrenamiento

La model card describe un modelo MoE de 397B parámetros construido sobre la estela de Ornith-1.0, que a su vez partía de Qwen3.5 y Gemma4 con fases adicionales de preentrenamiento continuado, mid-training y post-training. El número de parámetros activos por token, la profundidad, el mecanismo de atención y la longitud de contexto no se detallan en la información disponible.

La innovación destacada es metodológica: Ornith-1.5 amplía el bucle de auto-mejora desde la optimización de scaffolds y rollouts hasta la optimización conjunta de generación de tareas, construcción de harnesses y rollouts de solución. El entrenamiento combina generación automática de tareas nuevas con aprendizaje por refuerzo sobre las recompensas de esos rollouts. No se especifican en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, con foco declarado en tareas de ingeniería de software.
- Resolución de tareas agénticas en terminal: Terminal-Bench 2.1 con 80,8 puntos en modo Claude Code y 86,1 en la cifra destacada del resumen.
- Reparación y resolución de incidencias en repositorios reales: SWE-bench Verified (86), SWE-bench Pro (65,1) y SWE-bench Multilingual.
- Evaluación en DeepSWE con 56,0 puntos.
- Capacidad multilingüe parcial evidenciada por la evaluación en SWE-bench Multilingual, aunque sin listado de idiomas soportados.
- Integración con harnesses agénticos tipo Claude Code, según la propia tabla de benchmarks.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Automatización de tareas de terminal y DevOps: el modelo está evaluado específicamente en Terminal-Bench 2.1 con harness tipo Claude Code, por lo que encaja en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa sobre entornos shell.
- Resolución automática de issues en repositorios: con 86 puntos en SWE-bench Verified y 65,1 en SWE-bench Pro, es adecuado para agentes que leen un issue, localizan el código relevante y proponen un parche verificable mediante tests.
- Mantenimiento de bases de código multilingües: la evaluación en SWE-bench Multilingual indica que puede abordar repositorios con varios lenguajes de programación en un mismo proyecto.
- Agentes de programación autónomos de múltiples pasos: el diseño de auto-mejora sobre rollouts y harnesses sugiere que el modelo está optimizado para bucles largos de planificación, edición y verificación.
- Asistencia en refactorizaciones grandes: su escala de 397B parámetros totales en formato MoE permite manejar contexto de código amplio, aunque la longitud de contexto no está publicada y debe verificarse antes de producción.
- Evaluación comparativa de modelos abiertos: por su licencia MIT y sus cifras publicadas frente a GLM-5.2, DeepSeek-V4-Flash y Claude Opus 4.8, sirve como referencia en estudios de selección de modelo para equipos de plataforma.
- Integración vía `transformers`: al declarar esa librería y la etiqueta `endpoints_compatible`, puede desplegarse en infraestructuras compatibles con la API de transformers y endpoints gestionados.

## Benchmarks y rendimiento

Datos extraídos de la model card (los valores de la fila Terminal-Bench 2.1 corresponden a la variante con Claude Code; el resumen del autor cita 86,1 en Terminal-Bench 2.1 y 56,0 en DeepSWE, cifras que no coinciden con la tabla y deben tratarse con cautela):

| Benchmark | Ornith-1.5-397B | DeepSeek-V4-Flash-0731 (284B) | GLM-5.2 (753B) | Claude Opus 4.8 | Kimi K3 (2.8T) | Ornith-1.0-397B |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Claude Code) | 80,8 | 78,5 | 81 | 78,9 | - | 78,2 |
| SWE-bench Verified | 86 | 81,6 | 83 | 85,8 | 86,2 | 82,4 |
| SWE-bench Pro | 65,1 | 64,4 | 62,1 | 68 | - | 62,2 |
| SWE-bench Multilingual | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSWE | 56,0 (según resumen del autor) | no disponible | no disponible | 59,0 (según resumen) | no disponible | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de 397B parámetros totales requiere almacenar todos los pesos (del orden de cientos de GB en FP16/BF16), por lo que la inferencia en precisión nativa exige nodos multi-GPU; no se confirma el número de parámetros activos ni las cuantizaciones soportadas.
- GPU recomendadas: no disponible. Por escala, se esperaría un despliegue en clústeres con A100/H100/H200 o equivalentes; no hay confirmación en la información.
- Compatibilidad con GPU de consumo: no disponible; improbable en precisión nativa dado el tamaño.
- Opciones de despliegue: la model card declara `transformers` como librería y la etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 2.1 | SWE-bench Verified | SWE-bench Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Ornith-1.5-397B | 397B (MoE) | no disponible | 80,8 | 86 | 65,1 | MIT | Hugging Face (`Zijolpa/ornith-397b`) |
| DeepSeek-V4-Flash-0731 | 284B | no disponible | 78,5 | 81,6 | 64,4 | no disponible | citado en la model card |
| GLM-5.2 | 753B | no disponible | 81 | 83 | 62,1 | no disponible | citado en la model card |
| Claude Opus 4.8 | no disponible | no disponible | 78,9 | 85,8 | 68 | propietaria | API de Anthropic |
| Kimi K3 | 2,8T | no disponible | - | 86,2 | - | no disponible | citado en la model card |
| Ornith-1.0-397B | 397B | no disponible | 78,2 | 82,4 | 62,2 | no disponible | generación anterior |

## Limitaciones y advertencias

- La model card está truncada en la información proporcionada: faltan filas de la tabla de benchmarks (SWE-bench Multilingual y otras) y secciones posteriores como seguridad, uso responsable o detalles de entrenamiento.
- Existe una discrepancia entre el resumen del autor (86,1 en Terminal-Bench 2.1 y 56,0 en DeepSWE) y la tabla de benchmarks (80,8 en Terminal-Bench 2.1 con Claude Code); conviene verificar la fuente antes de citar cifras.
- No se publican parámetros activos, longitud de contexto, idiomas soportados ni formatos de cuantización, lo que dificulta planificar despliegues en producción.
- El repositorio aparece bajo el usuario `Zijolpa` con 0 descargas y 0 likes, mientras que la model card enlaza a `ornith-ai/Ornith-1.5-397B`; la procedencia y la integridad del checkpoint deben verificarse antes de usarlo.
- La licencia declarada es MIT, pero el enlace de licencia apunta a un repositorio distinto (`ornith-ai/Ornith-1.5-397B`), por lo que conviene confirmar los términos aplicables al checkpoint concreto.
- Riesgo de alucinación y sesgos: no hay información publicada en la model card proporcionada.
- El enfoque de auto-mejora con generación automática de tareas puede introducir sesgos en la distribución de tareas de entrenamiento; no se documenta ninguna mitigación.
- No se especifican restricciones de uso comercial más allá de la licencia MIT declarada.

## Enlaces

- Hugging Face: https://huggingface.co/Zijolpa/ornith-397b
- Blog del autor: https://ornith.ai/ornith_1_5.html
- Licencia referenciada: https://huggingface.co/ornith-ai/Ornith-1.5-397B/blob/main/LICENSE
- Repositorio referenciado en la model card: https://huggingface.co/ornith-ai/Ornith-1.5-397B
