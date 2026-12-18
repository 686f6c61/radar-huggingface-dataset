# tencent/Hy-Embodied-Apexio-1.0-m-hy05

## Resumen
Hy-Embodied-Apexio-1.0-m-hy05 es un modelo de IA encarnada (embodied AI) desarrollado por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. Se trata del núcleo PerAction preentrenado de la familia Hy-Embodied-Apexio-1.0, en su variante de tamaño medio ("m") con HY-Embodied-0.5 como sistema de cognición (Cognition-Sys1). El modelo está diseñado para robótica y modelado del mundo, y se entrena desde cero sobre un espacio de estado-acción de cuerpo completo de 100 dimensiones denominado pose100, compartido por todas las encarnaciones de preentrenamiento.

El modelo resuelve el problema de disponer de un punto de partida genérico para el post-entrenamiento en robots concretos: en lugar de entrenar desde cero para cada plataforma, se parte de este checkpoint, se recorta ("slice") a la morfología del robot objetivo mediante la herramienta `apexio-peraction checkpoint init` y se post-entrena con demostraciones en formato LeRobot v3. Su relevancia radica en que combina un núcleo de acción de arquitectura Mixture-of-Transformers con un modelo de visión-lenguaje (VLM) que actúa como sistema cognitivo, logrando una latencia de acción de 28,1 ms con 3,26B de parámetros en el núcleo PerAction.

La arquitectura emplea flow matching y un espacio de representación pose100, con un total de 6.767.458.232 parámetros en los pesos completos según los metadatos del Hub. El modelo se distribuye bajo licencia Apache-2.0 (con una licencia comunitaria adicional de Tencent HY derivada de HY-Embodied-0.5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) con expertos de Perception / Action / Prediction; núcleo PerAction (width 1664 x depth 28, 26 cabezas, multiplicadores FFN 4/6/2) + Cognition-Sys1 (HY-Embodied-0.5 MoT VLM) |
| Parametros totales | 6.767.458.232 (pesos completos según metadatos del Hub) |
| Parametros activos | 3,26B en el núcleo PerAction; Cognition-Sys1: 4B totales, 2,2B activos (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16, format_version 4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE_Tencent_HY, licencia comunitaria derivada de HY-Embodied-0.5) |
| Formato de pesos | safetensors (bf16, format_version 4) |

## Arquitectura y entrenamiento
El núcleo PerAction es un Mixture-of-Transformers de anchura 1664 y profundidad 28 con 26 cabezas de atención, que integra tres tipos de expertos: Perception, Action y Prediction, con multiplicadores de FFN de 4, 6 y 2 respectivamente. Este núcleo suma 3,26B de parámetros. El sistema cognitivo Cognition-Sys1 es el VLM HY-Embodied-0.5, un MoT con 4B de parámetros totales y 2,2B activos, que se lee como 32 tokens de registro en secuencia ("in-sequence register tokens"). Durante el entrenamiento, el embedding de vocabulario de Cognition-Sys1 permanece congelado y se aplica una tasa de aprendizaje de 0,1x; sus tokens de objetivo se cachean fuera del bucle de control.

El modelo se entrena desde cero sobre el espacio de estado-acción pose100 de 100 dimensiones, compartido por todas las encarnaciones de preentrenamiento. Utiliza flow matching como paradigma de generación de acciones. El checkpoint se distribuye como punto de partida para post-entrenamiento: el flujo recomendado recorta las proyecciones de 100 dimensiones a la morfología del robot objetivo (por ejemplo, `robotwin_joint14`) y luego se post-entrena con demostraciones LeRobot v3, inicializando las cabezas de lectura ("readout") desde cero. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset en la documentación proporcionada.

## Capacidades
- Generación de acciones robóticas en el espacio pose100 de cuerpo completo (100 dimensiones).
- Percepción visual integrada mediante el codificador DINOv3 (repositorio con acceso restringido que requiere autenticación).
- Razonamiento cognitivo de alto nivel mediante Cognition-Sys1 (HY-Embodied-0.5 VLM), con tokens de objetivo cacheados fuera del bucle de control.
- Modelado del mundo (world model): el experto Prediction sugiere capacidad de predicción de estados futuros.
- Control en bucle cerrado con latencia de acción de 28,1 ms.
- Soporte de post-entrenamiento para morfologías de robot personalizadas mediante recorte de proyecciones.
- Integración con el ecosistema LeRobot v3 para datos de demostración.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Post-entrenamiento de robots manipuladores: partir del checkpoint preentrenado, recortar las proyecciones pose100 a la morfología del robot (por ejemplo, `robotwin_joint14`) y post-entrenar con demostraciones LeRobot v3, reduciendo el coste frente a entrenar desde cero.
- Manipulación bimanual o de cuerpo completo: el espacio pose100 de 100 dimensiones cubre el cuerpo completo, lo que permite controlar robots con múltiples articulaciones y extremidades desde un único punto de partida.
- Benchmarking en entornos simulados: el checkpoint post-entrenado `Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin` sirve para evaluar políticas en RoboTwin 2.0 con la receta de post-entrenamiento incluida en el repositorio.
- Investigación en modelos del mundo: el experto Prediction y la arquitectura MoT permiten estudiar la predicción de estados futuros en tareas de interacción física.
- Control de robots con requisitos de baja latencia: con 28,1 ms de latencia de acción, es adecuado para bucles de control en tiempo real en tareas de manipulación interactiva.
- Desarrollo de agentes encarnados con percepción continua: el diseño "always-on" y el sistema cognitivo con tokens de objetivo cacheados permiten operar en modo perceptual continuo sin recalcular el razonamiento de alto nivel en cada paso de control.
- Selección de variante por presupuesto de cómputo: la familia incluye variantes nano (0,47B, 7,8 ms) y s (1,46B, 17,5 ms) para escenarios con restricciones de hardware, y la variante m (3,26B, 28,1 ms) para mayor capacidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 13,6 GB en bf16 (pesos completos de 6,77B parámetros). En bf16 se estiman aproximadamente 14 GB de VRAM para los pesos; no se dispone de datos de cuantización publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño (13,6 GB en bf16), el modelo es desplegable en GPUs con al menos 16 GB de VRAM en bf16; las variantes nano y s de la familia reducen este requisito.
- Cabe en GPU de consumo: previsiblemente en GPUs con 16 GB o más en bf16, aunque no se confirma en la documentación.
- Opciones de despliegue: el paquete `apexio-peraction` del repositorio de GitHub (instalación con `pip install -e "packages/apexio-peraction[train]"`); carga mediante `PerActionCore.from_pretrained` en PyTorch con dtype bfloat16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de acción de 28,1 ms para la variante m (7,8 ms para nano, 17,5 ms para s). El throughput no está disponible.
- Requisito adicional: el codificador DINOv3 es un repositorio con acceso restringido que requiere iniciar sesión con una cuenta autorizada por Meta (`hf auth login`).

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Params PerAction | Latencia de acción | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 (este) | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-umt5 | m | UMT5-small-trim32k (congelado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias
- Es un checkpoint preentrenado, no un modelo listo para producción: requiere post-entrenamiento sobre la morfología del robot objetivo antes de su uso real.
- Las cabezas de lectura ("readout") se inicializan desde cero en el post-entrenamiento, por lo que el rendimiento inicial tras el recorte no está garantizado.
- El codificador DINOv3 es un repositorio con acceso restringido (gated) que exige autorización de Meta, lo que puede bloquear el despliegue en entornos sin acceso concedido.
- La licencia Apache-2.0 se acompaña de la Tencent HY Community License (derivada de HY-Embodied-0.5) y un fichero NOTICE obligatorio; es necesario revisar sus restricciones para uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- No se han publicado benchmarks que permitan comparar el rendimiento con alternativas.
- La latencia de 28,1 ms corresponde a la variante m; las variantes nano y s ofrecen menor latencia a costa de capacidad.
- El modelo está orientado a robótica y modelado del mundo, no a tareas generales de texto o generación de código.

## Enlaces
- Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Colección de modelos Hy-Embodied-Apexio-1.0: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Paper (arXiv): https://arxiv.org/abs/2612.13810
- Código (GitHub): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Documentación de post-entrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Página del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Variante nano-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Variante s-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Variante s-rynn1.1: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Variante nano-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Variante s-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Variante m-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Variante m-hy05-RoboTwin (post-entrenada): https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
