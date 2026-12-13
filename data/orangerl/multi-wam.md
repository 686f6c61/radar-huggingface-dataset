# Orangerl/multi-wam

## Resumen

Multi-WAM es un modelo de mundo (world model) orientado a robótica, desarrollado por el usuario Orangerl y publicado en Hugging Face bajo el identificador `Orangerl/multi-wam`. El modelo combina un componente de predicción de mundo visual ("World") con un componente de política de acción ("Action"), entrenados de forma conjunta sobre el simulador RoboTwin 2.0, con el objetivo de modelar la dinámica de escenas robóticas multi-vista y generar acciones de manipulación a partir de observaciones sincronizadas de tres cámaras.

La arquitectura se apoya en un backbone Qwen3-VL-2B-Instruct congelado, junto con un códec de latentes visuales (también congelado) y dos módulos entrenables: World y Action. El entrenamiento se realizó sobre 50 tareas de RoboTwin 2.0, con 26.950 episodios de entrenamiento (limpios y aleatorizados), tres vistas sincronizadas, imágenes y acciones muestreadas a 20 Hz y latentes del códec a 10 Hz. El repositorio ocupa 831,3 GB, lo que refleja que contiene checkpoints completos, entornos empaquetados, vídeos de evaluación y artefactos de reproducción.

El modelo es relevante en el contexto de la investigación en world models para robótica, donde se busca que un sistema aprenda simultáneamente a predecir la evolución del entorno y a actuar sobre él. No obstante, conviene subrayar que la model card es explícita sobre el estado del proyecto: se trata de un handoff de investigación reproducible, con resultados parciales, componentes incompletos (exportación v2, runtime, adaptador y equivalencia final con pesos reales de Qwen pendientes) y sin nuevos pesos, puntuaciones v2 ni ejecuciones en GPU reclamadas en la última entrega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model híbrido: backbone Qwen3-VL-2B-Instruct congelado + códec de latentes visuales congelado + módulos World y Action entrenables |
| Parametros totales | no disponible (no se detalla el recuento; el backbone base es Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no se especifican; el backbone Qwen3-VL es multilingüe, pero el modelo está orientado a robótica) |
| Licencia | other (licencia personalizada, sin detalle de términos en la información disponible) |
| Formato de pesos | no disponible (checkpoints PyTorch; el repo incluye entornos empaquetados y artefactos de reproducción) |

## Arquitectura y entrenamiento

Multi-WAM se estructura como un sistema de dos cabezas entrenables sobre un backbone multimodal congelado. El backbone es Qwen3-VL-2B-Instruct, que aporta representaciones visión-lenguaje; el códec de latentes visuales (identificado como "codec step 125000") comprime las observaciones a latentes a 10 Hz. Sobre esta base se entrenan dos módulos: World, que modela la dinámica visual del entorno, y Action, que genera las acciones de manipulación. El entrenamiento conjunto se realizó sobre RoboTwin 2.0, con 50 tareas, 26.950 episodios (limpios y aleatorizados), tres vistas sincronizadas y acciones e imágenes muestreadas a 20 Hz.

El entrenamiento se llevó a cabo en configuraciones de 4 y 8 GPUs. La continuación de octubre de 2026 usó 8 GPUs con batch 15 por GPU y batch global de 120. Los checkpoints históricos incluyen el paso 17.700 (8 rangos, con optimizador, scheduler, sampler y RNG), el paso 25.000 y el paso 30.181 (8 GPUs), y el checkpoint conjunto final de 4 GPUs en el paso 6.563. La evaluación oficial del paso 6.563 con entrada compatible con BGR alcanzó un 72,09 % sobre los 100 casos tarea/dominio. Un resultado anterior de bucle cerrado sobre el paso 12.531 midió 4.437/9.600 = 46,22 % sobre 96 de 100 grupos tarea-dominio completados, cifra que la propia model card advierte que no es un número completo comparable a C2C/C2R de artículo. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de dinámica visual de escenas robóticas multi-vista (módulo World).
- Generación de acciones de manipulación robótica a partir de observaciones sincronizadas de tres cámaras (módulo Action).
- Modelado conjunto mundo-acción sobre el simulador RoboTwin 2.0.
- Procesamiento de latentes visuales a 10 Hz y de imágenes/acciones a 20 Hz.
- Aprovechamiento de las capacidades visión-lenguaje del backbone Qwen3-VL-2B-Instruct (congelado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada del modelo.
- Capacidades multilingües: no disponible (no se declaran).
- Capacidades especiales (thinking mode, visión, audio): visión multi-cámara en el contexto robótico; no se declaran otras.

## Casos de uso

- Investigación en world models para robótica: el modelo permite estudiar cómo un sistema aprende conjuntamente a predecir la evolución visual del entorno y a generar acciones, usando RoboTwin 2.0 como banco de pruebas reproducible.
- Manipulación robótica en simulación: sirve para entrenar y evaluar políticas de acción en 50 tareas de RoboTwin 2.0 con tres vistas sincronizadas, lo que resulta adecuado para experimentos de imitación y planificación.
- Reproducción de experimentos: los artefactos de release (checkpoints, manifiestos, scripts de restauración, checksums y vídeos de evaluación) permiten reconstruir el pipeline y verificar resultados en un clúster con GPU NVIDIA y renderizador Vulkan.
- Estudio de evaluación en bucle cerrado: los resultados reportados (72,09 % en el paso 6.563 y 46,22 % en el paso 12.531) permiten analizar la brecha entre evaluación parcial y benchmark completo.
- Base para investigación en modelos multi-vista: la combinación de tres cámaras y latentes a 10 Hz es útil para estudiar representaciones espacio-temporales en robótica.
- Docencia y formación en IA robótica: el handoff reproducible, con tests de CPU y guías de restauración, facilita que estudiantes reproduzcan un pipeline de entrenamiento conjunto mundo-acción.
- Desarrollo de pipelines de evaluación: las herramientas de mini-eval retenidas y los scripts de verificación permiten construir flujos de evaluación controlados antes de lanzar entrenamientos completos.

## Benchmarks y rendimiento

| Evaluación | Checkpoint | Resultado | Notas |
|---|---|---|---|
| Evaluación oficial completa (entrada BGR) | step 6563 (4 GPUs) | 72,09 % sobre 100 casos tarea/dominio | Resultado oficial del release 2026-11-05 |
| Bucle cerrado | step 12531 | 4.437/9.600 = 46,22 % sobre 96/100 grupos tarea-dominio completados | La model card advierte que no es un número completo comparable a C2C/C2R |
| Tests de CPU | release 2026-12-08 | 130 tests superados | Restauración independiente verificada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica explícitamente que no se reclaman nuevos pesos, puntuación v2 ni ejecución en GPU en la última entrega.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone es Qwen3-VL-2B-Instruct, pero el sistema completo incluye códec y módulos World/Action, y el repo de 831,3 GB sugiere checkpoints y entornos empaquetados de gran tamaño.
- GPU recomendadas: el entrenamiento documentado usó configuraciones de 4 y 8 GPUs; la evaluación single-GPU de RoboTwin se documentó en el bring-up del 2026-10-18. No se especifican modelos concretos (A100, H100, RTX 4090).
- ¿Cabe en GPU consumer? no disponible.
- Opciones de despliegue: el pipeline se basa en PyTorch y en un entorno conda empaquetado (`conda/envs/mira`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos adicionales: driver NVIDIA compatible y renderizador Vulkan para el entorno de evaluación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros world models para robótica ni con políticas de manipulación comparables, y no se detallan parámetros totales que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Estado de investigación incompleto: la model card indica que la exportación/runtime/adaptador v2, la equivalencia final con pesos reales de Qwen y las salidas de datos limpiados siguen pendientes; no se reclaman nuevos pesos ni puntuación v2.
- Resultados parciales: la cifra de 46,22 % corresponde a 96 de 100 grupos y a un checkpoint antiguo (step 12531); no debe tratarse como benchmark oficial completo.
- Dependencia de datos externos: los datos crudos de RoboTwin no están empaquetados y deben descargarse por separado.
- Compatibilidad de entrada: el checkpoint BGR del paso 6.563 no debe evaluarse con el modo de entrada RGB más reciente.
- Licencia "other": no se detallan los términos; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Idiomas: no se declaran capacidades multilingües; el modelo está orientado a robótica, no a texto general.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de dinámica visual y acción, los errores se manifestarían como predicciones físicamente inconsistentes o acciones fallidas.
- Reproducibilidad: requiere configuración de proxy y credenciales propias (SwanLab/HF); los helpers de descarga solo preservan el proxy permitido del workspace.
- Tamaño del repo: 831,3 GB implica requisitos de almacenamiento y ancho de banda considerables para la restauración.

## Enlaces

- Hugging Face: https://huggingface.co/Orangerl/multi-wam
- Pipeline v2 (release 2026-12-08): `release-20261208/source/workspace_joint/docs/PIPELINE_V2_STATUS.md`
- Trabajo pendiente v2: `release-20261208/source/workspace_joint/docs/V2_REMAINING_WORK.md`
- Evidencia de decisiones (Claude): `release-20261208/source/workspace_joint/docs/CLAUDE_DECISIONS_20261208.md`
- Instrucciones de restauración: `release-20261208/REPRODUCE.md`
- Release histórico 2026-11-05: `release-20261105/README.md`
- Bring-up de evaluación 2026-10-18: `PROGRESS_20261018.md`
- Guía de progreso y reproducción 2026-10-14: `PROGRESS_20261014.md`
- Skill de continuación: `skills/multi-wam-joint-continue/SKILL.md`
- Manifiesto del release 2026-10-14: `release-20261014/RELEASE_MANIFEST.json`
- Checksums: `release-20261014/SHA256SUMS`
- Informe de progreso 2026-10-10: `PROGRESS_20261010.md`
- Resumen histórico 2026-09-02: `PROGRESS_20260902.md`
