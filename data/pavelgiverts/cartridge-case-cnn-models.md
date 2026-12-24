# pavelgiverts/cartridge-case-cnn-models

## Resumen

`cartridge-case-cnn-models` es un conjunto de ocho modelos de clasificación de imágenes publicado por Pavel Giverts (pavelgiverts) que determinan el modelo de arma de fuego a partir de fotografías del culote de vainas de calibre 9 mm Luger. Los modelos clasifican cada imagen en una de 37 clases definidas por características de clase, como las marcas de la cara del cierre y el orificio del percutor. Es un recurso de ciencia forense orientado a la investigación de disparos y a la asistencia pericial.

El repositorio no contiene un modelo único, sino ocho redes convolucionales entrenadas por separado con backbones de la librería `timm` preentrenados en ImageNet: Xception, InceptionV3, InceptionResNetV2, ResNet50, DenseNet121, ConvNeXtTiny, ResNet101V2 y EfficientNetV2S. El mejor modelo individual es EfficientNetV2S, con un Top-1 del 0,655 y un Top-3 del 0,816 sobre el conjunto de test del artículo asociado (4.798 imágenes de 645 armas). El repositorio ocupa 0,9 GB y se distribuye bajo licencia CC-BY-4.0.

La relevancia actual es acotada pero clara: se trata de un caso de uso forense concreto, con código de entrenamiento e inferencia reproducible en Zenodo y una demo en Hugging Face Spaces, que permite evaluar de forma transparente el rendimiento de distintas arquitecturas CNN sobre un problema de clasificación fino con clases muy similares entre sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone de `timm` (Xception, InceptionV3, InceptionResNetV2, ResNet50, DenseNet121, ConvNeXtTiny, ResNet101V2, EfficientNetV2S) + global average pooling + cabeza FC (256 unidades, ReLU, dropout 0,3) + capa de salida de 37 clases |
| Parametros totales | No disponible de forma explícita; el tamaño de cada fichero de pesos oscila entre 29,5 MB (DenseNet121) y 219,6 MB (InceptionResNetV2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de imagen RGB de 500 × 500 píxeles |
| Tipos de cuantizacion | No disponible (solo se publican pesos en precisión de entrenamiento, formato `.pth`) |
| Idiomas soportados | No aplica (clasificación de imágenes); etiquetas de clase en inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pth` (diccionario con `state_dict`, `model_metadata`, `class_names`, `config`, `best_epoch` y `best_metrics`) |

## Arquitectura y entrenamiento

Cada uno de los ocho modelos es una red convolucional de transferencia de aprendizaje. Se parte de un backbone de `timm` preentrenado en ImageNet, se aplica global average pooling y se añade una cabeza nueva: una capa totalmente conectada de 256 unidades con ReLU, dropout de 0,3 y una capa de salida de 37 unidades. La entrada es una imagen RGB de 500 × 500 píxeles, normalizada con los ajustes por defecto de cada backbone en `timm`. Los nombres de fichero indican un régimen de entrenamiento con 200 imágenes por clase (`trainable200`) y el número de épocas hasta el mejor punto de validación (entre 13 y 20 según el modelo).

Las imágenes de entrenamiento proceden de los sistemas EvoFinder, IBIS y BalScan (sección 2.1 del artículo). El conjunto de test del artículo comprende 4.798 imágenes de 645 armas. En el artículo se evalúan además tres ensembles formados por promedio de probabilidades de clase: el Ensemble A (Xception, InceptionV3, InceptionResNetV2 y EfficientNetV2S), el Ensemble B (el A más ConvNeXtTiny) y el Ensemble C (los ocho modelos). No se detalla en la información disponible el número total de tokens de entrenamiento ni el uso de RLHF/DPO, algo que no aplica a un modelo de clasificación de imágenes. Cada fichero `.pth` es autocontenido: el código de Zenodo reconstruye el modelo a partir de él sin necesidad de otros ficheros. La configuración almacenada contiene rutas locales y una versión anterior de las reglas de dominio, lo que según el autor no afecta a las predicciones.

## Capacidades

- Clasificación de imágenes del culote de vainas de 9 mm Luger en 37 clases de modelo de arma, definidas por características de clase (marcas de la cara del cierre, orificio del percutor).
- Predicción con probabilidades: el script `predict_single_image` devuelve las `top_k` clases más probables con sus probabilidades, y `predict_single_image_pytorch.py` guarda las probabilidades de las 37 clases.
- Combinación en ensembles por promedio de probabilidades de clase (Ensemble A, B y C definidos en el artículo).
- Extracción de características mediante backbones `timm` preentrenados en ImageNet, reutilizables para otras tareas de clasificación de imágenes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes de dominio muy restringido.
- No hay modo de razonamiento ni capacidades de visión general más allá de la clasificación en las 37 clases entrenadas.

## Casos de uso

- Triaje pericial en laboratorio de balística: dada una fotografía del culote de una vaina recogida en escena, el modelo propone las tres clases de arma más probables para orientar la búsqueda del examinador antes de la comparación manual.
- Priorización de colas de análisis: en un laboratorio con gran volumen de vainas, usar EfficientNetV2S (Top-3 de 0,816) como primer filtro para agrupar casos por modelo de arma candidato y reducir el número de comparaciones manuales.
- Investigación y desarrollo de métodos forenses: comparar el rendimiento de ocho arquitecturas CNN sobre el mismo conjunto de datos para estudiar qué familias de backbone funcionan mejor en texturas de marcas de herramientas.
- Validación de pipelines de adquisición de imágenes: comprobar si las fotografías de un nuevo sistema de captura (o de condiciones distintas a EvoFinder, IBIS y BalScan) degradan las predicciones, usando los modelos como referencia.
- Docencia y formación de examinadores: usar la demo en Hugging Face Spaces para mostrar de forma interactiva cómo las marcas de la cara del cierre y del percutor separan clases de armas.
- Evaluación de ensembles: reproducir los ensembles A, B y C promediando probabilidades para estudiar la ganancia de combinar modelos con distintos backbones en un problema de clases finas.
- Integración en herramientas de gestión de evidencia: llamar a `predict_single_image` desde un servicio interno que adjunte a cada evidencia las probabilidades de las 37 clases como metadato, siempre con revisión humana posterior.

## Benchmarks y rendimiento

Los datos publicados en la model card son de precisión a nivel de imagen sobre el conjunto de test del artículo (4.798 imágenes de 645 armas):

| Arquitectura | Fichero | Modelo `timm` | Test Top-1 | Test Top-3 | Tamaño (MB) |
|---|---|---|---|---|---|
| Xception | `Xception_trainable200_epoch20_valacc0.6699.pth` | `xception` | 0,630 | 0,797 | 85,7 |
| InceptionV3 | `InceptionV3_trainable200_epoch15_valacc0.6619.pth` | `inception_v3` | 0,615 | 0,784 | 89,6 |
| InceptionResNetV2 | `InceptionResNetV2_trainable200_epoch13_valacc0.6743.pth` | `inception_resnet_v2` | 0,631 | 0,805 | 219,6 |
| ResNet50 | `ResNet50_trainable200_epoch16_valacc0.6442.pth` | `resnet50` | 0,605 | 0,781 | 96,5 |
| DenseNet121 | `DenseNet121_trainable200_epoch15_valacc0.6560.pth` | `densenet121` | 0,616 | 0,799 | 29,5 |
| ConvNeXtTiny | `ConvNeXtTiny_trainable200_epoch17_valacc0.6664.pth` | `convnext_tiny` | 0,619 | 0,805 | 112,2 |
| ResNet101V2 | `ResNet101V2_trainable200_epoch20_valacc0.6558.pth` | `resnetv2_101` | 0,615 | 0,786 | 172,7 |
| EfficientNetV2S | `EfficientNetV2S_trainable200_epoch15_valacc0.6900.pth` | `tf_efficientnetv2_s` | 0,655 | 0,816 | 83,0 |

EfficientNetV2S es el mejor modelo individual (0,655 Top-1, 0,816 Top-3). No se han publicado en la información disponible los resultados numéricos de los ensembles A, B y C, ni comparativas con modelos externos de la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con entrada de 500 × 500 píxeles y modelos de entre 29,5 MB y 219,6 MB de pesos, la inferencia de una sola imagen cabe holgadamente en GPU de consumo; las cifras exactas de pico de memoria no se publican.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; para lotes grandes se benefician de GPUs de datacenter (A100, H100) o de consumo de gama alta (RTX 4090). No se especifican requisitos oficiales en la model card.
- GPU de consumo: sí, todos los modelos caben en GPUs de consumo actuales, incluido el mayor (InceptionResNetV2, 219,6 MB de pesos). La limitación real es la memoria para procesar lotes grandes, no el tamaño del modelo.
- Opciones de despliegue: PyTorch directamente con el código de Zenodo (`cnn_transfer_learning_module_pytorch_domain_metrics.predict_single_image`), descarga de pesos con `huggingface_hub`, y la demo en Hugging Face Spaces. No se documentan exportaciones a GGUF, ONNX, TensorRT, vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de otros modelos públicos de la misma tarea (determinación de modelo de arma a partir de imágenes de vainas) en la información proporcionada. La comparativa más cercana es interna, entre las ocho arquitecturas del propio repositorio:

| Modelo | Tamaño (MB) | Test Top-1 | Test Top-3 | Licencia |
|---|---|---|---|---|
| EfficientNetV2S (mejor individual) | 83,0 | 0,655 | 0,816 | CC-BY-4.0 |
| InceptionResNetV2 | 219,6 | 0,631 | 0,805 | CC-BY-4.0 |
| Xception | 85,7 | 0,630 | 0,797 | CC-BY-4.0 |
| ConvNeXtTiny | 112,2 | 0,619 | 0,805 | CC-BY-4.0 |
| DenseNet121 (menor) | 29,5 | 0,616 | 0,799 | CC-BY-4.0 |
| InceptionV3 | 89,6 | 0,615 | 0,784 | CC-BY-4.0 |
| ResNet101V2 | 172,7 | 0,615 | 0,786 | CC-BY-4.0 |
| ResNet50 | 96,5 | 0,605 | 0,781 | CC-BY-4.0 |

Alternativas en modelos de clasificación de imágenes genéricos (por ejemplo, backbones `timm` sin ajuste) no son comparables en precisión sobre esta tarea porque no están entrenados en las 37 clases.

## Limitaciones y advertencias

- Herramienta de apoyo a la investigación, no un dictamen: el autor indica explícitamente que los modelos sugieren clases posibles y que todo resultado debe ser verificado por un examinador de armas de fuego.
- Dominio y calibre restringidos: solo conocen las 37 clases del artículo y únicamente el calibre 9 mm Luger. Cualquier otra arma o calibre queda fuera de su alcance.
- Dependencia de la fuente de imagen: las imágenes de entrenamiento proceden de EvoFinder, IBIS y BalScan; imágenes de otros sistemas o tomadas en otras condiciones pueden dar resultados pobres.
- Requisito de encuadre: la imagen debe mostrar el culote completo de una única vaina.
- Precisión moderada: el mejor modelo individual alcanza 0,655 de Top-1 y 0,816 de Top-3, por lo que un 34,5 % de las imágenes no acierta a la primera y un 18,4 % no tiene la clase correcta entre las tres primeras.
- Etiquetas inconsistentes: los nombres de clase conservan erratas del conjunto de datos (por ejemplo, `General rectangulat apertures`, `Walter P99`, `SigSauer 210`) que difieren ligeramente del artículo; hay que mapearlos antes de integrarlos en producción.
- Configuración almacenada con rutas locales y reglas de dominio de una versión anterior: el autor afirma que no afecta a las predicciones, pero conviene no consumir esos campos como configuración efectiva.
- Sesgos conocidos: no se documentan análisis de sesgo por fabricante, tipo de arma, condición de la vaina ni por sistema de captura.
- Riesgo de alucinación en sentido forense: al ser un clasificador de 37 clases, siempre asigna probabilidades entre ellas, incluso ante imágenes fuera de dominio o de mala calidad; no hay mecanismo de rechazo documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribución; deben respetarse los términos de atribución al autor y al artículo citado.
- Sin información sobre cuantización ni exportaciones a formatos ligeros: el despliegue en producción requiere PyTorch y el código de Zenodo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pavelgiverts/cartridge-case-cnn-models
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/pavelgiverts/firearms-determination
- Código de entrenamiento, test y clasificación en Zenodo: https://doi.org/10.5281/zenodo.25341059
- DOI del repositorio en Hugging Face: https://doi.org/10.57967/hf/12549
- Artículo de referencia (manuscrito enviado a Forensic Science International): Giverts P., Griber A., Wintermans D., Rahm J., Werner V., Jalabert G., Svagzdys R., Topalli Q., Riva F. «Determination of firearm model by the marks on cartridge cases using convolutional neural networks» (sin URL directa en la información disponible)
