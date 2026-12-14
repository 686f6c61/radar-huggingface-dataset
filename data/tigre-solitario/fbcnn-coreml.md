# tigre-solitario/FBCNN-CoreML

## Resumen

FBCNN-CoreML es la conversión al formato Core ML del modelo FBCNN (Flexible Blind JPEG Artifacts Removal), una red neuronal convolucional desarrollada originalmente por Jiaxi Jiang, Kai Zhang y Radu Timofte y presentada en el paper "Towards Flexible Blind JPEG Artifacts Removal" (ICCV 2021). El modelo resuelve un problema concreto de restauración de imagen: eliminar los artefactos de bloque y el ruido introducidos por la compresión JPEG, con la particularidad de que es "ciego" y "flexible", es decir, estima por sí mismo el nivel de compresión aplicado y permite ajustar la intensidad de limpieza mediante un parámetro de entrada.

La conversión la firma el usuario tigre-solitario y mantiene los pesos originales de `fbcnn_color.pth` (release v1.0) sin cambios más allá del formato. El paquete es un ML Program en precisión float16, pensado para ejecutarse en el Neural Engine de iPhone, iPad y Mac, con entrada en teselas de 512 × 512 píxeles. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia práctica reside en que lleva un modelo de restauración de imagen de investigación a un formato desplegable en hardware Apple de consumo, con inferencia acelerada por Neural Engine y una calidad verificada de 52 dB PSNR frente al original en PyTorch sobre una imagen de 1536 × 2048 píxeles procesada por teselas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FBCNN (red convolucional para eliminación de artefactos JPEG), convertida a Core ML ML Program |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada en teselas de 512 × 512) |
| Tipos de cuantizacion | float16 (half floats) en el ML Program |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ML Program (`FBCNN.mlpackage.zip`), empaquetado en zip |
| Entrada | `image` 1 × 3 × 512 × 512 float16 (RGB, 0…1); `qf` 1 × 1 float16 (1 − calidad JPEG / 100) |
| Salida | `clean` 1 × 3 × 512 × 512 float16 (RGB, 0…1); `qf_pred` 1 × 1 float16 |
| Tamano del repositorio | 0,1 GB |
| Libreria | coreml |

## Arquitectura y entrenamiento

El modelo subyacente es FBCNN, una red convolucional de imagen a imagen diseñada específicamente para la eliminación de artefactos JPEG. Su característica diferencial es el tratamiento "flexible y ciego" del factor de calidad: la red incorpora una rama de estimación que predice el factor de calidad JPEG (`qf_pred`) a partir del codificador, y una entrada explícita de control (`qf`) que permite modular la intensidad de la limpieza. Un valor de `qf` más alto implica una limpieza más agresiva. Esta separación entre estimación y control permite aplicar un único valor de `qf` coherente a toda la imagen, evitando discontinuidades entre teselas adyacentes.

La conversión a Core ML preserva los pesos originales de `fbcnn_color.pth` (release v1.0) sin modificación más allá del cambio de formato, en precisión float16 y con entrada fija de 512 × 512 píxeles. El proceso recomendado para imágenes completas consiste en dividir la imagen en teselas de 512 píxeles con cierto solapamiento, calcular la mediana de `qf_pred` sobre varias teselas y limpiar todas las teselas con ese mismo `qf`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni el uso de técnicas de RLHF o DPO, ya que se trata de un modelo de visión y la model card no detalla esos aspectos.

## Capacidades

- Eliminación de artefactos de compresión JPEG (bloques y ruido) en imágenes en color.
- Estimación automática del factor de calidad JPEG de la imagen de entrada mediante `qf_pred`.
- Control flexible de la intensidad de limpieza mediante el parámetro de entrada `qf` (1 − calidad JPEG / 100).
- Procesamiento por teselas de 512 × 512 píxeles con solapamiento para cubrir imágenes de cualquier resolución.
- Inferencia acelerada en el Neural Engine de dispositivos Apple (iPhone, iPad, Mac).
- Ejecución también en GPU de Apple con resultados equivalentes (52 dB PSNR verificado en ambos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo de imagen a imagen.

## Casos de uso

- Restauración de fotografías antiguas o recomprimidas: el modelo puede limpiar imágenes que han pasado por múltiples ciclos de compresión JPEG, estimando el nivel de degradación con `qf_pred` y aplicando la limpieza adecuada con el `qf` correspondiente.
- Preprocesado en aplicaciones de edición fotográfica en iOS y macOS: integración en apps nativas que necesiten mejorar la calidad de imágenes antes de tareas posteriores como upscaling o análisis, aprovechando la aceleración por Neural Engine.
- Limpieza de imágenes para visión por computador: reducir artefactos JPEG antes de alimentar modelos de detección o segmentación, mejorando la calidad de la entrada en pipelines de visión artificial.
- Procesamiento por lotes en Mac: uso del modelo en scripts o herramientas de escritorio para restaurar colecciones de imágenes comprimidas, dividiendo en teselas y aplicando un `qf` global coherente.
- Recuperación de capturas de pantalla y documentos escaneados: eliminar los artefactos de bloque visibles en imágenes con texto o gráficos comprimidos con JPEG de baja calidad.
- Demostración y experimentación con Core ML: servir como ejemplo de conversión de un modelo de restauración de imagen de PyTorch a Core ML, útil para desarrolladores que quieran replicar el flujo con otros modelos.
- Mejora de miniaturas y previsualizaciones: limpiar imágenes de baja calidad generadas por compresión agresiva antes de mostrarlas al usuario en aplicaciones móviles.

## Benchmarks y rendimiento

La model card reporta una verificación de calidad frente al original en PyTorch sobre una imagen de 1536 × 2048 píxeles procesada por teselas: 52 dB PSNR tanto en el Neural Engine como en la GPU, sin diferencias visibles. No se han publicado resultados de benchmarks estándar (como los del paper original de FBCNN en datasets de eliminación de artefactos JPEG) en la información disponible.

| Metrica | Valor |
|---|---|
| PSNR frente a PyTorch original (1536 × 2048, por teselas) | 52 dB |
| Dispositivo Neural Engine | Equivalente a GPU, sin diferencias visibles |
| Dispositivo GPU | Equivalente a Neural Engine, sin diferencias visibles |
| Benchmarks estándar (MMLU, HumanEval, etc.) | no aplica (modelo de imagen) |

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo se ejecuta en el Neural Engine o GPU de Apple, no en GPUs NVIDIA.
- GPU recomendadas: hardware Apple con Neural Engine (iPhone, iPad, Mac con chip Apple Silicon). No se especifican requisitos de GPU NVIDIA porque el formato Core ML está orientado a plataformas Apple.
- Compatibilidad con GPU de consumo: el modelo está diseñado para ejecutarse en dispositivos Apple de consumo (iPhone, iPad, Mac), no en GPUs de consumo tipo RTX.
- Opciones de despliegue: Core ML (ML Program) en apps iOS, iPadOS y macOS; no se mencionan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: no disponible en la información proporcionada; la model card solo confirma que la inferencia se ejecuta en Neural Engine y GPU con resultados equivalentes.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo original FBCNN (PyTorch) es la referencia directa, pero no se han incluido datos de rendimiento comparativo ni de otros modelos de eliminación de artefactos JPEG en la documentación disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FBCNN-CoreML | no disponible | no aplica | Apache 2.0 | Core ML | Hugging Face |
| FBCNN original (PyTorch) | no disponible | no aplica | Apache 2.0 | PyTorch | GitHub |
| Otros modelos de restauración JPEG | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en eliminación de artefactos JPEG; no realiza otras tareas de restauración como eliminación de ruido genérico, desenfoque o superresolución.
- La entrada está fija a teselas de 512 × 512 píxeles; las imágenes completas deben dividirse con solapamiento y recomponerse, lo que añade complejidad de implementación.
- El parámetro `qf` debe calcularse de forma coherente para toda la imagen (mediana de `qf_pred` sobre varias teselas) para evitar discontinuidades entre teselas adyacentes.
- No se dispone de información sobre sesgos del modelo, ya que se trata de un modelo de imagen y la model card no los documenta.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede introducir artefactos o suavizado excesivo en zonas de textura fina si el `qf` no es el adecuado.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución a los autores originales (Jiaxi Jiang, Kai Zhang y Radu Timofte) y conservar el archivo LICENSE.
- El modelo solo es desplegable en plataformas Apple compatibles con Core ML; no es portable a otros entornos sin reconversión.
- No se especifican limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/tigre-solitario/FBCNN-CoreML
- Repositorio original de FBCNN (código y pesos): https://github.com/jiaxi-jiang/FBCNN
- Paper original: "Towards Flexible Blind JPEG Artifacts Removal", ICCV 2021 (Jiaxi Jiang, Kai Zhang, Radu Timofte)
