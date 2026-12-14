# PBatch23888/immaculate-orientation

## Resumen

Immaculate Orientation es un clasificador de imágenes ONNX de 4,8 MiB que detecta fotografías desorientadas en incrementos de 90 grados (0°, 90° horario, 180° y 270° horario). Lo publica el usuario PBatch23888 como componente auxiliar del proyecto Immaculate, una herramienta de control de calidad de datasets, y su función es alimentar el detector `Misoriented()` de esa librería para corregir automáticamente la rotación de imágenes antes de usarlas en entrenamiento o evaluación.

El modelo es un destilado del backbone MobileNetV4 Conv-Small (2,50M parámetros) a partir de un profesor ConvNeXt-Small DINOv3, con un total de 4,8 MiB en pesos FP16 y cómputo FP32. Acepta tensores `uint8` RGB de 192×192 píxeles con la normalización ImageNet plegada en el grafo y devuelve cuatro probabilidades softmax en orden horario. Su relevancia práctica está en que resuelve un problema muy concreto de los pipelines de visión por computador (imágenes rotadas que degradan el entrenamiento) con un coste computacional mínimo y una latencia de CPU de pocos segundos para centenares de imágenes.

La licencia Apache-2.0 y el formato ONNX lo hacen fácilmente integrable en producción, aunque se trata de un modelo muy especializado: no genera texto, no razona y no cubre otras tareas de visión. La model card no documenta idiomas ni benchmarks generalistas, y su validación se limita a los conjuntos internos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 Conv-Small (backbone `mobilenetv4_conv_small.e2400_r224_in1k`) destilado de ConvNeXt-Small DINOv3 |
| Parametros totales | 2,50M (backbone); tamano del artefacto 4,8 MiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 192×192×3) |
| Tipos de cuantizacion | pesos FP16 con computo FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`orientation.onnx`), SHA-256 `e892709a58f707fdb090be19d9eaff7521abf6f6f14623c37d887408f9932ea9` |

## Arquitectura y entrenamiento

El modelo es una red convolucional MobileNetV4 Conv-Small de 2,50M parámetros, inicializada desde los pesos ImageNet-1k de `timm` (Apache-2.0), que actúa como estudiante en un proceso de destilación de conocimiento en cuatro vías. El profesor es un ConvNeXt-Small DINOv3 (`convnext_small.dinov3_lvd1689m`), y la destilación se realizó con `alpha=0.7` y temperatura `T=2.0`. La entrada es un tensor `uint8` RGB de forma `(batch, 192, 192, 3)` estirado (sin recorte) y con la normalización ImageNet plegada dentro del grafo ONNX; la salida es un tensor `float32` de forma `(batch, 4)` con probabilidades softmax en orden horario `[0°, 90° CW, 180°, 270° CW]`.

El entrenamiento se realizó sobre aproximadamente 341.000 imágenes procedentes de CC3M, Fisheye8K y los datasets de teledetección RESISC45 y EuroSAT, estos últimos entrenados con objetivos uniformes `[0.25, 0.25, 0.25, 0.25]` para que las imágenes cenitales, de satélite o aéreas no se marquen como desorientadas. El umbral por defecto es 0,9: se considera desorientada una imagen cuando `max(p90, p180, p270) >= 0.9`. La validación sobre el conjunto de retención (2.034 imágenes orientadas y 11.700 invariantes) reporta `acc=88,94%`, `P@90=98,47%`, `R@90=76,11%` y `inv_FPR@90=0,04%`.

## Capacidades

- Clasificación de orientación en cuatro clases (0°, 90° horario, 180°, 270° horario) con salida de probabilidades softmax.
- Detección de imágenes desorientadas mediante umbral configurable (por defecto 0,9).
- Discriminación de imágenes invariantes a la orientación (satélite, cenital, aérea) para evitar falsos positivos en dominios de teledetección.
- Procesamiento por lotes (`batch` dinámico en la primera dimensión).
- Inferencia en CPU y GPU a través de runtime ONNX; el paquete `immaculate[onnx]` descarga y cachea el modelo verificando el SHA-256.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Limpieza de datasets de imagen: antes de entrenar un modelo de visión, el clasificador recorre el corpus y marca las imágenes rotadas para corregirlas con `Image.rotate(angle, expand=True)`, tal como muestra el ejemplo de la model card.
- Preprocesado en pipelines MLOps: integrado como etapa de validación en un DAG de ingesta (Airflow, Prefect o similar) para rechazar o corregir automáticamente imágenes con orientación incorrecta antes de almacenarlas en el feature store.
- Control de calidad de fototecas y archivos documentales: detección de escaneos y fotografías girados en repositorios de imágenes de empresa, con latencia de CPU de 2,83 s para 628 imágenes en el conjunto Copydays.
- Curaduría de datasets de teledetección: gracias al entrenamiento con objetivos uniformes en RESISC45 y EuroSAT, no marca como desorientadas las imágenes de satélite o aéreas, por lo que puede aplicarse directamente en pipelines geoespaciales.
- Moderación y normalización en plataformas de contenido: verificación de orientación en la subida de imágenes de usuario para evitar visualizaciones incorrectas.
- Preentrenamiento y aumento de datos: garantizar que las imágenes de aumento por rotación no se confundan con errores de orientación reales, mejorando la coherencia de las etiquetas en tareas de clasificación y detección.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Holdout (2.034 orientadas + 11.700 invariantes) | Accuracy | 88,94% |
| Holdout | Precision @ umbral 0,9 | 98,47% |
| Holdout | Recall @ umbral 0,9 | 76,11% |
| Holdout | FPR en invariantes @ umbral 0,9 | 0,04% |
| Copydays 4-way (628 imagenes, 471 desorientadas, confianza 0,9) | Precision | 98,4% |
| Copydays 4-way | Recall | 80,0% |
| Copydays 4-way | Tiempo en CPU | 2,83 s |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para lotes pequeños; el artefacto pesa 4,8 MiB y el backbone tiene 2,50M parámetros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 3060, RTX 4090, A100, H100); no requiere aceleradores de gama alta.
- Cabe en GPU consumer y también en CPU: la model card reporta 2,83 s para 628 imágenes en CPU, lo que equivale a unos 222 imágenes por segundo en ese escenario.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), el paquete `immaculate[onnx]`, o cualquier runtime compatible con ONNX (por ejemplo, servidores de inferencia ONNX). No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: 2,83 s para 628 imágenes en CPU en el conjunto Copydays; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Immaculate Orientation | 2,50M | 192×192×3 | Clasificacion de orientacion 4 vias | Apache-2.0 | ONNX en Hugging Face |
| MobileNetV4 Conv-Small (ImageNet-1k) | 2,50M | 224×224×3 | Clasificacion de imagenes generica (1.000 clases) | Apache-2.0 | `timm` |
| ConvNeXt-Small DINOv3 (profesor) | no disponible en la informacion | no disponible | Backbone de vision autosupervisado | no disponible en la informacion | Pesos DINOv3 |

No se dispone en la informacion proporcionada de otros clasificadores de orientacion directamente comparables; la comparativa se limita al backbone base y al profesor usados en la destilacion.

## Limitaciones y advertencias

- Modelo altamente especializado: solo clasifica orientación en múltiplos de 90 grados; no detecta rotaciones arbitrarias ni corrige perspectiva.
- El recall al umbral por defecto (0,9) es del 76,11% en el holdout y del 80,0% en Copydays, por lo que una parte de las imágenes desorientadas no se detectará; bajar el umbral aumenta el recall a costa de más falsos positivos.
- La validación se limita a conjuntos internos del autor (holdout y Copydays); no hay evaluación independiente publicada.
- Riesgo de falsos positivos en dominios visuales no representados en el entrenamiento (CC3M, Fisheye8K, RESISC45, EuroSAT); las imágenes invariantes a la orientación se mitigan con objetivos uniformes, pero no se garantiza su cobertura total.
- No se documentan sesgos demográficos, geográficos ni culturales; al entrenar con CC3M, puede heredar los sesgos de esa fuente.
- No apto para tareas de generación de texto, razonamiento, código, matemáticas ni agentes; la ficha no debe interpretarse como un modelo de lenguaje.
- Licencia Apache-2.0: permite uso comercial y modificación, pero el backbone parte de pesos ImageNet-1k de `timm` también Apache-2.0; conviene conservar los avisos de atribución.
- El modelo se distribuye únicamente en ONNX; no se ofrecen pesos en safetensors ni GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PBatch23888/immaculate-orientation
- Repositorio del proyecto Immaculate: https://github.com/Pbatch/Immaculate
- Backbone MobileNetV4 en `timm`: `mobilenetv4_conv_small.e2400_r224_in1k`
- Profesor ConvNeXt-Small DINOv3: `convnext_small.dinov3_lvd1689m`
- Paper de MobileNetV4 (referencia del backbone): no disponible en la informacion proporcionada
- Paper de DINOv3 (referencia del profesor): no disponible en la informacion proporcionada
