# yangxiaowai/HemaMorph

## Resumen

HemaMorph es un modelo fundacional de visión por computador especializado en imágenes de células hematológicas, desarrollado por el grupo Intelligent Medical Research Group y publicado en Hugging Face por el usuario yangxiaowai. Se trata de un modelo de extracción de características visuales (pipeline `image-feature-extraction`) entrenado mediante aprendizaje autosupervisado en dos etapas sobre un corpus a escala de millones de imágenes de células sanguíneas, según el manuscrito asociado "HemaMorph: A Million-Scale Self-Supervised Foundation Model for Hematological Cell Images".

El paquete de pesos incluye seis checkpoints: cuatro profesores autosupervisados (ViT-B/16 y ConvNeXt-B, en etapa 1 y etapa 2) y dos clasificadores supervisados de 86 clases (ViT-B/16 y ConvNeXt-B, etapa 1). Ambos backbones derivan de la familia DINOv3 de Meta, concretamente de `facebook/dinov3-vitb16-pretrain-lvd1689m` y `facebook/dinov3-convnext-base-pretrain-lvd1689m`, sobre los que se aplica un preentrenamiento adicional con datos del dominio hematológico.

La relevancia del modelo reside en su carácter de fundacional de dominio: en lugar de entrenar clasificadores de células desde cero, los investigadores pueden reutilizar estas representaciones para tareas de morfología celular, clasificación de leucocitos, detección de anomalías o recuperación de imágenes similares. El repositorio ocupa 2,3 GB y los pesos se distribuyen como diccionarios PyTorch portables con la arquitectura, el preprocesado y los metadatos de procedencia embebidos en el propio checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 y ConvNeXt-B (dos backbones, derivados de DINOv3) |
| Parametros totales | no disponible (ViT-B/16 y ConvNeXt-B son arquitecturas de tipo base; el numero exacto no se detalla en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 256x256 px en los ejemplos) |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en precision completa como diccionarios PyTorch `.pth`) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | dinov3-license (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | `.pth` (diccionarios PyTorch portables con metadatos embebidos) |

## Arquitectura y entrenamiento

HemaMorph emplea dos arquitecturas backbone: un Vision Transformer ViT-B/16 y una ConvNeXt-B, ambas inicializadas desde los pesos DINOv3 publicados por Meta (`facebook/dinov3-vitb16-pretrain-lvd1689m` y `facebook/dinov3-convnext-base-pretrain-lvd1689m`). El entrenamiento autosupervisado se organiza en dos etapas (stage 1 y stage 2), con cabezas de proyeccion DINO/iBOT, lo que sitúa al modelo en la estela de los metodos de destilacion autosupervisada tipo DINOv2/DINOv3. Los checkpoints SSL incluyen el estado completo del profesor (backbone y cabezas de proyeccion), la configuracion completa del backbone para reconstruirlo sin conexion, y metadatos de preprocesado y procedencia.

Segun los registros de entrenamiento archivados citados en la model card, los clasificadores supervisados de 86 clases se entrenaron con supervision conjunta sobre 14 conjuntos de datos de clasificacion celular, excluyendo la coleccion a nivel de paciente AML Hehr, con 679.758 filas de entrenamiento y 103.244 de validacion en los manifiestos. La validacion conjunta incluye particiones de test de origen como Raabin-WBC Test-A (4.339 filas) y ZhongNan (5.809 filas), por lo que esas particiones no constituyen tests limpios para el modelo conjunto. El numero exacto de imagenes del corpus autosupervisado, la composicion detallada del dataset y los detalles de aumentacion no se especifican en la informacion proporcionada.

## Capacidades

- Extraccion de caracteristicas visuales de imagenes de celulas hematologicas mediante el token CLS del backbone (`extract_cls_features`).
- Clasificacion supervisada en 86 clases de morfologia celular con los checkpoints `Supervised-86Class`.
- Inicializacion de la etapa 2 a partir de los profesores autosupervisados de la etapa 1 (reutilizacion del checkpoint SSL como inicializacion).
- Aprendizaje autosupervisado de dominio: representaciones transferibles a tareas posteriores de hematologia.
- Compatibilidad con dos arquitecturas (ViT-B/16 y ConvNeXt-B) para distintos compromisos de rendimiento y coste computacional.
- Carga offline: la configuracion del backbone va embebida en el checkpoint, sin necesidad de descargar pesos DINOv3 genericos.
- Soporte de tool calling / function calling: no aplica (modelo de vision, no generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica.
- Capacidades especiales: metadatos de preprocesado y procedencia embebidos, indice `checkpoint_index.json` con SHA-256 y verificacion mediante `SHA256SUMS`.

## Casos de uso

- Clasificacion automatizada de morfologia celular en laboratorio clinico: los clasificadores de 86 clases permiten asignar una imagen de celula a una de las 86 categorias morfologicas entrenadas, integrables en el flujo de un analizador hematologico o en la revision de frotis.
- Extraccion de embeddings para recuperacion de imagenes similares: usando el token CLS del backbone SSL se pueden indexar miles de imagenes de celulas y recuperar casos morfologicamente parecidos para apoyo al diagnostico o para construir galerias de referencia.
- Preentrenamiento de clasificadores downstream con pocas etiquetas: las representaciones autosupervisadas sirven como inicializacion para tareas con datasets pequenos (por ejemplo, subtipos de leucemia o anomalias poco frecuentes), reduciendo la necesidad de anotacion masiva.
- Control de calidad y deteccion de artefactos en capturas de frotis: los embeddings permiten detectar imagenes fuera de distribucion (desenfoque, restos, tinciones anomalas) antes de pasarlas a un clasificador o a un revisor humano.
- Investigacion en morfologia hematologica: comparacion de representaciones ViT-B/16 frente a ConvNeXt-B para estudiar que arquitectura captura mejor determinados rasgos celulares, con checkpoints de etapa 1 y etapa 2 para analisis de ablacion.
- Agrupamiento no supervisado de poblaciones celulares: los embeddings del modelo SSL pueden alimentar clustering (k-means, HDBSCAN) para descubrir subpoblaciones morfologicas sin etiquetas, util en estudios exploratorios.
- Pipeline de investigacion reproducible: el indice `checkpoint_index.json` con SHA-256 y el manifiesto `SHA256SUMS` permiten verificar la integridad de los pesos en entornos de laboratorio con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (exactitud, F1, AUC) para los clasificadores de 86 clases ni comparaciones cuantitativas con otros modelos de hematologia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un backbone de tipo base (ViT-B/16 o ConvNeXt-B) a 256x256 px en FP32 se puede estimar en el orden de 1-2 GB, y en FP16 en torno a 0,5-1 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible; por tamano de backbone, una GPU consumer moderna (RTX 3060/4060 o superior) deberia bastar para inferencia por lotes pequenos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de los backbones base, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: carga directa con PyTorch mediante `load_feature_extractor` y `load_classifier` del repositorio fuente; exportacion a TorchScript/ONNX no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HemaMorph | ViT-B/16 y ConvNeXt-B (DINOv3) | no disponible | imagen 256x256 px | dinov3-license | Hugging Face + GitHub |
| DINOv3 (Meta) | ViT y ConvNeXt | segun variante | imagen variable | DINOv3 license | Hugging Face |
| Modelos de hematologia especificos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con otros modelos fundacionales de hematologia no esta disponible en la informacion proporcionada. El referente directo son los pesos DINOv3 originales de Meta, de los que HemaMorph parte y sobre los que aplica preentrenamiento de dominio.

## Limitaciones y advertencias

- Modelo de vision sin capacidades generativas ni linguisticas: no admite prompts de texto ni tool calling.
- La validacion conjunta incluye particiones de test de origen (Raabin-WBC Test-A, ZhongNan), por lo que las metricas sobre esas particiones no son tests limpios; hay que usar particiones reservadas propias para evaluar generalizacion.
- El entrenamiento conjunto excluye la coleccion AML Hehr a nivel de paciente; el comportamiento en ese dominio no esta validado.
- Los checkpoints publicos de etapa 1 contienen solo el componente profesor; la transferencia de estudiante solo es posible desde un checkpoint de entrenamiento propio completo.
- Licencia `dinov3-license` (etiquetada como `other`): es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no son las de una licencia permisiva estandar.
- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo de dominio medico, los sesgos de los conjuntos de entrenamiento (tinciones, escaneres, poblaciones) pueden afectar a la generalizacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero existe riesgo de clasificacion erronea confiada en clases poco representadas.
- No se documentan cuantizaciones oficiales ni formatos GGUF/ONNX; el despliegue eficiente requiere conversion propia.
- El repositorio incluye archivos AppleDouble (`._*`) en unidades formateadas para macOS que deben ignorarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yangxiaowai/HemaMorph
- Repositorio fuente en GitHub: https://github.com/Intelligent-Medical-Research-Group/HemaMorph
- Seccion de descargas del repositorio (incluye espejo en Baidu Netdisk): https://github.com/Intelligent-Medical-Research-Group/HemaMorph#downloads
- Modelo base ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Modelo base ConvNeXt-B: https://huggingface.co/facebook/dinov3-convnext-base-pretrain-lvd1689m
