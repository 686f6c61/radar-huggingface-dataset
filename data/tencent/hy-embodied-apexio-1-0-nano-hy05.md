# tencent/Hy-Embodied-Apexio-1.0-nano-hy05

## Resumen

Hy-Embodied-Apexio-1.0-nano-hy05 es el checkpoint de preentrenamiento del núcleo PerAction de la familia Hy-Embodied-Apexio-1.0 (Hy-Apexio), desarrollada por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. No es un modelo de lenguaje: es un modelo de mundo orientado a robótica encarnada (embodied AI) que predice acciones de cuerpo completo en un espacio estado-acción de 100 dimensiones denominado `pose100`, compartido por todos los cuerpos usados durante el preentrenamiento. Su función es servir como punto de partida para el posentrenamiento en un robot concreto.

El modelo combina dos componentes: un núcleo PerAction de tipo Mixture-of-Transformers con 0,47B de parámetros (anchura 768, profundidad 16, 12 cabezas) y un sistema de cognición denominado Cognition-Sys1 basado en el VLM HY-Embodied-0.5 (4B totales, 2,2B activos), que se lee como 32 tokens de registro dentro de la secuencia. El total de parámetros del repositorio asciende a 4.196.187.064 (aproximadamente 4,2B), coherente con la suma del núcleo y el VLM en bf16.

La relevancia de este checkpoint reside en su enfoque de reutilización: en lugar de entrenar un controlador por robot, se parte de un núcleo preentrenado en un espacio de pose unificado, se recortan las proyecciones a la morfología del robot objetivo mediante `apexio-peraction checkpoint init` y se posentrena con demostraciones en formato LeRobot v3. La latencia de acción declarada para la variante nano es de 7,8 ms, lo que lo sitúa en el rango de control reactivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + VLM MoT como Cognition-Sys1 |
| Parametros totales | 4.196.187.064 (~4,2B) |
| Parametros activos | 0,47B en PerAction core; 2,2B activos en Cognition-Sys1 (HY-Embodied-0.5, 4B totales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, con LICENSE_Tencent_HY (Tencent HY Community License, derivada de HY-Embodied-0.5) y NOTICE asociado |
| Formato de pesos | safetensors (bf16, format_version 4), acompañado de configuración YAML, procesador de Cognition-Sys1 y manifest.json con SHA256 |

## Arquitectura y entrenamiento

El núcleo PerAction es un Mixture-of-Transformers con anchura 768 y profundidad 16 (12 cabezas de atención) que integra tres expertos diferenciados por multiplicador de FFN: Perception (×4), Action (×6) y Prediction (×2). El modelo se entrena desde cero sobre el espacio estado-acción `pose100` de 100 dimensiones, compartido por todas las morfologías empleadas en el preentrenamiento, lo que permite transferir conocimiento entre cuerpos. La variante nano declara una latencia de acción de 7,8 ms, frente a 17,5 ms de la talla s y 28,1 ms de la talla m.

Cognition-Sys1 es el VLM HY-Embodied-0.5, un transformer multimodal con mezcla de expertos (4B totales, 2,2B activos), que se lee dentro de la secuencia como 32 tokens de registro. En este checkpoint el VLM se entrena con el embedding de vocabulario congelado y una tasa de aprendizaje de 0,1×, y sus tokens de objetivo se cachean fuera del bucle de control, de modo que no penalizan la latencia por paso. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de acciones de cuerpo completo en el espacio `pose100` de 100 dimensiones, con cabezas de lectura (readout) inicializadas desde cero para el posentrenamiento.
- Percepción visual integrada mediante un codificador DINOv3 (repositorio con acceso restringido que requiere autenticación y autorización de Meta).
- Cognición de alto nivel vía HY-Embodied-0.5, que aporta comprensión de instrucciones y objetivos en forma de tokens de registro.
- Adaptación a morfologías arbitrarias mediante recorte de proyecciones (`checkpoint init --embodiment`), con nombres de cuerpo empaquetados o YAML propio.
- Posentrenamiento sobre demostraciones en formato LeRobot v3 con normalización de estadísticas externa.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso genérico, generación de texto libre ni procesamiento de audio.

## Casos de uso

- Manipulación robótica de dos brazos: se recortan las proyecciones al cuerpo del robot y se posentrena con demostraciones teleoperadas; el núcleo preentrenado reduce el volumen de datos necesario frente a entrenar desde cero.
- Benchmark de referencia RoboTwin 2.0: el repositorio incluye la receta `robotwin_joint14` y un checkpoint ya posentrenado (`m-hy05-RoboTwin`), útil para reproducir resultados y comparar morfologías.
- Control reactivo de alta frecuencia: con 7,8 ms de latencia de acción en la talla nano, el modelo es apto para bucles de control que requieren decenas de hercios.
- Investigación en modelos de mundo: el experto Prediction (FFN ×2) permite estudiar la dinámica estado-acción aprendida y su transferencia entre cuerpos.
- Prototipado rápido en laboratorio: la talla nano (0,47B en PerAction) permite iterar el posentrenamiento con recursos moderados antes de escalar a las tallas s o m.
- Evaluación de sistemas de cognición alternativos: la familia ofrece variantes con UMT5-small congelado o RynnBrain1.1-2B, lo que permite aislar la contribución del VLM al rendimiento del controlador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta latencias de acción por talla (7,8 ms en nano, 17,5 ms en s, 28,1 ms en m) y no incluye métricas de éxito en tareas, MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,4 GB en bf16, por lo que la inferencia completa requiere del orden de 9-10 GB de VRAM contando activaciones y buffers; el núcleo PerAction aislado (0,47B) cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican en la documentación. Por tamaño, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberían alojar el checkpoint completo en bf16; para posentrenamiento con `torchrun --nproc_per_node 8` se asume un nodo de 8 GPU, presumiblemente A100 o H100, aunque el modelo no lo confirma.
- Cabe en GPU de consumo: sí, en tarjetas con 12-24 GB para inferencia en bf16; no se documentan requisitos para cuantización a 8 o 4 bits.
- Opciones de despliegue: el paquete propio `apexio-peraction` (instalable con `pip install -e "packages/apexio-peraction[train]"`) y el repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con su naturaleza de modelo de control y no de lenguaje.
- Latencia: 7,8 ms por acción en la talla nano según la model card. No se publica throughput agregado ni latencia del VLM fuera del bucle de control.

## Comparativa con modelos similares

| Modelo | Parametros (nucleo) | Cognicion | Latencia de accion | Licencia |
|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | 0,47B | HY-Embodied-0.5 (4B, 2,2B activos) | 7,8 ms | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-s-hy05 | 1,46B | HY-Embodied-0.5 | 17,5 ms | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-m-hy05 | 3,26B | HY-Embodied-0.5 | 28,1 ms | Apache-2.0 + Tencent HY |
| Hy-Embodied-Apexio-1.0-nano-umt5 | 0,47B | UMT5-small-trim32k (congelado) | 7,8 ms | Apache-2.0 + Tencent HY |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de otras familias; la comparativa se limita a las tallas y variantes de cognición publicadas por el propio autor.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento, no un controlador listo para producción: las cabezas de lectura se inicializan desde cero y requieren posentrenamiento en el robot objetivo.
- El codificador DINOv3 es un repositorio con acceso restringido; sin autorización de Meta el flujo de uso no es reproducible.
- La licencia combina Apache-2.0 con la Tencent HY Community License, derivada de HY-Embodied-0.5; es necesario revisar ambas antes de un uso comercial, ya que la segunda puede imponer condiciones adicionales.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; al no ser un modelo de lenguaje, estas métricas no aplican directamente, pero la falta de información impide evaluar riesgos de generalización fuera de las morfologías de entrenamiento.
- No se especifican la longitud de contexto, el volumen de datos de entrenamiento ni la composición del dataset, lo que limita el análisis de robustez y de dominio de aplicación.
- El rendimiento fuera de las morfologías empaquetadas depende de la calidad del YAML de cuerpo y de las estadísticas de normalización aportadas por el usuario.
- Cero descargas y cero likes en el momento de la consulta: no existe validación comunitaria independiente del comportamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Repositorio de código: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Guía de posentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Variante s-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Variante m-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Variante m-hy05-RoboTwin (posentrenada): https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
- Variante nano-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
