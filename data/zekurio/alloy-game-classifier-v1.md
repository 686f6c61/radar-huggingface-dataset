# zekurio/alloy-game-classifier-v1

## Resumen

Alloy Game Classifier v1 es un clasificador de imágenes en formato ONNX que identifica a qué videojuego de PC corresponde una captura de pantalla o un fotograma de gameplay entre 73 títulos populares. Lo desarrolla el usuario zekurio como componente del proyecto Alloy, una herramienta que sugiere automáticamente el juego al subir clips o capturas. El modelo resuelve un problema acotado pero práctico: la categorización automática de contenido de gameplay sin intervención manual, con rechazo explícito de juegos no vistos mediante umbrales de energía y confianza.

Técnicamente se apoya en el backbone ConvNeXt-Small preentrenado en ImageNet-22k y afinado en ImageNet-1k (`timm/convnext_small.fb_in22k_ft_in1k`), al que se añade una cabeza de clasificación coseno con 73 salidas. El modelo se distribuye como un único fichero ONNX de 190,2 MiB (opset 18) que acepta tensores `[batch, 3, 224, 224]` y devuelve logits y un embedding L2-normalizado de 768 dimensiones. Es relevante por su enfoque de calibración (temperatura ajustada, umbral de confianza y umbral de energía OOD) y por su rendimiento en CPU, que lo hace desplegable sin GPU.

No es un modelo generativo ni un LLM: es un clasificador de imágenes especializado, con licencia MIT y pensado para integrarse en pipelines de catalogación de contenido. Su utilidad principal está en la organización automática de bibliotecas de clips, la moderación de contenido y la generación de metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (backbone `convnext_small.fb_in22k_ft_in1k`) con cabeza de clasificación coseno |
| Parametros totales | no disponible (backbone ConvNeXt-Small, ~50 M de parámetros según arquitectura base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 dentro de ONNX) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18), fichero único `model.onnx` de 190,2 MiB |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt-Small, una red convolucional moderna con bloques tipo transformer (depthwise convolution, LayerNorm, GELU y proyecciones invertidas), preentrenada en ImageNet-22k y afinada en ImageNet-1k. Sobre las características del penúltimo bloque se aplica una cabeza de clasificación con producto escalar coseno para las 73 clases de juegos. La entrada es una imagen RGB redimensionada de forma directa (bicúbica) a 224x224 sin recorte central, decisión que preserva las cuatro esquinas del HUD, y normalizada con media y desviación típica de ImageNet. Las salidas son `logits` (73 valores pre-softmax) y `embedding` (768 dimensiones L2-normalizadas).

El entrenamiento se realizó en una GPU NVIDIA L4 de Google Colab durante 20 épocas, con precisión mixta BF16, Mixup/CutMix, EMA y aumentos específicos de gameplay (recompresión JPEG, desenfoque, borrado aleatorio y sin volteo horizontal, ya que el HUD rompe la simetría). La calibración incluye una temperatura de 0,797601, un umbral de confianza de 0,35 y un umbral de energía OOD de -5,015806, ajustados sobre 626 imágenes de 15 juegos no vistos. El conjunto de evaluación se deduplicó por hash perceptual y se agrupó por autor para evitar fugas entre particiones.

## Capacidades

- Clasificación de imágenes de gameplay en 73 juegos de PC, con etiquetas y Steam AppID asociados.
- Salida de logits pre-softmax y probabilidades calibradas mediante temperatura.
- Embedding de 768 dimensiones L2-normalizado para búsqueda por similitud o clustering.
- Rechazo de juegos no vistos mediante umbral de energía OOD y umbral de confianza.
- Agregación multi-fotograma: promediar logits de 3 a 5 fotogramas de un clip reduce errores por menús, pantallas de carga o fotogramas oscuros.
- Inferencia en CPU con ONNX Runtime (latencia de ~50-91 ms por fotograma en un Ryzen 5 5600X).
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso.

## Casos de uso

- Catalogación automática de bibliotecas de clips: al subir un vídeo, el sistema muestrea 4 fotogramas, promedia logits y etiqueta el clip con el juego correspondiente, aprovechando la precisión del 99,56% en clips de 4 fotogramas.
- Sugerencia de juego en una plataforma de compartición: integrado en el backend de Alloy, el modelo propone el título al usuario durante la subida y este confirma o corrige, reduciendo el esfuerzo manual de metadatos.
- Moderación y organización de contenido: clasificar capturas para aplicar políticas por juego (por ejemplo, restricciones de edad o de comunidad) o para enrutar contenido a secciones temáticas.
- Búsqueda visual por similitud: usar el embedding de 768 dimensiones para recuperar capturas visualmente parecidas o agrupar clips del mismo título sin depender de la etiqueta predicha.
- Detección de contenido fuera de catálogo: el umbral de energía OOD (AUROC 0,9073 en 15 juegos no vistos) permite marcar capturas que no corresponden a ninguno de los 73 títulos y derivarlas a revisión o a un clasificador alternativo.
- Analítica de catálogo: agregar predicciones sobre grandes volúmenes de capturas para medir la distribución de juegos en una plataforma o detectar tendencias, con inferencia en CPU que evita costes de GPU.
- Preetiquetado para anotación humana: generar etiquetas iniciales con confianza calibrada (ECE 0,0230 en test) para acelerar el etiquetado de nuevos datasets de gameplay.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Split | Muestras | Top-1 | Top-3 | Top-5 | Macro F1 | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Validación (fotograma único) | 1.601 | 89,82% | 95,88% | 97,00% | 0,8964 | 0,0189 |
| Test (fotograma único) | 1.596 | 89,47% | 95,30% | 96,12% | 0,8947 | 0,0230 |
| Test (promedio de logits de 4 fotogramas) | 1.825 | 99,56% | 99,84% | - | - | - |

| Métrica adicional | Valor |
| --- | ---: |
| AUROC de energía OOD en 15 juegos no vistos | 0,9073 |
| Latencia CPU (1 fotograma, Ryzen 5 5600X) | ~50-91 ms |
| Latencia CPU (lote de 4 fotogramas) | ~167-371 ms |

## Requisitos de hardware

- Inferencia en CPU viable: ONNX Runtime con `CPUExecutionProvider` ofrece ~50-91 ms por fotograma, suficiente para procesamiento por lotes y servicios de baja concurrencia.
- VRAM estimada en GPU: no disponible; el fichero ONNX pesa 190,2 MiB en float32, por lo que la huella en memoria es reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT) puede ejecutar el modelo, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración con `alloy-ml` mediante variables de entorno `MACHINE_LEARNING_HF_REPO` y `MACHINE_LEARNING_DEFAULT_MODEL`.
- Throughput: no disponible más allá de las latencias por fotograma y por lote de 4 indicadas por el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en ConvNeXt-Small, cuya arquitectura y tamaño son públicos, pero no se han facilitado resultados de clasificadores alternativos de juegos para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| alloy-game-classifier-v1 | no disponible (ConvNeXt-Small) | imagen 224x224, 73 clases | Top-1 89,47% (test), 99,56% (clip 4 frames) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura limitada a 73 juegos de PC; los juegos fuera de catálogo se marcan mediante umbrales OOD y de confianza, pero juegos visualmente similares de la misma saga o motor pueden generar falsos positivos en un fotograma único.
- El rendimiento en fotograma único (Top-1 89,47%) es notablemente inferior al de clip multi-fotograma (99,56%); en producción conviene usar 3-5 fotogramas y promediar logits.
- Los umbrales de calibración (temperatura 0,797601, confianza 0,35, energía OOD -5,015806) están ajustados a la distribución de entrenamiento; pueden requerir reajuste en dominios distintos (resoluciones, plataformas o regiones diferentes).
- Riesgo de sesgo hacia los juegos sobrerrepresentados en el dataset de entrenamiento; no se han publicado análisis por clase más allá del resumen de evaluación.
- No procesa texto, audio ni vídeo de forma nativa; el tratamiento de clips requiere muestreo de fotogramas externo.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; los resultados de benchmarks no están verificados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v1
- Repositorio del proyecto Alloy: https://github.com/zekurio/alloy
- Informe de evaluación: https://huggingface.co/zekurio/alloy-game-classifier-v1/blob/main/evaluation/evaluation_summary.md
- JSON de evaluación: https://huggingface.co/zekurio/alloy-game-classifier-v1/blob/main/evaluation/evaluation_report.json
- Modelo base en timm: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k
