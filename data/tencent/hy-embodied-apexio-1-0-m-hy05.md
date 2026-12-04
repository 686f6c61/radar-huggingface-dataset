# tencent/Hy-Embodied-Apexio-1.0-m-hy05

## Resumen

Hy-Embodied-Apexio-1.0-m-hy05 es el núcleo PerAction preentrenado del tier `m` de la familia Hy-Embodied-Apexio-1.0, un sistema de IA encarnada (embodied AI) desarrollado por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. El modelo resuelve el problema del control motor de robots de cuerpo completo: dado un objetivo y observaciones perceptivas, predice acciones en un espacio de estado-acción unificado de 100 dimensiones denominado `pose100`, compartido por todos los cuerpos robóticos usados en el preentrenamiento.

La arquitectura combina dos componentes: un núcleo PerAction basado en Mixture-of-Transformers de 3,26B parámetros (anchura 1664, profundidad 28, 26 cabezas) con expertos separados de percepción, acción y predicción, y un módulo Cognition-Sys1 basado en el VLM MoT HY-Embodied-0.5 (4B totales, 2,2B activos) que aporta tokens de objetivo leídos como 32 tokens de registro en secuencia. El checkpoint completo suma 6.767.458.232 parámetros en safetensors bf16.

Es relevante porque no es un modelo listo para usar en producción: es un punto de partida para postentrenamiento. El flujo previsto consiste en recortar las proyecciones de 100 dimensiones al cuerpo del robot objetivo mediante `apexio-peraction checkpoint init` y postentrenar con demostraciones en formato LeRobot v3. La licencia es Apache-2.0, aunque incorpora componentes bajo la Tencent HY Community License derivada de HY-Embodied-0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + VLM MoT Cognition-Sys1 |
| Parametros totales | 6.767.458.232 (3,26B PerAction + 4B Cognition-Sys1, 2,2B activos) |
| Parametros activos | 2,2B en Cognition-Sys1 (MoE); PerAction no es MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con LICENSE_Tencent_HY para componentes derivados de HY-Embodied-0.5) |
| Formato de pesos | safetensors (bf16, format_version 4) |
| Dimension del PerAction core | Anchura 1664 x profundidad 28, 26 cabezas |
| Expertos PerAction | Percepcion / Accion / Prediccion con multiplicadores FFN 4 / 6 / 2 |
| Espacio de accion | pose100 (100-D cuerpo completo) |
| Latencia de accion | 28,1 ms |
| Tamano del repo | 13,6 GB |

## Arquitectura y entrenamiento

El núcleo PerAction emplea una arquitectura Mixture-of-Transformers con tres expertos diferenciados (percepción, acción y predicción) que comparten un transformer de anchura 1664 y profundidad 28 con 26 cabezas de atención. Los multiplicadores FFN de 4, 6 y 2 para cada experto respectivamente implican que el experto de acción tiene la mayor capacidad de cómputo, seguido de percepción y predicción. El modelo se entrena desde cero sobre el espacio de estado-acción `pose100` de 100 dimensiones, que unifica la representación de todos los cuerpos robóticos usados durante el preentrenamiento.

El módulo Cognition-Sys1 es el VLM HY-Embodied-0.5, un transformer de mezcla de expertos con 4B parámetros totales y 2,2B activos. Se lee como 32 tokens de registro insertados en la secuencia, y sus tokens de objetivo se cachean fuera del bucle de control, lo que reduce la latencia en inferencia. Durante el entrenamiento, el embedding de vocabulario del VLM permanece congelado y se aplica una tasa de aprendizaje de 0,1x. El encoder visual DINOv3 es un repositorio con acceso restringido que requiere autenticación y concesión de permiso por parte de Meta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Predicción de acciones motoras de cuerpo completo en un espacio de 100 dimensiones (`pose100`) a partir de observaciones perceptivas.
- Percepción visual multimodal mediante el encoder DINOv3 y el VLM Cognition-Sys1.
- Modelado de mundo (world model) con un experto de predicción dedicado que anticipa estados futuros.
- Generación de objetivos mediante el VLM, con tokens de objetivo cacheados fuera del bucle de control.
- Adaptación a cuerpos robóticos arbitrarios mediante recorte de proyecciones (`--embodiment`).
- Postentrenamiento con demostraciones en formato LeRobot v3 para especialización en tareas concretas.
- Inferencia de baja latencia: 28,1 ms por acción en el tier `m`.
- No se especifican capacidades de tool calling, agentes multi-paso ni soporte multilingüe en la información disponible.

## Casos de uso

- **Postentrenamiento para brazos robóticos de 14 articulaciones**: el modelo sirve como inicialización para robots tipo RoboTwin 2.0 (`robotwin_joint14`); se recortan las proyecciones de 100 dimensiones al cuerpo objetivo y se ajusta con demostraciones, aprovechando que el preentrenamiento ya ha visto múltiples morfologías.
- **Manipulación bimanual en laboratorio**: el espacio `pose100` cubre cuerpo completo, por lo que el modelo puede inicializar políticas para tareas que requieren coordinación de dos brazos y torso, reduciendo el número de demostraciones necesarias frente a entrenar desde cero.
- **Investigación en modelos de mundo para robótica**: el experto de predicción permite evaluar la capacidad del modelo de anticipar estados futuros, útil para planificación basada en modelo y para estudiar la calidad de las representaciones latentes.
- **Despliegue en robots con restricciones de latencia**: los 28,1 ms por acción del tier `m` permiten bucles de control a frecuencias del orden de decenas de hercios; para latencias menores existen los tiers `s` (17,5 ms) y `nano` (7,8 ms) de la misma familia.
- **Ablación de componentes cognitivos**: la familia ofrece variantes con Cognition-Sys1 basado en HY-Embodied-0.5, RynnBrain1.1-2B o UMT5-small-trim32k (congelado o entrenado), lo que permite estudiar el impacto del módulo de cognición en el rendimiento motor con el mismo núcleo PerAction.
- **Generación de datos sintéticos de trayectorias**: el modelo puede usarse para producir rollouts en simulación que sirvan como datos aumentados antes del ajuste fino con demostraciones reales.
- **Evaluación comparativa de morfologías**: al compartir el espacio `pose100`, un mismo checkpoint preentrenado puede recortarse a distintos cuerpos, facilitando estudios de transferencia entre robots.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada en bf16**: el checkpoint completo tiene 6.767.458.232 parámetros; a 2 bytes por parámetro son aproximadamente 13,5 GB de pesos, más activaciones y el encoder DINOv3. Se recomienda al menos 24 GB de VRAM para inferencia y bastante más para postentrenamiento.
- **GPU recomendadas**: para postentrenamiento, el ejemplo oficial usa `torchrun --nproc_per_node 8`, lo que sugiere un nodo de 8 GPU (A100/H100). Para inferencia, una RTX 4090 (24 GB) o A100/H100 son opciones razonables.
- **Consumer GPU**: cabe en GPUs de 24 GB en bf16 para inferencia del núcleo; el postentrenamiento con 8 procesos no es viable en hardware de consumo.
- **Opciones de despliegue**: el paquete oficial `apexio-peraction` (`pip install -e "packages/apexio-peraction[train]"`), con carga vía `PerActionCore.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no encajan con un modelo de robótica.
- **Latencia**: 28,1 ms por acción en el tier `m`; el throughput no se especifica.
- **Dependencia externa**: el encoder DINOv3 es un repositorio con acceso restringido que requiere `hf auth login` y permiso concedido por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| **Hy-Embodied-Apexio-1.0-m-hy05** | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-umt5 | m | UMT5-small-trim32k (congelado) | 3,26B | 28,1 ms | Apache-2.0 |

No se dispone de información sobre modelos comparables de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- El checkpoint es un modelo preentrenado, no una política lista para producción: requiere postentrenamiento con demostraciones del robot objetivo antes de su despliegue.
- El encoder DINOv3 está sujeto a acceso restringido por parte de Meta; sin permiso concedido no es posible cargar el modelo.
- El espacio de acción `pose100` debe recortarse al cuerpo del robot; un recorte incorrecto o un `embodiment` mal definido degrada el rendimiento.
- La licencia Apache-2.0 convive con la Tencent HY Community License aplicada a componentes derivados de HY-Embodied-0.5; es necesario revisar ambas antes de un uso comercial.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática; el modelo no es un LLM de propósito general y no debe evaluarse como tal.
- El postentrenamiento de referencia requiere 8 GPU en paralelo, lo que limita su reproducibilidad en entornos pequeños.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que dificulta planificar despliegues con requisitos estrictos de memoria.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Colección de la familia: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Guía de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Variante nano: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Variante s: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Variante s con RynnBrain1.1: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Variante nano con UMT5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Variante s con UMT5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Variante m con UMT5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Variante postentrenada en RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
