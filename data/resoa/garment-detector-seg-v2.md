# resoa/garment-detector-seg-v2

## Resumen

`resoa/garment-detector-seg-v2` es un modelo de detección de objetos con segmentación de instancias especializado en prendas de vestir y complementos, entrenado sobre el conjunto de datos Fashionpedia con 46 clases. Lo publica el usuario `resoa` en Hugging Face bajo infraestructura de la plataforma y se distribuye con licencia Apache 2.0.

El modelo parte de la familia RF-DETR en su variante de segmentación `RFDETRSegSmall` y se ha ajustado durante 10 épocas en una GPU de Colab (12,033 horas de entrenamiento registradas). Su pipeline declarado es `object-detection` y el repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto orientado a despliegue en entornos con recursos limitados.

Es relevante para proyectos de visión por computador aplicada al sector moda, comercio electrónico y catalogación de inventario, donde se necesita localizar y segmentar prendas individuales (camisetas, pantalones, bolsos, accesorios) en imágenes de producto o de usuario. La segmentación por instancia permite obtener máscaras por prenda, algo útil para tareas de virtual try-on, limpieza de fondos o anotación automática, aunque el rendimiento desciende de forma notable en las categorías de piezas pequeñas y ribetes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (familia DETR, variante de segmentación `RFDETRSegSmall`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño del repositorio 0,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR, una familia de detectores de objetos derivada de la arquitectura DETR (Detection Transformer) con un backbone preentrenado y un cabezal de detección y máscaras por instancia. En esta versión se emplea la variante `RFDETRSegSmall`, que añade una rama de predicción de máscaras para segmentación de instancias. No se ha publicado información sobre el número de parámetros ni sobre el backbone concreto.

El ajuste se realizó sobre Fashionpedia con 46 clases, divididas en prendas principales (0–12), accesorios (13–26) y partes de prenda y ribetes (27–45). El entrenamiento duró 10 épocas en una GPU de Colab con un tiempo total documentado de 12,033 horas. No se mencionan técnicas de RLHF, DPO ni estrategias específicas de aumento de datos o decodificación especulativa.

## Capacidades

- Detección de objetos en imágenes con 46 clases propias de Fashionpedia (prendas, accesorios, partes y ribetes).
- Segmentación de instancias: genera máscaras por cada objeto detectado, no solo cuadros delimitadores.
- Localización de prendas principales con alto rendimiento relativo (Box mAP de 0,6203 en las clases 0–12).
- Detección de accesorios (clases 13–26) con Box mAP de 0,5392.
- Reconocimiento de partes de prenda y ribetes (clases 27–45) con Box mAP de 0,2062.
- Inferencia mediante el pipeline `object-detection` de Hugging Face Transformers.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo de pensamiento ni capacidades de audio.

## Casos de uso

- Catalogación automática de productos de moda: el modelo puede procesar imágenes de catálogo y devolver, por prenda y accesorio detectado, una etiqueta de clase y una máscara, suficiente para generar fichas de producto estructuradas y agrupar inventario por categoría sin anotación manual.
- Anotación asistida para conjuntos de datos de moda: al ser un modelo pequeño con salida de detección y segmentación, se puede usar como preetiquetador en pipelines de datos de Fashionpedia o de conjuntos propios, reduciendo el trabajo de revisión humana y manteniendo un licencia Apache 2.0 compatible con uso comercial.
- Virtual try-on y cambio de prenda: la máscara por instancia permite aislar la camiseta, pantalón o vestido del usuario para sustituirlo por otra prenda; el rendimiento en prendas principales (Box mAP 0,6203) es adecuado para este escenario, siempre revisando casos límite.
- Limpieza de fondos y recortes para e-commerce: extraer la prenda principal con su máscara para componer imágenes de producto sobre fondo blanco o neutro, sin necesidad de anotación. La segmentación de instancias evita recortes manuales.
- Moderación y búsqueda visual en marketplaces: indexar imágenes de anuncios por conjunto de clases detectadas (tipo de prenda, accesorios) para filtrar contenido o habilitar filtros visuales de búsqueda.
- Análisis de conjuntos de imágenes de usuario (UGC): cuantificar frecuencia de prendas y accesorios en fotos de clientes para estudios de tendencias o de marca, aprovechando la salida estructurada.
- Sistemas de recomendación de tallas o ajuste: la localización de la prenda principal y su máscara pueden alimentar módulos posteriores de estimación de ajuste, aunque requeriría complementar el modelo con estimadores específicos.

## Benchmarks y rendimiento

Evaluación COCO completa sobre Fashionpedia `val2020` (1.158 imágenes):

| Metrica | Score |
|---|---:|
| Box mAP@[.50:.95] | 0,4246 |
| Box mAP@50 | 0,5541 |
| Mask mAP@[.50:.95] | 0,3703 |
| Mask mAP@50 | 0,5201 |
| Main Garments (0–12) Box mAP | 0,6203 |
| Accessories (13–26) Box mAP | 0,5392 |
| Garment Parts & Trims (27–45) Box mAP | 0,2062 |
| Small Trim (<32 px) Recall @ 0,30 | 0,1009 (575 GT) |

El autor referencia los ficheros `per_class_v2.json` y `eval_v2.json` del repositorio para el desglose completo por clase, no disponibles en el contenido proporcionado. No se han publicado comparativas con otros detectores de moda en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un detector `Small` del tamaño del repositorio (0,1 GB) es esperable que quepa en GPUs de consumo, pero no hay cifras oficiales.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una GPU de Colab (modelo no indicado, 12,033 horas totales).
- Cabe en consumer GPU: probable por el tamaño del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: pipeline `object-detection` de Hugging Face Transformers; compatible con librerías de la familia RF-DETR. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado resultados de modelos comparables en la información disponible. Los modelos de detección de prendas de referencia (por ejemplo, variantes DETR estándar o modelos específicos de Fashionpedia) podrían servir como comparativa, pero no se aportan métricas para establecerla.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resoa/garment-detector-seg-v2` | no disponible | no aplica | Box mAP 0,4246; Mask mAP 0,3703 (Fashionpedia val2020) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en partes de prenda y ribetes: Box mAP de 0,2062 para las clases 27–45, y Recall @ 0,30 de 0,1009 para ribetes pequeños (<32 px, 575 GT). No es fiable para elementos finos o de pequeño tamaño.
- No se documentan sesgos conocidos, pero el entrenamiento sobre Fashionpedia puede heredar sesgos de composición del dataset (tipos de prenda, estilos y demografía de las imágenes).
- Riesgo de alucinación o falsos positivos/negativos en imágenes fuera de dominio (productos no de moda, iluminación adversa, prendas superpuestas).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar cumplimiento de las obligaciones de la licencia.
- El repo ocupa 0,1 GB y no se indica el formato exacto de pesos, por lo que conviene verificar compatibilidad con el pipeline `object-detection` antes de integrar.
- Solo 10 épocas de entrenamiento: la madurez del modelo es limitada y no hay validación adicional fuera del conjunto `val2020`.
- No es un modelo de lenguaje: no admite instrucciones, tool calling ni razonamiento; su uso se restringe a visión por computador.
- El autor no ha publicado un desglose per-class en la información proporcionada; los ficheros `per_class_v2.json` y `eval_v2.json` deben consultarse en el repositorio para conocer el rendimiento por clase.

## Enlaces

- Hugging Face: https://huggingface.co/resoa/garment-detector-seg-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
