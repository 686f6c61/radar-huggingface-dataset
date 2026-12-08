# yuvarajk2109/surfaceguard-models

## Resumen

SurfaceGuard models es un repositorio de pesos de segmentación de imágenes orientado a la detección de defectos en superficies industriales, publicado por el usuario yuvarajk2109 como parte de un proyecto de curso. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo, sino de un conjunto de dos modelos de visión por computador especializados en segmentación semántica de defectos superficiales: una variante de SegFormer-B3 y una U-Net con encoder EfficientNet-B0.

El repositorio incluye dos versiones: `segformer_mit_b3/v1`, un SegFormer-B3 afinado a partir del encoder MiT-B3 de NVIDIA, y `unet_efficientnet_b0/v2`, una U-Net con encoder EfficientNet-B0 preentrenado en ImageNet. Ambos se entrenaron con datos de la competición de Kaggle "Industrial Surface Defect Detection".

Es relevante para desarrolladores que necesiten un punto de partida para control de calidad visual automatizado en entornos industriales, aunque su licencia restrictiva (NVIDIA Source Code License para SegFormer, solo uso no comercial e investigación) limita su aplicación en producción. El tamaño del repositorio es de 0,2 GB y no cuenta con descargas ni métricas de uso publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B3 (transformer jerárquico con decoder MLP) y U-Net con encoder EfficientNet-B0 (CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | NVIDIA Source Code License for SegFormer (no comercial, solo investigación y evaluación); U-Net con encoder EfficientNet-B0 sujeta a la licencia del repositorio "other" |
| Formato de pesos | no disponible (repo de 0,2 GB; presumiblemente PyTorch, no confirmado) |

## Arquitectura y entrenamiento

El repositorio contiene dos arquitecturas distintas. La primera, `segformer_mit_b3/v1`, es un SegFormer-B3 construido sobre el encoder MiT-B3 de NVIDIA. SegFormer combina un encoder transformer jerárquico sin positional encodings con un decoder ligero basado en perceptrones multicapa, lo que produce segmentación densa con un coste computacional moderado. La segunda, `unet_efficientnet_b0/v2`, es una U-Net clásica con encoder EfficientNet-B0 preentrenado en ImageNet, un diseño convolutional habitual para segmentación biomédica e industrial.

Ambos modelos se entrenaron con datos de la competición de Kaggle "Industrial Surface Defect Detection". No se especifican en la model card el número de imágenes, la resolución de entrenamiento, la composición del dataset, las funciones de pérdida ni si se aplicaron técnicas de aumento de datos o ajuste fino adicional. Tampoco se documenta si hubo validación cruzada o métricas de evaluación publicadas.

## Capacidades

- Segmentación semántica de imágenes para detección de defectos superficiales industriales.
- Dos variantes de arquitectura para comparar enfoques transformer (SegFormer-B3) y convolucional (U-Net + EfficientNet-B0).
- Aprendizaje por transferencia: SegFormer parte del encoder MiT-B3 de NVIDIA y U-Net de un encoder EfficientNet-B0 preentrenado en ImageNet.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la segmentación de imágenes.

## Casos de uso

- Control de calidad en líneas de fabricación: el modelo segmenta defectos en imágenes de superficies (arañazos, manchas, grietas) para inspección automatizada, usando la variante SegFormer-B3 por su capacidad de capturar contexto global.
- Investigación académica en visión por computador: sirve como baseline reproducible para comparar SegFormer frente a U-Net en tareas de segmentación de defectos, dado que incluye ambas arquitecturas en un mismo repositorio.
- Prototipado de sistemas de inspección visual: la U-Net con EfficientNet-B0 ofrece una alternativa convolucional ligera para despliegue en entornos con recursos limitados, aunque la licencia restringe el uso comercial.
- Evaluación de técnicas de transferencia de aprendizaje: permite estudiar el impacto de partir de encoders preentrenados (MiT-B3 e ImageNet) en un dominio industrial específico.
- Docencia y proyectos de curso: el repositorio está etiquetado explícitamente como proyecto de curso, por lo que es adecuado como material didáctico para prácticas de segmentación.
- Benchmarking interno de arquitecturas de segmentación: comparar la calidad de máscaras generadas por ambas variantes sobre el mismo conjunto de imágenes industriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. SegFormer-B3 y U-Net con EfficientNet-B0 son modelos de tamaño moderado (repo de 0,2 GB), por lo que previsiblemente caben en GPUs de consumo, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible en tarjetas con 8 GB o más, pero no se documenta.
- Opciones de despliegue: no se especifican (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión; podría usarse PyTorch/TorchScript/ONNX, pero no se confirma).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard segformer_mit_b3/v1 | SegFormer-B3 | no disponible | no aplica | NVIDIA Source Code License (no comercial) | Hugging Face, 0 descargas |
| SurfaceGuard unet_efficientnet_b0/v2 | U-Net + EfficientNet-B0 | no disponible | no aplica | other (repo) | Hugging Face, 0 descargas |
| SegFormer original (NVIDIA) | SegFormer (B0-B5) | no disponible en esta ficha | no aplica | NVIDIA Source Code License | Público en NVlabs |
| U-Net original | U-Net | no disponible en esta ficha | no aplica | MIT (implementación de referencia) | Público |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la variante SegFormer está cubierta por la NVIDIA Source Code License for SegFormer, que limita el uso a investigación y evaluación no comercial. No apta para producción comercial sin licencia adicional.
- La licencia de la variante U-Net se declara como "other" sin detallar términos, lo que genera incertidumbre legal para uso comercial.
- Proyecto de curso: no hay evidencia de validación robusta, métricas publicadas ni mantenimiento; el repositorio tiene 0 descargas y 1 like.
- Sin documentación de sesgos: no se describe la distribución del dataset de entrenamiento ni posibles sesgos hacia tipos concretos de defectos o materiales.
- Riesgo de sobreajuste al dataset de la competición de Kaggle, con posible falta de generalización a otras superficies o condiciones de iluminación.
- No se especifican la resolución de entrada, el formato de pesos ni los requisitos de preprocesado, lo que dificulta la reproducibilidad.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K.
- Ausencia de información sobre alucinación no aplica; en su lugar, el riesgo es de falsos positivos/negativos en la segmentación, sin métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/yuvarajk2109/surfaceguard-models
- Licencia SegFormer (NVIDIA): https://github.com/NVlabs/SegFormer/blob/master/LICENSE
- Competición Kaggle de origen de los datos: https://www.kaggle.com/competitions/industrial-surface-defect-detection
