# tysirai/XRV-DenseNet121-All-CXR

## Resumen

XRV-DenseNet121-All-CXR es un modelo de clasificacion multilabel de radiografias de torax (CXR) publicado por TysirAI, derivado de los pesos de DenseNet121 de la libreria TorchXRayVision (Cohen et al., MIDL 2022). Toma una imagen de radiografia de torax como entrada y devuelve 14 probabilidades y logits, uno por patologia del conjunto estandar de etiquetas de NIH ChestX-ray14 (atelectasia, cardiomegalia, derrame, infiltracion, masa, nodulo, neumonia, neumotorax, consolidacion, edema, enfisema, fibrosis, engrosamiento pleural y hernia).

El modelo cuenta con 7.049.682 parametros y se distribuye como checkpoint DenseNet121 con pesos en formatos safetensors y PyTorch, bajo una interfaz propia de TysirAI (carga via `tysirai.load`). Su relevancia radica en que agrupa en un unico checkpoint el entrenamiento multi-dominio sobre NIH14, PadChest, CheXpert, MIMIC-CXR-JPG, OpenI, RSNA Pneumonia y etiquetas Google de NIH, lo que permite evaluar rendimiento medio (AUROC medio 71,66 en NIH14) y comportamiento por patologia en la leaderboard publica de TysirAI.

La version actual es v3, con licencia CC-BY-4.0 para los pesos y Apache-2.0 para el codigo, y registro de 857 descargas en el Hub. Es un modelo de clasificacion de imagen, no un modelo generativo: no soporta texto, tool calling ni agentes, y sus salidas son puntuaciones de probabilidad por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (red convolucional densa, clasificacion multilabel) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | CC-BY-4.0 para los pesos; Apache-2.0 para el codigo |
| Formato de pesos | safetensors, PyTorch (.pt) |
| Tarea | image-classification (medical/classification/multilabel) |
| Salidas | 14 clases: `multilabel:probs` y `multilabel:logits` (Tensor(B, K)) |
| Version | v3 |

## Arquitectura y entrenamiento

El modelo emplea DenseNet121, una red convolucional con conexiones densas entre bloques, adaptada a clasificacion multilabel de 14 patologias toracicas. Hereda la implementacion y los pesos base de TorchXRayVision (Cohen et al., MIDL 2022), con codigo original en el repositorio `mlmed/torchxrayvision` y pesos originales publicados en sus releases. El checkpoint final corresponde a la combinacion multi-dominio `nih-pc-chex-mimic_ch-google-openi-kaggle-densenet121`, entrenada con augmentaciones de rotacion (rot45), traslacion (tr15) y escalado (sc15), con tasa de aprendizaje 0,01 y semilla 0.

Los datos de entrenamiento documentados incluyen `tysirai/NIH-ChestXray14-Cls`, PadChest, `tysirai/CheXpert-Cls`, `tysirai/MIMIC-CXR-JPG-Cls`, etiquetas Google de NIH, OpenI y RSNA Pneumonia. La licencia de los datos de entrenamiento se declara como "mixed", lo que refleja la combinacion de dominios con condiciones de uso heterogeneas. No se documenta en la informacion disponible el numero exacto de imagenes, la composicion por dataset ni el uso de tecnicas de ajuste tipo RLHF/DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es el entrenamiento conjunto sobre multiples dominios para mejorar la generalizacion cruzada, un aspecto estudiado por los papers de referencia (arXiv:2002.02497).

## Capacidades

- Clasificacion multilabel de 14 patologias en radiografias de torax: atelectasia, cardiomegalia, consolidacion, edema, derrame, enfisema, fibrosis, hernia, infiltracion, masa, nodulo, engrosamiento pleural, neumonia y neumotorax.
- Salida dual: probabilidades (`multilabel:probs`) y logits (`multilabel:logits`) por imagen y por clase.
- Procesamiento por lotes (`Tensor(B, K)`) con entrada de imagen RGB.
- Capacidad multilingue: no aplica (modelo de vision sin componente textual).
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Modo de pensamiento o generacion de texto: no soportado.

## Casos de uso

- Triaje automatizado de radiografias en servicios de urgencias: el modelo devuelve probabilidades por patologia que pueden ordenar la revision de estudios con mayor probabilidad de hallazgos como cardiomegalia, derrame o neumotorax, priorizando al radiologo.
- Segunda lectura en investigacion retrospectiva: aplicado sobre cohortes historicas de NIH14, CheXpert o MIMIC-CXR, permite generar etiquetas probabilisticas consistentes para estudios de epidemiologia y analisis de poblacion.
- Seleccion de casos para revision: con la salida de 14 probabilidades, un sistema puede filtrar estudios con probabilidad baja en todas las clases para reducir la carga de lectura manual.
- Sistema de soporte a la decision como componente de un pipeline: encaja como clasificador CNN de referencia en arquitecturas de investigacion, combinado con otros clasificadores o con metadatos del paciente.
- Comparacion de rendimiento entre dominios: al entrenar sobre multiples datasets, permite analizar el comportamiento cruzado (por ejemplo, entrenar y evaluar entre CheXpert y NIH14) para medir generalizacion.
- Docencia y validacion de pipelines: el ejemplo de la model card carga una radiografia PA y produce probabilidades y logits en CPU, util como test de integracion del SDK TysirAI en entornos sin GPU.
- Generacion de variables para modelos de riesgo: las probabilidades por patologia pueden usarse como features en modelos posteriores de prediccion de desenlaces, siempre con supervision clinica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test NIH14 (`tysirai/NIH-ChestXray14-Cls`, split test, revision v1), AUROC en porcentaje:

| Patologia | AUROC |
|---|---|
| Hernia | 87,36 |
| Cardiomegalia | 84,69 |
| Derrame | 78,04 |
| Edema | 77,40 |
| Masa | 73,60 |
| Atelectasia | 71,75 |
| Promedio (14 clases) | 71,66 |
| Consolidacion | 69,52 |
| Engrosamiento pleural | 69,09 |
| Fibrosis | 68,77 |
| Infiltracion | 66,19 |
| Neumotorax | 66,03 |
| Nodulo | 65,71 |
| Neumonia | 65,31 |
| Enfisema | 59,73 |

La model card indica que todos los resultados tienen `verified: false` y proceden de la ejecucion `0bf58f1f28ca3900` de la leaderboard `TysirAI cxr board 2026.2`. No se han publicado en la informacion disponible resultados adicionales (por ejemplo, sobre CheXpert, MIMIC-CXR o PadChest) ni comparaciones oficiales con otros modelos dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 7,05 millones de parametros, en precision FP32 los pesos ocupan aproximadamente 28 MB, por lo que la memoria dominante seran las activaciones dependientes del tamano de la imagen de entrada.
- GPU recomendadas: no se documentan. Por tamano del modelo, cabe en cualquier GPU consumer (RTX 3090, RTX 4090, RTX 3080) y en GPU de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si; incluso en CPU, como muestra el ejemplo de la model card ejecutado en CPU con `tysirai 0.1.8` el 2026-12-29.
- Opciones de despliegue: carga via el SDK TysirAI (`tysirai.load("hf://tysirai/XRV-DenseNet121-All-CXR@v3")`); al estar los pesos en safetensors/PyTorch, es desplegable tambien en frameworks estandar de PyTorch. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un clasificador CNN de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Clases | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|---|
| XRV-DenseNet121-All-CXR (TysirAI) | 7,05 M | Imagen (CXR) | 14 | no aplica | CC-BY-4.0 (pesos) | AUROC medio 71,66 en NIH14 |
| DenseNet121 multi-dominio de TorchXRayVision (original) | no disponible en la informacion | Imagen (CXR) | 14 | no aplica | no disponible en la informacion | No disponible en la informacion; el checkpoint base es el de origen |
| Modelos de clasificacion CXR de terceros (por ejemplo, basados en EfficientNet o ViT) | no disponible | Imagen (CXR) | variable | no aplica | variable | no disponible en la informacion |

No se dispone de datos comparativos oficiales dentro de la informacion proporcionada frente a otros modelos de la misma tarea; la unica comparacion directa es con los pesos originales de TorchXRayVision, de los que este modelo deriva.

## Limitaciones y advertencias

- No es un dispositivo medico ni un diagnostico: la propia model card advierte que el ejemplo de salida no constituye un diagnostico. Su uso en entornos clinicos reales requiere validacion regulatoria externa.
- Sesgos conocidos: al entrenarse sobre NIH14, PadChest, CheXpert, MIMIC-CXR-JPG, OpenI y RSNA Pneumonia, hereda los sesgos de seleccion de esos conjuntos (poblaciones, equipos y protocolos de adquisicion distintos). No se documenta un analisis de sesgos por subgrupo demografico.
- Riesgo de falsos positivos y negativos: el AUROC medio de 71,66 en NIH14 implica un rendimiento modesto, con clases especialmente debiles como enfisema (59,73), neumonia (65,31), nodulo (65,71) y neumotorax (66,03). No se documentan umbrales calibrados por clase.
- Salidas sin calibracion documentada: las probabilidades provienen de logits sin informacion sobre calibracion (temperatura, isotonic regression) en la informacion disponible.
- Alcance limitado: solo cubre las 14 patologias del conjunto NIH14; no detecta otras patologias toracicas ni proporciona localizacion (no es un modelo de segmentacion ni de deteccion con bounding boxes).
- Restricciones de licencia: los pesos estan bajo CC-BY-4.0 (permite uso comercial con atribucion), el codigo bajo Apache-2.0, pero los datos de entrenamiento se declaran como "mixed", lo que puede imponer restricciones adicionales segun el dataset de origen (especialmente MIMIC-CXR y PadChest, con condiciones de acceso restringido).
- Resultados no verificados: todos los benchmarks de la model card tienen `verified: false`, por lo que deben considerarse declaraciones del autor y no evaluaciones independientes.
- Repositorio con tamano declarado de 0,0 GB y 0 likes: la madurez y el soporte de la comunidad son limitados en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/XRV-DenseNet121-All-CXR
- Paper TorchXRayVision (arXiv:2111.00595): https://arxiv.org/abs/2111.00595
- Paper sobre limites de generalizacion cruzada (arXiv:2002.02497): https://arxiv.org/abs/2002.02497
- Codigo original TorchXRayVision: https://github.com/mlmed/torchxrayvision
- Pesos originales de TorchXRayVision: https://github.com/mlmed/torchxrayvision/releases/download/v1/nih-pc-chex-mimic_ch-google-openi-kaggle-densenet121-d121-tw-lr001-rot45-tr15-sc15-seed0-best.pt
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Dataset NIH-ChestXray14-Cls: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Dataset CheXpert-Cls: https://huggingface.co/datasets/tysirai/CheXpert-Cls
- Dataset MIMIC-CXR-JPG-Cls: https://huggingface.co/datasets/tysirai/MIMIC-CXR-JPG-Cls
- Ejemplo de codigo de la model card: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- README de licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
