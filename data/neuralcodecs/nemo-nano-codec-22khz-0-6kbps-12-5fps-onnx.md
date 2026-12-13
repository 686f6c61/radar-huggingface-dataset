# NeuralCodecs/nemo-nano-codec-22khz-0.6kbps-12.5fps-ONNX

## Resumen

NeMo Nano Codec (22 kHz, 0,6 kbps, 12,5 fps) en formato ONNX es la conversion a ONNX del codec de audio neuronal desarrollado por NVIDIA dentro de su framework NeMo. Se trata de un codificador-decodificador con cuantizacion vectorial que comprime audio a 22 kHz en tokens discretos a una tasa de bits muy baja (0,6 kbps) con una tasa de tramas de 12,5 fps, y reconstruye la senal a partir de esos tokens. El modelo resuelve el problema del almacenamiento y transmision eficiente de audio para pipelines de modelos generativos de audio, donde los tokens discretos actuan como representacion intermedia.

La relevancia de esta version ONNX radica en que elimina la dependencia del stack NeMo/PyTorch en tiempo de inferencia: basta con `onnxruntime` y NumPy para ejecutar el encoder y el decoder. Esto facilita el despliegue en entornos de produccion ligeros, servicios en contenedores y plataformas con requisitos estrictos de dependencias. El repositorio ocupa 0,3 GB y contiene los grafos ONNX del encoder y del decoder.

El modelo base es `nvidia/nemo-nano-codec-22khz-0.6kbps-12.5fps` y la conversion la firma NeuralCodecs. La arquitectura es de tipo encoder-decoder con cuantizacion escalar finita (FSQ) segun el paper asociado, y esta pensada como componente de feature extraction para sistemas de audio-to-audio. No es un modelo de lenguaje ni un generador de audio por si mismo: es la pieza de tokenizacion/reconstruccion que otros sistemas consumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec de audio neuronal encoder-decoder con cuantizacion vectorial (FSQ segun paper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa audio por tramas de 1764 muestras) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el modelo base se publica como pesos completos) |
| Idiomas soportados | no disponible (procesa senal de audio, no texto) |
| Licencia | Dual: pesos originales bajo NVIDIA Open Model License; modificaciones bajo Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx y decoder.onnx) |
| Frecuencia de muestreo | 22.050 Hz, mono |
| Tasa de bits | 0,6 kbps |
| Tasa de tramas | 12,5 fps |
| Muestras por trama | 1764 |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El codec sigue una arquitectura de dos etapas: un encoder que comprime la forma de onda de audio en tokens discretos mediante cuantizacion vectorial (el paper describe cuantizacion escalar finita, FSQ) y un decoder que reconstruye la senal a partir de esos tokens. El modelo opera a 22 kHz en mono y produce una representacion a 0,6 kbps con 12,5 tramas por segundo, lo que implica 1764 muestras de audio por trama. Esta tasa de bits extremadamente baja lo situa en la categoria de codecs de muy baja tasa, orientados a representaciones compactas para modelos generativos.

Segun el titulo del paper (arXiv:2508.05835), el entrenamiento combina FSQ con un esquema de entrenamiento basado en modelos de lenguaje. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La innovacion principal es la combinacion de una tasa de bits muy reducida con una reconstruccion de audio de calidad utilizable, lo que permite tokenizar audio para su uso en pipelines de generacion.

La version ONNX conserva la arquitectura del modelo original y exporta los grafos del encoder y del decoder como sesiones independientes de ONNX Runtime. El encoder requiere que la entrada se rellene (padding) hasta multiplos de 1764 muestras antes de la inferencia.

## Capacidades

- Tokenizacion de audio: convierte formas de onda de 22 kHz mono en secuencias de tokens discretos mediante el encoder.
- Reconstruccion de audio: el decoder regenera la senal a partir de los tokens, permitiendo round-trip audio-tokens-audio.
- Compresion de muy baja tasa: 0,6 kbps, adecuada para almacenamiento y transmision eficiente.
- Procesamiento por tramas: trabaja con tramas de 1764 muestras a 12,5 fps, lo que permite procesamiento por bloques.
- Integracion ligera: ejecutable solo con `onnxruntime` y NumPy, sin dependencia de PyTorch ni NeMo.
- Uso como feature extraction: la pipeline declarada es `feature-extraction`, pensada como componente de sistemas mayores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- No tiene capacidades multilingues ni de vision: opera exclusivamente sobre senal de audio.
- No dispone de modo thinking ni capacidades de audio-a-texto.

## Casos de uso

- Tokenizacion para modelos generativos de audio: el encoder convierte audio real en tokens discretos que alimentan modelos de lenguaje de audio o sistemas de generacion condicionada, gracias a su representacion compacta a 0,6 kbps.
- Almacenamiento eficiente de audio: convertir grabaciones a tokens para reducir el espacio de almacenamiento en archivos o bases de datos, con reconstruccion posterior mediante el decoder.
- Transmision de audio en entornos de ancho de banda limitado: la tasa de 0,6 kbps permite enviar audio comprimido en canales muy restringidos y reconstruirlo en el receptor.
- Preprocesamiento en pipelines de speech-to-speech: usar el codec como capa de representacion intermedia entre un sistema de reconocimiento y uno de sintesis, estandarizando la representacion de audio.
- Despliegue en servicios ligeros: al requerir solo ONNX Runtime, el codec puede integrarse en contenedores minimos, funciones serverless o dispositivos con dependencias restringidas.
- Prototipado de codecs y experimentacion: servir como baseline reproducible para comparar tasas de bits, calidad de reconstruccion y latencia en investigacion de codecs neuronales.
- Anonimizacion o transformacion de audio: al pasar por el cuello de botella de tokens discretos, la senal se reconstruye con perdida, lo que puede usarse en escenarios donde se busca una representacion no fiel del original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 0,3 GB y el modelo es un codec de audio de tamano reducido, por lo que la huella de memoria es baja, pero no se proporcionan cifras exactas.
- GPU recomendadas: no disponible. Al ser un modelo pequeno, cabe esperar ejecucion en CPU y en GPUs de consumo, pero no se confirma en la informacion.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repo (0,3 GB), aunque no se confirma explicitamente.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo base sin conversion ONNX es `nvidia/nemo-nano-codec-22khz-0.6kbps-12.5fps`, del que esta version es una exportacion. No se aportan comparaciones con otros codecs neuronales (por ejemplo, EnCodec o DAC) en la informacion disponible.

| Modelo | Formato | Tasa de bits | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeuralCodecs/nemo-nano-codec-22khz-0.6kbps-12.5fps-ONNX | ONNX | 0,6 kbps | Dual (NVIDIA Open Model + Apache 2.0) | Hugging Face |
| nvidia/nemo-nano-codec-22khz-0.6kbps-12.5fps | NeMo/PyTorch | 0,6 kbps | NVIDIA Open Model License | Hugging Face |
| Otros codecs neuronales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No dispone de capacidades multilingues, de vision ni de audio-a-texto.
- La reconstruccion es con perdida: la compresion a 0,6 kbps implica una fidelidad limitada de la senal reconstruida.
- Requiere entrada de audio a 22.050 Hz en mono y con padding a multiplos de 1764 muestras; un preprocesado incorrecto produce errores o artefactos.
- Licencia dual: los pesos originales estan sujetos a la NVIDIA Open Model License, con restricciones de uso (vigilancia ilegal, recogida de datos biometricos sin consentimiento, acoso o enganno). Las modificaciones de la conversion estan bajo Apache 2.0, pero el uso de los pesos sigue las condiciones de NVIDIA.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el decoder puede introducir artefactos o reconstruir contenido distinto del original en pasajes complejos.
- No se han publicado benchmarks en la informacion disponible, por lo que la calidad objetiva de reconstruccion no puede verificarse con datos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documentan sesgos especificos; al operar sobre audio, podria reflejar sesgos del dataset de entrenamiento en la calidad de reconstruccion segun el tipo de voz o sonido.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralCodecs/nemo-nano-codec-22khz-0.6kbps-12.5fps-ONNX
- Modelo base: https://huggingface.co/nvidia/nemo-nano-codec-22khz-0.6kbps-12.5fps
- Paper: https://arxiv.org/abs/2508.05835v1
- Repositorio NeMo: https://github.com/NVIDIA-NeMo/NeMo
- Licencia NVIDIA Open Model: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
