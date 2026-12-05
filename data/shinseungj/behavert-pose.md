# ShinSeungJ/behavert-pose

## Resumen

BehaVERT-pose es un repositorio de modelos de estimación de pose para ratones de laboratorio desarrollado por ShinSeungJ en el marco del proyecto BehaVERT, publicado en la *International Journal of Computer Vision* (2026). Contiene dos modelos basados en Ultralytics YOLO12-pose que predicen 12 keypoints anatómicos por ratón, pensados para alimentar pipelines de análisis automático de comportamiento animal en vídeo.

El repositorio incluye dos variantes según el escenario experimental: `oft-pose` (YOLO12s-pose, campo abierto con vista cenital y un solo ratón) y `sbea-pose` (YOLO12m-pose, grabaciones del Social Behavior Atlas con dos ratones por vista de cámara). Ambos modelos detectan los mismos 12 puntos anatómicos (hocico, orejas, centro torácico, extremidades anteriores y posteriores, base, centro y punta de la cola, y centro corporal).

Es relevante para investigadores en neurociencia del comportamiento y etología computacional porque sustituye el etiquetado manual de keypoints por inferencia automática, integrándose con el resto del ecosistema BehaVERT para pasar de vídeo a clasificación de comportamiento en un solo paso. La licencia AGPL-3.0, impuesta por el uso de Ultralytics, condiciona su uso en productos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO12-pose (Ultralytics); `oft-pose`: YOLO12s-pose, `sbea-pose`: YOLO12m-pose |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de PyTorch; compatible con exportaciones de Ultralytics) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch) + `config.json` por carpeta |
| Keypoints | 12 por raton (nose, left ear, right ear, thoracic center, left forelimb/forepaw, right forelimb/forepaw, tail base, left hindlimb/hindpaw, right hindlimb/hindpaw, tail middle, tail tip, body center) |
| Tamano del repo | 0,1 GB |
| Resolucion de entrada recomendada | `imgsz 1440` (oft-pose), `imgsz 1504` (sbea-pose) |

## Arquitectura y entrenamiento

Ambos modelos emplean la arquitectura YOLO12-pose de Ultralytics, un detector de objetos de una etapa con cabeza de keypoints. `oft-pose` usa el backbone YOLO12s (variante small) y `sbea-pose` el YOLO12m (variante medium). La salida es un conjunto de 12 coordenadas normalizadas por ratón detectado, con un `max_det` recomendado de 1 (oft) o 2 (sbea) ratones por fotograma.

Según la model card, el entrenamiento se realizó con fotogramas anotados manualmente: para `oft-pose`, ratones individuales en campo abierto con vista cenital a tamaño de imagen 1440; para `sbea-pose`, fotogramas de las grabaciones del Social Behavior Atlas (Han et al., *Nature Machine Intelligence* 2024) a tamaño 1504, empleados en la reconstrucción 3D de dichas grabaciones. No se especifican en la información disponible el número de imágenes, la composición del dataset, ni si hubo aumento de datos o ajuste fino adicional. Tampoco se detallan innovaciones técnicas más allá de las propias de YOLO12.

## Capacidades

- Estimación de pose de ratón con 12 keypoints anatómicos por individuo.
- Detección multi-ratón por fotograma (hasta 2 con `sbea-pose` en configuraciones SBeA).
- Inferencia sobre vídeo en streaming mediante `model.predict(..., stream=True)`.
- Integración directa con el pipeline BehaVERT (`oft-pose` alimenta `oft-behavior` para clasificación de comportamiento).
- Exportación a otros formatos a través de las utilidades de Ultralytics (no documentado en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un modelo de visión.
- No realiza seguimiento (tracking) de identidad entre fotogramas ni entre vistas de cámara; eso queda a cargo del usuario.
- Capacidades multilingües: no aplica.

## Casos de uso

- Análisis de comportamiento en campo abierto: `oft-pose` procesa vídeos cenitales de un ratón y extrae trayectorias de keypoints que alimentan el modelo `oft-behavior` para clasificar conductas (acicalamiento, locomoción, rearing) en un solo comando `behavert decode`.
- Estudios de interacción social: `sbea-pose` detecta dos ratones por vista de cámara en grabaciones tipo SBeA, permitiendo analizar proximidad, orientación y contacto entre individuos.
- Reconstrucción 3D de pose: al combinar varias vistas de cámara con `sbea-pose`, se pueden triangular las coordenadas 2D y obtener pose 3D, tal como se usó en el trabajo original.
- Fenotipado de modelos animales: cuantificación automática de patrones motores en ratones knock-out o tratados, sustituyendo la anotación manual de keypoints por inferencia a `imgsz 1440`/`1504`.
- Análisis de marcha y cinemática de extremidades: los keypoints de extremidades anteriores y posteriores permiten medir ángulos articulares y ciclos de zancada a partir de las coordenadas normalizadas.
- Integración en pipelines de neurociencia de sistemas: combinación con registros electrofisiológicos o de calcium imaging sincronizados con el vídeo, usando los keypoints como variable de comportamiento alineada temporalmente.
- Docencia y prototipado rápido: al cargarse con `hf_hub_download` y `ultralytics.YOLO`, sirve como punto de partida para cursos o proyectos que necesiten pose animal sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, YOLO12s-pose y YOLO12m-pose son modelos ligeros (repo de 0,1 GB) y caben holgadamente en GPUs de consumo, pero no se confirma un valor concreto.
- GPU recomendadas: no disponible. Por el tamaño de los pesos, una RTX 3060/4060 o superior debería ser suficiente para inferencia, aunque no está verificado en la documentación.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio (0,1 GB) y la familia YOLO12s/m, pero el dato no está confirmado.
- Opciones de despliegue: Ultralytics (`ultralytics.YOLO`), pipeline BehaVERT (`pip install "behavert[pose]"`), y exportaciones estándar de Ultralytics (ONNX, TensorRT, etc.) aunque no documentadas en la model card.
- Latencia y throughput: no disponibles. La resolución de entrada alta (`imgsz 1440`/`1504`) incrementa el coste computacional frente a los 640 habituales en YOLO.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Especie | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BehaVERT-pose (este) | YOLO12-pose | 12 | Ratón | AGPL-3.0 | Hugging Face |
| DeepLabCut | Redes específicas (ResNet, etc.) | Configurable | Cualquiera | LGPL-3.0 (código) | GitHub |
| SLEAP | Redes específicas | Configurable | Cualquiera (multi-animal) | BSD-3 | GitHub |
| Ultralytics YOLO-pose genérico | YOLO | 17 (persona) | Humano | AGPL-3.0 | Ultralytics |

No se dispone de datos de rendimiento comparativo (mAP, PCK) en la información proporcionada para establecer una comparación cuantitativa con DeepLabCut o SLEAP.

## Limitaciones y advertencias

- No realiza seguimiento de identidad entre fotogramas ni entre vistas de cámara; con varios ratones, la asignación de identidades queda al usuario.
- Entrenado para condiciones específicas (campo abierto cenital y SBeA); el rendimiento fuera de esos dominios (otras cepas, iluminación, ángulos) no está documentado.
- No se han publicado métricas de precisión (mAP, PCK, error de píxel) en la información disponible, lo que dificulta evaluar su calidad objetiva.
- Licencia AGPL-3.0 impuesta por Ultralytics: cualquier uso en servicios de red o productos derivados obliga a liberar el código bajo la misma licencia; no es apta para productos comerciales cerrados sin licencia comercial de Ultralytics.
- Al usar `sbea-pose` con grabaciones SBeA, la model card pide citar también el paper de Han et al. (2024).
- Riesgo de falsos positivos o detecciones espurias con `conf` bajo (0,05 recomendado): conviene validar visualmente con `--overlay` en el pipeline BehaVERT.
- Al ser un modelo de visión, no tiene sesgos lingüísticos ni de alucinación textual, pero sí puede fallar en oclusiones, reflejos o ratones parcialmente fuera de cuadro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShinSeungJ/behavert-pose
- Repositorio del proyecto BehaVERT: https://github.com/ShinSeungJ/BehaVERT
- Modelos de comportamiento: https://huggingface.co/ShinSeungJ/behavert
- Paper (IJCV 2026): https://doi.org/10.1007/s11263-026-02834-y
- Paper SBeA (Han et al., Nature Machine Intelligence 2024): no disponible en la información proporcionada
- Ultralytics (licencia): https://ultralytics.com/license
