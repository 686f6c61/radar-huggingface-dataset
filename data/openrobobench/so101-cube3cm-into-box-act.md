# openrobobench/so101-cube3cm-into-box-act

## Resumen

`openrobobench/so101-cube3cm-into-box-act` es una política robótica de línea base publicada por OpenRoboBench para la misión simulada `so101_sim.cube3cm_into_box` (código interno M002), consistente en introducir un cubo de 3 cm en una caja con el brazo SO-ARM101. El modelo emplea la arquitectura ACT (Action Chunking with Transformers) de LeRobot, con un backbone visual ResNet-18 y un chunk de 100 acciones, y se distribuye como checkpoint de 51.668.614 parámetros en formato `safetensors` (0,2 GB de repositorio).

Su relevancia es operativa más que de rendimiento: no está ajustado para ganar la competición, sino para servir como referencia del tablero y permitir que un participante verifique su servidor de políticas, la conexión con el entorno y el flujo de evaluación práctica antes de sustituirlo por su propio modelo. La misión M002 está retirada del tablero público; la misión activa de pick-and-place con SO-ARM101 es M01 (bloque de 4 cm a una bandeja), con su propio dataset y baseline ACT.

La licencia es CC BY 4.0, lo que permite uso comercial con atribución. El modelo se carga con LeRobot v0.7.0 mediante `lerobot-policy-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) de LeRobot, backbone visual ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control con chunk de 100 acciones; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica; no procesa lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors` más ficheros de preprocesado y postprocesado en safetensors y JSON) |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Entradas | Imágenes de cámara (frontal y de muñeca) y 6 posiciones articulares |
| Salidas | 6 objetivos articulares |
| Chunk de acciones | 100 |
| Dataset de entrenamiento | `openrobobench/so101-cube3cm-into-box` (50 demostraciones, 11.080 fotogramas a 30 fps) |
| Pasos de entrenamiento | 20.000 |
| Tamaño de lote | 16 |
| Optimizador | AdamW, lr 1e-05 |
| Librería | LeRobot v0.7.0 |
| Pipeline | robotics |
| Descargas / likes | 47 / 0 |
| Fecha de creación / actualización | 2026-12-18 / 2026-12-22 |

## Arquitectura y entrenamiento

El modelo es una política de imitación ACT (Action Chunking with Transformers): un transformer que, a partir de observaciones visuales de dos cámaras (frontal y de muñeca) y del estado articular de 6 grados de libertad, predice un chunk de 100 acciones consecutivas de 6 objetivos articulares. El backbone visual es una ResNet-18 inicializada con pesos ImageNet de torchvision (BSD-3-Clause); el backbone ya entrenado está embebido en `model.safetensors`, de modo que `pretrained_backbone_weights` está vacío y no se descarga nada adicional al cargar el modelo.

El entrenamiento se realizó íntegramente en simulación sobre 50 demostraciones de la misión (11.080 fotogramas a 30 fps), durante 20.000 pasos con lote de 16, optimizador AdamW y tasa de aprendizaje 1e-05. No se menciona en la información disponible el uso de RLHF, DPO ni ningún otro ajuste por preferencias. El repositorio incluye además procesadores de normalización y desnormalización (`policy_preprocessor_step_3_normalizer_processor.safetensors` y `policy_postprocessor_step_0_unnormalizer_processor.safetensors`) junto con sus ficheros JSON de configuración.

## Capacidades

- Control robótico de pick-and-place en simulación para el brazo SO-ARM101: toma un cubo de 3 cm y lo introduce en una caja.
- Política visomotora que combina dos vistas de cámara (frontal y de muñeca) con el estado articular de 6 articulaciones.
- Predicción de chunks de 100 acciones, lo que reduce el error de acumulación típico de políticas paso a paso.
- Salida de 6 objetivos articulares por paso, lista para enviarse al controlador del brazo.
- Integración con LeRobot v0.7.0 mediante `lerobot-policy-server`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Verificación de infraestructura de competición: cargar el modelo con `lerobot-policy-server --config_path=server.yaml --model.repo_or_path=...` para comprobar que el servidor de políticas, la conexión con el entorno y el pipeline de evaluación funcionan antes de subir un modelo propio.
- Referencia de puntuación en el tablero de OpenRoboBench: sirve como línea base contra la que comparar el rendimiento de políticas candidatas en la misión M002.
- Punto de partida para fine-tuning: al ser un checkpoint ACT completo con preprocesadores incluidos, puede reentrenarse con el dataset `openrobobench/so101-cube3cm-into-box` o adaptarse a misiones similares de pick-and-place.
- Pruebas de reproducción en local sin robot: combinado con el kit de práctica de OpenRoboBench, permite ejecutar la política en simulación y validar el flujo de envío.
- Desarrollo de pipelines de evaluación de políticas: útil para probar métricas de éxito, temporización y normalización de observaciones en un caso controlado de 50 demostraciones.
- Estudio de arquitecturas ACT: el checkpoint permite inspeccionar el tamaño real del modelo (51,6 M de parámetros), el coste de inferencia con ResNet-18 y el efecto del chunk de 100 acciones en tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo es la referencia del tablero y que no está ajustado para ganar, pero no incluye tasas de éxito ni métricas numéricas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria es del orden de unos pocos cientos de MB en fp32, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) e incluso podría ejecutarse en CPU para pruebas.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint.
- Opciones de despliegue: `lerobot-policy-server` de LeRobot v0.7.0 con `--config_path=server.yaml` y `--model.repo_or_path`; el servidor se configura con el `server.yaml` que se obtiene en la página de envío de OpenRoboBench.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openrobobench/so101-cube3cm-into-box-act` (este) | 51.668.614 | Chunk de 100 acciones | No publicado | CC BY 4.0 | Hugging Face, misión M002 retirada |
| `openrobobench/so101-block4cm-into-bin-act` | No disponible | No disponible | No publicado | No disponible | Hugging Face, baseline de la misión M01 activa |
| Otras políticas ACT de LeRobot | No disponible | No disponible | No disponible | No disponible | Repositorio LeRobot |

La alternativa directamente comparable es el baseline ACT de la misión M01 (bloque de 4 cm a bandeja), que sustituye a este modelo en el tablero público. No se dispone de datos de parámetros ni de rendimiento de ese checkpoint en la información proporcionada.

## Limitaciones y advertencias

- La misión M002 está retirada del tablero público: este modelo no corresponde a la misión activa M01 y no debe usarse como referencia de la competición actual.
- Entrenado solo en simulación con 50 demostraciones; no hay evidencia de transferencia a robot real ni de robustez ante variaciones de iluminación, cámara o posición inicial.
- No está ajustado para maximizar la tasa de éxito: es una línea base de verificación, no un modelo de producción.
- No procesa lenguaje ni instrucciones textuales; la tarea está fijada por el entorno y el dataset.
- No se han publicado métricas de rendimiento, por lo que no es posible estimar su tasa de éxito sin ejecutarlo.
- La licencia CC BY 4.0 permite uso comercial con atribución ("OpenRoboBench baseline (so101_m002_act)"); LeRobot (Apache-2.0) no está incluido en el repositorio y el backbone ResNet-18 original es BSD-3-Clause.
- Al cargar el modelo no se descargan pesos adicionales, pero es necesario disponer de LeRobot v0.7.0 y del `server.yaml` generado en la página de envío de OpenRoboBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openrobobench/so101-cube3cm-into-box-act
- Dataset: https://huggingface.co/datasets/openrobobench/so101-cube3cm-into-box
- OpenRoboBench: https://openrobobench.org
- Tablero de la misión M02 (actual, tres bloques a bandejas de color): https://openrobobench.org/board/10
- Tablero de la misión M01 (pick-and-place de bloque de 4 cm, activa): https://openrobobench.org/board/7
- Dataset de la misión M01: https://huggingface.co/datasets/openrobobench/so101-block4cm-into-bin
- Baseline ACT de la misión M01: https://huggingface.co/openrobobench/so101-block4cm-into-bin-act
- Página de envío (para obtener `server.yaml`): https://openrobobench.org/submit
- Guía paso a paso: https://openrobobench.org/guide
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
