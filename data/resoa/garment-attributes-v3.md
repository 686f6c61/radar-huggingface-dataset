# resoa/garment-attributes-v3

## Resumen

`resoa/garment-attributes-v3` es un clasificador multi-etiqueta de atributos de prendas de vestir entrenado sobre el conjunto de datos Fashionpedia, con 218 atributos posibles. Lo desarrolla el usuario `resoa` y se publica en Hugging Face bajo licencia Apache 2.0. La versión 3 sustituye la arquitectura de clasificación de la versión 2 por `google/siglip2-base-patch16-384`, lo que eleva la resolución de entrada de 224×224 a 384×384 y multiplica por casi tres el número de tokens espaciales procesados (de 196 a 576), mejorando la detección de detalles finos como costuras, abalorios, herrajes metálicos y ribetes.

El problema que resuelve es la anotación automática de atributos en imágenes de moda con distribuciones muy desequilibradas: el reparto de las 218 clases sigue una cola larga severa. Para atacarlo, la versión 3 introduce Asymmetric Loss (ASL) con `gamma_neg=4.0` y `clip=0.05` en lugar de BCE, y añade una calibración de temperatura fuera de bolsa (`T = 0.3345`) junto con umbrales óptimos por atributo según F1. El resultado es una mejora de Macro-mAP de +0,0949 en el ajuste de recorte `pad=0.25` frente a la versión 2 (0,5590 vs 0,4641), con una probabilidad bootstrap de superioridad de 1.000.

Es relevante ahora porque demuestra un patrón de actualización reproducible y honesto para modelos de visión especializada: mismos datos, mismo arnés de evaluación, y ganancias concentradas precisamente en las clases raras (+0,1141 en el bucket de 100–300 positivos). El modelo tiene 93,3 millones de parámetros y un repositorio de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 base, ViT con patch size 16 a 384×384 (`google/siglip2-base-patch16-384`) + cabeza de clasificación multi-etiqueta |
| Parametros totales | 93.343.706 (93,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); 576 tokens espaciales con entrada de 384×384 |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (modelo de imagen; etiquetas en inglés procedentes de Fashionpedia) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `google/siglip2-base-patch16-384`, un transformer de visión con parches de 16×16 píxeles. A una entrada de 384×384 se generan 576 tokens espaciales, frente a los 196 que produce el mismo backbone a 224×224, lo que permite resolver elementos de menos de 2 píxeles en la imagen original: costuras, abalorios, herrajes metálicos y ribetes. Sobre las representaciones del backbone se aplica una cabeza de clasificación multi-etiqueta con 218 salidas, una por atributo de Fashionpedia.

El entrenamiento utiliza el conjunto Fashionpedia (fotografía de moda de calle y editorial), con el checkpoint de la época 3. La función de pérdida es Asymmetric Loss con `gamma_neg=4.0` y `clip=0.05`, elegida para compensar el desequilibrio severo de las 218 clases. La versión 2 usaba BCE. Además, se ha realizado una calibración de temperatura fuera de bolsa que reduce el error de calibración esperado (ECE) de 0,1109 a 0,0199 con `T = 0.3345`, y se han estimado umbrales por atributo óptimos para F1. Los artefactos auxiliares se distribuyen en el repositorio (`calibration.json`, `per_attribute_v3.json`).

## Capacidades

- Clasificación multi-etiqueta de 218 atributos de prendas sobre imágenes de moda (Fashionpedia).
- Reconocimiento de detalles finos a alta resolución: costuras, abalorios, herrajes metálicos, ribetes y acabados.
- Manejo de colas largas: ASL y umbrales por atributo mejoran de forma marcada las clases raras.
- Salida probabilística calibrada (temperatura `T = 0.3345`, ECE 0,0199), apta para umbralización por atributo.
- Robusta frente a distintos niveles de relleno del recorte: mejora de Macro-mAP de +0,0249 con `pad=0.08`, +0,0949 con `pad=0.25` y +0,2020 con `pad=0.50`.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de la imagen.

## Casos de uso

- Etiquetado automático de catálogo en comercio electrónico: el modelo asigna los 218 atributos de Fashionpedia a cada fotografía de producto, lo que permite generar filtros de búsqueda facetada y fichas de producto sin anotación manual. La calibración incluida permite fijar umbrales por atributo según la precisión exigida por cada categoría.
- Moderación y control de calidad de anuncios de moda: al ser multi-etiqueta y estar calibrado, puede detectar atributos incoherentes con la descripción del vendedor (por ejemplo, una prenda etiquetada como "de cuero" sin herrajes ni acabado compatible), sirviendo de señal de revisión.
- Análisis de tendencias en redes sociales y editoriales: procesar lotes de imágenes de moda de calle y agregar la distribución de atributos por temporada o región; el modelo está entrenado específicamente sobre fotografía de calle y editorial de Fashionpedia, el dominio más cercano a este caso.
- Indexación y búsqueda visual por atributos: construir un índice vectorial o de etiquetas a partir de las 218 salidas y permitir consultas del tipo "vestido con ribete de encaje y botones metálicos", combinando las probabilidades calibradas.
- Enriquecimiento de datasets de visión para entrenamiento posterior: usar el modelo como anotador débil sobre imágenes no etiquetadas, con el filtro de confianza que permiten los umbrales F1-óptimos por atributo, y revisar manualmente solo las clases de baja confianza.
- Automatización de inventario en retail: clasificar fotos de prendas tomadas en tienda o almacén; el modelo avisa de que las fotos de estudio en plano y de fábrica pueden requerir ajuste de umbrales mediante `calibration.json`, por lo que conviene validar en una muestra antes de desplegar.
- Detección de atributos para sistemas de recomendación de moda: alimentar un ranker con las 218 probabilidades como características estructuradas, aprovechando la mejora en clases raras (+0,1141 en Macro-mAP para clases con 100–300 positivos) que suelen ser las más discriminativas en recomendación.

## Benchmarks y rendimiento

Evaluación sobre Fashionpedia `val2020` con 3.711 instancias y 212 etiquetas activas, mismo arnés para ambas versiones:

| Relleno del recorte | v2 (224 px, BCE) Macro-mAP | v3 (384 px, ASL) Macro-mAP | Delta Macro-mAP | Bootstrap P(v3 > v2) | v2 → v3 Micro-F1 |
|---|---:|---:|---:|---:|---:|
| `pad = 0.08` (ajustado) | 0,4798 | 0,5047 | +0,0249 | 1,000 | 0,7234 → 0,6865 |
| `pad = 0.25` (por defecto) | 0,4641 | 0,5590 | +0,0949 (±0,0083) | 1,000 | 0,7038 → 0,7057 |
| `pad = 0.50` (holgado) | 0,3163 | 0,5183 | +0,2020 | 1,000 | 0,6082 → 0,6763 |

Métricas adicionales con `pad = 0.25`:

- Tasa de mejora por etiqueta: 184 de 211 etiquetas mejoran (27 empeoran); tabla completa en `per_attribute_v3.json`.
- Buckets de soporte en cola larga: raras (100–300 positivos de entrenamiento) +0,1141; medias (300–1000) +0,1066; comunes (1000+) +0,0741.
- Calibración fuera de bolsa: temperatura `T = 0.3345`, ECE de 0,1109 a 0,0199.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 93,3 M de parámetros, unos 0,37 GB en fp32 y unos 0,19 GB en fp16/bf16, más el coste de las activaciones a 384×384 (576 tokens espaciales). En fp16 cabe holgadamente por debajo de 1 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM es suficiente; RTX 4090, A100 o H100 permiten lotes grandes y evaluación en paralelo del backsbone y la cabeza.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 16xx, RTX 30xx y 40xx), así como en Apple Silicon con MPS.
- Opciones de despliegue: `transformers` con la clase SigLIP 2 y el pipeline `image-classification`, además de exportación a ONNX o TensorRT/OpenVINO no documentada en la información disponible. El repositorio ocupa 1,5 GB, dominio dominado por los pesos del backbone.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).
- Requisito operativo indicado por el autor: pasar cada recorte de prenda por `resoa/garment-crop-gate-nano` y rechazar recortes menores de 48 px o muy ocluidos antes de invocar el clasificador.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución de entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `resoa/garment-attributes-v3` | 93,3 M | 384×384 (576 tokens espaciales) | No aplica | Macro-mAP 0,5590 en Fashionpedia val2020 (`pad=0.25`) | Apache 2.0 | Hugging Face |
| `resoa/garment-attributes-v2` | No disponible (backbone SigLIP 2 base, ~93 M) | 224×224 (196 tokens espaciales) | No aplica | Macro-mAP 0,4641 en el mismo arnés | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-384` (backbone base sin cabeza de atributos) | ~93,3 M | 384×384 | No aplica | No entrenado para atributos de prendas | Apache 2.0 | Hugging Face |
| Otros clasificadores de atributos de moda (DeepFashion Attribute, modelos especializados de Fashionpedia) | No disponible | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio estrecho: entrenado con fotografía de moda de calle y editorial de Fashionpedia (época 3). Las fotos de estudio en plano y de suelo de fábrica pueden requerir ajuste de umbrales mediante `calibration.json`.
- Recortes pequeños o muy ocluidos penalizan el rendimiento: el autor recomienda pasar cada recorte por `resoa/garment-crop-gate-nano` y rechazar los de tamaño inferior a 48 px.
- El ajuste del relleno del recorte afecta al resultado; el valor por defecto recomendado es `pad = 0.25`, que es el que se usó para los umbrales por atributo.
- 27 de 211 etiquetas empeoran frente a la versión 2 con `pad = 0.25`; consultar `per_attribute_v3.json` antes de sustituir v2 en producción para una clase concreta.
- Micro-F1 cae en el recorte ajustado (`pad = 0.08`: de 0,7234 a 0,6865), pese a mejorar Macro-mAP; conviene elegir la métrica objetivo antes de desplegar.
- Calibración dependiente del dominio: el ECE de 0,0199 se midió fuera de bolsa en Fashionpedia; sobre datos propios puede ser necesario recalibrar.
- Alucinación: al ser un clasificador, el riesgo se manifiesta como falsos positivos en clases raras; los umbrales por atributo y la calibración lo mitigan pero no lo eliminan.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no impone restricciones de campo de uso.
- Sesgos conocidos: no disponible en la información proporcionada; el dataset Fashionpedia condiciona la distribución de atributos (indumentaria occidental, mayoritariamente femenina y de calle).
- Idioma: las etiquetas son los nombres de atributo de Fashionpedia, en inglés; no hay etiquetas en castellano en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/resoa/garment-attributes-v3
- Versión anterior: https://huggingface.co/resoa/garment-attributes-v2
- Modelo de filtrado previo de recortes: https://huggingface.co/resoa/garment-crop-gate-nano
- Backbone: https://huggingface.co/google/siglip2-base-patch16-384
- Artefactos del repositorio: `calibration.json`, `per_attribute_v3.json` (en la raíz del repo)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
