# Retrieve0/Qwen3-ForcedAligner-0.6B-TensorRT-Decoder

## Resumen

Qwen3-ForcedAligner-0.6B-TensorRT-Decoder es una exportacion a ONNX del decodificador de texto del modelo Qwen3-ForcedAligner-0.6B de Qwen, preparada especificamente para su compilacion y ejecucion con TensorRT. El modelo original es un alineador forzado ("forced aligner") orientado a tareas de reconocimiento automatico del habla (ASR), que permite asignar marcas temporales precisas a palabras o tokens dentro de un audio transcrito. Esta variante ha sido publicada por el usuario Retrieve0 y no por el equipo oficial de Qwen.

La aportacion tecnica de esta exportacion es que el grafo ONNX recibe directamente los `inputs_embeds` (embeddings de audio ya fusionados) junto con las posiciones temporales `ts_positions`, de modo que el decodificador recolecta los estados ocultos en esas posiciones y aplica una cabeza de clasificacion de 5.000 filas. Todo el decodificador se ejecuta en un unico forward pass sin cache KV, lo que simplifica el despliegue y reduce la latencia en pipelines de alineacion.

El modelo base tiene 0,6B de parametros y se publica bajo licencia Apache-2.0. Es relevante ahora porque facilita integrar alineacion forzada de alta precision en produccion sobre GPU NVIDIA usando TensorRT, con exportaciones separadas en BF16 y FP16 y un perfil de ventana que admite hasta 1.024 tokens y 256 slots de timestamp (aproximadamente 36 segundos de audio y 128 palabras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de text del alineador Qwen3-ForcedAligner), exportado como grafo ONNX de un solo forward pass sin cache KV |
| Parametros totales | 0,6B (heredados del modelo base Qwen/Qwen3-ForcedAligner-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Perfil `window`: hasta 1.024 tokens y 256 slots de timestamp (aprox. 36 s de audio y 128 palabras) |
| Tipos de cuantizacion | BF16 y FP16 (exportaciones ONNX); no se documentan cuantizaciones INT8/INT4 |
| Idiomas soportados | no disponible (la model card no detalla idiomas; el modelo base es multilingue segun Qwen, pero no se especifica aqui) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`), compilable a TensorRT `.engine` localmente |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX del decodificador de texto del alineador forzado Qwen3-ForcedAligner-0.6B. El grafo recibe `inputs_embeds` (embeddings de audio ya fusionados por el encoder) y `ts_positions` (posiciones de los timestamps a predecir). Internamente recolecta los estados ocultos en esas posiciones y aplica una cabeza de clasificacion de 5.000 filas, produciendo la prediccion de alineacion en un unico forward pass sin cache KV. Esta decision de diseno elimina la necesidad de gestionar estado autoregresivo y simplifica la integracion en TensorRT.

La exportacion se ofrece en dos precisiones: BF16 (para GPU con soporte BF16) y FP16 (para GPU NVIDIA mas antiguas). El runtime nativo `qwen3-asr-native.exe --align` exige la exportacion FP16, ya que sus kernels de timestamp y su tabla de embeddings son FP16 y rechazan un decodificador BF16; el alineador en Python acepta cualquiera de las dos precisiones. No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO, ya que esta ficha describe una exportacion y no el entrenamiento del modelo base.

## Capacidades

- Alineacion forzada de texto sobre audio: asigna marcas temporales a palabras o tokens de una transcripcion dada.
- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`), en combinacion con el encoder correspondiente.
- Ejecucion en un unico forward pass sin cache KV, adecuada para inferencia de baja latencia.
- Integracion con TensorRT mediante compilacion local de engines para la GPU objetivo.
- Exportaciones en BF16 y FP16 para cubrir GPU modernas y antiguas.
- Perfil `window` con limites definidos: hasta 1.024 tokens y 256 slots de timestamp (aprox. 36 s de audio y 128 palabras).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Subtitulado y sincronizacion de transcripciones: dado un audio y su transcripcion, el alineador asigna timestamps por palabra para generar subtitulos SRT/VTT precisos; el perfil `window` cubre segmentos de hasta 36 segundos, adecuado para dividir audios largos en ventanas.
- Generacion de karaoke y resaltado de texto: al disponer de marcas temporales por palabra, se puede resaltar en tiempo real la palabra que se esta pronunciando en una interfaz de reproduccion.
- Anotacion de corpus para entrenamiento de ASR: el alineador permite etiquetar automaticamente audios con timestamps a nivel de palabra, acelerando la creacion de datasets supervisados.
- Control de calidad de transcripciones: comparar los timestamps predichos con los esperados ayuda a detectar desalineaciones, omisiones o inserciones en transcripciones producidas por otro sistema ASR.
- Busqueda y recuperacion sobre audio indexado: con timestamps por palabra se pueden construir indices que permitan saltar al instante exacto de una consulta dentro de un archivo de audio o video.
- Integracion en pipelines de produccion con TensorRT: al compilar el engine localmente para la GPU objetivo y combinarlo con el encoder exportado, se obtiene un pipeline de alineacion de baja latencia desplegable en servidores NVIDIA con CUDA 12.8 y TensorRT 11.4.0.106.
- Procesamiento por lotes en Windows: el runtime nativo `qwen3-asr-native.exe --align` (con la exportacion FP16) permite ejecutar la alineacion desde linea de comandos en entornos Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,8 GB en total, por lo que la huella en VRAM del decodificador en BF16/FP16 sera del orden de unos pocos GB incluyendo el encoder y los buffers de TensorRT, pero no se documenta una cifra concreta.
- GPU recomendadas: NVIDIA con soporte CUDA; BF16 requiere GPU con soporte BF16 (por ejemplo, arquitecturas Ampere o posteriores), FP16 para GPU NVIDIA mas antiguas.
- Cabe en consumer GPU: si, previsiblemente en GPU NVIDIA consumer con soporte CUDA y suficiente VRAM para el encoder y el engine compilado, aunque no se especifica un modelo concreto.
- Opciones de despliegue: ONNX Runtime, TensorRT (compilacion local de `.engine` con `build-engine.exe` o `qwen3-asr build-aligner --preset window`), runtime nativo `qwen3-asr-native.exe` y el repositorio Qwen3-ASR-TensorRT para la integracion encoder/decoder.
- Entorno de referencia: CUDA 12.8, TensorRT 11.4.0.106, Python 3.10-3.13; Windows probado y soportado, Linux deberia funcionar con paquetes compatibles de CUDA, TensorRT y PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Retrieve0/Qwen3-ForcedAligner-0.6B-TensorRT-Decoder | 0,6B | Hasta 1.024 tokens y 256 slots de timestamp (aprox. 36 s de audio, 128 palabras) | ONNX (BF16/FP16), compilable a TensorRT | Apache-2.0 | Exportacion del decodificador para TensorRT, sin cache KV |
| Qwen/Qwen3-ForcedAligner-0.6B | 0,6B | no disponible | no disponible | Apache-2.0 (segun el modelo base) | Modelo original del que deriva esta exportacion |
| Retrieve0/Qwen3-ForcedAligner-0.6B-TensorRT-Encoder | no disponible | no disponible | ONNX | Apache-2.0 | Exportacion complementaria del encoder para el mismo pipeline |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El perfil `window` limita la entrada a 1.024 tokens y 256 slots de timestamp (aprox. 36 s de audio y 128 palabras); audios mas largos deben dividirse en ventanas.
- El runtime nativo `qwen3-asr-native.exe --align` solo acepta la exportacion FP16; usar BF16 con el provoca rechazo.
- Los archivos `.engine` de TensorRT no se incluyen porque dependen de la arquitectura de la GPU objetivo y del entorno de compilacion; es necesario compilarlos localmente.
- Requiere GPU NVIDIA con CUDA y TensorRT; no es un modelo ejecutable en CPU ni en GPU sin soporte CUDA.
- Windows esta probado y soportado; en Linux se espera compatibilidad pero no se garantiza.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- Al ser una exportacion derivada, debe conservarse la atribucion y la licencia del modelo base Qwen/Qwen3-ForcedAligner-0.6B (Apache-2.0).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.
- No se documentan resultados de benchmarks que permitan evaluar la precision de la alineacion frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Retrieve0/Qwen3-ForcedAligner-0.6B-TensorRT-Decoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Exportacion del encoder: https://huggingface.co/Retrieve0/Qwen3-ForcedAligner-0.6B-TensorRT-Encoder
- Repositorio del runtime: https://github.com/lost0427/Qwen3-ASR-TensorRT
