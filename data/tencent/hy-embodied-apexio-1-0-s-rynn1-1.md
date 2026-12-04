# tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1

## Resumen

Hy-Embodied-Apexio-1.0-s-rynn1.1 es un modelo preentrenado de robótica y IA encarnada desarrollado por Tencent Robotics X, Futian Laboratory y el equipo Tencent Hy. Se trata del núcleo PerAction de la familia Hy-Embodied-Apexio-1.0, en su variante de tier `s` acompañada de RynnBrain1.1-2B como módulo Cognition-Sys1. El modelo está entrenado desde cero sobre el espacio de estados y acciones de cuerpo completo `pose100` (100 dimensiones), compartido por todos los embodiment de preentrenamiento, y se distribuye como punto de partida para postentrenamiento en un robot objetivo.

La arquitectura combina un Mixture-of-Transformers de 1.46B parámetros en el núcleo PerAction (ancho 1024, profundidad 28, 16 cabezas, con expertos de percepción, acción y predicción) y un VLM RynnBrain1.1-2B como sistema de cognición que se lee mediante 32 tokens de registro en secuencia. El resultado son 3.394.456.072 parámetros totales en un repositorio de 6.9 GB en formato safetensors (bf16, format_version 4).

Su relevancia actual reside en que ofrece un punto de partida abierto (licencia Apache-2.0) para el postentrenamiento de políticas robóticas sobre demostraciones LeRobot v3, con herramientas de recorte del cuerpo (`apexio-peraction checkpoint init`) y recetas concretas como RoboTwin 2.0. La latencia de acción declarada para este tier es de 17.5 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (PerAction core) + VLM RynnBrain1.1-2B como Cognition-Sys1 |
| Parametros totales | 3.394.456.072 |
| Parametros activos | 1.46B en el nucleo PerAction (no es MoE clasico; expertos Perception/Action/Prediction con FFN multipliers 4/6/2) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4) |

## Arquitectura y entrenamiento

El modelo se estructura en dos componentes. El primero es el núcleo PerAction, un Mixture-of-Transformers de ancho 1024 y profundidad 28 con 16 cabezas de atención, que integra tres expertos diferenciados (Percepción, Acción y Predicción) con multiplicadores FFN de 4, 6 y 2 respectivamente, sumando 1.46B parámetros. El segundo es Cognition-Sys1, basado en el VLM RynnBrain1.1-2B, que se lee como 32 tokens de registro en secuencia; durante el entrenamiento se congeló el embedding de vocabulario y se aplicó una tasa de aprendizaje de 0.1x, y sus tokens de objetivo se cachean fuera del bucle de control para no penalizar la latencia.

El preentrenamiento se realiza desde cero sobre el espacio de estado-acción de cuerpo completo `pose100` de 100 dimensiones, compartido por todos los embodiment del preentrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es la separación entre cognición (cacheada fuera del bucle) y acción (PerAction en el bucle de control), lo que permite una latencia de acción de 17.5 ms en este tier. El modelo se distribuye con cabezas de lectura reinicializadas, ya que el postentrenamiento las inicia desde cero.

## Capacidades

- Generación de acciones robóticas de cuerpo completo en el espacio `pose100` de 100 dimensiones.
- Percepción visual integrada mediante el experto de percepción y el VLM RynnBrain1.1-2B.
- Predicción de estados futuros mediante el experto de predicción dedicado.
- Razonamiento guiado por objetivos a través de los tokens de registro de Cognition-Sys1.
- Postentrenamiento sobre demostraciones LeRobot v3 y recorte al cuerpo del robot objetivo.
- Soporte de recetas de postentrenamiento publicadas, como RoboTwin 2.0 con `robotwin_joint14`.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento explícito, visión general o audio: no disponible en la información proporcionada.

## Casos de uso

- Manipulación robótica de cuerpo completo: el modelo actúa como política base que, tras recortar las proyecciones de 100 dimensiones al cuerpo del robot, genera acciones articulares a partir de observaciones visuales y de estado, con 17.5 ms de latencia por paso.
- Postentrenamiento en robots humanoides: partiendo de los pesos preentrenados, se ajusta el modelo con demostraciones propias del robot para adaptar la política a su morfología y tarea.
- Benchmark de manipulación RoboTwin 2.0: la receta `robotwin_joint14` permite reproducir y comparar resultados de postentrenamiento sobre este entorno estandarizado.
- Investigación en IA encarnada: sirve como referencia de escalado Cognition-Sys1 frente a las variantes con HY-Embodied-0.5 y UMT5-small-trim32k dentro de la misma familia.
- Sistemas de control con caché de objetivos: al cachear los tokens de objetivo fuera del bucle, es adecuado para control en tiempo real donde el razonamiento de alto nivel no necesita recalcularse en cada paso.
- Desarrollo de agentes perceptivos siempre activos: el diseño "Always-On Perceptual" apunta a operaciones interactivas continuas donde la percepción y la predicción se mantienen activas junto a la acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6.8 GB solo para pesos (3.39B parámetros × 2 bytes), más overhead de activaciones y del codificador DINOv3.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU con al menos 16 GB de VRAM resulta razonable para bf16.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16 GB o más (por ejemplo, RTX 4080/4090), aunque no se confirma en la documentación.
- Opciones de despliegue: paquete `apexio-peraction` (instalación vía `pip install -e "packages/apexio-peraction[train]"`), con carga mediante `PerActionCore.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia de acción declarada: 17.5 ms para el tier `s`.
- Throughput: no disponible.
- Requiere acceso al repositorio restringido de DINOv3 de Meta mediante `hf auth login`.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | RynnBrain1.1-2B (entrenado) | 1.46B | 17.5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1.46B | 17.5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1.46B | 17.5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0.47B | 7.8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3.26B | 28.1 ms | Apache-2.0 |

La comparación con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado, no una política lista para producción: requiere postentrenamiento sobre el robot objetivo y el recorte de las proyecciones de 100 dimensiones a su morfología.
- Las cabezas de lectura se inicializan desde cero en el postentrenamiento, por lo que el rendimiento depende críticamente de la calidad y cantidad de demostraciones.
- El codificador DINOv3 es un repositorio restringido que exige acceso concedido por Meta; sin él no se puede ejecutar el pipeline completo.
- No se documentan sesgos conocidos, composición del dataset ni riesgos de alucinación en la información disponible.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la evaluación de escenarios multilingües o de contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los componentes de terceros (DINOv3, RynnBrain1.1-2B) antes de desplegar en producción.
- El modelo está diseñado para el espacio `pose100`; embodiment con morfologías muy distintas pueden requerir ajustes adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Informe técnico (PDF): https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/Hy-Embodied-Apexio-1.0.pdf
- Colección de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Guía de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Variante nano-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Variante s-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Variante m-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05
- Variante nano-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-umt5
- Variante s-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-umt5
- Variante m-umt5: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-umt5
- Variante postentrenada RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
