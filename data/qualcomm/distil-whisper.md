# qualcomm/Distil-Whisper

## Resumen

Distil-Whisper es una versión destilada de Whisper Small, un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por OpenAI y destilado por el equipo de Hugging Face. Esta ficha concreta corresponde a la variante publicada por Qualcomm en su Hugging Face, que no es un modelo nuevo entrenado desde cero, sino un paquete de artefactos pre-exportados y optimizados para ejecutarse sobre la NPU de dispositivos con chipset Qualcomm Snapdragon y Dragonwing. El checkpoint base es `distil-whisper/distil-small.en`, es decir, la variante en inglés de 166M parámetros en el encoder y 211M en el decoder (377M en total).

El modelo resuelve el problema de la transcripción de voz en tiempo real en el borde (edge), donde no hay GPU dedicada ni conectividad garantizada. Frente a Whisper Small completo, la destilación reduce el número de capas del decoder y mantiene una calidad de transcripción cercana, lo que permite inferencias de decodificación en el rango de 5 a 14 ms por paso según el chipset. Qualcomm distribuye los pesos en formatos ONNX, QNN_DLC y TFLITE, todos en precisión float, listos para desplegar con QAIRT 2.51.

La relevancia de esta publicación es práctica: es un ejemplo de cómo un modelo de ASR open source (licencia MIT) se empaqueta para aceleración por hardware específico, con métricas de latencia y memoria medidas por dispositivo. Es útil para desarrolladores que quieran integrar ASR local en aplicaciones Android, sistemas de automoción o dispositivos IoT con Snapdragon, sin tener que realizar el proceso de exportación y compilación por su cuenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado) |
| Parámetros totales | 377M (166M encoder + 211M decoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de audio de 30 s (80x3000); secuencia de decodificación máxima de 200 tokens |
| Tipos de cuantización | Float (los artefactos publicados son float; no se listan variantes cuantizadas) |
| Idiomas soportados | Inglés (checkpoint `distil-small.en`) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (pre-exportados); checkpoint base PyTorch |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un encoder que procesa espectrogramas log-Mel de 80 canales y 3000 frames (30 segundos de audio), y un decoder autorregresivo que genera tokens de transcripción hasta un máximo de 200. La variante destilada reduce el número de capas del decoder respecto a Whisper Small, lo que disminuye el coste computacional manteniendo el encoder intacto. La destilación se realizó sobre el modelo original de Whisper Small, siguiendo la implementación del repositorio `huggingface/distil-whisper`.

Qualcomm no detalla en esta model card el volumen de datos de entrenamiento ni la composición del dataset de destilación; esa información pertenece al modelo base publicado por Hugging Face. Tampoco se documenta el uso de RLHF o DPO, algo esperable en un modelo de ASR. La innovación destacable de esta publicación no está en el entrenamiento, sino en el pipeline de exportación: los pesos se compilan a formatos que ejecutan la inferencia íntegramente en la NPU del chipset, con el decoder como unidad medida en la tabla de rendimiento.

## Capacidades

- Transcripción de voz a texto en inglés a partir de audio de hasta 30 segundos por ventana.
- Reconocimiento automático del habla con salida de tokens de texto (pipeline `automatic-speech-recognition`).
- Ejecución en NPU de dispositivos Qualcomm con latencias de decodificación de milisegundos de un solo dígito en los chipsets más recientes.
- Exportación personalizable: la librería Qualcomm AI Hub Models permite recompilar con pesos ajustados, formas de entrada propias y configuraciones de dispositivo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta visión, audio de entrada más allá de la transcripción ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés en este checkpoint.

## Casos de uso

- Subtitulado en tiempo real en aplicaciones Android: el modelo se integra en el pipeline de captura de audio y genera transcripciones con latencia de decodificación inferior a 15 ms en Snapdragon 8 Gen 1 y por debajo de 6 ms en Snapdragon 8 Elite Gen 5, suficiente para subtítulos sincronizados.
- Asistentes de voz sin conexión: al ejecutarse en la NPU del dispositivo, permite dictado y comandos de voz en inglés sin enviar audio a la nube, lo que reduce costes y mejora la privacidad.
- Transcripción de reuniones en portátiles con Snapdragon X Elite: con 11,4 ms por paso de decodificación y un consumo de memoria de hasta 180 MB, es viable procesar audio en segundo plano sin penalizar la batería.
- Sistemas de automoción: el chipset SA8295P aparece en la tabla de rendimiento con 13,7 ms de decodificación, lo que habilita comandos de voz y transcripción de notas en el vehículo.
- Dispositivos IoT y wearables con Dragonwing: los chipsets IQ-8275, IQ-9075 e IQ-X7181 muestran latencias de 11 a 12,5 ms con huellas de memoria de 10 a 54 MB, adecuadas para hardware con recursos muy limitados.
- Procesamiento por lotes en el borde para actas y notas de voz: el modelo puede transcribir grabaciones de hasta 30 segundos por fragmento y encadenarse para audio más largo, todo localmente.
- Evaluación y prototipado de ASR en hardware Qualcomm: el paquete pre-exportado permite medir latencia y memoria reales antes de comprometerse con una integración en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible. La model card sí incluye métricas de inferencia por dispositivo, de las que se recoge una selección:

| Chipset | Runtime | Tiempo de inferencia (decoder) | Memoria pico |
|---|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy | ONNX | 5,534 ms | 16-361 MB |
| Snapdragon 8 Elite Gen 6 | ONNX | 6,591 ms | 48-382 MB |
| Snapdragon X2 Elite | ONNX | 4,996 ms | 39 MB |
| Snapdragon X Elite | ONNX | 11,388 ms | 180 MB |
| Snapdragon 8 Gen 3 | ONNX | 8,847 ms | 23-497 MB |
| Snapdragon 8 Gen 1 | ONNX | 13,789 ms | 50-391 MB |
| Dragonwing IQ-8275 | ONNX | 12,572 ms | 10-54 MB |
| Dragonwing IQ-X7181 | ONNX | 11,388 ms | 180 MB |
| SA8295P | QNN_DLC | 13,696 ms | 0-196 MB |

Todas las mediciones corresponden a precisión float y ejecución en NPU. No se aportan cifras de throughput agregado ni de calidad de transcripción.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU; el modelo está pensado para NPU. En float, el decoder ocupa 450 MB y el encoder 332 MB, unos 782 MB en total de pesos.
- GPU recomendadas: no se documentan requisitos de GPU; el despliegue objetivo es la NPU de Qualcomm.
- ¿Cabe en GPU de consumo? Los 782 MB de pesos permiten ejecución en cualquier GPU consumer, pero esta publicación no incluye artefactos para CUDA.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC con QAIRT 2.51 y TFLITE. La librería Qualcomm AI Hub Models permite recompilar para otros dispositivos.
- Latencia y throughput: decodificación de 5 a 14 ms por paso según chipset; memoria pico entre 0 y 497 MB según configuración y runtime. No se publica throughput de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Distil-Whisper (Qualcomm) | 377M | 30 s | Inglés | MIT | ONNX, QNN_DLC, TFLITE |
| Whisper Small | 244M | 30 s | Multilingüe | MIT | PyTorch, GGUF, ONNX |
| Distil-Whisper Small (Hugging Face) | 377M | 30 s | Inglés | MIT | PyTorch, safetensors |

La comparativa de calidad (WER) entre estas variantes no está disponible en la información proporcionada. La diferencia principal de la versión de Qualcomm es el empaquetado para NPU y las métricas por chipset, no el modelo en sí.

## Limitaciones y advertencias

- Solo inglés: el checkpoint `distil-small.en` no transcribe otros idiomas.
- Ventana de audio limitada a 30 segundos por inferencia y 200 tokens de decodificación; audio más largo requiere segmentación y concatenación.
- No se han publicado métricas de calidad (WER) en esta model card, por lo que el rendimiento de transcripción debe validarse con datos propios.
- Riesgo de alucinación inherente a los modelos Whisper: en segmentos con ruido o silencio puede generar texto plausible no presente en el audio.
- Sesgos de Whisper Small heredados del dataset de entrenamiento original (dominio de acentos y variedades del inglés presentes en los datos).
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones de los artefactos precompilados y del SDK de Qualcomm (QAIRT) para producción.
- Dependencia de hardware Qualcomm para las rutas optimizadas; en otras plataformas habría que usar el modelo base de Hugging Face.
- La model card no documenta el proceso de destilación ni los datos empleados; la trazabilidad completa remite al modelo base.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/qualcomm/Distil-Whisper)
- [Distil-Whisper en Qualcomm AI Hub](https://aihub.qualcomm.com/models/distil_whisper)
- [Repositorio Qualcomm AI Hub Models](https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/distil_whisper)
- [Implementación de Distil-Whisper en Hugging Face](https://github.com/huggingface/distil-whisper)
- [Qualcomm AI Hub Workbench](https://workbench.aihub.qualcomm.com)
- [Paper de referencia (arXiv:2311.00430)](https://arxiv.org/abs/2311.00430)
- [Sitio corporativo de Qualcomm](https://www.qualcomm.com/)
