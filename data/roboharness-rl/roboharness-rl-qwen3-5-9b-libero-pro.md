# RoboHarness-RL/RoboHarness-RL-Qwen3.5-9B-LIBERO-Pro

## Resumen

RoboHarness-RL-Qwen3.5-9B-LIBERO-Pro es un checkpoint de investigación publicado por el equipo RoboHarness-RL (aim-uofa) que adapta el modelo de lenguaje y visión Qwen3.5-9B al control de robots manipuladores. El modelo parte de los pesos de Qwen/Qwen3.5-9B y se entrena en dos fases: un ajuste supervisado (SFT) sobre datos de manipulación y un refinamiento con aprendizaje por refuerzo multi-turno mediante GRPO sobre el benchmark LIBERO-Pro. El objetivo es convertir un VLM generalista en una política capaz de interpretar instrucciones en lenguaje natural, observar imágenes de la escena y emitir acciones de manipulación de forma iterativa.

La relevancia del checkpoint reside en su metodología: en lugar de entrenar una política específica desde cero, el equipo aplica un bucle agéntico de RL donde el modelo razona, actúa y recibe recompensas a lo largo de múltiples turnos de interacción con el entorno simulado. Según la model card, esta aproximación eleva la tasa de éxito media en LIBERO-Pro del 1,8 % del modelo base al 73,3 %, con mejoras especialmente marcadas en las suites Goal y Long, históricamente las más difíciles para políticas de manipulación.

El modelo tiene 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) y se distribuye en formato safetensors con un repositorio de 18,8 GB, lo que corresponde a pesos en precisión de 16 bits. La licencia es Apache 2.0 para el checkpoint, mientras que los pesos base quedan sujetos a la licencia de Qwen3.5. Es un modelo de nicho, orientado a evaluación e investigación en robótica, no a despliegue conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-9B; no se detalla la configuración interna en la información disponible |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (checkpoint); pesos base bajo licencia Qwen3.5 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Qwen3.5-9B, un modelo de lenguaje con capacidades de visión (etiquetado como `vlm` y `qwen3_5` en el repositorio). Sobre esa base, el equipo aplica un pipeline en dos etapas. La primera es un ajuste supervisado (SFT) con datos de manipulación del benchmark LIBERO-Pro, que ya eleva la tasa de éxito media del 1,8 % al 57,8 %. La segunda etapa es un entrenamiento con GRPO (Group Relative Policy Optimization) multi-turno, implementado en su framework LiteHarness, donde el modelo interactúa con el entorno durante varios pasos, recibe recompensas basadas en el éxito de la tarea y optimiza su política de acción.

La innovación principal es el enfoque agéntico: el VLM no emite una acción única, sino que opera en un bucle de percepción-razonamiento-acción, lo que le permite corregir errores intermedios y planificar secuencias largas. El entrenamiento se realiza sobre las ocho suites de LIBERO-Pro (combinaciones de tarea y swap: Spatial, Object, Goal y Long), con un total de 800 episodios de evaluación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas adicionales como DPO.

## Capacidades

- Control de manipulación robótica: genera acciones motoras a partir de instrucciones en lenguaje natural e imágenes de la escena, evaluado en el simulador LIBERO-Pro.
- Razonamiento multi-turno: el entrenamiento con GRPO multi-turno le permite encadenar varios pasos de percepción y acción dentro de un mismo episodio.
- Comprensión visuolingüística: al derivar de un VLM, procesa entradas conjuntas de imagen y texto.
- Planificación de tareas de horizonte largo: la suite Long de LIBERO-Pro mide su capacidad para completar secuencias extendidas de manipulación.
- Adaptación a variaciones de escena: las suites Swap evalúan su robustez ante cambios en la disposición de objetos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de investigación en manipulación: el checkpoint sirve como referencia reproducible para comparar nuevas políticas de RL sobre LIBERO-Pro, ejecutando las 800 episodios del split `clean_eval` con el script oficial.
- Desarrollo de políticas agénticas para robots: equipos que investigan bucles percepción-acción pueden partir de este modelo y adaptarlo a sus propios entornos simulados, aprovechando que ya ha aprendido a corregir errores intermedios.
- Generación de datos sintéticos de manipulación: el modelo puede actuar como política experta en simulación para generar trayectorias etiquetadas que alimenten el entrenamiento de modelos más pequeños.
- Estudio de técnicas de RL para VLMs: permite analizar el efecto de GRPO multi-turno frente a SFT puro, con una diferencia medida de 15,5 puntos porcentuales en la tasa de éxito media.
- Benchmarking de frameworks de evaluación robótica: útil para validar la integración de LiteHarness con otros modelos o para comparar implementaciones de LIBERO-Pro.
- Prototipado de asistentes robóticos en simulación: antes de trasladar una política a hardware real, el modelo permite probar instrucciones en lenguaje natural sobre escenas simuladas y medir la tasa de éxito por suite.
- Investigación en robustez ante cambios de dominio: las suites Swap permiten estudiar cómo generaliza el modelo cuando cambian objetos o disposiciones respecto al entrenamiento.

## Benchmarks y rendimiento

Resultados en LIBERO-Pro con LiteHarness, sobre 800 episodios (8 suites Task/Swap). Los valores T/S indican Task/Swap en porcentaje de éxito.

| Etapa | Spatial (T/S) | Object (T/S) | Goal (T/S) | Long (T/S) | Media |
|---|---|---|---|---|---|
| Base (Qwen3.5-9B) | 1,0 / 1,0 | 2,0 / 0,0 | 5,0 / 5,0 | 0,0 / 0,0 | 1,8 % |
| SFT | 77,0 / 71,0 | 86,0 / 79,0 | 52,0 / 49,0 | 19,0 / 29,0 | 57,8 % |
| RoboHarness-RL | 95,0 / 81,0 | 86,0 / 86,0 | 83,0 / 71,0 | 42,0 / 42,0 | 73,3 % |

No se han publicado resultados de benchmarks en la información disponible más allá de LIBERO-Pro (no hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de visión general).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16 (18,8 GB de repositorio) se necesitan aproximadamente 19-20 GB de VRAM solo para los pesos, más memoria para el contexto visual y las activaciones; en cuantización de 8 bits cabría en torno a 10-11 GB y en 4 bits alrededor de 6-7 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para inferencia en fp16 sin compromisos; una RTX 4090 (24 GB) puede alojar los pesos en fp16 pero con margen ajustado para contextos largos.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti; no se garantiza en GPUs de 8 GB.
- Opciones de despliegue: el flujo oficial usa el paquete `roboharness_rl` con el entorno LiteHarness (`LITEHARNESS_ENV=libero`) y descarga vía `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; dependen del simulador LIBERO-Pro y del bucle multi-turno, no solo del modelo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, la comparativa más directa es con su propio modelo base y con la etapa SFT del mismo pipeline:

| Modelo | Parámetros | Contexto | LIBERO-Pro (media) | Licencia |
|---|---|---|---|---|
| Qwen3.5-9B (base) | 9,4 B | no disponible | 1,8 % | licencia Qwen3.5 |
| RoboHarness-RL SFT | 9,4 B | no disponible | 57,8 % | Apache 2.0 |
| RoboHarness-RL (GRPO) | 9,4 B | no disponible | 73,3 % | Apache 2.0 |

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para LIBERO-Pro; su rendimiento fuera de ese simulador o en robots reales no está validado en la información disponible.
- Riesgo de sobreajuste al benchmark: la evaluación se realiza sobre las mismas suites empleadas en el entrenamiento, sin datos de generalización a otros entornos.
- Brecha Task/Swap: en Spatial y Goal el rendimiento cae entre 12 y 14 puntos al pasar de Task a Swap, lo que indica sensibilidad a cambios en la disposición de objetos.
- Suite Long limitada: con un 42 % de éxito en ambas variantes, las tareas de horizonte largo siguen siendo un punto débil.
- Idiomas y contexto no documentados: no se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingües o con entradas extensas.
- Sesgos: no se documentan análisis de sesgos en la model card; al derivar de un VLM generalista, puede heredar sesgos de los datos de preentrenamiento de Qwen3.5.
- Alucinación: en un contexto de robótica, el riesgo se traduce en acciones plausibles pero incorrectas; el bucle multi-turno mitiga parcialmente el problema, pero no lo elimina.
- Licencia: el checkpoint es Apache 2.0, pero los pesos base quedan sujetos a la licencia de Qwen3.5; conviene revisar sus términos para uso comercial.
- Madurez: 55 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (noviembre de 2026) sin validación comunitaria extensa.
- Dependencia del harness: la evaluación requiere clonar el repositorio, instalar el paquete y configurar LiteHarness, lo que añade complejidad frente a un modelo puramente textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoboHarness-RL/RoboHarness-RL-Qwen3.5-9B-LIBERO-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2611.32016
- Página del proyecto: https://aim-uofa.github.io/RoboHarness-RL/
- Código: https://github.com/aim-uofa/RoboHarness-RL
