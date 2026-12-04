# sanjithrj/tiny-ear-asr

## Resumen

Tiny Ear ASR es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por el usuario sanjithrj, diseñado específicamente para inferencia en dispositivo (on-device) y en modo streaming. Con solo 19,33 millones de parámetros y un tamaño de 20 MB en cuantización INT8, el modelo apunta a escenarios donde los recursos computacionales son extremadamente limitados: wearables, teléfonos móviles, sistemas embebidos y aplicaciones de borde.

La arquitectura es un transformer con bucles (looped transformer): almacena 12 bloques pero ejecuta dos grupos de ellos dos veces con los mismos pesos, de modo que cada fragmento de audio procesa la profundidad efectiva de un modelo de 17 bloques con el coste de memoria de uno de 12. El modelo soporta decodificación CTC y TDT (Token-and-Duration Transducer), con un modo streaming de 640 ms de latencia.

Su relevancia actual radica en la combinación de un tamaño mínimo, múltiples formatos de exportación (ONNX, CoreML, ExecuTorch, TFLite, safetensors) y licencia Apache 2.0, lo que facilita su integración en pipelines de producción móvil sin dependencias de nube. El modelo está entrenado exclusivamente en inglés y declara resultados de WER en LibriSpeech en condiciones de streaming.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer (12 bloques almacenados, 2 grupos ejecutados dos veces) |
| Parámetros totales | 19,33 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de streaming de 640 ms) |
| Tipos de cuantización | INT8 (20 MB en dispositivo); pesos en safetensors, ONNX, CoreML, ExecuTorch, TFLite |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, CoreML, ExecuTorch, TFLite, PyTorch |

## Arquitectura y entrenamiento

Tiny Ear ASR emplea un transformer con bucles en el que los 12 bloques almacenados se organizan en dos grupos que se ejecutan dos veces cada uno con pesos compartidos. Este esquema de reciclaje de pesos permite obtener una profundidad efectiva de 17 bloques con el coste de almacenamiento de 12, reduciendo el número de parámetros a 19,33 M. El modelo incorpora cabeceras de decodificación CTC y TDT (Token-and-Duration Transducer), lo que lo hace adecuado tanto para transcripción offline como para streaming incremental.

Los datos de entrenamiento declarados en la model card incluyen los conjuntos espnet/yodas-granary, nvidia/Granary, ai4bharat/NPTEL y openslr/librispeech_asr. No se especifica el número total de horas de audio ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR). La model card referencia los papers arXiv 2304.06795, 2305.05084, 2005.08100, 2104.09864 y 2411.04699, que cubren arquitecturas conformer, transformer con bucles y técnicas de ASR streaming.

## Capacidades

- Reconocimiento automático del habla en inglés con decodificación CTC y TDT.
- Modo streaming con latencia de 640 ms, apto para transcripción en tiempo real.
- Inferencia en dispositivo con 20 MB en INT8, sin necesidad de GPU.
- Exportación multiplataforma: ONNX, CoreML, ExecuTorch, TFLite y safetensors.
- Integración en pipelines de PyTorch y despliegue en móviles y sistemas embebidos.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio de entrada más allá del propio reconocimiento de voz.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modo streaming de 640 ms y los 20 MB en INT8 permiten dictado y subtitulado en vivo directamente en el teléfono, sin enviar audio a la nube.
- Asistentes de voz en wearables: el tamaño reducido y los formatos CoreML y TFLite facilitan su despliegue en relojes inteligentes y auriculares con recursos limitados.
- Subtitulado automático de vídeo en el dispositivo: la decodificación CTC permite generar subtítulos en inglés para contenido grabado sin conexión.
- Sistemas de atención al cliente en kioscos: transcripción local de comandos de voz en terminales de autoservicio, preservando la privacidad del usuario al no transmitir audio.
- Domótica y control por voz embebido: integración en microcontroladores o SoCs de bajo consumo mediante ExecuTorch o TFLite para comandos de voz locales.
- Herramientas de accesibilidad: transcripción de conversaciones en aplicaciones de asistencia para personas con discapacidad auditiva, ejecutándose íntegramente en el dispositivo.
- Prototipado rápido de pipelines ASR: la disponibilidad de pesos en safetensors y ONNX permite experimentar en PyTorch y exportar a producción sin reentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| tiny-ear-asr-19m | LibriSpeech test-clean | WER (streaming, 640 ms) | 19,4 |
| tiny-ear-asr-19m | LibriSpeech test-clean | Accuracy (100 - WER) | 80,6 |
| tiny-ear-asr-19m | LibriSpeech test-other | WER (streaming, 640 ms) | 32,6 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; aproximadamente 20 MB en INT8 para despliegue en dispositivo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para entrenamiento o experimentación, cualquier GPU consumer es suficiente.
- Cabe en cualquier GPU consumer e incluso en CPU y microcontroladores con soporte para ExecuTorch o TFLite.
- Opciones de despliegue: PyTorch, ONNX Runtime, CoreML (Apple), ExecuTorch (Meta), TFLite (Google), llama.cpp no aplica (no es un modelo de lenguaje).
- Latencia y throughput estimados: latencia de streaming de 640 ms declarada por el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/streaming | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-ear-asr-19m | 19,33 M | Streaming 640 ms | 19,4 (streaming) | Apache 2.0 | Hugging Face |
| Whisper tiny | 39 M | No streaming nativo | No disponible en la información | MIT | Hugging Face |
| Wav2Vec2 base | 95 M | No streaming nativo | No disponible en la información | Apache 2.0 | Hugging Face |
| Conformer small (referencia) | Variable | Streaming según configuración | No disponible en la información | Variable | Diversos |

No se dispone de datos de benchmarks comparativos directos en la información proporcionada para los modelos alternativos; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado su rendimiento en otros idiomas.
- El WER de 19,4 en test-clean y 32,6 en test-other en modo streaming es elevado en comparación con modelos ASR más grandes; no es adecuado para transcripción de alta precisión sin post-procesado.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados en el dataset de entrenamiento o vocabulario técnico.
- No se especifica la composición exacta del dataset de entrenamiento ni el número de horas, lo que dificulta evaluar sesgos demográficos o lingüísticos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo no es un modelo de lenguaje: no soporta generación de texto libre, tool calling ni razonamiento multi-paso.
- La ventana de streaming de 640 ms limita la capacidad de aprovechar contexto acústico prolongado en comparación con modelos offline.

## Enlaces

- Hugging Face: https://huggingface.co/sanjithrj/tiny-ear-asr
- Paper sobre looped transformers: https://arxiv.org/abs/2304.06795
- Paper sobre arquitecturas ASR streaming: https://arxiv.org/abs/2305.05084
- Paper Conformer: https://arxiv.org/abs/2005.08100
- Paper sobre transformer con bucles: https://arxiv.org/abs/2104.09864
- Paper TDT: https://arxiv.org/abs/2411.04699
- Dataset espnet/yodas-granary: https://huggingface.co/datasets/espnet/yodas-granary
- Dataset nvidia/Granary: https://huggingface.co/datasets/nvidia/Granary
- Dataset ai4bharat/NPTEL: https://huggingface.co/datasets/ai4bharat/NPTEL
- Dataset openslr/librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
