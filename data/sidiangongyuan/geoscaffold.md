# sidiangongyuan/GeoScaffold

## Resumen

GeoScaffold es una pérdida auxiliar de entrenamiento para detectores 3D colaborativos en entornos V2X (vehicle-to-everything). No es un modelo generativo ni un LLM: es un método de supervisión densa que se aplica durante el entrenamiento de detectores de objetos 3D basados en nubes de puntos LiDAR y se elimina en inferencia, de modo que el detector final conserva su arquitectura, coste de comunicación y coste computacional originales. Lo desarrollan investigadores de la Renmin University of China, la Universidad de Tsinghua y QiYuanLab.

El mecanismo consiste en predecir, en cada ancla positiva, qué celdas de una rejilla superpuesta al ancla caen dentro de la caja ground-truth, proporcionando una señal de localización mucho más densa que la regresión directa de parámetros de caja. El repositorio publica los checkpoints de 11 métodos de fusión (AttFuse, F-Cooper, CoBEVT, Where2comm, V2X-ViT, V2VNet, DiscoNet, CoAlign, ERMVP, HEAL y otros) en el benchmark UrbanIng-V2X, tanto en versión nativa como con GeoScaffold, además de detectores de referencia Ego-only, Early Fusion y Late Fusion.

Su relevancia radica en que mejora la localización de cajas en percepción colaborativa sin incrementar el coste en producción: según la model card, en el split de validación de UrbanIng-V2X eleva AP@0.5 en 0,98 puntos y AP@0.7 en 0,55 puntos de media sobre 11 métodos de fusión. El repositorio ocupa 1,2 GB y los checkpoints individuales pesan entre 25 y 85 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: checkpoints de detectores 3D colaborativos basados en LiDAR (AttFuse, F-Cooper, CoBEVT, Where2comm, V2X-ViT, V2VNet, DiscoNet, CoAlign, ERMVP, HEAL, entre otros) |
| Parametros totales | No disponible (los checkpoints pesan entre 25,3 MB y 84,9 MB según el método) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de percepción 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión 3D / nubes de puntos) |
| Licencia | UCLA Academic Software License (uso académico y de investigación sin ánimo de lucro); el dataset UrbanIng-V2X subyacente es CC BY-NC-ND 4.0 |
| Formato de pesos | PyTorch `.pth` (`net_epoch20.pth`, `net_epoch30.pth`, `net_epoch40.pth`, `net_epoch60.pth` según el método) |

## Arquitectura y entrenamiento

GeoScaffold no define una arquitectura de red propia, sino un módulo de supervisión que se acopla a detectores 3D colaborativos existentes. En cada ancla positiva, una cabeza auxiliar predice una rejilla binaria sobre el ancla indicando qué celdas quedan dentro de la caja ground-truth. Esta supervisión densa guía al detector hacia cajas mejor localizadas, atacando un problema conocido de la percepción colaborativa: el NMS tiende a descartar la caja colaborativa mejor localizada en favor de la de mayor puntuación. La cabeza auxiliar se elimina en inferencia, por lo que el detector resultante mantiene intactos su arquitectura, su protocolo de comunicación y su coste de inferencia.

El entrenamiento se realiza sobre el benchmark UrbanIng-V2X. Cada pareja Native/+GeoScaffold comparte datos, semilla, orden de muestras, aumentación, configuración de optimizador, planificación de learning rate y número de épocas, de modo que la única diferencia es la pérdida auxiliar. Los checkpoints publicados corresponden a la época final de cada ejecución (20, 30, 40 o 60 épocas según el método) y el código lee el checkpoint y la configuración desde el directorio pasado con `--model_dir`. No se detallan en la información disponible el número de tokens, la composición del dataset ni si se empleó RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Detección de objetos 3D sobre nubes de puntos LiDAR en escenarios de conducción autónoma.
- Percepción colaborativa V2X: fusión de información entre vehículos y/o infraestructura (V2V, V2I) mediante métodos intermedios, tempranos y tardíos.
- Mejora de la localización de cajas 3D mediante supervisión densa en entrenamiento (GeoScaffold), sin coste adicional en inferencia.
- Compatibilidad con múltiples métodos de fusión: AttFuse, F-Cooper, CoBEVT, Where2comm, V2X-ViT, V2VNet, DiscoNet, CoAlign, ERMVP, HEAL y los detectores de referencia Ego-only, Early Fusion y Late Fusion.
- Evaluación con métricas AP@0.3, AP@0.5 y AP@0.7 sobre el split de validación de UrbanIng-V2X (cruces 1 y 2).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión 2D, tool calling, agentes ni multilingüismo.

## Casos de uso

- Percepción colaborativa en intersecciones urbanas: desplegar un detector con GeoScaffold (por ejemplo V2X-ViT + GeoScaffold, con AP@0.5 de 29,08) en vehículos conectados que comparten características intermedias para detectar vehículos y peatones ocultos en cruces, aprovechando que la pérdida auxiliar no añade latencia ni ancho de banda en inferencia.
- Investigación académica en detección 3D colaborativa: usar los pares Native/+GeoScaffold como línea base reproducible para estudiar el efecto de la supervisión densa de localización, ya que cada par comparte semilla, datos y planificación de entrenamiento.
- Desarrollo de sistemas V2I en infraestructura de tráfico: emplear los checkpoints de Early Fusion o Late Fusion como referencia y comparar frente a métodos intermedios con GeoScaffold para decidir el compromiso entre coste de comunicación y precisión de localización.
- Validación de protocolos de comunicación V2X: evaluar cómo afecta la localización mejorada a la selección de mensajes en métodos como Where2comm (+GeoScaffold alcanza AP@0.5 de 26,16 frente a 24,89 en nativo), relevante para diseñar esquemas de compresión de características.
- Benchmarking de nuevos detectores colaborativos: integrar la pérdida GeoScaffold en un detector propio y comparar su ganancia frente a los 11 métodos publicados en UrbanIng-V2X, usando los checkpoints liberados como referencia.
- Formación y docencia en conducción autónoma: utilizar el repositorio y los checkpoints (25-85 MB por modelo) como material práctico para ilustrar fusión V2X y supervisión densa en detección 3D, con requisitos de hardware modestos.
- Análisis de robustez de localización a distintos umbrales de IoU: los resultados AP@0.3/0.5/0.7 publicados permiten estudiar cómo la ganancia de GeoScaffold se concentra en umbrales estrictos (por ejemplo F-Cooper pasa de 11,19 a 12,57 en AP@0.7).

## Benchmarks y rendimiento

Resultados en el split de validación de UrbanIng-V2X (cruces 1 y 2), AP en porcentaje, checkpoints finales:

| Método | Variante | AP@0.3 | AP@0.5 | AP@0.7 |
|---|---|---|---|---|
| Ego-only | referencia | 22,55 | 16,12 | 5,41 |
| Early Fusion | referencia | 23,76 | 17,35 | 6,46 |
| Late Fusion | referencia | 27,25 | 19,40 | 6,88 |
| AttFuse | Native | 24,25 | 18,18 | 7,16 |
| AttFuse | +GeoScaffold | 25,19 | 18,89 | 7,30 |
| F-Cooper | Native | 31,62 | 25,35 | 11,19 |
| F-Cooper | +GeoScaffold | 33,12 | 27,43 | 12,57 |
| CoBEVT | Native | 28,27 | 22,45 | 8,76 |
| CoBEVT | +GeoScaffold | 28,53 | 22,94 | 9,07 |
| Where2comm | Native | 30,21 | 24,89 | 11,13 |
| Where2comm | +GeoScaffold | 30,90 | 26,16 | 11,78 |
| V2X-ViT | Native | 33,86 | 26,38 | 11,16 |
| V2X-ViT | +GeoScaffold | 36,35 | 29,08 | 12,58 |
| V2VNet | Native | 22,84 | 17,11 | 6,65 |
| V2VNet | +GeoScaffold | 23,48 | 17,95 | 7,07 |
| DiscoNet | Native | 30,64 | 25,52 | 11,37 |
| DiscoNet | +GeoScaffold | 30,84 | 25,75 | 11,61 |
| CoAlign | Native | 28,22 | 19,96 | 7,38 |
| CoAlign | +GeoScaffold | 28,27 | 20,10 | 7,45 |
| ERMVP | Native | 29,19 | 23,76 | 10,04 |
| ERMVP | +GeoScaffold | 29,86 | 24,15 | 10,72 |

La model card indica que, de media sobre 11 métodos de fusión, GeoScaffold mejora AP@0.5 en 0,98 puntos y AP@0.7 en 0,55 puntos. Los resultados de HEAL no aparecen completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints pesan entre 25,3 MB y 84,9 MB, por lo que el modelo en memoria es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por el tamaño de los checkpoints, una RTX 3060 o superior es suficiente para inferencia, y para entrenamiento se recomienda una GPU con al menos 16-24 GB (RTX 4090, A100, H100) según el tamaño de lote y el método de fusión.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño de los pesos (decenas de MB).
- Opciones de despliegue: el código oficial en PyTorch (repositorio de GitHub) lee el checkpoint y la configuración desde `--model_dir`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Contexto | Rendimiento (AP@0.5 en UrbanIng-V2X) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GeoScaffold + V2X-ViT | Detector 3D colaborativo con pérdida auxiliar | Checkpoint de 42,0 MB | No aplica | 29,08 | UCLA Academic Software License | Hugging Face y GitHub |
| V2X-ViT (Native) | Detector 3D colaborativo | Checkpoint de 38,3 MB | No aplica | 26,38 | UCLA Academic Software License | Hugging Face y GitHub |
| F-Cooper + GeoScaffold | Detector 3D colaborativo con pérdida auxiliar | Checkpoint de 31,6 MB | No aplica | 27,43 | UCLA Academic Software License | Hugging Face y GitHub |
| Where2comm + GeoScaffold | Detector 3D colaborativo con comunicación selectiva | Checkpoint de 31,6 MB | No aplica | 26,16 | UCLA Academic Software License | Hugging Face y GitHub |
| Late Fusion (referencia) | Fusión tardía de detecciones | Checkpoint de 25,3 MB | No aplica | 19,40 | UCLA Academic Software License | Hugging Face y GitHub |

No se dispone de comparativas con modelos de otras familias (por ejemplo, detectores 3D de un solo vehículo como PointPillars o CenterPoint) en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: UCLA Academic Software License cubre únicamente uso académico y de investigación sin ánimo de lucro; el uso comercial requiere permisos adicionales no detallados.
- El dataset de entrenamiento, UrbanIng-V2X, se distribuye bajo CC BY-NC-ND 4.0, lo que añade restricciones de no uso comercial y no derivados sobre los datos.
- GeoScaffold es una pérdida de entrenamiento: no aporta mejoras si se usa el checkpoint nativo sin reentrenar; la ganancia depende de reentrenar cada detector con la pérdida auxiliar.
- Las mejoras medias son moderadas (0,98 puntos de AP@0.5 y 0,55 de AP@0.7 sobre 11 métodos) y variables: en CoAlign la ganancia en AP@0.5 es de solo 0,14 puntos.
- Los resultados publicados corresponden únicamente al split de validación de UrbanIng-V2X (cruces 1 y 2); no hay datos de generalización a otros datasets o entornos.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje; los riesgos se limitan a la precisión de detección 3D en condiciones no representadas en el dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- No se especifican requisitos de hardware ni latencias medidas, lo que dificulta estimar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sidiangongyuan/GeoScaffold
- Paper (arXiv): https://arxiv.org/abs/2611.27667
- Código (GitHub): https://github.com/sidiangongyuan/GeoScaffold
- Licencia (UCLA Academic Software License): archivo LICENSE en el repositorio de Hugging Face y en el de GitHub
