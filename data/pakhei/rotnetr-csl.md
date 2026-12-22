# Pakhei/rotnetr-csl

## Resumen

RotNetR-CSL es un modelo de vision por computador especializado en estimar el angulo de rotacion de imagenes circulares, es decir, predice cuantos grados hay que girar una imagen para dejarla en posicion vertical correcta. Lo desarrolla el usuario Pakhei y se publica bajo licencia Apache-2.0 en Hugging Face. Resuelve un problema muy concreto: la orientacion arbitraria de imagenes con recorte circular, algo habitual en fotografia de producto, escaneos, avatares o datasets que requieren normalizacion angular.

Tecnicamente es un clasificador `regnet_y_3_2gf` de torchvision (unos 18,18 millones de parametros) cuya capa final se sustituye por una proyeccion lineal de 1512 a 128 clases. Cada clase representa un angulo de 2,8125 grados, cubriendo los 360 grados completos con una unica prediccion. Emplea una cabeza de Circular Smooth Label (CSL) con distribucion gaussiana y decodificacion circular, lo que evita los problemas de discontinuidad en la frontera entre 359 y 0 grados.

El modelo se distribuye en tres formatos: safetensors en FP32 (72,8 MB), ONNX FP32 (72,4 MB) y ONNX INT8 estatico (19,2 MB), lo que permite desplegarlo tanto en servidor como en navegador mediante ONNX Runtime Web. Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en cliente para una tarea de vision que normalmente requiere modelos mucho mas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY-3.2GF (torchvision) con cabeza lineal 1512 a 128 |
| Parametros totales | 18.183.162 (aproximadamente 18,18 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | FP32 (safetensors y ONNX) e INT8 estatico (ONNX) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32), ONNX (FP32, opset 17, batch dinamico), ONNX INT8 estatico |

## Arquitectura y entrenamiento

El modelo parte de `regnet_y_3_2gf` de torchvision, inicializado con pesos de ImageNet, y sustituye la capa de clasificacion por una `Linear(1512, 128)`. La entrada es un tensor `[B, 3, 224, 224]` en float32 con normalizacion ImageNet y una mascara circular blanca aplicada sobre la region exterior al circulo inscrito (centro en 111,5, 111,5 y radio 112). La salida son 128 logits donde la clase `k` esta centrada en `k x 2,8125 grados`. La funcion de perdida es la divergencia KL entre un objetivo CSL gaussiano (sigma de 2 bins, equivalente a 5,625 grados) y la salida softmax.

El entrenamiento tiene dos fases. La primera es un preentrenamiento autosupervisado de prediccion de rotacion aleatoria sobre 22.000 imagenes de MS COCO 2017, con recortes cuadrados aleatorios, angulos en [0, 360), color jitter y compresion JPEG opcional. La segunda fase es un ajuste fino sobre 13.084 imagenes circulares reales deduplicadas por MD5, con aumentos de rotaciones de 90 grados sin perdida y variaciones de brillo y contraste de mas o menos 8 %. El checkpoint publicado se calento desde un checkpoint anterior afinado con 2.000 imagenes, y se entreno con autocast bf16, optimizador AdamW con OneCycleLR (10 % de warm-up), weight decay 0,01, batch 64, LR pico 4e-5 y hasta 20 epocas con parada temprana.

La innovacion tecnica principal es la decodificacion circular `circular_soft_argmax` (radio 4, potencia 2), que toma el bin pico y agrega los bins vecinos ponderados por `p_k^2` usando `atan2` sobre senos y cosenos. Esto evita que un modo secundario a 180 grados arrastre la prediccion hacia 90 grados y resuelve correctamente la costura entre 359 y 0 grados sin reentrenamiento. Tambien soporta TTA 4x rotando la entrada 0, 90, 180 y 270 grados y promediando las distribuciones desplazadas circularmente.

## Capacidades

- Estimacion de angulo de rotacion en el rango completo 0-360 grados con resolucion de 2,8125 grados.
- Clasificacion de orientacion de imagenes circulares (recortes redondos, avatares, fotografia de producto).
- Decodificacion configurable: `argmax` (v1) o `circular_soft_argmax` (v1.1, por defecto).
- Test-time augmentation 4x opcional que mejora MAE y precision.
- Inferencia en navegador mediante ONNX Runtime Web (WebAssembly, un solo hilo), con unos 0,1 s por imagen en CPU de portatil.
- Ejecucion en CPU y GPU con PyTorch, ONNX Runtime o cualquier runtime compatible con ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Normalizacion de fotografia de producto: en catalogos de e-commerce con recortes circulares, el modelo predice el angulo de rotacion y permite enderezar automaticamente las imagenes antes de publicarlas, gracias a su resolucion de 2,8125 grados y a la decodificacion circular que evita errores en la frontera 359/0.
- Procesado de avatares y perfiles: las plataformas que reciben imagenes circulares de usuario pueden corregir la orientacion en el cliente con el modelo ONNX INT8 de 19,2 MB, sin enviar la imagen a un servidor.
- Escaneo de documentos y sellos circulares: deteccion de la orientacion de sellos, logotipos o timbres circulares en flujos de digitalizacion, donde el modelo aporta MAE inferior a 6 grados en el conjunto de evaluacion.
- Preprocesado de datasets de vision: normalizacion angular automatica de imagenes circulares antes de entrenar otros modelos, reduciendo la variabilidad de orientacion en los datos.
- Demos interactivas en navegador: el Space oficial ejecuta el modelo 100 % local via ONNX Runtime Web, lo que sirve como ejemplo de despliegue sin servidor para aplicaciones de privacidad estricta.
- Control de calidad en lineas de inspeccion: verificacion de que piezas o etiquetas circulares llegan con la orientacion esperada, usando el modelo en CPU junto a una camara industrial.
- Herramienta de accesibilidad o edicion: correccion automatica de orientacion en aplicaciones de retoque fotografico para recortes circulares, con latencia de aproximadamente 0,1 s en portatil.

## Benchmarks y rendimiento

Evaluacion sobre 1.200 imagenes circulares reales reservadas, sin solapamiento con entrenamiento. Se considera correcta una prediccion dentro de mas o menos 7,5 grados.

| Backend (tamano) | Decoder | Inferencia | MAE (grados) | Mediana (grados) | Top-1 a mas/menos 7,5 grados | Flip a partir de 150 grados |
|---|---|---|---|---|---|---|
| PyTorch FP32 safetensors (72,8 MB) | argmax | raw | 5,87 | 1,81 | 95,50 % | 1,67 % |
| PyTorch FP32 safetensors (72,8 MB) | argmax | 4x TTA | 5,47 | 1,69 | 96,33 % | 1,58 % |
| PyTorch FP32 safetensors (72,8 MB) | circular soft-argmax | raw | 5,68 | 1,64 | 95,75 % | 1,67 % |
| PyTorch FP32 safetensors (72,8 MB) | circular soft-argmax | 4x TTA | 5,35 | 1,56 | 96,33 % | 1,58 % |
| ONNX FP32 (72,4 MB) | argmax | raw | 5,87 | 1,81 | 95,50 % | 1,67 % |
| ONNX FP32 (72,4 MB) | argmax | 4x TTA | 5,47 | 1,69 | 96,33 % | 1,58 % |
| ONNX FP32 (72,4 MB) | circular soft-argmax | raw | 5,68 | 1,64 | 95,75 % | 1,67 % |
| ONNX FP32 (72,4 MB) | circular soft-argmax | 4x TTA | 5,35 | 1,56 | 96,33 % | 1,58 % |
| ONNX INT8 (19,2 MB) | argmax | raw | 6,66 | 1,91 | 94,67 % | 2,00 % |
| ONNX INT8 (19,2 MB) | argmax | 4x TTA | 5,58 | 1,88 | 96,17 % | 1,50 % |

Los resultados con decodificador circular soft-argmax y TTA 4x en ONNX INT8 no aparecen completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para batch pequeno; el modelo tiene 18,18 M de parametros y la entrada es 224x224, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o alto throughput, cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: PyTorch (safetensors), ONNX Runtime (FP32 o INT8), ONNX Runtime Web (WebAssembly en navegador), y cualquier runtime compatible con ONNX (por ejemplo, TensorRT o OpenVINO tras conversion).
- Latencia y throughput estimados: aproximadamente 0,1 s por imagen en CPU de portatil con ONNX Runtime Web en un solo hilo WASM, tanto en INT8 como en FP32. No se proporcionan cifras de throughput para GPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de estimacion de rotacion en la informacion disponible. Como referencia de categoria, RotNet original (Gidaris et al.) y variantes como RotNetR son enfoques de prediccion de rotacion basados en clasificacion de 4 clases (0, 90, 180, 270 grados), mientras que RotNetR-CSL cubre los 360 grados con 128 bins y resolucion de 2,8125 grados, lo que supone una granularidad mucho mayor. No obstante, no hay datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado especificamente para imagenes circulares: la mascara circular blanca sobre la region exterior al circulo inscrito es parte del preprocesado obligatorio; usarlo con imagenes no circulares o sin aplicar la mascara degradara la precision.
- Entradas no cuadradas se estiran a 224x224, lo que distorsiona la geometria y puede afectar a la estimacion.
- Riesgo de confusion con rotaciones de 180 grados en imagenes con simetria o poco contenido visual; el conjunto de evaluacion reporta entre 1,5 % y 2 % de flips a partir de 150 grados.
- El modelo se calento desde un checkpoint cuya primera fase se preentreno con imagenes de COCO, por lo que los ejemplos de COCO de la demo son ilustrativos y no forman parte de un conjunto reservado.
- No es un modelo de texto ni multimodal: no procesa lenguaje, no soporta tool calling ni agentes.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones de atribucion.
- El modelo no ha sido evaluado en dominios muy distintos a los de entrenamiento (imagenes circulares reales); el rendimiento en dominios especializados (medico, satelital, microscopia) es desconocido.
- Solo se han publicado 10 descargas y 0 likes en el momento de la ficha, lo que indica un modelo reciente y con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pakhei/rotnetr-csl
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Pakhei/rotnetr-csl-demo
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/PakHeiPoon/rotnetr-csl
- Dataset MS COCO 2017 (usado en preentrenamiento): https://cocodataset.org/
