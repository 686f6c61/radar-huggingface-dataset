# tysirai/RAD-DINO

## Resumen

RAD-DINO es un codificador visual especializado en radiografías de tórax, publicado originalmente por Microsoft bajo el identificador `microsoft/rad-dino`. Este repositorio, `tysirai/RAD-DINO`, es un empaquetado de tipo `rebuild` mantenido por TysirAI que expone el modelo con la librería `tysirai` para la tarea `medical/chest_xray/embedding`. El modelo toma una imagen radiográfica en RGB y devuelve un vector de características de 768 dimensiones (el token de clase tras la última capa de normalización), pensado para usarse como entrada de un clasificador mediante una sonda lineal.

Su relevancia radica en que RAD-DINO fue entrenado sin etiquetas con el objetivo de auto-supervisión DINOv2 sobre un corpus de aproximadamente 882.775 radiografías de tórax procedentes de MIMIC-CXR, CheXpert, NIH ChestX-ray14, PadChest y BRAX. Esto lo convierte en un extractor de características genérico y reutilizable para múltiples tareas clínicas (clasificación, recuperación, detección de hallazgos) sin necesidad de reentrenar el backbone.

Esta versión concreta (v3) no aloja los pesos originales: en la primera carga descarga el archivo `model.safetensors` de Microsoft desde Hugging Face y reproduce el modelo original con fidelidad declarada de 0,0e+00 sobre el conjunto de fidelidad. La versión v3 requiere una release de TysirAI posterior a v0.1.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con preentrenamiento auto-supervisado DINOv2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 518 x 518 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen; sin procesamiento de texto) |
| Licencia | MIT (pesos) / Apache-2.0 (código); datos de entrenamiento de licencia mixta |
| Formato de pesos | safetensors (descargados desde Hugging Face en la primera carga; no se aloja una copia local) |

## Arquitectura y entrenamiento

RAD-DINO es un codificador de imágenes basado en un Vision Transformer entrenado con la metodología DINOv2, un esquema de auto-supervisión sin texto ni etiquetas. Según la información disponible, el preentrenamiento se realizó conjunto de 882.775 radiografías de tórax: MIMIC-CXR, CheXpert, NIH ChestX-ray14 (incluyendo el split oficial de test completo), PadChest y BRAX. No se dispone de datos detallados sobre número de capas, dimensión de atención ni configuraciones específicas en la información proporcionada.

La salida del modelo es el token de clase tras la última capa de normalización, con 768 valores, que la documentación oficial recomienda como representación de la imagen para usar con un clasificador. El preprocesado de entrada reproduce el del repositorio original: imagen en RGB, redimensionado del lado corto a 518 píxeles con interpolación bicúbica de PIL, recorte central a 518 x 518 y normalización con media 0,5307 y desviación estándar 0,2583.

## Capacidades

- Extracción de embeddings de características de radiografías de tórax con salida de 768 dimensiones por imagen.
- Soporte para clasificación downstream mediante sonda lineal (receta `probe/1`).
- Compatible con la interfaz `tysirai` (`model(images=...)`) y con el `AutoModel` / `AutoImageProcessor` de `transformers` del repositorio original de Microsoft.
- Fidelidad numérica respecto al modelo original verificada en 0,0e+00 sobre el conjunto de fidelidad.
- No es un modelo generativo: no produce texto, diagnósticos ni descripciones clínicas.
- No implementa tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificación de hallazgos patológicos: el embedding de 768 dimensiones se alimenta a una sonda lineal o clasificador ligero para tareas como detección de neumonía, cardiomegalia o derrame pleural, evitando reentrenar el backbone.
- Recuperación de casos similares (image retrieval): indexar los embeddings del corpus de radiografías para recuperar estudios visualmente similares y apoyar la revisión clínica o la búsqueda de casos comparables.
- Búsqueda y agrupamiento no supervisado: utilizar los embeddings para clustering de estudios y análisis de distribución de patologías en grandes volúmenes de imagen.
- Feature extraction previa a modelos propios: usar RAD-DINO como extractor congelado en pipelines de visión médica, sustituyendo a un ViT entrenado en ImageNet.
- Investigación en estrategias de fusión multimodal: el embedding de imagen sirve como componente visual para combinar con informes o variables clínicas tabulares.
- Evaluación de sesgos y distribución: analizar cómo se distribuyen los embeddings entre distintos datasets y subpoblaciones para detectar dominios o hallazgos poco representados.
- Monitorización de calidad de datos: detectar estudios atípicos o artefactos comparando el embedding con la distribución de referencia del servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (0,3 GB) no refleja el tamaño real de los pesos, que se descargan desde Hugging Face en la primera carga.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no determinada; la inferencia sobre un ViT de entrada 518 x 518 suele requerir, en la práctica, varios GB de VRAM, pero no hay un dato publicado en la información disponible.
- Opciones de despliegue: librería `tysirai` (vía `tysirai.load("hf://tysirai/RAD-DINO@v3")`) o `transformers` con `AutoModel`/`AutoImageProcessor` apuntando a `microsoft/rad-dino`. vLLM, llama.cpp, Ollama y TGI no son aplicables (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tysirai/RAD-DINO v3 | ViT DINOv2, imagen médica | 518 x 518 px | MIT (pesos) / Apache-2.0 (código) | Hugging Face (pesos remotos) | Embedding 768; 882.775 radiografías sin etiqueta |
| microsoft/rad-dino (original) | ViT DINOv2, imagen médica | 518 x 518 px | MIT (pesos) / uso solo investigación | Hugging Face | Fuente de los pesos de v3; fidelidad 0,0e+00 |
| Otros encoders radiológicos | no disponible | no disponible | no disponible | no disponible | no se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Uso restringido a investigación: el README original de `microsoft/rad-dino` indica que se comparte solo con fines de investigación y no está destinado al uso clínico; esta limitación se hereda.
- Sesgos de datos: el preentrenamiento incluye MIMIC-CXR, CheXpert, NIH ChestX-ray14, PadChest y BRAX, con sesgos propios de cada institución y población; no ha recibido validación clínica externa en esta información.
- Contaminación de test: el modelo incluyó NIH ChestX-ray14 completo (incluido el split oficial de test) en el preentrenamiento, por lo que las métricas sobre ese split no reflejan el comportamiento de un encoder que nunca vio esas imágenes.
- Riesgo de sobreinterpretación: la salida es un vector de características, no una diagnosis; la documentación advierte explícitamente de que el ejemplo no constituye diagnóstico.
- Licencia de datos mixta: aunque los pesos son MIT, la licencia de los datos de entrenamiento es mixta, lo que puede condicionar usos derivados.
- Modelo no generativo: no produce texto ni razonamiento; no aplicar a tareas conversacionales ni de generación de informes.
- Dependencias de versión: v3 requiere una release de TysirAI posterior a v0.1.6; versiones anteriores cargan v2.
- Privacidad: el corpus incluye MIMIC-CXR, lo que exige cumplimiento de las condiciones de uso de datos clínicos si se reentrena o afina.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/RAD-DINO
- Modelo original (Microsoft): https://huggingface.co/microsoft/rad-dino
- Pesos originales: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper: Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Ejemplos de la librería tysirai: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- Licencia y fuente de los ejemplos: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Dataset utilizado para clasificación: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
