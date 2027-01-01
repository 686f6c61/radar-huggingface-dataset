# punyajain/so101-act-v4-sim-pick-place

## Resumen

SO-101 ACT v4 es una política robótica basada en Action Chunking Transformer (ACT) entrenada con LeRobot para una tarea concreta de manipulación en simulación: coger un cubo rojo y colocarlo sobre un objetivo verde con un brazo SO-101 simulado. La desarrolla el usuario de Hugging Face `punyajain` y se publica como checkpoint de inferencia, no como modelo de propósito general.

El modelo predice bloques de 30 acciones a partir del estado articular (6 valores) y de dos vistas RGB de cámara (frontal y de muñeca, 240×320). Se entrenó con 180 episodios y 109.071 fotogramas de demostraciones guionizadas, con una columna vertebral ResNet18 congelada hasta la capa 3 y entrenables la capa 4 y el transformer.

Su relevancia es limitada pero ilustrativa: documenta de forma transparente el proceso de entrenamiento, la selección de checkpoint y una evaluación cerrada con métricas estrictas. Los resultados muestran un rendimiento bajo (6/64 éxitos totales, 84% de fallos de agarre), lo que lo convierte en un caso útil para estudiar los límites de la imitación en simulación y el ajuste de pasos de ejecución por bloque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) con backbone ResNet18 congelado hasta layer3; layer4 y transformer entrenables |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política robótica; entrada de estado de 6 articulaciones y dos imágenes de 240×320) |
| Tipos de cuantizacion | Cuantización de características definida en `qscale.json` (escalas idénticas a las de `norm.json`); no se detallan otros formatos |
| Idiomas soportados | No disponibles (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint personalizado: `policy_state.pt` (PyTorch) y `resnet18_tv.pth` (pesos ImageNet de ResNet18); carga mediante `inference.py` |

## Arquitectura y entrenamiento

El modelo es una política ACT de LeRobot con un backbone visual ResNet18 inicializado con pesos ImageNet (`resnet18_tv.pth`). La parte congelada del backbone abarca hasta la capa 3; la capa 4 y el transformer son entrenables. La política recibe el estado de 6 articulaciones del SO-101 (`shoulder_pan.pos`, `shoulder_lift.pos`, `elbow_flex.pos`, `wrist_flex.pos`, `wrist_roll.pos`, `gripper.pos`) y dos vistas RGB (frontal y de muñeca) y predice bloques de 30 acciones. Los brazos usan grados desde el rango medio y el gripper va de 0 (cerrado) a 100 (abierto).

El entrenamiento se realizó sobre el dataset `punyajain/so101_sim_pick_place_v4`, con 180 episodios y 109.071 fotogramas de demostraciones simuladas guionizadas. Se usaron características en caché de un fotograma de cada dos (54.536 fotogramas) con muestreo uniforme, y se reservaron para validación los episodios cuyo índice módulo 10 es igual a 7. El v4 se inicializó desde el v3, y el v3 desde el v2. Se entrenó en CPU durante 80,6 minutos (11.554 pasos) y el checkpoint se eligió por el MSE de validación del primer paso. No se menciona RLHF ni DPO.

## Capacidades

- Generación de acciones robóticas en bloques de 30, a partir de estado articular y dos vistas RGB.
- Manipulación pick-and-place de un cubo rojo sobre un objetivo verde en simulación.
- Control de brazo de 6 grados de libertad (cinco articulaciones del brazo más gripper).
- Inferencia en tiempo real en CPU con LeRobot 0.7.0 y PyTorch 2.15.0.
- Uso de dos cámaras simultáneas (frontal y de muñeca) con resolución 240×320.
- Selección de pasos de ejecución por bloque (recomendado: 20 pasos por bloque, sin ensamblado temporal).
- No dispone de visión generalista, lenguaje, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de imitación en simulación: sirve para verificar el pipeline de LeRobot con ACT y comparar el efecto de los pasos ejecutados por bloque (10, 20 y 30) y del ensamblado temporal sobre la tasa de éxito.
- Estudio de fallos de agarre en política de manipulación: con un 84% de fallos de agarre a 20 pasos, es útil como referencia negativa para analizar por qué una política guionizada no generaliza en configuraciones extra-wide.
- Punto de partida para reentrenamiento o fine-tuning con datos propios: el checkpoint se carga con `inference.py` y admite inicialización desde v3/v4, por lo que puede servir como base para nuevas iteraciones en el mismo entorno simulado.
- Pruebas de integración de LeRobot en CPU: al ejecutarse con PyTorch 2.15.0 en CPU, permite validar instalaciones de LeRobot 0.7.0, NumPy, OpenCV y `huggingface_hub` sin GPU.
- Evaluación comparativa de configuraciones de ejecución: los resultados publicados (narrow, wide, extra-wide) permiten usar el modelo como caso de estudio de métricas de éxito estricto y de fallos de agarre.
- Docencia y demostración de políticas de imitación: un ejemplo pequeño (0,1 GB) de política ACT con checkpoint personalizado y código de inferencia incluido, adecuado para explicar cómo se separa el backbone congelado del resto de la política.

## Benchmarks y rendimiento

Evaluación en bucle cerrado en simulación: 780 pasos (26 s) por despliegue y renders de 240×320. Conjuntos de prueba: 20 diseños narrow (semillas 1000–1019), 22 wide (semillas 5000–5023, excluyendo 5005 y 5021) y 22 extra-wide. Éxito: cubo a menos de 3 cm del objetivo, elevado más de 3 cm y sobre la mesa al final. Éxito estricto: a menos de 1 cm y elevado más de 5 cm. Fallo de agarre: el cubo nunca se elevó.

| Política / ajuste | Narrow | Wide | Extra-wide | Total | Estricto | Elevaciones | Fallos de agarre |
|---|---:|---:|---:|---:|---:|---:|---:|
| v3, 20 pasos ejecutados | 5/20 | 1/22 | 0/22 | 6/64 | 4 | 11 | 53/64 (83%) |
| **v4, 20 pasos ejecutados** | **3/20** | **3/22** | **0/22** | **6/64** | **3** | **10** | **54/64 (84%)** |
| v4, 10 pasos ejecutados | 0/20 | 0/22 | 1/22 | 1/64 | 0 | 2 | 62/64 (97%) |
| v4, 30 pasos ejecutados | 2/20 | 3/22 | 0/22 | 5/64 | 3 | 10 | 54/64 (84%) |
| v4, ensamblado temporal | 1/20 | 3/22 | 0/22 | 4/64 | 2 | 7 | 57/64 (89%) |

## Requisitos de hardware

- Inferencia validada en CPU con PyTorch 2.15.0; el modelo se entrenó en CPU en 80,6 minutos (11.554 pasos), lo que indica requisitos de cómputo modestos.
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere que cabe en GPU de consumo, aunque no se publican cifras de memoria.
- GPU recomendadas: no disponible; no se especifica ninguna GPU en la documentación.
- Cabe en GPU de consumo: el tamaño del repo (0,1 GB) lo hace compatible en principio con cualquier GPU de consumo actual, pero no hay mediciones publicadas.
- Opciones de despliegue: carga mediante `inference.py` incluido en el repositorio (no con `ACTPolicy.from_pretrained`), con LeRobot 0.7.0, PyTorch 2.15.0, NumPy, OpenCV y `huggingface_hub`. No se documenta vLLM, llama.cpp ni Ollama, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; solo se indica que el entrenamiento en CPU tardó 80,6 minutos.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SO-101 ACT v4 | Pick-and-place simulado (SO-101) | No disponible | Estado de 6 articulaciones + 2 vistas 240×320 | 6/64 éxito total a 20 pasos; 3 estrictos; 84% fallos de agarre | No disponible | Hugging Face (`punyajain/so101-act-v4-sim-pick-place`) |
| SO-101 ACT v3 | Pick-and-place simulado (SO-101) | No disponible | Igual que v4 | 6/64 éxito total a 20 pasos; 4 estrictos; 83% fallos de agarre | No disponible | Referenciado en la model card de v4; no se enlaza |
| SO-101 ACT v5 | Pick-and-place simulado (SO-101) | No disponible | Igual que v4 | Según la model card, no mejoró respecto a v4 | No disponible | No se enlaza |
| Otras políticas ACT de LeRobot | Manipulación por imitación | No disponible | Variable | No disponible | No disponible | Ecosistema LeRobot |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación, con demostraciones guionizadas de una sola tarea; no se ha validado en un robot real.
- Fallos de agarre frecuentes: 54/64 ensayos (84%) con 20 pasos ejecutados.
- Cero éxitos en diseños extra-wide con 20 pasos ejecutados (0/22).
- En diseños narrow, el v3 superó al v4 (5/20 frente a 3/20).
- El checkpoint es personalizado: el backbone congelado se almacena por separado y debe cargarse con `inference.py`; `ACTPolicy.from_pretrained` no es la vía correcta.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Sin capacidades de lenguaje, visión generalista ni tool calling; no es un modelo de propósito general.
- La model card no publica parámetros totales ni requisitos de VRAM, por lo que el dimensionamiento de despliegue debe medirse empíricamente.
- Depende de versiones concretas (LeRobot 0.7.0, PyTorch 2.15.0); cambios de versión pueden romper la carga del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/punyajain/so101-act-v4-sim-pick-place
- Dataset de entrenamiento: https://huggingface.co/datasets/punyajain/so101_sim_pick_place_v4
- Repositorio RoboLang en GitHub: https://github.com/Punyajain-cmd/robolang-vla-manipulation (el código del SO-101 ACT no está actualmente en este repositorio)
- Sitio web del autor: https://punya-personal-site.vercel.app/
