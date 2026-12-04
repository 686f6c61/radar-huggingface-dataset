# SpeechAntiSpoofingBenchmarks/CLAD

## Resumen

CLAD (Contrastive Learning-based Audio Deepfake detector) es un contramedida de anti-spoofing de audio diseñada para detectar voces sintéticas y deepfakes de audio. Lo desarrollan Haolin Wu, Jing Chen, Ruiying Du y colaboradores, y se publicó en el artículo "CLAD: Robust Audio Deepfake Detection Against Manipulation Attacks with Contrastive Learning" (arXiv:2404.15854, 2024). El repositorio de Hugging Face lo empaqueta el proyecto SpeechAntiSpoofingBenchmarks para su uso en la Speech Anti-Spoofing Arena.

El modelo aborda un problema concreto: los detectores de deepfakes de audio suelen degradarse cuando el atacante aplica manipulaciones sobre la señal (cambios de volumen, fading, inyección de ruido). CLAD entrena el codificador con aprendizaje contrastivo para que el embedding de 160 dimensiones sea robusto frente a esas transformaciones, y añade una capa lineal que produce un logit de dos clases (bonafide / spoof).

Técnicamente es un modelo muy pequeño (298.210 parámetros, 0,298 M) que opera directamente sobre la forma de onda cruda a 16 kHz, con una ventana determinista de 64.600 muestras (aproximadamente 4 segundos). Se distribuye en formato ONNX y con soporte para TensorRT, lo que facilita su integración en pipelines de verificación de locutor y sistemas anti-fraude en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | AASIST (sinc-convolution + RawNet2-style residual encoder + graph-attention heterogénea) con cabecera lineal |
| Parámetros totales | 298.210 (0,298 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 64.600 muestras (~4 s a 16 kHz); no aplica contexto de texto |
| Tipos de cuantización | FP32; export ONNX (opset 17, batch dinámico); TensorRT FP32 (FP16 no recomendado) |
| Idiomas soportados | no disponible (el modelo opera sobre señal acústica, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | `.pth.tar` (PyTorch), `.onnx`, motor TensorRT generado localmente |

## Arquitectura y entrenamiento

CLAD trabaja directamente sobre la forma de onda de audio en float32, mono, 16 kHz. La cadena es: un front-end de convolución sinc, un codificador residual estilo RawNet2 que genera un mapa de características espectro-temporales, y capas de graph-attention con apilamiento heterogéneo (el codificador AASIST, procedente de la implementación de clovaai/aasist). El aprendizaje contrastivo moldea el embedding de 160 dimensiones para que sea robusto frente a ataques de manipulación de audio (cambios de volumen, fading, inyección de ruido), y una única capa lineal lo proyecta a un logit de dos clases. La puntuación de la Arena es el logit de la clase bonafide (`out[:, 1]`).

El checkpoint publicado es `CLAD_150_10_2310.pth.tar`. No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset de entrenamiento ni si se emplearon etapas de RLHF o DPO (no aplican a un detector acústico de este tipo). La innovación destacable es precisamente el uso de aprendizaje contrastivo para robustecer el embedding frente a manipulaciones, junto con la exportación a ONNX y TensorRT con paridad verificada (Spearman 0,9996 frente a PyTorch y EER idéntico).

## Capacidades

- Detección de audio deepfake y voz sintética: devuelve una puntuación donde un valor mayor indica mayor probabilidad de ser audio genuino (bonafide).
- Robustez frente a ataques de manipulación: cambios de volumen, fading e inyección de ruido.
- Procesamiento de forma de onda cruda a 16 kHz sin extracción manual de características.
- Ventana determinista de 64.600 muestras (repetición por tiling si la señal es más corta, sin recorte aleatorio).
- Exportación ONNX (opset 17, batch dinámico) y TensorRT con clase de inferencia lista para usar (`CLADTRT`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador binario de audio.
- No tiene capacidades multilingües ni de texto; su dominio es exclusivamente acústico.

## Casos de uso

- Verificación anti-fraude en banca y telecomunicaciones: integrado como filtro previo a la autenticación por voz, detecta si la grabación enviada por el cliente es sintética antes de validar la identidad.
- Moderación de contenido en plataformas de audio: análisis por lotes de clips subidos por usuarios para marcar posibles voces generadas por IA antes de su publicación.
- Protección de sistemas de verificación de locutor (ASV): CLAD actúa como contramedida de anti-spoofing en la cadena de autenticación biométrica, descartando muestras manipuladas.
- Monitorización de llamadas en centros de atención: procesamiento en tiempo casi real de segmentos de 4 segundos para alertar de intentos de suplantación con voz clonada.
- Evaluación de robustez de otros modelos: uso como detector de referencia en bancos de pruebas de deepfakes de audio, aprovechando su sensibilidad a manipulaciones de volumen y ruido.
- Despliegue en entornos con recursos limitados: con solo 0,298 M de parámetros y export ONNX, cabe en CPU y GPU de gama baja para filtrado masivo de archivos de audio.
- Investigación en forense de audio: análisis de evidencias sonoras para determinar si un fragmento ha sido generado o manipulado sintéticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la paridad entre TensorRT y PyTorch (Spearman 0,9996 y EER idéntico), sin cifras absolutas de EER, t-DCF ni comparaciones numéricas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima (inferior a 1 GB en FP32), dado el tamaño de 0,298 M de parámetros.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para la ruta TensorRT; para PyTorch, GPU de gama baja o incluso CPU es suficiente.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (modelo `clad.onnx`), TensorRT (clase `CLADTRT`, motor FP32 generado localmente y específico por arquitectura de GPU).
- Latencia y throughput: no disponibles en la información proporcionada. El motor TensorRT debe reconstruirse con `CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=<n> python trt_clad.py export`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CLAD | 0,298 M | ventana fija ~4 s a 16 kHz | MIT | Hugging Face, ONNX, TensorRT |
| AASIST (clovaai) | no disponible | forma de onda cruda | no disponible | GitHub |
| RawNet2 | no disponible | forma de onda cruda | no disponible | repositorios académicos |

No se dispone de datos de rendimiento comparativos entre estos sistemas en la información proporcionada, por lo que la comparación se limita a parámetros, formato de entrada y licencia.

## Limitaciones y advertencias

- Ventana fija de aproximadamente 4 segundos: señales más largas deben segmentarse y agregarse; señales más cortas se repiten por tiling, lo que puede alterar la distribución acústica.
- Sensible a la calidad de la señal: aunque se entrena para resistir manipulaciones, grabaciones con ruido extremo o códecs agresivos pueden degradar la detección.
- Riesgo de falsos positivos y falsos negativos: como todo detector binario, puede clasificar erróneamente voces genuinas con procesamiento intenso o deepfakes de alta calidad.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta herramientas ni agentes.
- Licencia MIT, lo que permite uso comercial, pero se recomienda revisar las condiciones del repositorio original (CLAD23/CLAD) y del codificador AASIST (clovaai/aasist).
- El motor TensorRT es específico de la arquitectura de GPU y debe reconstruirse en cada entorno; FP16 no es recomendable según la model card.
- No se documentan sesgos demográficos ni cobertura lingüística; el rendimiento puede variar según acento, idioma y características del locutor.
- El repositorio tiene muy poca tracción (32 descargas, 0 likes) y no se han publicado métricas absolutas de EER en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/CLAD
- Paper: https://arxiv.org/abs/2404.15854
- Código original: https://github.com/CLAD23/CLAD
- Implementación AASIST: https://github.com/clovaai/aasist
