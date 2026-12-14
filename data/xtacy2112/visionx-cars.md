# xtacy2112/visionx-cars

## Resumen

VisionX Cars es un clasificador de imágenes especializado en identificar el modelo exacto de un coche a partir de una fotografía. Lo desarrolla el usuario xtacy2112 y se distribuye como un modelo ONNX listo para inferencia, sin necesidad de framework de entrenamiento. Resuelve una tarea de clasificación fina (fine-grained): distinguir entre 196 clases de vehículos pertenecientes a 49 marcas, correspondientes al dataset Stanford Cars, con años de modelo mayoritariamente entre 2007 y 2012.

El modelo parte de un ConvNeXt-Tiny preentrenado (`convnext_tiny.in12k_ft_in1k_384`) y se ha afinado por completo sobre Stanford Cars. La entrada es una imagen RGB de 384x384 píxeles normalizada con las medias y desviaciones estándar de ImageNet, y la salida es un vector de 196 logits cuyo orden de clases se detalla en `class_names.json`. Según la model card, alcanza un 95,5% de top-1 y un 99,9% de top-5 sobre 1.619 fotos de test reservadas.

Su relevancia práctica está en el despliegue ligero: se ofrece una versión completa de 107 MB y una versión cuantizada a int8 de 28 MB pensada para ejecutarse en el navegador con ONNX Runtime Web. La licencia es de solo investigación, lo que limita su uso comercial, y el repositorio es pequeño (0,1 GB) y sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (`convnext_tiny.in12k_ft_in1k_384`), afinado completamente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | int8 (ONNX cuantizado) y precisión completa (float32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | research-only (solo investigación) |
| Formato de pesos | ONNX (`visionx_cars.onnx`, `visionx_cars_int8.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN moderna de tipo ConvNeXt en su variante Tiny, inicializada desde los pesos `convnext_tiny.in12k_ft_in1k_384` (preentrenados en ImageNet-12k y afinados en ImageNet-1k a 384x384) y posteriormente afinada de forma completa sobre el dataset Stanford Cars. No se trata de un transformer ni de un modelo híbrido: es una red convolucional con bloques ConvNeXt, diseñada para clasificación de imágenes.

La información disponible no detalla el número de épocas, la composición exacta del dataset de entrenamiento, el uso de aumentos de datos ni si hubo técnicas de regularización específicas. La model card únicamente confirma el proceso de fine-tuning completo y reporta el rendimiento sobre 1.619 imágenes de test reservadas. La innovación destacable es la doble distribución: un modelo completo de 107 MB y una versión cuantizada a int8 de 28 MB que, según el autor, dio la misma respuesta top-1 que el modelo completo en las 77 fotos comprobadas, lo que la hace apta para inferencia en navegador.

## Capacidades

- Clasificación de imágenes de coches en 196 clases correspondientes a 49 marcas (Stanford Cars).
- Identificación de modelo y año aproximado dentro del rango 2007-2012 del dataset.
- Inferencia en navegador mediante la versión int8 y ONNX Runtime Web.
- Entrada estandarizada: imagen RGB redimensionada a 384x384, escalada a 0-1 y normalizada con media (0.485, 0.456, 0.406) y desviación (0.229, 0.224, 0.225).
- Salida de 196 logits con orden de clases documentado en `class_names.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni diálogo: es exclusivamente un clasificador visual.
- Capacidades multilingües: no aplica.

## Casos de uso

- Identificación de vehículos en aplicaciones móviles: el modelo puede clasificar una foto tomada con el móvil y devolver la marca y modelo entre 196 clases, con la versión int8 ejecutándose localmente en el navegador sin enviar la imagen a un servidor.
- Catalogación automática de inventario en concesionarios o portales de segunda mano: permite etiquetar lotes de fotos de vehículos con la clase predicha y reducir la revisión manual, siempre que el parque de vehículos esté dentro del rango 2007-2012 del dataset.
- Moderación y organización de contenido en plataformas de anuncios: clasificar imágenes subidas por usuarios para asignar categoría de vehículo y detectar publicaciones mal etiquetadas.
- Asistentes de tasación o peritaje preliminar: como primer filtro para identificar el modelo antes de una inspección humana, usando el top-5 cuando la confianza del top-1 sea baja.
- Investigación en visión por computador: servir de baseline afinado para experimentos de clasificación fina, comparación de cuantización o evaluación de robustez en dominios de vehículos.
- Demostraciones educativas de despliegue ONNX: ilustra el flujo completo de exportación, cuantización int8 y ejecución en navegador con ONNX Runtime Web, útil para docencia o prototipos.
- Automatización de archivo fotográfico: etiquetar grandes colecciones de imágenes de coches para búsqueda y organización por marca y modelo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Top-1 accuracy (1.619 imágenes de test) | 95,5% |
| Top-5 accuracy (1.619 imágenes de test) | 99,9% |
| Coincidencia int8 vs. modelo completo (77 fotos) | misma respuesta top-1 en todas |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo de 107 MB requiere muy poca memoria; con un lote pequeño cabe holgadamente en cualquier GPU con 2 GB o más. La versión int8 de 28 MB es aún más ligera.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o L4; para despliegue en edge, RTX 4090, RTX 3060 o incluso iGPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM, y la versión int8 puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), y servidores de inferencia compatibles con ONNX como Triton o un endpoint propio con FastAPI.
- Latencia y throughput: no disponibles de forma numérica; por el tamaño del modelo, la inferencia por imagen es del orden de milisegundos en GPU y decenas de milisegundos en CPU para la versión int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionX Cars (este modelo) | no disponible (ConvNeXt-Tiny) | no aplica | 95,5% top-1 en Stanford Cars | research-only | ONNX en Hugging Face |
| ConvNeXt-Tiny base (ImageNet) | ~28 M | no aplica | no aplica a Stanford Cars sin fine-tuning | MIT / CC-BY según variante | Hugging Face, timm |
| ResNet-50 fine-tuned en Stanford Cars | ~25 M | no aplica | no disponible en esta ficha | varía | ampliamente disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial; el dataset Stanford Cars es de uso no comercial y el modelo se comparte en los mismos términos.
- Sesgo de dominio: entrenado con imágenes de Stanford Cars, mayoritariamente modelos de 2007-2012; puede fallar con vehículos modernos, ángulos atípicos, baja iluminación u oclusión.
- Riesgo de clasificación errónea: al ser clasificación fina entre 196 clases, modelos visualmente similares pueden confundirse; conviene usar el top-5 y umbrales de confianza en producción.
- Sin información sobre sesgos demográficos o geográficos: no disponible.
- Sin soporte de texto, diálogo ni tool calling.
- La cuantización int8 solo se validó en 77 fotos; su robustez en un conjunto mayor no está documentada.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria externa.
- No se detallan los datos de entrenamiento ni el proceso de validación más allá del conjunto de test reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xtacy2112/visionx-cars
- Dataset Stanford Cars (referencia de las clases): no disponible en la información proporcionada
- Repositorio del modelo base ConvNeXt-Tiny: no disponible en la información proporcionada
- Documentación de ONNX Runtime Web: no disponible en la información proporcionada
