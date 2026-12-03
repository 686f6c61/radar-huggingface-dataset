# tencent/Hy-Embodied-Apexio-1.0-m-umt5

## Resumen

Hy-Embodied-Apexio-1.0-m-umt5 es un checkpoint preentrenado del núcleo PerAction del modelo Hy-Embodied-Apexio-1.0 (Hy-Apexio), desarrollado por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. No es un modelo de lenguaje al uso: es un modelo de robótica encarnada (embodied AI) que aprende una política de acciones sobre un espacio de estado-acción de cuerpo completo de 100 dimensiones denominado pose100, compartido por todos los cuerpos robóticos usados en el preentrenamiento. Su función es servir como punto de partida para el postentrenamiento sobre un robot concreto.

La arquitectura combina un núcleo PerAction de tipo Mixture-of-Transformers con anchura 1664 y profundidad 28 (26 cabezas), que integra tres expertos (Percepción, Acción y Predicción) con multiplicadores de FFN de 4, 6 y 2 respectivamente, sumando 3,26 mil millones de parámetros. La cognición (Cognition-Sys1) la aporta un codificador UMT5-small con vocabulario recortado a 32k tokens (35M parámetros), congelado en esta variante, leído mediante un pool Perceiver de profundidad 2 sobre la instrucción en texto. El total real de parámetros en safetensors es de 2.966.841.821.

Es relevante porque representa una aproximación modular y escalable a los modelos fundacionales para robótica: el mismo núcleo PerAction se ofrece en varios tamaños (nano, s, m) y con distintos módulos de cognición (HY-Embodied-0.5 entrenado, RynnBrain1.1-2B o UMT5-small congelado). Este checkpoint concreto es la referencia de capacidad en modo solo texto, útil para validar arquitectura y recetas de postentrenamiento antes de invertir en variantes con cognición entrenada. La licencia Apache-2.0 facilita su uso comercial y su integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) con expertos Perception/Action/Prediction + codificador UMT5-small como Cognition-Sys1 |
| Parametros totales | 2.966.841.821 (3,26B en el núcleo PerAction; 35M en el codificador UMT5-small) |
| Parametros activos | no disponible (tres expertos con FFN de multiplicadores 4/6/2, sin datos de activación por token) |
| Longitud de contexto | vocabulario recortado a 32k tokens en Cognition-Sys1; longitud de secuencia de instrucción no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo procesa instrucciones en texto vía UMT5-small) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4) + YAML de configuración + tokenizer y vocab_map.npy de UMT5 |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers de anchura 1664 y profundidad 28 con 26 cabezas de atención, organizado en tres expertos especializados: Percepción, Acción y Predicción, con multiplicadores de FFN de 4, 6 y 2. Este diseño separa el procesamiento de la información sensorial, la generación de acciones y la predicción de estados futuros, lo que encaja con un modelo de mundo orientado a control robótico. El modelo se entrena desde cero sobre el espacio pose100, un espacio de estado-acción de cuerpo completo de 100 dimensiones compartido por todos los cuerpos del preentrenamiento, lo que permite transferir conocimiento entre morfologías distintas.

La parte de cognición la cubre UMT5-small con un vocabulario recortado a 32k tokens (35M parámetros), congelado en esta variante. Sus tokens de objetivo se cachean fuera del bucle de control, de modo que la latencia de acción no se ve penalizada por la codificación de la instrucción. La lectura de la instrucción se hace mediante un pool Perceiver de profundidad 2. El checkpoint incluye además un codificador DINOv3 (repositorio con acceso restringido en Hugging Face) para la parte perceptiva. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el modelo es explícitamente preentrenado y sus cabezas de lectura arrancan sin entrenar, tal como las inicia el postentrenamiento.

## Capacidades

- Generación de acciones de cuerpo completo en el espacio pose100, pensada para control robótico.
- Predicción de estados futuros mediante el experto de Predicción (modelo de mundo).
- Percepción visual a través de DINOv3 para construir representaciones del entorno.
- Comprensión de instrucciones en texto mediante el codificador UMT5-small congelado.
- Segmentación de la política a morfologías concretas mediante la herramienta `apexio-peraction checkpoint init` con el parámetro `--embodiment`.
- Postentrenamiento sobre demostraciones en formato LeRobot v3 para adaptar el modelo a un robot objetivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso en texto: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio como modelo generativo de lenguaje: no disponible (el modelo no es un LLM de propósito general).

## Casos de uso

- Postentrenamiento sobre un robot humanoide propio: se descarga el checkpoint, se recortan las proyecciones de 100 dimensiones al cuerpo del robot con `apexio-peraction checkpoint init --embodiment` y se entrena con las demostraciones del robot en LeRobot v3, aprovechando el preentrenamiento en pose100 como inicialización.
- Benchmark de recetas de postentrenamiento: al ser la variante de referencia solo texto con cognición congelada, sirve para aislar el efecto del núcleo PerAction frente a variantes con HY-Embodied-0.5 o RynnBrain1.1 entrenados, comparando curvas de aprendizaje y latencia.
- Manipulación bimanual en simulación (RoboTwin 2.0): la receta incluida en el repositorio permite reproducir el postentrenamiento con `embodiment=robotwin_joint14` y `data=robotwin`, útil para validar el pipeline antes de pasar a hardware real.
- Investigación en modelos de mundo para robótica: el experto de Predicción permite estudiar la dinámica del entorno y la planificación a corto plazo en el espacio pose100 sin depender de un LLM externo.
- Desarrollo de controladores con latencia controlada: la latencia de acción de 28,1 ms del tier `m` y el cacheo de los tokens de instrucción fuera del bucle de control lo hacen apto para bucles de control de decenas de hercios en laboratorio.
- Base para destilación o ablaciones de arquitectura: al publicarse en varios tamaños (nano 0,47B, s 1,46B, m 3,26B) con la misma interfaz, permite estudiar el escalado del núcleo PerAction manteniendo el resto del pipeline fijo.
- Evaluación comparativa de módulos de cognición: al existir variantes con UMT5 congelado, UMT5 entrenado y HY-Embodied-0.5, se puede medir cuánto aporta cada módulo de cognición al rendimiento final en una misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la latencia de acción del núcleo PerAction por tier: 7,8 ms (nano), 17,5 ms (s) y 28,1 ms (m). No se incluyen métricas de éxito en tareas, MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,97B parámetros en bf16, los pesos ocupan aproximadamente 5,9 GB; sumando activaciones y el codificador DINOv3, se recomienda un mínimo de 12-16 GB de VRAM. No se dispone de cifras oficiales.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y postentrenamiento; el ejemplo de la model card usa `torchrun --nproc_per_node 8`, lo que sugiere 8 GPU para la receta RoboTwin 2.0.
- GPU de consumo: es plausible que quepa en RTX 4090 (24 GB) para inferencia en bf16; para postentrenamiento se necesitaría reducir lote o usar precisión mixta. No confirmado por el autor.
- Opciones de despliegue: el paquete oficial `apexio-peraction` del repositorio de GitHub (instalable con `pip install -e "packages/apexio-peraction[train]"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia: 28,1 ms por acción en el tier `m` según la model card; el throughput no está disponible.
- Requisito adicional: el codificador DINOv3 es un repositorio con acceso restringido en Hugging Face y requiere `hf auth login` con una cuenta autorizada por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Cognición | Params PerAction | Latencia de acción | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-m-umt5 (este) | m | UMT5-small-trim32k (congelado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | UMT5-small-trim32k (congelado) | 0,47B | 7,8 ms | Apache-2.0 |

No se dispone de información sobre modelos comparables de otros desarrolladores (por ejemplo, políticas robóticas fundacionales de otros laboratorios) en la información proporcionada, por lo que la comparativa se limita a la propia familia Hy-Apexio.

## Limitaciones y advertencias

- El checkpoint es preentrenado y sus cabezas de lectura arrancan sin entrenar; no es utilizable directamente en un robot sin una etapa de postentrenamiento.
- Requiere segmentar las proyecciones de 100 dimensiones al cuerpo del robot objetivo; un embodiment mal definido degradará el rendimiento.
- La variante `umt5` congela el módulo de cognición, por lo que la comprensión de instrucciones está limitada por la calidad de UMT5-small y no se adapta durante el postentrenamiento.
- El codificador DINOv3 tiene acceso restringido en Hugging Face y exige autorización de Meta, lo que puede bloquear el despliegue en entornos sin cuenta habilitada.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas; al no ser un modelo generativo de lenguaje, estas métricas no aplican directamente.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los componentes de terceros (UMT5, DINOv3) antes de distribuir un producto.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en producción.
- No se publican resultados de benchmarks ni métricas de éxito en tareas reales, lo que impide estimar su rendimiento antes de postentrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Colección Hy-Embodied-Apexio-1.0 en Hugging Face: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Guía de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Variante m-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Variante m-hy05 postentrenada en RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
- Variante s-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Variante nano-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Variante s-rynn1.1: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
