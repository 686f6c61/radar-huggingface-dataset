# qualcomm/Silero-VAD

## Resumen
Silero-VAD es un detector de actividad de voz (VAD) compacto y listo para producción, basado en una arquitectura LSTM. Originalmente desarrollado por Silero y reempaquetado aquí por Qualcomm como `qualcomm/Silero-VAD`, procesa fragmentos de audio de 512 muestras (32 ms a 16 kHz) y devuelve una probabilidad de habla por fragmento, permitiendo detección de segmentos de voz en streaming o sobre ficheros.

Con solo 0,24 millones de parámetros y un tamaño de 2,27 MB en precisión float, está diseñado para despliegue en el borde (edge), en particular en dispositivos Qualcomm Snapdragon mediante NPU. Qualcomm proporciona artefactos preexportados en ONNX, QNN_DLC y TFLite, además de la librería Qualcomm AI Hub Models para exportar con configuraciones personalizadas.

Su relevancia actual radica en que funciona como componente de preprocesado en pipelines de ASR, asistentes de voz y telefonía: filtrar silencio reduce coste de cómputo y latencia. Los tiempos de inferencia medidos en Snapdragon se sitúan entre 0,058 y 0,243 ms por fragmento en NPU, con consumo de memoria de hasta 40 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM (red recurrente) |
| Parametros totales | 0,24 M (0.24M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 512 muestras (32 ms a 16 kHz) |
| Tipos de cuantizacion | float; w8a16_mixed_int16 |
| Idiomas soportados | no disponible (entrenado sobre un corpus multilingüe según la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLite (además de PyTorch en la librería) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura basada en LSTM según la model card. La entrada es de 512 muestras de audio a 16 kHz, es decir, fragmentos de 32 ms, y la salida es una probabilidad de habla por fragmento. El tamaño en float es de 2,27 MB con 0,24 M de parámetros, lo que lo hace apto para ejecución en NPU de dispositivos Snapdragon y otras plataformas Qualcomm Dragonwing.

La model card indica que fue entrenado sobre un corpus multilingüe grande, pero no detalla número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Esta versión de Qualcomm es un reempaquetado de la implementación de Silero-VAD alojada en el repositorio `snakers4/silero-vad` y exportada a través de Qualcomm AI Hub Models (versión v0.70.0). No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Detección de actividad de voz en tiempo real sobre fragmentos de 32 ms a 16 kHz.
- Procesamiento de audio en streaming o sobre ficheros completos.
- Salida de probabilidad de habla por fragmento, apta para umbralización y segmentación.
- Ejecución en NPU de dispositivos Qualcomm con latencias sub-milisegundo por fragmento.
- Exportación a ONNX, QNN_DLC y TFLite desde la librería Qualcomm AI Hub Models.
- No dispone de tool calling, agentes, capacidades multimodales ni modo de razonamiento; es un clasificador de audio.

## Casos de uso
- Preprocesado de pipelines ASR: eliminar silencio antes de alimentar un modelo de reconocimiento de voz reduce el cómputo y la latencia, aprovechando la ventana de 32 ms y la latencia inferior a 1 ms por fragmento en NPU.
- Asistentes de voz en movilidad: detección de inicio y fin de habla en dispositivos Snapdragon para activar la captura de audio solo cuando hay voz, con un coste de memoria inferior a 40 MB.
- Telefonía y VoIP: segmentación de llamadas en tramos con y sin voz para compresión, transcripción o moderación, usando los formatos ONNX o QNN_DLC preexportados.
- Grabación inteligente y notas de voz: recortar automáticamente silencios en grabaciones de reuniones o dictados antes de almacenarlas o transcribirlas.
- Moderación de audio en plataformas: filtrar fragmentos sin voz antes de aplicar modelos de clasificación de contenido o reconocimiento de habla.
- Sistemas de kiosco y atención al cliente: integrar el detector en el borde para activar el micrófono cuando hay un usuario hablando y ahorrar energía.
- Integración en dispositivos IoT con Qualcomm Dragonwing: despliegue en plataformas QCS8550, QCS8450 o IQ-8275 con los artefactos TFLite u ONNX incluidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (por ejemplo, métricas de detección de voz) en la información disponible. La model card sí recoge tiempos de inferencia y memoria por dispositivo:

| Dispositivo | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,072 | 0-24 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0,071 | 0-24 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,058 | 1-1 | NPU |
| Snapdragon X Elite | ONNX | float | 0,072 | 0-0 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0,128 | 0-40 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 0,22 | 0-4 | NPU |
| Qualcomm Dragonwing QCS8550 (Proxy) | ONNX | float | 0,098 | 0-2 | NPU |
| Qualcomm QCS8450 | ONNX | float | 0,128 | 0-40 | NPU |
| Qualcomm Dragonwing IQ-9075 | ONNX | float | 0,108 | 0-4 | NPU |
| Qualcomm Dragonwing IQ-X7181 | ONNX | float | 0,072 | 0-0 | NPU |
| Qualcomm Dragonwing Q-8750 | ONNX | float | 0,071 | 0-24 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,064 | 0-25 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16_mixed_int16 | 0,069 | 0-25 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16_mixed_int16 | 0,069 | 1-1 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | w8a16_mixed_int16 | 0,097 | 0-4 | NPU |
| Qualcomm Dragonwing Q-6690 | ONNX | w8a16_mixed_int16 | 0,243 | 0-26 | NPU |
| Qualcomm Dragonwing Q-7790 | ONNX | w8a16_mixed_int16 | 0,102 | 0-25 | NPU |

## Requisitos de hardware
- VRAM estimada: no hay VRAM por ser un modelo de 2,27 MB y 0,24 M de parámetros; la memoria pico medida en los dispositivos Qualcomm oscila entre 0 y 40 MB.
- GPU recomendadas: la model card no lista GPU; está optimizado para NPU de Snapdragon y Dragonwing. Ejecución en CPU/GPU mediante ONNX Runtime u otras alternativas es posible con los artefactos ONNX universales, pero no hay datos de rendimiento publicados en esos entornos.
- Cabe en hardware de consumo y en microcontroladores/nPU por su tamaño de 2,27 MB.
- Opciones de despliegue: ONNX Runtime 1.30.0/1.28.0, QAIRT 2.51 (QNN_DLC), TFLite, y la librería Qualcomm AI Hub Models para exportación con configuraciones personalizadas.
- Latencia y throughput: 0,058 a 0,243 ms por fragmento de 32 ms en los chipsets listados en NPU, lo que equivale a más de 4.000 fragmentos por segundo (en torno a 133 s de audio por segundo a tiempo real) en los casos más rápidos.
- Formato de entrada: 512 muestras a 16 kHz (32 ms por fragmento).

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos de modelos alternativos de detección de actividad de voz (por ejemplo, otras variantes de Silero-VAD, WebRTC VAD o cualquier otro proyecto) que permitan una comparación cuantitativa. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| qualcomm/Silero-VAD | 0,24 M | 512 muestras (32 ms a 16 kHz) | MIT | Hugging Face, Qualcomm AI Hub | 0,058-0,243 ms/fragmento en NPU Qualcomm |
| Alternativas VAD | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Las métricas publicadas son de latencia y memoria; no hay datos de precisión (ROC, tasa de falsos positivos) en la información disponible.
- La model card indica entrenamiento sobre un corpus multilingüe, pero no detalla el idioma ni la composición del conjunto de evaluación; el comportamiento fuera de los idiomas cubiertos puede degradarse.
- Restricción de tiempo real a 16 kHz y fragmentos de 32 ms; entradas a otras frecuencias de muestreo, otras resoluciones o audio con graves contaminaciones no están cubiertas por la documentación.
- Es un clasificador binario de voz/no voz; no provides transcripción ni diarización.
- Licencia MIT, por lo que permite uso comercial con atribución y sin obligaciones de copyleft adicionales.
- El repositorio de Hugging Face aparece con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una comunidad reducida; conviene validar la versión y el origen frente a la implementación canónica de `snakers4/silero-vad`.
- Los artefactos preexportados están orientados a chipsets Qualcomm; el rendimiento en hardware no Qualcomm requiere exportación adicional y no está documentado.

## Enlaces
- Hugging Face: https://huggingface.co/qualcomm/Silero-VAD
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/silero_vad
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (Silero-VAD, v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/silero_vad
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Implementación original de Silero-VAD: https://github.com/snakers4/silero-vad
- Referencia arXiv: https://arxiv.org/abs/2108.10447
- Web de Qualcomm: https://www.qualcomm.com/
- Registro de cuenta Qualcomm: https://myaccount.qualcomm.com/signup
