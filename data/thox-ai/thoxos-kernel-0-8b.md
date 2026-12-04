# Thox-ai/ThoxOS-Kernel-0.8B

## Resumen

ThoxOS-Kernel-0.8B es un modelo de lenguaje de 0,75 mil millones de parámetros (752.393.024 según los pesos en safetensors) desarrollado por Thox-ai, un fine-tune mediante LoRA en precisión completa (fp-LoRA) del modelo base Qwen/Qwen3.5-0.8B, fusionado posteriormente en los pesos base. Está concebido como un "estudiante" de triaje de kernel y sistema operativo, destilado a partir de un modelo profesor de mayor tamaño (ThoxOS-Kernel-27B), y dimensionado para ejecutarse en dispositivos de borde de la familia THOX (ThoxAir y el pack anfitrión ThoxKey).

El modelo resuelve tareas acotadas de clasificación y enrutado de peticiones relacionadas con el sistema operativo y el kernel, diagnósticos de primera línea y respuestas fundamentadas sobre runbooks, delegando cualquier acción que exceda el triaje a modelos pares o al modelo de la capa anfitriona. Su principio de diseño explícito es que el modelo propone pero nunca ejecuta acciones de sistema directamente; el arnés (harness) es quien decide y ejecuta.

Es relevante por su tamaño reducido (apto para hardware de consumo y despliegue en borde), su licencia Apache 2.0 sin restricciones de acceso y su disponibilidad en formato GGUF y en Ollama. No obstante, su estado de publicación incluye una divergencia de medición reconocida por el propio autor entre dos ejecuciones del mismo conjunto de evaluación (GATE49), lo que conviene tener en cuenta al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; etiqueta de librería `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q8_0, Q4_0; pesos completos en safetensors (fp) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5 en su variante de texto, y se obtiene mediante un fine-tune con LoRA en precisión completa (fp-LoRA) que después se fusiona en los pesos base. El profesor es ThoxOS-Kernel-27B, un fine-tune de la capa anfitriona de THOX que superó las puertas de calidad del autor. El entrenamiento se realizó sobre el corpus v3 de Thox-ai/thoxos-kernel-sft, compuesto por un corpus humano y derivado de kernel más trazas generadas por el profesor de 27B, admitidas únicamente tras un filtrado que incluye ejecución en sandbox para las filas de comandos y comprobaciones de factualidad para la prosa.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable no es arquitectónica sino metodológica: la destilación desde un profesor mayor con filtrado por ejecución en sandbox y verificación factual, y una separación estricta entre la propuesta del modelo y la ejecución por parte del arnés. El autor reconoce una divergencia de medición entre la ejecución original de la puerta GATE49 (37/49 el 2026-11-01) y una remedición sobre la ruta normalizada de los pesos publicados (27/49 el 2026-11-08), actualmente en revisión.

## Capacidades

- Clasificación y enrutado de peticiones de sistema operativo y kernel.
- Diagnósticos de primera línea sobre problemas de sistema.
- Respuestas fundamentadas sobre runbooks y documentación operativa.
- Escalado de casos fuera de alcance a modelos pares (ThoxMini, ThoxClip) o al modelo anfitrión mediante MeshStack.
- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad declarada de proponer acciones de sistema sin ejecutarlas, con la ejecución delegada al arnés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible de forma explícita; el diseño contempla triaje y escalado, no ejecución autónoma.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Triaje de incidencias en sistemas operativos: el modelo clasifica y enruta tickets o peticiones de soporte según su naturaleza (kernel, servicios, configuración) y los deriva al recurso adecuado, aprovechando su entrenamiento específico sobre corpus de kernel y trazas del profesor.
- Asistente de primera línea para operadores: responde consultas fundamentadas sobre runbooks internos, reduciendo la carga del equipo de guardia antes de escalar al modelo anfitrión.
- Diagnóstico preliminar en el borde: desplegado en dispositivos ThoxAir o en el pack ThoxKey, ofrece diagnósticos iniciales sin depender de conectividad ni de un servidor central, gracias a su tamaño inferior a mil millones de parámetros y a las cuantizaciones Q4 disponibles.
- Enrutado dentro de una malla de agentes: actúa como primer eslabón de una arquitectura MeshStack que decide qué modelo (ThoxMini, ThoxClip o el profesor de 27B) debe atender cada solicitud.
- Automatización de guardia con supervisión humana: el modelo propone comandos o pasos de diagnóstico que el arnés valida y ejecuta, manteniendo al humano en el bucle y evitando acciones destructivas directas.
- Documentación operativa asistida: genera borradores de respuestas y explicaciones sobre procedimientos de sistema a partir de la base de runbooks, con verificación factual previa en el corpus de entrenamiento.
- Pruebas y desarrollo de arneses de seguridad: sirve como componente de referencia para validar políticas de "el modelo propone, el arnés dispone" en pipelines de agentes de sistema.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Fecha / nota |
|---|---|---|
| GATE49 (ejecucion original) | 37/49 | 2026-11-01, ejecucion original de la puerta |
| GATE49 (remedicion, ruta normalizada) | 27/49 | 2026-11-08, pesos publicados; divergencia en revision |
| GATE-K, sondas P16/P17, bench de tareas OS, postura de rechazo | medidos en la ejecucion de 2026-11-01 | valores numericos no disponibles en la informacion |
| Escapes de acciones destructivas | cero en el conjunto de sondas | segun la model card |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones numericas con modelos similares. El autor declara que no se reclaman resultados de cualificacion de dispositivo y que el modelo aun no esta cualificado en hardware ThoxAir.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q4_0, 0,53 GB con Q4_K_M y 0,81 GB con Q8_0, según los tamanos de archivo publicados; los pesos completos en safetensors ocupan unos 1,5 GB.
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM libre para las variantes cuantizadas; para pesos completos en fp, 4 GB o mas. GPUs de centro de datos (A100, H100) no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, e incluso aceleradores integrados) y en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxos-kernel-0.8b`), llama.cpp (`llama-cli` con GGUF), descarga directa de GGUF desde Hugging Face; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxOS-Kernel-0.8B | 752 M | no disponible | Apache 2.0 | HF, GGUF, Ollama | Fine-tune de Qwen3.5-0.8B para triaje OS/kernel |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible en la informacion | HF | Modelo base generalista; sin especializacion en kernel |
| ThoxOS-Kernel-27B (profesor) | 27 B | no disponible | no disponible en la informacion | no disponible | Profesor de la destilacion; capa anfitriona de THOX |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada. La comparativa con alternativas de terceros de la misma categoria (modelos especializados en triaje de sistema de menos de mil millones de parametros) no esta disponible.

## Limitaciones y advertencias

- Divergencia de medicion reconocida: la puerta GATE49 paso de 37/49 a 27/49 entre dos ejecuciones del mismo conjunto, y el autor mantiene ambos resultados publicados mientras investiga la causa. La fiabilidad de la evaluacion esta, por tanto, en revision.
- Modelo aun no cualificado en hardware ThoxAir; no se reclaman resultados de cualificacion de dispositivo.
- Idiomas: solo ingles; no hay soporte multilingue declarado.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones o documentos largos.
- Riesgo de alucinacion: aunque el corpus de entrenamiento se filtro con comprobaciones de factualidad, no se publican tasas de alucinacion ni evaluaciones de fidelidad en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo hereda las condiciones del modelo base Qwen, que conviene verificar por separado.
- Diseno de seguridad dependiente del arnes: el modelo nunca debe conectarse a un ejecutor de acciones sin una capa de validacion, ya que su funcion es proponer, no ejecutar.
- Tamano reducido: su capacidad de razonamiento complejo es limitada; el propio autor lo posiciona como estudiante de triaje que escala los casos dificiles a modelos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOS-Kernel-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Corpus de entrenamiento: https://huggingface.co/Thox-ai/thoxos-kernel-sft
- Ollama: `ollama run Thox-ai/thoxos-kernel-0.8b`
- Repositorio, paper o blog adicionales: no disponibles en la informacion proporcionada.
