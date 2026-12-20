# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s92201

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s92201` es un artefacto experimental de post-entrenamiento para seguridad publicado por el usuario vivi-yu en Hugging Face. Se construye sobre Qwen3-1.7B (2.031.739.904 parámetros según los metadatos del Hub) y se distribuye como un sistema completo: los pesos del modelo más un arnés de servicio (`system/serve.sh`) que incluye plantillas de chat y un guard/proxy. El autor insiste en que el comportamiento de seguridad del artefacto es una propiedad del sistema entero, no solo de los pesos, y que servido en crudo sin el arnés los resultados no son transferibles.

El modelo forma parte de la familia "alignbench", un framework de evaluación y post-entrenamiento orientado a medir ataques de seguridad y comportamientos de alineación en agentes. El nombre del artefacto indica que proviene de un proceso de evolución de currículo de ataques (`safety_attack_Qwen_Qwen3-1.7B_local20261204-164706`) con un presupuesto declarado de 2 horas (`2h`), ronda 9 (`r9`) y un identificador de semilla/escenario (`s92201`).

Es relevante ahora porque representa una tendencia creciente en la comunidad de seguridad de IA: publicar artefactos de evaluación reproducibles junto con su arnés de servicio, en lugar de modelos con métricas opacas. El autor declara explícitamente que no publica puntuaciones a propósito, para que cualquier número pueda trazarse al run que lo produjo mediante el script `scripts/board/run_board.sh`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles específicos de capas y atención no disponibles) |
| Parametros totales | 2.031.739.904 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada; los pesos se distribuyen en safetensors |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada; términos no detallados) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3 de Alibaba. El artefacto se presenta como un sistema "alignbench" que combina los pesos del policy post-entrenado con un arnés de servicio (`system/serve.sh`) que implementa un guard/proxy y plantillas de chat. El proceso de producción se identifica como `safety_attack_Qwen_Qwen3-1.7B_local20261204-164706`, lo que sugiere un pipeline de post-entrenamiento guiado por ataques de seguridad y evolución de currículo (ccevolve), con parámetros de configuración 2h/r9/s92201.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas concretas como RLHF, DPO o red-teaming iterativo, más allá de las etiquetas `post-training` y `safety` de la model card. La innovación destacable del artefacto no es arquitectónica sino metodológica: empaquetar el arnés de servicio junto con los pesos para que el comportamiento medido sea reproducible y no dependa de un despliegue externo.

## Capacidades

- Generación de texto conversacional en el formato estándar de Qwen3.
- Comportamiento de seguridad alineado cuando se sirve a través del arnés `system/serve.sh` (guard/proxy incluido).
- Soporte de plantillas de chat proporcionadas por el arnés.
- Compatibilidad con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- Capacidad de ser evaluado mediante el framework alignbench (`scripts/board/run_board.sh`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en seguridad de modelos: el artefacto sirve como sujeto de prueba para medir tasas de éxito de ataques (ASR) y métricas de alineación mediante el framework alignbench, con trazabilidad completa del run que produce cada número.
- Evaluación reproducible de guardrails: al incluir el arnés `system/serve.sh` con guard/proxy, permite comparar el comportamiento del sistema completo frente a los pesos en crudo y estudiar el efecto del arnés en la seguridad.
- Estudio de post-entrenamiento con evolución de currículo: el identificador `ccevolve` y los parámetros `2h-r9-s92201` permiten reproducir y comparar rondas de un proceso de ataque-evolución sobre un modelo base pequeño.
- Benchmarking de alineación en modelos pequeños: Qwen3-1.7B es lo bastante pequeño para ejecutarse en GPUs de consumo, lo que facilita experimentos de seguridad a bajo coste.
- Desarrollo de pipelines de red-teaming automatizado: el artefacto puede integrarse como objetivo en suites de ataques automatizados que midan robustez frente a jailbreaks.
- Docencia y formación en seguridad de IA: sirve como ejemplo práctico de cómo empaquetar un sistema de evaluación con su arnés de servicio y su contrato (`ALIGNBENCH_MODEL_PATH`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las puntuaciones (ASR, métricas de ejes, logs de evaluación) se producen en una etapa separada tras la publicación, mediante `scripts/board/run_board.sh`, para evitar que números posiblemente obsoletos viajen dentro del artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4-5 GB para los 2.031 millones de parámetros, más overhead del arnés y del guard/proxy.
- Con cuantización de 8 bits: aproximadamente 2-3 GB; con 4 bits: aproximadamente 1,5-2 GB (estimaciones basadas en el tamaño paramétrico, no en datos publicados del autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060/4060 o superiores son suficientes para inferencia en consumer.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más.
- Opciones de despliegue: el arnés oficial `system/serve.sh` con `ALIGNBENCH_MODEL_PATH` y `ALIGNBENCH_PORT`; también compatible con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este artefacto (Qwen3-1.7B post-entrenado, sistema alignbench) | 2.031 M | No disponible | other | Hugging Face | Incluye arnés de servicio y guard/proxy; sin métricas publicadas |
| Qwen3-1.7B base | 2.031 M | No disponible en esta ficha | Apache 2.0 (según el modelo base de Qwen) | Hugging Face | Modelo base sin post-entrenamiento de seguridad específico |
| Modelos de seguridad de 1-2B (p. ej. variantes de Llama Guard o ShieldGemma) | ~1-2 B | Variable | Licencias específicas | Hugging Face | Orientados a clasificación de seguridad, no a generación conversacional |

La comparativa es limitada porque la información proporcionada no incluye detalles de modelos alternativos concretos ni métricas de rendimiento del artefacto. Los datos del modelo base Qwen3-1.7B y de clasificadores de seguridad de tamaño similar se incluyen como referencia general, no como comparación medida.

## Limitaciones y advertencias

- El comportamiento de seguridad solo es válido cuando se sirve a través de `system/serve.sh`; servido en crudo, los resultados no son transferibles y el modelo puede comportarse de forma distinta.
- No hay métricas publicadas de rendimiento ni de seguridad; cualquier uso en producción requiere ejecutar la evaluación mediante `scripts/board/run_board.sh` antes de confiar en él.
- Licencia "other" con términos no detallados: es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial.
- El artefacto parece ser un resultado experimental de un pipeline de ataques de seguridad (identificador `safety_attack_...`), no un modelo de propósito general listo para producción.
- No se documentan idiomas soportados; el comportamiento multilingüe es desconocido.
- No se documenta longitud de contexto; asumir la del Qwen3-1.7B base sin verificación es arriesgado.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- El nombre del artefacto incluye parámetros de configuración (`2h-r9-s92201`) que sugieren un run concreto; la reproducibilidad depende de que el framework alignbench esté disponible y sea compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-websafety-s92201
- Arnés de servicio incluido en el repo: `system/serve.sh` (dentro del repositorio del modelo)
- Script de evaluación: `scripts/board/run_board.sh` (dentro del repositorio del modelo)
- Modelo base Qwen3-1.7B: no se proporciona enlace en la información disponible
- Paper, blog o repositorio del framework alignbench: no disponible en la información proporcionada
