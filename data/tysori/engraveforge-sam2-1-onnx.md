# Tysori/engraveforge-sam2.1-onnx

## Resumen

EngraveForge SAM 2.1 ONNX es un conjunto de exportaciones a formato ONNX de los checkpoints oficiales SAM 2.1 (Segment Anything Model 2.1) de Meta, en sus variantes Hiera Large y Hiera Tiny. Lo publica el usuario Tysori en Hugging Face como dependencia de EngraveForge, una aplicación de escritorio de FleetReadyDesigns orientada a preparar imágenes para grabado láser, donde estos modelos alimentan la selección de máscaras por clic (funcionalidad Regions).

Los pesos son exactamente los de Meta: no ha habido reentrenamiento ni modificación de parámetros, solo conversión de formato. El objetivo es ejecutar la segmentación localmente con ONNX Runtime sin necesidad de PyTorch, lo que reduce el peso de las dependencias y facilita el despliegue en aplicaciones de escritorio.

La relevancia práctica reside en el pipeline de exportación verificado: el autor compara cada fichero ONNX con el `SAM2ImagePredictor` oficial de PyTorch obteniendo IoU de máscara entre 0,99933 y 1,0, y reproduce sesiones multi-clic con cero píxeles de diferencia en el caso Tiny. Es un ejemplo reproducible de conversión fiel de un modelo de segmentación a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera (vision transformer jerárquico) y decoder de máscaras; exportado a ONNX |
| Parametros totales | no disponible (el repo ocupa 1,0 GB e incluye variantes Large y Tiny) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024×1024 píxeles) |
| Tipos de cuantizacion | no disponible (los ficheros son exportaciones ONNX en precisión original; el tag de Hugging Face indica `base_model:quantized`) |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17 para el encoder, opset 16 para los decoders) |

Ficheros incluidos:

| Fichero | Tamano | SHA-256 |
|---|---|---|
| `sam2.1_hiera_large_image_encoder.onnx` | 852,5 MB | `b1bb556ea8c2c656c254f20e0201125198d3a8747613c24c22e995a408a07110` |
| `sam2.1_hiera_large_image_decoder.onnx` | 16,6 MB | `f692d2cc4ae4c1b96ce3c74d1471fd0e1ec6eb3533f8af5e3af0645e4c3d05b0` |
| `sam2.1_hiera_large_image_decoder_multi.onnx` | 16,6 MB | `317dda5377ec695d219c019373b4b9103c97a4c4aa0a4b31a90e74079f2ec556` |
| `sam2.1_hiera_tiny_image_encoder.onnx` | 109,5 MB | `4fa20aa4c83e144761c1215e438ec77214aa089ad70c6acfa189d3449d0c56b9` |
| `sam2.1_hiera_tiny_image_decoder.onnx` | 16,6 MB | `e662f5175559891f52008a4d00a030de8a9a5d94f54c368f70d20ae12a3c38d4` |
| `sam2.1_hiera_tiny_image_decoder_multi.onnx` | 16,6 MB | `dfd50c23e5355b9f67b33b79c98bcec52861c042df077cd881b7ed92bb6fdca5` |

## Arquitectura y entrenamiento

SAM 2.1 es la versión actualizada de SAM 2 de Meta, un modelo de segmentación de imágenes y vídeo promptable. En estas exportaciones se emplean las configuraciones `sam2.1_hiera_l.yaml` y `sam2.1_hiera_t.yaml` del repositorio oficial `facebookresearch/sam2`. El modelo se divide en dos piezas exportadas por separado:

- **Image encoder**: procesa la imagen una sola vez. Entrada `image` de forma [1, 3, 1024, 1024]; salidas `image_features_0`, `image_features_1` e `image_embeddings`.
- **Image decoder**: transforma clics en máscaras. Acepta `point_coords` [L, P, 2] en píxeles de la imagen de 1024, `point_labels` [L, P] (1 incluir, 0 excluir), `input_masks` [L, 1, 256, 256] con los logits de baja resolución previos, `has_input_masks` [L] y `original_image_size` [2] (alto y ancho). Devuelve `masks` a tamaño completo con interpolación bilineal y umbral 0, `iou_predictions` y `low_res_masks` de 256×256 limitados a ±32.

Existen dos variantes de decoder: la estándar usa `multimask_output=False` con el mecanismo de estabilidad dinámica de SAM 2, mientras que `image_decoder_multi` devuelve tres máscaras candidatas (`multimask_output=True`) para el primer clic.

No ha habido entrenamiento ni ajuste fino adicional: los pesos provienen de los checkpoints oficiales `sam2.1_hiera_large.pt` y `sam2.1_hiera_tiny.pt` de Meta. La conversión se realizó con los wrappers de exportación de la herramienta SAM2 de ONNX Runtime (licencia MIT) sin modificar, sobre torch 2.5.1 (CPU), onnx 1.24.0, onnxruntime 1.26.0 y Python 3.12. El autor indica que exportar la variante Tiny en Windows y en Linux produjo ficheros idénticos byte a byte. La verificación frente a `SAM2ImagePredictor` de PyTorch da IoU de máscara entre 0,999997 y 1,0 en Large y entre 0,99933 y 1,0 en Tiny, con puntuaciones idénticas; una sesión multi-clic previa de Tiny reproducida aparte coincidió con 0 píxeles distintos.

## Capacidades

- Segmentación de imágenes promptable mediante clics positivos (incluir) y negativos (excluir).
- Generación de máscaras a resolución completa de la imagen original a partir de los logits de baja resolución.
- Multimáscara: tres candidatas por clic inicial para desambiguar objetos solapados.
- Refinamiento iterativo multi-clic realimentando los logits de 256×256 previos.
- Predicción de calidad de máscara mediante `iou_predictions`.
- Ejecución local con ONNX Runtime, sin dependencias de PyTorch.
- No incluye cabecera de texto, tool calling, agentes ni capacidades multilingües: es estrictamente un modelo de visión.

## Casos de uso

- **Selección de regiones en herramientas de grabado láser**: es el uso previsto por el autor en EngraveForge; el usuario hace clic sobre la imagen y el modelo devuelve la máscara del objeto para generar la ruta de grabado, con ONNX Runtime como único runtime.
- **Aplicaciones de escritorio de edición y recorte**: al no requerir PyTorch ni GPU dedicada, se puede empaquetar como recurso del programa y ofrecer selección por clic en local sin envío de imágenes a servidores.
- **Segmentación asistida en herramientas de CAD o diseño de placas**: para aislar siluetas sobre fondos complejos antes de vectorizar, usando la variante Large cuando la precisión importa y Tiny cuando prima el tiempo de arranque en equipos modestos.
- **Prototipado en aplicaciones interactivas con CPU**: el encoder Tiny de 109,5 MB permite cargar el modelo y procesar la imagen una sola vez; los clics posteriores solo ejecutan el decoder de 16,6 MB, lo que hace viable el bucle interactivo en CPU.
- **Pipelines de datos con ONNX Runtime**: implementaciones en C#, Python, JavaScript o C++ pueden integrar el modelo con `onnxruntime` sin portar el framework de PyTorch, útil para sistemas de anotación automática en producción.
- **Generación de máscaras candidatas para revisión humana**: `image_decoder_multi` devuelve tres máscaras por clic; un sistema con intervención humana puede ofrecerlas y dejar que el usuario elija, reduciendo el número de clics en flujos de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta verificaciones de equivalencia numérica entre las exportaciones ONNX y el predictor oficial de PyTorch:

| Variante | IoU de máscara frente a PyTorch | Puntuaciones | Replay independiente |
|---|---|---|---|
| Hiera Large | 0,999997 - 1,0 en cada paso | Idénticas | no reportado |
| Hiera Tiny | 0,99933 - 1,0 | Idénticas | 0 píxeles distintos en todos los candidatos |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia del tamaño, el encoder Tiny ocupa 109,5 MB y el Large 852,5 MB en disco, y los decoders 16,6 MB cada uno. El modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles, el autor no especifica ninguna; el pipeline está orientado a ejecución local en CPU.
- En GPU de consumo: no hay datos que confirmen compatibilidad o rendimiento en tarjetas concretas.
- Despliegue: ONNX Runtime (opset 17 para encoder, opset 16 para decoders). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

Preprocesado necesario para reproducir SAM 2.1: escalar RGB a 0–1, redimensionar a 1024×1024 con bilineal antialias (según el autor, `BILINEAR` de Pillow sobre datos float coincide con torchvision con un error aproximado de 1e-6), normalizar con media (0,485, 0,456, 0,406) y desviación (0,229, 0,224, 0,225), y escalar las coordenadas de clic por 1024/W y 1024/H.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| EngraveForge SAM 2.1 ONNX | Large y Tiny | 1024×1024 | ONNX | Apache 2.0 | Exportación fiel sin reentrenar; sin PyTorch |
| SAM 2.1 oficial (Meta) | Hiera Tiny, Small, Base+, Large | 1024×1024 | PyTorch (.pt) | Apache 2.0 | Referencia original; incluye variantes Small y Base+ no presentes aquí |
| SAM 2 (versión anterior) | Hiera Tiny a Large | 1024×1024 | PyTorch | Apache 2.0 | Versión previa, sin las mejoras de 2.1 |

No se han proporcionado datos de modelos comparables de terceros en la misma categoría de exportaciones ONNX, por lo que no se incluyen métricas comparativas adicionales.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; hereda los sesgos del dataset de entrenamiento de SAM 2.1 de Meta.
- Riesgo de alucinación en el sentido de máscaras incorrectas ante clics ambiguos o regiones solapadas: para eso `image_decoder_multi` devuelve tres candidatas, y el autor no reporta tasas de fallo.
- Limitaciones de entrada: la imagen se reescala siempre a 1024×1024, por lo que los detalles por debajo de esa resolución efectiva pueden perderse. Las coordenadas de clic deben escalarse a ese espacio.
- No es un modelo de texto ni multimodal generativo; no admite prompts lingüísticos ni etiquetas semánticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; los ficheros no están avalados ni afiliados a Meta.
- Caveat de producción: la verificación de equivalencia es numérica frente a PyTorch, pero no se aportan mediciones de latencia ni consumo de memoria en hardware concreto. El repo tiene 0 descargas y 1 like en el momento de la consulta.
- Dependencias de ejecución: requiere ONNX Runtime compatible con opset 17 para el encoder y opset 16 para los decoders.

## Enlaces

- Hugging Face: https://huggingface.co/Tysori/engraveforge-sam2.1-onnx
- Repositorio oficial de SAM 2: https://github.com/facebookresearch/sam2
- Modelo base Large: https://huggingface.co/facebook/sam2.1-hiera-large
- Modelo base Tiny: https://huggingface.co/facebook/sam2.1-hiera-tiny
