# NeuralCodecs/nemo-nano-codec-22khz-1.89kbps-21.5fps-ONNX

## Resumen

NeMo Nano Codec (22 kHz, 1,89 kbps, 21,5 fps) en formato ONNX es la conversión a ONNX Runtime del codec neural de audio desarrollado por NVIDIA dentro de su ecosistema NeMo. Se trata de un códec neuronal de muy bajo bitrate que comprime audio mono a 22.050 Hz en tokens discretos mediante cuantización vectorial y reconstruye la señal a partir de dichos tokens. El modelo resuelve el problema del almacenamiento y transmisión eficiente de audio en pipelines de modelos generativos, donde los tokens discretos son el formato de entrada natural para modelos de lenguaje aplicados a audio.

La relevancia de esta variante ONNX radica en que elimina la dependencia del framework NeMo y de PyTorch para la inferencia, permitiendo desplegar el códec en entornos ligeros, multiplataforma y sin GPU dedicada mediante ONNX Runtime. El repositorio ocupa aproximadamente 0,3 GB y se distribuye con licencia dual: los pesos originales bajo NVIDIA Open Model License y las modificaciones de conversión bajo Apache 2.0.

La arquitectura es de dos etapas (encoder y decoder) con cuantización vectorial escalar finita, según el paper asociado (arXiv:2508.05835). El modelo base es `nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps`. No se dispone de información sobre número de parámetros ni longitud de contexto en el sentido de modelos de lenguaje, ya que no es un modelo generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neural encoder-decoder con cuantización vectorial (finite scalar quantization) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa audio por frames de 1024 muestras) |
| Tipos de cuantizacion | no disponible (el modelo ya opera con tokens discretos internamente; el artefacto es ONNX en precisión original) |
| Idiomas soportados | no disponible (procesa audio independientemente del idioma) |
| Licencia | Dual: NVIDIA Open Model License (pesos originales) + Apache 2.0 (modificaciones) |
| Formato de pesos | ONNX (encoder.onnx y decoder.onnx) |

## Arquitectura y entrenamiento

El códec emplea una arquitectura de dos etapas. El encoder comprime la forma de onda de audio en tokens discretos mediante cuantización vectorial de escalar finito (finite scalar quantization, FSQ), una técnica que simplifica el espacio de código frente a la cuantización vectorial residual clásica. El decoder reconstruye la señal de audio a partir de esos tokens. Según el título del paper, el entrenamiento se apoya en técnicas basadas en modelos de lenguaje, lo que sugiere un enfoque de modelado autoregresivo o de predicción sobre la secuencia de tokens durante el entrenamiento.

El códec opera a 22.050 Hz, mono, con una tasa de bits de 1,89 kbps y una tasa de frames de 21,5 fps, lo que implica frames de 1024 muestras. El artefacto distribuido es una conversión del modelo original de NeMo a ONNX, con dos grafos separados (encoder y decoder) exportados para ONNX Runtime. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Compresión de audio a tokens discretos de muy bajo bitrate (1,89 kbps) preservando la reconstrucción a 22 kHz.
- Reconstrucción de audio a partir de tokens discretos mediante el decoder.
- Procesamiento de audio mono a 22.050 Hz con padding automático a frames de 1024 muestras.
- Inferencia sin dependencia de PyTorch ni NeMo, únicamente con ONNX Runtime.
- Ejecución potencial en CPU y en entornos con recursos limitados al no requerir framework de deep learning completo.
- Integración como tokenizador de audio en pipelines de modelos de lenguaje aplicados a audio (audio-to-audio, feature-extraction).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües en el sentido de modelos de lenguaje: es un componente de compresión de audio.

## Casos de uso

- Tokenización de audio para modelos de lenguaje de audio: el códec convierte la forma de onda en secuencias de tokens discretos que pueden alimentar directamente a un transformer generativo, gracias a su tasa de 21,5 fps y 1,89 kbps, que reduce drásticamente la longitud de secuencia frente a muestras crudas.
- Transmisión de voz en entornos de ancho de banda muy limitado: con 1,89 kbps, es adecuado para comunicaciones por satélite, redes de sensores o enlaces de radio de baja capacidad donde el audio a 22 kHz necesita comprimirse de forma agresiva.
- Almacenamiento eficiente de archivos de audio: la compresión a tokens permite archivar grandes volúmenes de audio con una huella mínima, útil en datasets de investigación y en sistemas de registro de llamadas.
- Despliegue en dispositivos edge sin GPU: al estar exportado a ONNX, puede ejecutarse con ONNX Runtime en CPU o en aceleradores ligeros, integrándose en aplicaciones móviles o embebidas sin cargar PyTorch.
- Preprocesamiento en pipelines de TTS y voice conversion: el encoder y el decoder pueden usarse como componente de tokenización y reconstrucción dentro de sistemas de síntesis de voz o conversión de voz que operen sobre tokens discretos.
- Investigación en códecs neuronales: la variante ONNX facilita la reproducibilidad y la comparación con otros códecs sin necesidad de instalar el stack NeMo, útil para benchmarks académicos de compresión de audio.
- Reducción de latencia en servicios de audio: al eliminar la sobrecarga de inicialización de NeMo y PyTorch, ONNX Runtime puede ofrecer tiempos de arranque y de inferencia más predecibles en servicios contenerizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,3 GB en disco; al ser un códec de audio pequeño, la huella en memoria es reducida, pero no se especifican cifras exactas.
- GPU recomendadas: no se especifican. Al ejecutarse sobre ONNX Runtime, puede usar GPU con el proveedor CUDA, pero también CPU.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del artefacto (0,3 GB), aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con Python mediante `pip install onnxruntime numpy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo original `nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps` es su equivalente en formato NeMo nativo; no se han encontrado en la información disponible otros códecs neuronales de bajo bitrate con los que establecer una comparación numérica fiable.

| Modelo | Formato | Bitrate | Frecuencia | Licencia |
|---|---|---|---|---|
| NeuralCodecs/nemo-nano-codec-22khz-1.89kbps-21.5fps-ONNX | ONNX | 1,89 kbps | 22 kHz | Dual (NVIDIA OML + Apache 2.0) |
| nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps | NeMo | 1,89 kbps | 22 kHz | NVIDIA Open Model License |
| Otros códecs neuronales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo procesa únicamente audio mono a 22.050 Hz; no soporta estéreo ni otras frecuencias de muestreo sin remuestreo previo.
- Requiere padding del audio a frames completos de 1024 muestras antes de la codificación, lo que introduce complejidad en la integración.
- La licencia es dual: los pesos originales están sujetos a la NVIDIA Open Model License, que impone restricciones de uso (prohibición de vigilancia ilegal, recogida ilícita de datos biométricos, acoso y engaño). El uso comercial debe verificarse contra dicha licencia, no solo contra Apache 2.0.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento, por lo que no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica) ni calidad subjetiva de reconstrucción (MOS).
- Al ser una conversión ONNX, puede haber diferencias numéricas menores respecto al modelo original en NeMo; no se documentan en la información disponible.
- No se especifican requisitos de versión de ONNX Runtime ni compatibilidad con proveedores de ejecución distintos del CPU.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralCodecs/nemo-nano-codec-22khz-1.89kbps-21.5fps-ONNX
- Modelo original: https://huggingface.co/nvidia/nemo-nano-codec-22khz-1.89kbps-21.5fps
- Paper: https://arxiv.org/abs/2508.05835v1
- Repositorio NeMo: https://github.com/NVIDIA-NeMo/NeMo
- Licencia NVIDIA Open Model: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
