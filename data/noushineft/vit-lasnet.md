# Noushineft/ViT-LASNet

## Resumen

ViT-LASNet es una familia de clasificadores de imágenes de plancton marino desarrollada por Noushineft (con código alojado en el Alan Turing Institute) en el marco del trabajo *Improving in situ real-time classification of long-tail marine plankton images for ecosystem studies*. El modelo aborda un problema central en la monitorización ecológica marina: los conjuntos de datos de plancton presentan una distribución de cola larga, donde unas pocas clases (detritus, copépodos) dominan el volumen de muestras mientras que muchas otras son extremadamente raras. Para mitigar este desequilibrio, ViT-LASNet aplica técnicas de *label-aware smoothing* sobre Vision Transformers preentrenados.

El repositorio agrupa seis checkpoints con distintas arquitecturas y estrategias de entrenamiento: tres variantes basadas en ViT-Base/16 (`vit-mislas`, `vit-mislas-entropy`, `vit-balce-3class`), una basada en BEiT-Base/16 (`beit-balce`) y dos líneas base con ResNet18 (`resnet18-18class-rgb`, `resnet18-3class-rgb`). Los modelos se entrenaron sobre imágenes del instrumento Plankton Imager (Pi-10) y clasifican 18 clases taxonómicas (o 3 clases en las variantes reducidas).

La relevancia actual del modelo radica en su aplicación a la monitorización ambiental automatizada: la clasificación en tiempo real de plancton permite estudiar ecosistemas marinos a gran escala, detectar cambios en la composición de comunidades y alimentar sistemas de alerta temprana. El checkpoint más reciente (`vit-mislas-entropy`, noviembre de 2026) alcanza una precisión del 0,9377 y un F1 ponderado de 0,9369 sobre el conjunto de test de Pi-10.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base/16), BEiT-Base/16 y ResNet18 según checkpoint |
| Parámetros totales | no disponible (ViT-Base/16 ≈ 86 M; BEiT-Base/16 ≈ 86 M; ResNet18 ≈ 11,7 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada 224×224 en ViT/BEiT, 256×256 en ResNet18) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); checkpoints organizados en subcarpetas |

## Arquitectura y entrenamiento

Los checkpoints principales se basan en ViT-Base/16 (`google/vit-base-patch16-224`) y BEiT-Base/16 (`microsoft/beit-base-patch16-224-pt22k-ft22k`), fine-tuneados sobre imágenes de plancton del instrumento Pi-10. La innovación principal es el uso de *Dynamic label-aware smoothing* (variantes `MiSLAS_vit`), una técnica diseñada para mitigar el sesgo hacia clases mayoritarias en distribuciones de cola larga, combinada con *logit-adjusted cross-entropy* (`Bal_CE`) en las variantes BEiT y de 3 clases. Los hiperparámetros de entrenamiento varían: `vit-mislas` usa lr 5e-5 durante 30 épocas; `vit-mislas-entropy` (noviembre de 2026) usa lr 5e-5 con la ponderación de atención corregida (entropía) y mejor época en la 7 de 10; `beit-balce` usa lr 5e-5 durante 20 épocas.

El conjunto de entrenamiento no se distribuye con los pesos y consiste en imágenes in situ etiquetadas en 18 clases taxonómicas (o 3 clases agregadas: copepod, detritus, noncopepod). No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset. El preprocesado difiere entre checkpoints: `vit-mislas` usa resize a 224 con media/std 0,5 según su `preprocessor_config.json`, mientras que `vit-mislas-entropy` emplea la transformación de entrenamiento (resize 256, centre crop 224, media/std de ImageNet). Los ResNet18 usan imágenes RGB redimensionadas a 256×256 y escaladas a [0, 1] sin normalización ImageNet.

## Capacidades

- Clasificación de imágenes de plancton en 18 clases taxonómicas (detritus, diatomeas, dinoflagelados, copépodos, cnidarios, tintínidos, etc.).
- Clasificación reducida en 3 clases agregadas (copepod, detritus, noncopepod) mediante `vit-balce-3class` y `resnet18-3class-rgb`.
- Manejo de distribuciones de cola larga mediante *label-aware smoothing* y *logit-adjusted cross-entropy*.
- Inferencia sobre imágenes del instrumento Plankton Imager (Pi-10) en formato TIFF convertido a RGB.
- Integración con la librería `transformers` (`ViTForImageClassification`, `BeitForImageClassification`) y con `torchvision` para los ResNet18.
- Carga directa mediante script de línea de comandos (`test/test.py`) del repositorio de código.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual de clasificación).

## Casos de uso

- Monitorización ecológica marina automatizada: clasificación en tiempo real de muestras de plancton capturadas por el instrumento Pi-10, permitiendo estudiar la composición de comunidades a gran escala sin revisión manual.
- Análisis de series temporales de plancton: procesamiento por lotes de imágenes históricas para detectar cambios estacionales o interanuales en la abundancia relativa de copépodos, diatomeas y dinoflagelados.
- Sistemas de alerta temprana de floraciones algales: identificación de clases de dinoflagelados y diatomeas asociadas a proliferaciones, con la precisión del 0,9377 del checkpoint `vit-mislas-entropy`.
- Investigación en desequilibrio de clases: uso de los checkpoints como referencia para comparar estrategias de *label-aware smoothing* frente a líneas base ResNet18 en datasets de cola larga.
- Clasificación rápida de tres clases en pipelines de pre-filtrado: la variante `vit-balce-3class` permite separar copépodos, detritus y no-copépodos con menor coste computacional antes de una clasificación fina.
- Integración en plataformas de observación oceánica: despliegue de los modelos ViT/BEiT vía `transformers` en servicios de inferencia para procesar imágenes in situ en tiempo cuasi real.
- Docencia y reproducibilidad en ciencia marina: los checkpoints y el script `test/test.py` permiten reproducir los resultados del paper sobre el conjunto de test de Pi-10 (11.015 imágenes).

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de Pi-10 (11.015 imágenes, 18 clases):

| Modelo | Preprocesado | Accuracy | F1 ponderado |
|---|---|---|---|
| `vit-mislas` | su `preprocessor_config.json` (resize 224, media/std 0,5) | 0,9299 | 0,9281 |
| `vit-mislas` | transformación de entrenamiento (resize 256, centre crop 224, ImageNet) | 0,9333 | 0,9324 |
| `vit-mislas-entropy` | su `preprocessor_config.json` (= transformación de entrenamiento) | 0,9377 | 0,9369 |

La model card indica que la mejora de `vit-mislas-entropy` frente a una ejecución equivalente con la ponderación de atención original (0,9364 / 0,9333) está dentro del ruido entre ejecuciones, por lo que debe interpretarse como un checkpoint mejorado y no como evidencia de que el cambio en la pérdida aporte una mejora real. No se publican resultados de benchmarks para las variantes BEiT ni ResNet18 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ViT-Base/16 y BEiT-Base/16 en fp32 requieren aproximadamente 350 MB de pesos (≈86 M de parámetros); en fp16 aproximadamente 175 MB. ResNet18 requiere aproximadamente 47 MB en fp32 (≈11,7 M de parámetros). El tamaño del repo (1,5 GB) incluye los seis checkpoints.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia; para entrenamiento o fine-tuning se recomienda A100 o H100.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM para inferencia en fp32.
- Opciones de despliegue: `transformers` (ViT/BEiT), `torchvision` + `safetensors` (ResNet18), script `test/test.py` del repositorio de código. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a clasificación de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Clases | Accuracy (Pi-10) | Licencia |
|---|---|---|---|---|---|
| `vit-mislas-entropy` | ViT-Base/16 | ≈86 M | 18 | 0,9377 | no disponible |
| `vit-mislas` | ViT-Base/16 | ≈86 M | 18 | 0,9299–0,9333 | no disponible |
| `beit-balce` | BEiT-Base/16 | ≈86 M | 18 | no disponible | no disponible |
| `resnet18-18class-rgb` | ResNet18 | ≈11,7 M | 18 | no disponible | no disponible |

No se dispone de información sobre modelos comparables externos de clasificación de plancton en la documentación proporcionada.

## Limitaciones y advertencias

- Los modelos se entrenaron con imágenes de un único instrumento (Pi-10) y sus condiciones de imagen; se espera una precisión menor en otros imageadores o regiones sin fine-tuning.
- Las clases raras tienen pocos ejemplos de entrenamiento, por lo que sus predicciones son menos fiables que las de clases comunes.
- Son modelos de investigación y no han sido validados para monitorización operativa.
- La licencia no está especificada, lo que impide confirmar si se permite el uso comercial.
- El conjunto de datos de entrenamiento no se distribuye con los pesos, lo que limita la reproducibilidad completa del entrenamiento.
- El checkpoint `vit-mislas-entropy` es una única ejecución (semilla 42); su mejora está dentro del ruido entre ejecuciones.
- No se especifican sesgos conocidos más allá del desequilibrio de clases inherente al dataset.
- Riesgo de alucinación no aplica en sentido textual, pero existe riesgo de clasificación errónea en clases poco representadas.

## Enlaces

- Hugging Face: https://huggingface.co/Noushineft/ViT-LASNet
- Paper (Springer): https://link.springer.com/chapter/10.1007/978-3-031-92387-6_8
- Código (GitHub): https://github.com/alan-turing-institute/ViT-LASNet
- Página del proyecto: https://alan-turing-institute.github.io/ViT-LASNet/
