# yihong1120/Construction-Hazard-Pose

## Resumen

Construction Hazard Pose es un modelo de estimación de pose y detección de objetos orientado a la seguridad en obras de construcción, desarrollado por el usuario yihong1120 en colaboración con el socio industrial CHANG-DAR. Se basa en la familia YOLO26 de Ultralytics y detecta 26 clases de objetos relevantes en obra (personas, maquinaria, vehículos e infraestructura), asignando a cada instancia una caja delimitadora y hasta 17 puntos clave específicos de la clase.

El modelo resuelve un problema concreto: la monitorización automática de riesgos laborales y de maquinaria en entornos de construcción, donde la pose de los trabajadores y la disposición de la maquinaria permiten detectar situaciones peligrosas. Es relevante porque, a diferencia de los modelos de pose genéricos centrados solo en personas, amplía la detección de keypoints a maquinaria pesada (por ejemplo, el brazo y el cucharón de una excavadora) y a vehículos de obra.

Se publica en cinco tamaños (n, s, m, l, x) con pesos en múltiples precisiones (FP32, FP16 e INT8 mediante cuantización post-entrenamiento) y formatos de despliegue (PyTorch, ONNX y TensorRT). El repositorio ocupa 1,2 GB y la validación se realizó sobre 3.865 imágenes originales con 23.780 objetos etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), estimación de pose y detección de objetos |
| Parametros totales | No disponible (cinco variantes: YOLO26n, s, m, l, x) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 640 x 640) |
| Tipos de cuantizacion | FP32, FP16, INT8 (PTQ parcial y PTQ completa) |
| Idiomas soportados | en |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch, ONNX, TensorRT |
| Tarea (pipeline) | Keypoint detection |
| Clases detectadas | 26 (personas, maquinaria, vehículos, infraestructura) |
| Keypoints por instancia | Hasta 17, específicos por clase |
| Tamaño del repositorio | 1,2 GB |
| Dataset de entrenamiento | yihong1120/CHD-Pose-Dataset |
| DOI | 10.57967/hf/13028 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 de Ultralytics, una red de detección de una sola etapa extendida con una cabeza de estimación de pose que predice, para cada instancia detectada, una caja delimitadora y hasta 17 puntos clave definidos según la clase del objeto. Las definiciones de keypoints, reglas de visibilidad y esqueletos se documentan en el fichero `keypoint_schema.json` del repositorio. La entrada estándar en los benchmarks es de 640 x 640 píxeles.

El entrenamiento se realizó durante 100 épocas con datos aumentados sobre el dataset CHD-Pose. La validación se llevó a cabo sobre 3.865 imágenes originales de validación con 23.780 objetos etiquetados. Para la cuantización INT8 se aplicó PTQ (cuantización post-entrenamiento) usando 512 imágenes originales de entrenamiento para calibrar la entropía, en dos variantes: PTQ parcial (toda la cabeza de pose en FP16) y PTQ completa (las 33 convoluciones de la cabeza en INT8). No se empleó QAT (cuantización con entrenamiento). La lista completa de clases se divide en grupos: personas y señalización (person, safety_cone), movimiento de tierras (excavator, bulldozer, loader, road_roller, asphalt_paver), elevación y cimentación (crane, forklift, aerial_work_platform, piling_rig), vehículos de obra y transporte (dump_truck, concrete_mixer_truck, concrete_pump_truck, flatbed_truck, box_truck, semi_trailer), vehículos de emergencia y carretera (fire_truck, pickup_truck, van, car, bus, motorcycle, bicycle) e infraestructura y procesamiento (utility_pole, mobile_crusher).

## Capacidades

- Detección de objetos en 26 clases propias de entornos de obra de construcción.
- Estimación de pose con hasta 17 puntos clave por instancia, con esquemas específicos por clase: articulaciones de trabajadores y puntos estructurales de maquinaria (brazo y cucharón de excavadora, por ejemplo).
- Detección simultánea de personas, maquinaria pesada, vehículos de obra, vehículos de carretera e infraestructura en una sola pasada.
- Inferencia en tiempo real con latencias de milisegundos según el tamaño y la precisión del modelo.
- Exportación a varios formatos de despliegue: PyTorch, ONNX y TensorRT.
- Cuantización INT8 mediante PTQ para reducir el tamaño y la latencia del modelo.
- Salida con puntuaciones de confianza por detección y por keypoint (el umbral de ejemplo usado en las imágenes es 0,50).
- No soporta texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión por computador.

## Casos de uso

- Monitorización de seguridad laboral en tiempo real: una cámara de obra alimenta al modelo para detectar trabajadores y estimar su pose (por ejemplo, posición corporal), lo que permite señalar posturas o situaciones de riesgo y generar alertas cuando un operario queda expuesto.
- Detección de proximidad entre personas y maquinaria: al combinar las cajas y keypoints de personas y de excavadoras o grúas, un sistema supervisor puede alertar cuando un trabajador se sitúa dentro del radio de giro o del alcance de una máquina.
- Control de maquinaria en la obra: los keypoints específicos de excavadoras, grúas y plataformas elevadoras permiten supervisar la orientación del brazo o del cucharón y detectar maniobras fuera de procedimiento.
- Análisis de flujo de vehículos de obra y logística de planta: la detección de camiones, hormigoneras, camiones grúa y vehículos de carretera posibilita conteos y seguimiento de rutas dentro del recinto.
- Auditoría automática de registros de vídeo: procesar grabaciones almacenadas para elaborar informes de incidentes, con cadenas de evidencia basadas en detecciones y poses etiquetadas por clase.
- Soluciones de vigilancia perimetral en obras: con las variantes YOLO26n en FP16 (latencia mediana de 1,04 ms y 5.848 imágenes/s en lote de 16 sobre RTX 4090) se puede desplegar una inferencia de alta frecuencia por cámara para múltiples cámaras simultáneas.
- Integración en plataformas de gestión de obra basadas en visión: los pesos ONNX y TensorRT permiten incrustar el modelo en flujos de procesamiento existentes con control de precisión y latencia.

## Benchmarks y rendimiento

Evaluación sobre 3.865 imágenes originales de validación de CHD-Pose con 23.780 objetos etiquetados. Se muestran las métricas de Pose mAP50-95 y Box mAP50-95 por tamaño y precisión:

| Modelo | Entrada | Épocas | Pose FP32 | Pose FP16 | Pose PTQ parcial | Pose PTQ completa |
|---|---:|---:|---:|---:|---:|---:|
| YOLO26n | 640 | 100 | 8,94 % | 8,94 % | 8,27 % | 6,35 % |
| YOLO26s | 640 | 100 | 12,60 % | 12,58 % | 5,83 % | 0,82 % |
| YOLO26m | 640 | 100 | 14,30 % | 14,26 % | 13,77 % | 12,25 % |
| YOLO26l | 640 | 100 | 14,60 % | 14,61 % | 3,51 % | 3,25 % |
| YOLO26x | 640 | 100 | 15,69 % | 15,68 % | 15,55 % | 14,76 % |

| Modelo | Entrada | Épocas | Box FP32 | Box FP16 | Box PTQ parcial | Box PTQ completa |
|---|---:|---:|---:|---:|---:|---:|
| YOLO26n | 640 | 100 | 33,32 % | 33,33 % | 31,67 % | 30,17 % |
| YOLO26s | 640 | 100 | 42,10 % | 42,10 % | 28,31 % | 23,93 % |
| YOLO26m | 640 | 100 | 45,08 % | 45,10 % | 44,39 % | 43,48 % |
| YOLO26l | 640 | 100 | 46,97 % | 46,96 % | 28,65 % | 28,46 % |
| YOLO26x | 640 | 100 | 48,91 % | 48,89 % | 48,51 % | 47,65 % |

Datos destacados de los autores:

- El mejor Pose mAP corresponde a YOLO26x FP32, con un 15,69 % en keypoints y un 48,91 % en cajas.
- YOLO26x PTQ parcial fue el modelo más rápido en mantener al menos el 95 % del mejor Pose mAP, con una latencia mediana de 3,46 ms en lote 1.
- YOLO26n FP16 registró la latencia mediana más baja (1,04 ms) y el mayor rendimiento en lote de 16: 5.848 imágenes/s.
- YOLO26m en lote 16: FP16 alcanzó 1.326 imágenes/s frente a 1.055 de la PTQ parcial, con Pose mAP de 14,26 % frente a 13,77 %.
- La cuantización INT8 es sensible al tamaño: la PTQ parcial redujo el Pose mAP 6,74 puntos en YOLO26s y 11,10 puntos en YOLO26l respecto a FP16; los autores recomiendan FP16 para estos tamaños.

## Requisitos de hardware

- VRAM estimada: los pesos ONNX van desde 5,69 MiB (YOLO26n FP16) hasta modelos YOLO26x de mayor tamaño; el repositorio completo ocupa 1,2 GB. En inferencia real la VRAM adicional depende del tamaño de lote y de la resolución de entrada; no se proporcionan cifras exactas de VRAM en la información disponible.
- GPU recomendadas: las mediciones proporcionadas se hicieron sobre una NVIDIA RTX 4090. Para despliegues en servidor son aplicables GPU como A100, H100 o L40 según el tamaño de lote requerido.
- GPU de consumo: sí, cabe en GPU de consumo; con RTX 4090 se obtuvieron latencias medianas de 1,04 ms (YOLO26n FP16) a 3,46 ms (YOLO26x PTQ parcial) en lote 1.
- Opciones de despliegue: PyTorch, ONNX Runtime, TensorRT; la librería declarada es `ultralytics`, lo que permite cargar los pesos con el flujo estándar de Ultralytics.
- Latencia y rendimiento (RTX 4090): YOLO26n FP32: 1,53 ms mediana, p95 de 3,81 ms, 2.600 imágenes/s en lote 16; YOLO26n FP16: 1,04 ms mediana, p95 de 3,22 ms, 5.848 imágenes/s en lote 16; YOLO26m FP16: 1.326 imágenes/s en lote 16.
- Nota: los nombres de precisión describen el grafo exportado; TensorRT puede usar precisiones de acumulación internas distintas.

## Comparativa con modelos similares

| Modelo | Tarea principal | Clases | Keypoints | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Construction Hazard Pose (YOLO26) | Pose y detección en obra | 26 específicas de obra | Hasta 17 por clase (incluye maquinaria) | AGPL-3.0 | Hugging Face (yihong1120/Construction-Hazard-Pose) |
| Modelos YOLO de pose estándar (familia YOLO) | Pose de personas | Centrados en persona | Keypoints humanos estándar | Licencia del fabricante (habitualmente AGPL-3.0 o comercial) | Disponibles en el repositorio de Ultralytics; no incluidos en la información proporcionada |
| Modelos de estimación de pose genéricos (por ejemplo, de keypoints humanos) | Pose de personas | Centrados en persona | Keypoints humanos | Variables | No comparados en la información disponible |

No se han encontrado comparaciones directas con otros modelos en la información proporcionada; la tabla anterior destaca únicamente las diferencias funcionales conocidas.

## Limitaciones y advertencias

- Sesgos: el modelo se entrenó con el dataset CHD-Pose; su precisión depende de la similitud de los escenarios, iluminación, ángulo de cámara y tipos de maquinaria con los dados en entrenamiento. No se documentan evaluaciones de sesgo demográfico.
- Riesgo de alucinación: como todo detector de visión, puede producir detecciones falsas positivas o puntos clave imprecisos cuando el objeto está ocluido o parcialmente fuera de plano; los keypoints tienen puntuación de confianza y deben filtrarse con umbrales.
- Rendimiento de pose: los valores de Pose mAP50-95 son moderados (máximo 15,69 % en YOLO26x FP32), lo que indica que la estimación de keypoints, especialmente en maquinaria, es menos fiable que la detección de cajas (hasta 48,91 %).
- Cuantización INT8: la PTQ completa degrada de forma severa el rendimiento en algunos tamaños (Pose mAP de 0,82 % en YOLO26s y 3,25 % en YOLO26l). Los autores recomiendan usar FP16 en esos casos; la cuantización INT8 debe validarse antes de producción.
- Limitaciones de idioma: no aplica; el modelo no procesa texto. Los únicos metadatos de idioma son `en`.
- Restricciones de licencia: AGPL-3.0; su uso en servicios en red implica obligaciones de compartir el código fuente modificado según la licencia AGPL. Debe revisarse con el equipo legal antes de despliegues comerciales cerrados.
- Texto de la model card truncado en la información proporcionada: la tabla de descargas ONNX está cortada tras YOLO26n PTQ parcial, por lo que faltan datos de las variantes restantes.
- Contexto de uso: los datos de latencia y rendimiento provienen de mediciones en una RTX 4090 con resoluciones y lotes concretos; deben reproducirse en el hardware de destino.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/yihong1120/Construction-Hazard-Pose
- Dataset CHD Pose: https://huggingface.co/datasets/yihong1120/CHD-Pose-Dataset
- Código fuente en GitHub: https://github.com/yihong1120/Construction-Hazard-Detection
- DOI del modelo: https://doi.org/10.57967/hf/13028
- Benchmarks del repositorio: ./BENCHMARKS.md
- Socio industrial CHANG-DAR: https://www.changdar.com.tw/
- Licencia del modelo: ./LICENSE
