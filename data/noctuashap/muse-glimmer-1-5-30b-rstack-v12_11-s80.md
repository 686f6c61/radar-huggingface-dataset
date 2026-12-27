# noctuashap/muse-glimmer-1.5-30b-rstack-v12_11-s80

## Resumen

Muse-Glimmer-1.5-30B RStack RL v12.11 (paso global 80) es un checkpoint de ajuste fino mediante aprendizaje por refuerzo del modelo base Muse-Glimmer-1.5-30B, publicado por el usuario noctuashap. Se trata de un modelo multimodal de tipo image-text-to-text orientado a robótica: la ejecución de entrenamiento emplea entornos de manipulación robótica multi-embodiment (LIBERO, RoboLab, RoboTwin y RoboUniverse en configuraciones Franka, ARX5 y AgileX) y optimiza el modelo con un algoritmo DrGRPO asíncrono con muestreo de importancia consistente con soporte y sin penalización KL contra referencia.

El interés actual del checkpoint reside en que documenta explícitamente toda la configuración de RL y las métricas del paso 80 (recompensa media, divergencia KL del actor, longitud media de respuesta de 83.965 tokens y 107,5 turnos de media), lo que permite reproducir y evaluar la metodología. El modelo tiene 29.776.626.688 parámetros en bfloat16, un repositorio de 59,6 GB, licencia Apache 2.0 y pipeline image-text-to-text, compatible con transformers y safetensors.

Al ser un checkpoint recién publicado (creado el 27 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta), no dispone de documentación adicional sobre la arquitectura interna del modelo base, la longitud de contexto, los idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (no disponible el detalle interno: transformer, MoE o hibrido) |
| Parametros totales | 29.776.626.688 (aproximadamente 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Los pesos se distribuyen en bfloat16; no se documentan variantes GGUF, GPTQ ni AWQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportado desde fragmentos FSDP de 8 rangos a safetensors bfloat16 estándar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo se basa en Muse-Glimmer-1.5-30B y utiliza la clase `MuseGlimmerForConditionalGeneration` en bfloat16 para tareas de imagen-texto a texto. No se proporciona información sobre el número de capas, el tipo de atención, si es un transformer denso, MoE o híbrido, ni sobre la longitud de contexto nativa. La innovación documentada de este checkpoint no es arquitectónica, sino de entrenamiento: se ha aplicado RL asíncrono con DrGRPO (GRPO con distribución asíncrona), muestreo de importancia consistente con soporte (`actor/sc_support_aligned = 1.0000`), recorte PPO en `[0.20, 0.28]`, tasa de aprendizaje `6e-7` y `KL = 0` sin penalización contra el modelo de referencia.

La topología de entrenamiento fue `8T + 12R`: 8 GPU de entrenamiento con FSDP y 12 GPU de rollout asíncrono. El muestreo de rollout usó `top_p = 0.99`, `top_k = 63` y esfuerzo de razonamiento `xhigh`. Los entornos de entrenamiento abarcan manipulación robótica multi-embodiment: LIBERO (Franka), RoboLab (Franka), RoboTwin (ARX5), RoboUniverse Franka y RoboUniverse AgileX. En el paso 80, la recompensa media bruta fue `0.6108` (0.5273 en grupos mixtos filtrados), el KL del actor `0.00339`, la fracción de recorte de política `0.01236` y la norma de gradiente `1.0827`. La longitud media de respuesta fue de 83.965 tokens con 107,5 turnos de media, y el muestreador simple envió 4.027 grupos (593 fáciles, 1.276 mixtos, 0 difíciles).

## Capacidades

- Generación de texto conversacional con entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento multi-turno extenso: las métricas del paso 80 muestran cadenas de 83.965 tokens y 107,5 turnos por respuesta, lo que evidencia capacitación para problemas de razonamiento largo.
- Planificación y ejecución de tareas robóticas de manipulación en cinco entornos y tres plataformas de hardware (Franka, ARX5, AgileX).
- Uso de recompensas de entorno en RL para alinear la política con objetivos de tarea robótica.
- No se documenta soporte de tool calling, function calling, agentes genéricos, visión generalista fuera de robótica, audio ni modos de pensamiento explícitos con etiquetas think.

## Casos de uso

- Simulación robótica en LIBERO: el modelo puede actuar como política de manipulación entrenada directamente en LIBERO (Franka) para tareas de agarre y colocación, aprovechando el ajuste con recompensas del entorno.
- Benchmark de manipulación multi-embodiment: permite evaluar el rendimiento de políticas entrenadas en RoboTwin (ARX5) y RoboUniverse (Franka y AgileX) en tareas cruzadas entre brazos robóticos.
- Investigación en RL con DrGRPO: el checkpoint sirve como referencia y punto de partida reproducible para experimentos con KL=0, recorte PPO y muestreo consistente con soporte.
- Evaluación de razonamiento largo: con respuestas de 83.965 tokens y 107,5 turnos de media, es útil para medir la estabilidad de cadenas de razonamiento extensas en entornos con retroalimentación de recompensa.
- Desarrollo de pipelines de rollout asíncrono: el modelo puede desplegarse en las 12 GPU de rollout de una configuración 8T+12R para generar trayectorias y datos de entrenamiento.
- Aplicaciones de visión-lenguaje en robótica: al ser image-text-to-text, puede usarse para subtareas de descripción de escenas y selección de acciones condicionada por observaciones visuales, aunque el alcance exacto no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las únicas métricas publicadas son de entrenamiento, no de evaluación extrínseca:

| Metrica | Valor (paso 80) |
|---|---|
| critic/rewards/raw_mean | 0.6108 |
| critic/rewards/mean (grupos mixtos filtrados) | 0.5273 |
| actor/ppo_kl | 0.00339 |
| actor/rollout_corr/kl | 0.00353 |
| actor/sc_support_aligned | 1.0000 |
| actor/grad_norm | 1.0827 |
| actor/pg_clipfrac | 0.01236 |
| response_length/mean | 83,965 tokens |
| num_turns/mean | 107.5 |
| simple_sampler (grupos despachados) | 4,027 (593 faciles, 1,276 mixtos, 0 dificiles) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 59,6 GB de pesos, mas overhead de activaciones y caché KV; se recomienda como mínimo una GPU de 80 GB o dos de 40-48 GB con paralelismo de tensor.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200; para el entrenamiento FSDP se usaron 8 GPU de entrenamiento mas 12 GPU de rollout en configuración 8T+12R.
- No cabe en GPU de consumo: una RTX 4090 (24 GB) no puede alojar los pesos en bfloat16; sería necesario cuantizar a 8 o 4 bits, opción no documentada oficialmente.
- Opciones de despliegue: transformers (biblioteca declarada), servidor compatible con endpoints y paralelismo FSDP para entrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las respuestas medias del entrenamiento (83.965 tokens y 107,5 turnos) sugieren latencias elevadas en generación completa.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer comparativas fiables; el modelo base Muse-Glimmer-1.5-30B no aparece documentado en la información proporcionada y no hay benchmarks publicados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| noctuashap/muse-glimmer-1.5-30b-rstack-v12_11-s80 | 29,78B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Muse-Glimmer-1.5-30B (base) | 30B (mismo tamano segun base_model) | no disponible | no disponible | Enlazado como base_model, sin datos en la información |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el ajuste en entornos robóticos concretos puede inducir sesgos hacia esos escenarios y plataformas.
- Riesgo de alucinación: las cadenas de razonamiento muy largas (83.965 tokens de media, 107,5 turnos) incrementan el riesgo de desviación y acumulación de errores en conversaciones largas.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada y no hay idiomas soportados declarados; no hay garantías de rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, pero el modelo base tiene condiciones no verificadas en la información disponible.
- Es un checkpoint de entrenamiento intermedio (paso global 80), no una versión final; su comportamiento en producción no está validado ni con benchmarks ni con evaluaciones de seguridad.
- El esfuerzo de razonamiento `xhigh` y las respuestas extremadamente largas implican costes elevados de inferencia y pueden no ser adecuados para aplicaciones con latencia estricta.
- El repositorio ocupa 59,6 GB y no incluye variantes cuantizadas, lo que limita su despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noctuashap/muse-glimmer-1.5-30b-rstack-v12_11-s80

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
