# pavelgiverts/cartridge-case-cnn-models

## Resumen

`pavelgiverts/cartridge-case-cnn-models` es un repositorio de ocho modelos de clasificación de imágenes basados en redes neuronales convolucionales (CNN) desarrollado por Pavel Giverts y colaboradores en el ámbito de la ciencia forense. Los modelos clasifican imágenes 2D de la cabeza de vainas de calibre 9 mm Luger en 37 clases de armas de fuego, definidas por características de clase como las marcas de la cara del cierre (breech face) y la apertura del percutor.

El repositorio acompaña a un manuscrito enviado a *Forensic Science International* y está pensado como herramienta de investigación e indagación pericial: sugiere posibles clases de arma para examen posterior, nunca como sustituto del dictamen de un experto en balística. La relevancia práctica reside en que ofrece un conjunto reproducible de checkpoints entrenados con `timm`, con métricas de test publicadas (Top-1 entre 0,605 y 0,655; Top-3 entre 0,781 y 0,817 sobre 4.798 imágenes de 645 armas) y código de entrenamiento e inferencia depositado en Zenodo.

Cada modelo combina un backbone preentrenado en ImageNet de la librería `timm`, global average pooling y una cabeza nueva (capa densa de 256 unidades con ReLU, dropout 0,3 y salida de 37 clases) sobre entradas RGB de 500 × 500 píxeles. El repositorio ocupa 0,9 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone `timm` (Xception, InceptionV3, InceptionResNetV2, ResNet50, DenseNet121, ConvNeXtTiny, ResNet101V2, EfficientNetV2S) + global average pooling + cabeza FC (256, ReLU, dropout 0,3, salida 37) |
| Parametros totales | No disponible de forma agregada; el tamaño de cada checkpoint oscila entre 29,5 MB (DenseNet121) y 219,6 MB (InceptionResNetV2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada de imagen RGB de 500 × 500 píxeles |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pth` (checkpoint PyTorch con `state_dict`, `model_metadata`, `class_names`, `config`, `best_epoch` y `best_metrics`) |

## Arquitectura y entrenamiento

Los ocho modelos son clasificadores de imagen supervisados de tipo transfer learning. Cada uno parte de un backbone convolucional de `timm` preentrenado en ImageNet, al que se añade global average pooling y una cabeza específica de 37 clases descrita en la model card: capa totalmente conectada de 256 unidades, activación ReLU, dropout de 0,3 y capa de salida de 37 unidades. La entrada es una imagen RGB de 500 × 500 píxeles normalizada con los ajustes por defecto de cada backbone en `timm`.

El entrenamiento se realizó sobre imágenes procedentes de los sistemas EvoFinder, IBIS y BalScan (sección 2.1 del artículo asociado). Los nombres de fichero indican el número de épocas del mejor checkpoint (`epoch13` a `epoch20`) y la precisión Top-1 de validación (`valacc` entre 0,6442 y 0,6900). La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento, ni menciona técnicas de RLHF o DPO, que no aplican a un clasificador de visión. En el artículo se documentan además tres ensamblados formados por promedio de probabilidades de clase: Ensemble A (Xception, InceptionV3, InceptionResNetV2 y EfficientNetV2S), Ensemble B (Ensemble A más ConvNeXtTiny) y Ensemble C (los ocho modelos).

## Capacidades

- Clasificación de imágenes de la cabeza de vainas de calibre 9 mm Luger en 37 clases de arma de fuego definidas por características de clase.
- Salida de probabilidades por clase (el script `predict_single_image_pytorch.py` guarda las probabilidades de las 37 clases) y recuperación de Top-k mediante `predict_single_image(..., top_k=3)`.
- Uso como componente en ensamblados por promedio de probabilidades (Ensemble A, B y C descritos en la model card).
- Inferencia sobre una sola imagen mediante el módulo `cnn_transfer_learning_module_pytorch_domain_metrics`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe: es exclusivamente un clasificador de imagen.

## Casos de uso

- Triaje pericial de vainas en laboratorio: clasificar imágenes de cabeza de vaina de 9 mm Luger y obtener las tres clases más probables para orientar la comparación manual del examinador, aprovechando que el modelo devuelve probabilidades por clase y Top-k configurable.
- Priorización de casos en una unidad de balística: procesar lotes de imágenes procedentes de sistemas IBIS o EvoFinder y ordenar las muestras por clase sugerida, de modo que los peritos revisen primero los casos con mayor probabilidad de coincidencia.
- Investigación académica en ciencia forense: reproducir los experimentos del artículo con los checkpoints publicados y las métricas de test, o entrenar variantes con el código de Zenodo para comparar arquitecturas CNN en esta tarea.
- Evaluación comparativa de backbones: utilizar los ocho modelos (Xception, InceptionV3, InceptionResNetV2, ResNet50, DenseNet121, ConvNeXtTiny, ResNet101V2, EfficientNetV2S) como banco de pruebas para medir el efecto de la arquitectura en la clasificación de marcas de cierre y percutor.
- Demostración y formación: probar el modelo en la aplicación web pública del autor para ilustrar a estudiantes o personal judicial cómo se aplica una CNN a la identificación de clases de arma a partir de marcas de vaina.
- Control de calidad de adquisición de imágenes: detectar imágenes que no cumplen el requisito de mostrar la cabeza completa de una vaina, ya que el propio autor advierte de que imágenes de otros sistemas o condiciones pueden dar resultados pobres.

## Benchmarks y rendimiento

Resultados de test a nivel de imagen publicados en la model card (4.798 imágenes de 645 armas):

| Arquitectura | Fichero | Modelo `timm` | Test Top-1 | Test Top-3 | Tamaño (MB) |
|---|---|---|---|---|---|
| Xception | `Xception_trainable200_epoch20_valacc0.6699.pth` | `xception` | 0,629 | 0,796 | 85,7 |
| InceptionV3 | `InceptionV3_trainable200_epoch15_valacc0.6619.pth` | `inception_v3` | 0,615 | 0,784 | 89,6 |
| InceptionResNetV2 | `InceptionResNetV2_trainable200_epoch13_valacc0.6743.pth` | `inception_resnet_v2` | 0,631 | 0,805 | 219,6 |
| ResNet50 | `ResNet50_trainable200_epoch16_valacc0.6442.pth` | `resnet50` | 0,605 | 0,781 | 96,5 |
| DenseNet121 | `DenseNet121_trainable200_epoch15_valacc0.6560.pth` | `densenet121` | 0,616 | 0,799 | 29,5 |
| ConvNeXtTiny | `ConvNeXtTiny_trainable200_epoch17_valacc0.6664.pth` | `convnext_tiny` | 0,618 | 0,803 | 112,2 |
| ResNet101V2 | `ResNet101V2_trainable200_epoch20_valacc0.6558.pth` | `resnetv2_101` | 0,615 | 0,786 | 172,7 |
| EfficientNetV2S | `EfficientNetV2S_trainable200_epoch15_valacc0.6900.pth` | `tf_efficientnetv2_s` | 0,655 | 0,817 | 83,0 |

EfficientNetV2S fue el mejor modelo individual. No se publican en la información disponible resultados numéricos de los ensamblados A, B y C.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los checkpoints (29,5 MB a 219,6 MB), la inferencia de un modelo individual con entrada de 500 × 500 píxeles cabe holgadamente en GPUs de consumo, aunque no se documenta el consumo medido.
- GPU recomendadas: no disponibles en la información proporcionada; el repositorio no indica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: previsiblemente sí para todos los modelos individuales dado el rango de tamaño, pero el dato no está confirmado en la model card.
- Opciones de despliegue: inferencia con PyTorch y el código de Zenodo (`predict_single_image`); la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo. Existe una aplicación web en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La única comparación interna es entre las ocho arquitecturas del propio repositorio (ver tabla de benchmarks): EfficientNetV2S obtiene el mejor Top-1 (0,655) y Top-3 (0,817) con 83,0 MB, mientras que DenseNet121 es el checkpoint más pequeño (29,5 MB) con Top-1 0,616 y Top-3 0,799, e InceptionResNetV2 el más grande (219,6 MB) con Top-1 0,631 y Top-3 0,805. No se dispone de datos de modelos comparables de terceros para la tarea de clasificación de vainas de 9 mm Luger en 37 clases.

## Limitaciones y advertencias

- Uso previsto restringido: los modelos son una ayuda de investigación e indagación; cada resultado debe ser verificado por un examinador de armas de fuego. No son aptos como prueba pericial automática.
- Dominio de datos limitado: las imágenes de entrenamiento proceden de los sistemas EvoFinder, IBIS y BalScan; imágenes de otros sistemas o tomadas en otras condiciones pueden producir resultados pobres.
- Requisito de entrada: la imagen debe mostrar la cabeza completa de una única vaina.
- Cobertura cerrada: los modelos solo conocen las 37 clases del artículo y únicamente el calibre 9 mm Luger; cualquier arma o calibre fuera de ese conjunto no está representado.
- Riesgo de error: el mejor modelo individual alcanza 0,655 de Top-1 en test, por lo que aproximadamente un tercio de las predicciones de primera opción son incorrectas; el Top-3 llega a 0,817.
- Etiquetas inconsistentes: la model card advierte de erratas en los nombres de clase respecto al artículo (`General rectangulat apertures`, `Walter P99`, `SigSauer 210/226/320`, `SMG - UZI`, `Beretta 9000 - Tilted Barrel`), lo que puede afectar al mapeo con taxonomías externas.
- Configuración almacenada: el campo `config` de los checkpoints contiene rutas locales y una versión anterior de las reglas de dominio; según el autor, esto no afecta a las predicciones.
- Licencia: CC-BY-4.0 permite uso comercial con atribución, pero no exime de las advertencias de validación pericial.
- Sesgos conocidos: no se documentan análisis de sesgo por fabricante, sistema de adquisición o condiciones de iluminación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pavelgiverts/cartridge-case-cnn-models
- Aplicación web de demostración: https://huggingface.co/spaces/pavelgiverts/firearms-determination
- Código de entrenamiento, test y clasificación (Zenodo): https://doi.org/10.5281/zenodo.25341060
- DOI del repositorio: https://doi.org/10.57967/hf/12549
- Artículo de referencia: Giverts P., Griber A., Wintermans D., Rahm J., Werner V., Jalabert G., Svagzdys R., Topalli Q., Riva F. "Determination of firearm model by the marks on cartridge cases using convolutional neural networks", manuscrito enviado a *Forensic Science International* (sin DOI disponible en la información proporcionada).
