# pandey1111/surfaceguard-ai-models

## Resumen

SurfaceGuard AI es una coleccion de pesos de modelos de segmentacion de defectos en superficies industriales, publicada por el usuario pandey1111 en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo, sino de tres redes de segmentacion semantica entrenadas especificamente para detectar cuatro clases de defectos sobre imagenes de superficie de entrada con resolucion 1 × 1 × 128 × 800 en escala de grises. El paquete incluye pesos en formato ONNX y PyTorch para tres arquitecturas distintas: U-Net con backbone ResNet-34, FPN con EfficientNet-B3 y U-Net++ con ResNet-34, todas operando internamente a 2× de resolucion.

El modelo resuelve un problema acotado de vision por computador en el ambito de la inspeccion visual automatizada (AVI) en fabricacion: la localizacion pixel a pixel de defectos superficiales y la clasificacion a nivel de imagen. Cada red devuelve simultaneamente logits de segmentacion (1 × 4 × 128 × 800) y logits de clasificacion de imagen (1 × 4), lo que permite un uso dual como segmentador y como clasificador de presencia de defecto.

Su relevancia es practica y de nicho: el autor reporta que el ensemble de los tres modelos con igual peso, TTA de 4 vistas con volteo y post-procesado ajustado alcanzo 0.7088 en el leaderboard de Kaggle. El repositorio ocupa 0.5 GB y se distribuye bajo licencia MIT, lo que facilita su reutilizacion comercial, aunque la documentacion publicada es muy escasa y no incluye detalles de entrenamiento, composicion del dataset ni evaluacion desagregada por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres redes de segmentacion: U-Net/ResNet-34, FPN/EfficientNet-B3 y U-Net++/ResNet-34 (todas a 2× resolucion interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1 × 1 × 128 × 800) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y PyTorch sin cuantizar) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (.onnx) y PyTorch (.pth) |

## Arquitectura y entrenamiento

El paquete contiene tres arquitecturas convolucionales de segmentacion construidas con la libreria segmentation-models-pytorch. La primera es una U-Net con encoder ResNet-34; la segunda es una FPN con encoder EfficientNet-B3; la tercera es una U-Net++ con encoder ResNet-34. Las tres reciben una imagen en escala de grises de 1 canal y 128 × 800 pixeles, normalizada con media 0.35135 y desviacion tipica 0.19460, y procesan internamente a 2× de resolucion antes de devolver la salida a la resolucion de entrada. Cada red produce dos cabezas: una de segmentacion con 4 clases a nivel de pixel y otra de clasificacion con 4 logits a nivel de imagen.

No se ha publicado informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de epocas, las funciones de perdida ni si se aplicaron tecnicas de aumento de datos mas alla del TTA en inferencia. Tampoco se documenta si hubo ajuste fino posterior ni calibracion de las cabezas. La unica innovacion tecnica descrita es el uso de un ensemble de igual peso de las tres redes combinado con test-time augmentation de 4 vistas con volteo y un post-procesado ajustado, que es la configuracion que alcanzo 0.7088 en el leaderboard de Kaggle.

## Capacidades

- Segmentacion semantica de defectos superficiales en 4 clases a nivel de pixel, con salida de logits de forma 1 × 4 × 128 × 800.
- Clasificacion a nivel de imagen en 4 clases mediante logits de forma 1 × 4, util para decidir si una muestra contiene defecto.
- Procesamiento de imagenes en escala de grises de 128 × 800 pixeles con normalizacion fija (media 0.35135, desviacion tipica 0.19460).
- Inferencia en CPU o GPU mediante los pesos ONNX exportados, sin dependencia de frameworks de lenguaje.
- Ensemble de tres arquitecturas con TTA de 4 vistas para mejorar la robustez de la prediccion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Inspeccion visual automatizada en linea de produccion: el modelo se integra en una camara industrial que captura tiras de superficie de 128 × 800 pixeles en escala de grises y devuelve un mapa de defectos por pixel para activar el rechazo de la pieza. La resolucion fija y la normalizacion concreta encajan con un pipeline de captura calibrado.
- Control de calidad en fabricacion de acero, textiles o papel: la segmentacion por clase permite distinguir tipos de defecto (por ejemplo, rayado, mancha, porosidad) y generar estadisticas por categoria para analisis de causa raiz.
- Clasificacion rapida de lotes: usando solo la cabeza de clasificacion (1 × 4), el modelo puede etiquetar imagenes como aptas o defectuosas antes de ejecutar la segmentacion completa, reduciendo coste computacional en cribado previo.
- Despliegue en el borde con ONNX Runtime: los ficheros ONNX permiten ejecutar la inferencia en dispositivos con recursos limitados o en CPUs industriales sin GPU dedicada, integrados en controladores de planta.
- Auditoria y trazabilidad de calidad: el mapa de segmentacion sirve como evidencia visual archivada junto a cada pieza, con la clase de defecto y su localizacion exacta, para cumplimiento de normativas de calidad.
- Investigacion en segmentacion de defectos: al estar bajo licencia MIT y con pesos en dos formatos, sirve como linea base reproducible para comparar nuevas arquitecturas o estrategias de TTA en datasets de superficies industriales.
- Ensemble en produccion: combinar las tres redes con TTA de 4 vistas replica la configuracion reportada por el autor y mejora la estabilidad frente a falsos positivos en superficies con textura variable.

## Benchmarks y rendimiento

| Configuracion | Metrica | Resultado |
|---|---|---|
| Ensemble de las tres redes con TTA de 4 vistas y post-procesado ajustado | Leaderboard de Kaggle (metrica no especificada en la model card) | 0.7088 |

No se han publicado resultados desagregados por clase, por arquitectura individual ni metricas adicionales como IoU, Dice o precision/recall en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con entradas de 128 × 800 y encoders ResNet-34 y EfficientNet-B3, la huella es moderada y cabe holgadamente en GPUs de 4-8 GB en precision FP32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no aportan ventaja significativa dado el tamano reducido de las redes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: ONNX Runtime (recomendado por la disponibilidad de ficheros .onnx), PyTorch nativo con los .pth, y exportacion a TensorRT o OpenVINO para optimizacion en produccion. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SurfaceGuard AI (este) | Ensemble de 3 redes de segmentacion | no disponible | 1 × 1 × 128 × 800 | 0.7088 en Kaggle | MIT | Hugging Face |
| U-Net estandar (segmentation-models-pytorch) | Segmentacion | ~24 M (ResNet-34) | Variable | no disponible | MIT (libreria) | Amplia |
| DeepLabV3+ con ResNet-50 | Segmentacion | ~26 M | Variable | no disponible | MIT (libreria) | Amplia |
| Mask R-CNN (torchvision) | Segmentacion de instancias | ~44 M | Variable | no disponible | BSD-3 | Amplia |

La comparativa con alternativas genericas es limitada porque no se han publicado metricas comparables en la misma tarea ni dataset. Los modelos citados son referencias de la literatura, no evaluaciones directas frente a SurfaceGuard AI.

## Limitaciones y advertencias

- La documentacion publicada es minima: no se detalla el dataset de entrenamiento, la procedencia de las imagenes, el numero de muestras ni la distribucion de clases, lo que impide evaluar sesgos y generalizacion.
- El modelo esta especializado en un dominio muy concreto (superficies industriales en escala de grises, 128 × 800) y no es transferible a otros tipos de imagen sin reentrenamiento.
- La metrica reportada (0.7088) corresponde al leaderboard de Kaggle con una metrica no especificada; no equivale a IoU ni a Dice y no debe interpretarse como rendimiento absoluto en produccion.
- Riesgo de sobreajuste al dataset de competicion y de degradacion ante cambios de iluminacion, camara o material no representados en el entrenamiento.
- No se documentan sesgos conocidos, pero al ser un modelo de vision industrial el riesgo principal es la disparidad de rendimiento entre clases de defecto y la posible infrarrepresentacion de defectos raros.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio objetivo antes de desplegarlo.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones y no debe evaluarse con benchmarks de NLP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandey1111/surfaceguard-ai-models
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/pandey1111/surfaceguard-ai
- Libreria segmentation-models-pytorch: https://github.com/qubvel/segmentation_models.pytorch
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion proporcionada.
