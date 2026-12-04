# tencent/Hy-Embodied-Apexio-1.0-s-umt5

## Resumen

Hy-Embodied-Apexio-1.0-s-umt5 es el núcleo PerAction preentrenado del modelo Hy-Embodied-Apexio-1.0 (Hy-Apexio), desarrollado conjuntamente por Tencent Robotics X, Futian Laboratory y Tencent Hy Team. Se trata de un modelo de robótica encarnada ("embodied AI") diseñado como punto de partida para el postentrenamiento en robots concretos, no como un modelo de lenguaje de propósito general. Su espacio de estados y acciones es un vector de 100 dimensiones de cuerpo completo denominado pose100, compartido por todas las morfologías usadas durante el preentrenamiento.

La arquitectura combina un núcleo PerAction de tipo Mixture-of-Transformers (anchura 1024, profundidad 28, 16 cabezas) con tres expertos (Percepción, Acción y Predicción) y un codificador de texto UMT5-small con vocabulario recortado a 32k tokens. El modelo cuenta con aproximadamente 1.216 millones de parámetros totales en safetensors, y el núcleo PerAction declara 1.46B de parámetros con una latencia de acción de 17,5 ms en el tier "s". La variante aquí descrita emplea el codificador UMT5-small-trim32k entrenado (no congelado), a diferencia de las variantes nano y m que lo mantienen congelado.

Su relevancia radica en que estandariza la interfaz entre instrucción en lenguaje natural y control motor de cuerpo completo, permitiendo reutilizar un mismo núcleo preentrenado y recortarlo después a la morfología de un robot específico mediante la herramienta `apexio-peraction checkpoint init`. Está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + codificador UMT5-small-trim32k (Cognition-Sys1) |
| Parametros totales | 1.216.584.925 (safetensors); núcleo PerAction: 1.46B |
| Parametros activos | no disponible (no es MoE clásico; son expertos por función: Percepción, Acción, Predicción) |
| Longitud de contexto | no disponible (vocabulario de texto recortado a 32k tokens; no se especifica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (el codificador es UMT5-small, multilingüe por diseño, pero la model card no detalla idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4); configuración YAML; tokenizer y vocab_map.npy en subdirectorio |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers con anchura 1024 y profundidad 28 (16 cabezas de atención), que integra tres expertos especializados con multiplicadores de FFN de 4, 6 y 2 para Percepción, Acción y Predicción respectivamente. El módulo Cognition-Sys1 es un codificador UMT5-small con vocabulario recortado a 32k tokens (35M de parámetros), leído mediante un pool Perceiver de profundidad 2 sobre la instrucción en bruto. En esta variante el codificador está entrenado (con embedding de vocabulario congelado y tasa de aprendizaje de 0,1x), y sus tokens de objetivo se cachean fuera del bucle de control, lo que reduce la latencia en inferencia.

El modelo se entrena desde cero sobre el espacio de estados-acciones pose100 de 100 dimensiones de cuerpo completo, compartido por todas las morfologías de preentrenamiento. El proceso de uso previsto es en dos fases: primero se recortan las proyecciones de 100 dimensiones a la morfología del robot destino (`apexio-peraction checkpoint init --embodiment`), y después se realiza postentrenamiento con demostraciones en formato LeRobot v3. La model card menciona flow-matching como técnica asociada y una receta de postentrenamiento basada en RoboTwin 2.0. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones motoras de cuerpo completo en un espacio de 100 dimensiones (pose100) a partir de instrucciones en lenguaje natural.
- Percepción visual integrada mediante un codificador DINOv3 (repositorio con acceso restringido que requiere autenticación en Hugging Face).
- Codificación de instrucciones textuales mediante UMT5-small, con pool Perceiver para extraer objetivos.
- Predicción de estados futuros a través del experto de Predicción del Mixture-of-Transformers.
- Interfaz de agente encarnado "always-on" orientada a operaciones interactivas.
- Adaptación a morfologías de robot distintas mediante recorte de proyecciones y postentrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-step en el sentido de LLM: no disponible (el concepto de agente aquí es encarnado, no conversacional).
- Capacidades multilingües explícitas: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Postentrenamiento en robots manipuladores de laboratorio: se parte de este checkpoint preentrenado, se recorta el espacio pose100 a la morfología del robot (por ejemplo, `robotwin_joint14`) y se ajusta con demostraciones LeRobot v3, reduciendo el coste frente a entrenar desde cero.
- Manipulación bimanual con instrucciones en lenguaje natural: el codificador UMT5-small convierte una orden textual en tokens de objetivo que guían al experto de Acción, adecuado para tareas de pick-and-place o ensamblaje.
- Control de cuerpo completo en robots humanoides: el espacio pose100 está pensado para morfologías de cuerpo completo, lo que permite reutilizar el preentrenamiento en plataformas con muchos grados de libertad.
- Investigación en world models para robótica: el experto de Predicción permite modelar la evolución del estado, útil para planificación y evaluación de políticas antes de ejecutarlas en hardware real.
- Evaluación comparativa en entornos simulados tipo RoboTwin 2.0: la receta de postentrenamiento documentada facilita reproducir experimentos y comparar variantes del modelo (nano, s, m) con distintas cabezas cognitivas.
- Despliegue en lazo de control de baja latencia: la latencia de acción declarada de 17,5 ms en el tier "s" y el cacheo de los tokens de objetivo fuera del bucle de control lo hacen apto para control reactivo en tiempo real.
- Prototipado de interfaces instrucción-acción: sirve como referencia de la interfaz Cognition-Sys1 para equipos que quieran integrar un codificador de texto propio (variantes con HY-Embodied-0.5 o RynnBrain1.1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta la latencia de acción por tier (17,5 ms para el tier "s"), sin métricas de éxito en tareas, MMLU, HumanEval ni GSM8K, que por otra parte no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.216 millones de parámetros en bf16, los pesos ocupan aproximadamente 2,4 GB; el repositorio completo pesa 2,6 GB. Conviene reservar VRAM adicional para el codificador DINOv3, el tokenizer y los buffers de activación.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), así como en A100, H100 o L40S para entrenamiento y postentrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM para inferencia en bf16, aunque no hay confirmación oficial.
- Opciones de despliegue: el paquete oficial `apexio-peraction` (instalable con `pip install -e "packages/apexio-peraction[train]"`), con carga vía `PerActionCore.from_pretrained` en PyTorch con dtype bfloat16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no encajan con un modelo de robótica.
- Latencia y throughput: latencia de acción declarada de 17,5 ms para el tier "s". Throughput no disponible.
- Requisito adicional: el codificador DINOv3 es un repositorio con acceso restringido, por lo que es necesario autenticarse con una cuenta autorizada por Meta (`hf auth login`).

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-s-umt5 (este) | s | UMT5-small-trim32k (entrenado) | 1.46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | UMT5-small-trim32k (congelado) | 0.47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-umt5 | m | UMT5-small-trim32k (congelado) | 3.26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1.46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1.46B | 17,5 ms | Apache-2.0 |

No se dispone de información sobre modelos comparables de otros desarrolladores en la misma categoría de world models encarnados con espacio de acción unificado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto conversacional ni responde a preguntas generales; su salida son acciones y predicciones en el espacio pose100.
- Requiere postentrenamiento obligatorio: el propio núcleo está pensado como punto de partida; las cabezas de lectura se inicializan desde cero y el modelo sin ajuste no es directamente operativo en un robot.
- Dependencia de una morfología concreta: es necesario recortar las proyecciones de 100 dimensiones a la morfología del robot destino antes de usarlo.
- Dependencia de un repositorio con acceso restringido (DINOv3) que exige autorización de Meta, lo que puede bloquear el despliegue.
- Sesgos conocidos: no disponible; no se documentan análisis de sesgo para este modelo.
- Riesgo de alucinación: no disponible en el sentido de LLM, pero existe riesgo de predicciones de acción erróneas fuera de la distribución de entrenamiento, sin que la model card cuantifique este extremo.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe verificarse la licencia del codificador DINOv3 y del tokenizer UMT5, que son componentes de terceros con condiciones propias.
- Ausencia de benchmarks publicados: no hay métricas de éxito en tareas que permitan estimar el rendimiento real antes de invertir en postentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Colección de modelos Hy-Embodied-Apexio-1.0: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Repositorio de código en GitHub: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Guía de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Variante nano con UMT5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Variante m con UMT5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Variante s con HY-Embodied-0.5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Variante s con RynnBrain1.1: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Variante m postentrenada en RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
