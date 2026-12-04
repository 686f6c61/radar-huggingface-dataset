# Stanleyhoo1/rc-scripted

## Resumen

rc-scripted es un paquete de pesos publicado por el usuario Stanleyhoo1 (equipo "botanical mews") para la política `RCScriptedPolicy` de su repositorio de políticas, enmarcado en el contexto del entorno de simulación Reality Check para robótica. No se trata de un modelo de lenguaje, sino de un artefacto compuesto por dos módulos: un estimador de percepción (`perception/`) y los activos auxiliares de un planificador scripted (`planner/`). El pipeline declarado en Hugging Face es "robotics".

El módulo de percepción combina una red ConvNeXt-tiny con una FPN para detección de keypoints, entrenada sobre renders generados con el motor Reality Check y ajustada con vistas de mitad de episodio y de muñeca. Estima la pose del fixture y la identidad y pose de cada pieza a partir de tres cámaras, refinando con la cámara de muñeca. Incluye además `domain.pt`, un clasificador binario real-vs-simulador que, ante imágenes de celda real, fuerza al estimador a usar la pose nominal del fixture y las estimaciones de las cámaras laterales.

El módulo de planificación contiene activos offline: el modelo cinemático del UR12e con pinza Robotiq 2F-140 (`robot.mjb`), dimensiones del fixture (`fixture_v3.json`), dimensiones de piezas (`kit.json`) y constantes de celda (`cell.json`). Es relevante como referencia para reproducir la línea base scripted del reto Reality Check, pero no es un modelo de propósito general ni un LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política robótica compuesta: ConvNeXt-tiny + FPN para keypoints (percepción) y planificador scripted con modelo cinemático (planner) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | other (con notas de licencias y procedencia en `planner/licenses/`) |
| Formato de pesos | no especificado en la model card; el repositorio incluye `domain.pt` (PyTorch) y `robot.mjb` (MuJoCo) |
| Tamaño del repositorio | 0,2 GB |
| Pipeline declarado | robotics |
| Entrada sensorial | tres cámaras más cámara de muñeca |
| Robot objetivo | UR12e con pinza Robotiq 2F-140 |

## Arquitectura y entrenamiento

La parte de percepción es un estimador de escena con backbone ConvNeXt-tiny y una red de keypoints con FPN. Según la model card, se entrenó sobre renders generados con el motor Reality Check y se ajustó con vistas de mitad de episodio y de muñeca. El estimador produce la pose del fixture, la identidad y pose de cada pieza a partir de tres cámaras y refina esas estimaciones con la cámara de muñeca. El clasificador `domain.pt` (real-vs-simulador) actúa como conmutador de dominio: en imágenes de celda real se abandona la estimación refinada y se recurre a la pose nominal del fixture y a las estimaciones de las cámaras laterales.

La parte de planificación no es una red neuronal entrenada, sino un planificador scripted que consume activos offline: el modelo cinemático `robot.mjb` compilado a partir de los modelos de robot del paquete de participantes de Reality Check, las dimensiones del fixture (`fixture_v3.json`), las dimensiones de las piezas (`kit.json`) y las constantes de celda (`cell.json`). No se documentan en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; tampoco se detallan innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de artefacto.

## Capacidades

- Estimación de pose del fixture y de la identidad y pose de cada pieza a partir de tres cámaras.
- Refinamiento de estimaciones mediante la cámara de muñeca.
- Clasificación real-vs-simulador para conmutar entre estimación refinada y pose nominal.
- Planificación scripted de manipulación sobre UR12e con pinza Robotiq 2F-140.
- Carga del modelo cinemático del robot en formato MuJoCo (`robot.mjb`).
- Generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües, modo thinking, audio: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Reproducción de la línea base scripted del reto Reality Check: cargar `RCScriptedPolicy` con los pesos de `perception/` y los activos de `planner/` para replicar el comportamiento de referencia del equipo botanical mews en el simulador.
- Evaluación de un pipeline de percepción sim-a-real: usar `domain.pt` para medir cómo se comporta el conmutador de dominio al pasar de renders del motor Reality Check a imágenes de celda real.
- Desarrollo de un estimador de pose de piezas propio: emplear la combinación ConvNeXt-tiny + FPN y el esquema de refinamiento con cámara de muñeca como punto de partida para un estimador alternativo.
- Integración en un banco de pruebas de manipulación con UR12e: reutilizar `robot.mjb` y `fixture_v3.json` para validar cinemática y colisiones antes de entrenar una política propia.
- Comparación de políticas scripted frente a políticas aprendidas: usar este paquete como referencia determinista para cuantificar la ganancia de un enfoque basado en aprendizaje en el mismo entorno.
- Análisis de sensibilidad a la cámara de muñeca: desactivar el refinamiento y comparar el rendimiento de la estimación con solo las tres cámaras frente al esquema completo.
- Auditoría de licencias y procedencia de activos: revisar `planner/licenses/` para verificar la trazabilidad de los modelos de robot y decidir si se pueden reutilizar en un proyecto derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el backbone ConvNeXt-tiny es ligero, pero la model card no proporciona cifras de memoria ni de latencia.
- GPU recomendadas: no disponibles; por el tamaño del backbone, una GPU consumer de gama media podría ser suficiente, pero no hay datos que lo confirmen.
- ¿Cabe en GPU consumer?: no confirmado en la información disponible.
- Opciones de despliegue: no disponibles; el paquete incluye pesos PyTorch (`domain.pt`) y un modelo MuJoCo (`robot.mjb`), lo que sugiere un despliegue con PyTorch más MuJoCo, sin que la model card lo detalle.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas scripted con percepción para Reality Check) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto ni tareas de generación, razonamiento o código.
- El estimador de percepción se entrenó sobre renders del simulador y se ajustó con vistas concretas; su generalización a otras cámaras, fixtures o condiciones de iluminación no está documentada.
- El conmutador de dominio `domain.pt` sustituye la estimación refinada por la pose nominal en imágenes reales, lo que puede degradar la precisión si la pose nominal no coincide con la real.
- El planificador es scripted, no aprendido: su comportamiento está limitado a los activos y constantes incluidos (`fixture_v3.json`, `kit.json`, `cell.json`) y no se adapta a variaciones no previstas.
- La licencia es "other" y los activos del robot provienen del paquete de participantes de Reality Check; es imprescindible revisar `planner/licenses/` antes de cualquier uso comercial o redistribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque el artefacto no es lingüístico; cualquier afirmación al respecto sería especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Stanleyhoo1/rc-scripted
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
