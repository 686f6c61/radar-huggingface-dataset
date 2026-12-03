# NoxNotreve/whisper-tiny

## Resumen

Whisper-tiny para LiteRT-LM es una versión empaquetada y cuantizada del modelo de reconocimiento automático de voz `openai/whisper-tiny` de OpenAI, publicada por el usuario NoxNotreve. El modelo original, presentado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022), es un transformer encoder-decoder de aproximadamente 39 millones de parámetros entrenado para transcripción de audio multilingüe. Esta variante concreta lo reempaqueta como un bundle autocontenido de 41,8 MB en formato `.litertlm` para el runtime LiteRT-LM Omni de Google, orientado a inferencia en dispositivo (Android, iOS, macOS, Linux y C++).

El problema que resuelve es la transcripción de voz a texto sin dependencia de red ni de Python, con todo lo necesario (pesos INT8, tokenizador BPE multilingüe de 51.865 tokens y metadatos de preprocesado log-mel) dentro de un único fichero. Frente al checkpoint FP32 de 151 MB, la cuantización dinámica INT8 reduce el peso 3,6 veces y acelera la inferencia en CPU ARM64 móvil.

Es relevante para desarrolladores que necesitan ASR local, de baja latencia y con huella mínima, en aplicaciones móviles o embebidas. El modelo procesa ventanas de audio de 30 segundos (3.000 tramas mel a 10 ms de salto) con solapamiento configurable para grabaciones más largas, y soporta 99 idiomas en su vocabulario, aunque por defecto transcribe en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | ~39 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (3.000 tramas mel, salto de 10 ms) |
| Tipos de cuantización | INT8 dinámica (41,8 MB); FP32 de referencia (151 MB) |
| Idiomas soportados | 99 idiomas en el vocabulario; por defecto inglés (`<|en|>`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle), `.tflite` (INT8 y FP32), `.tflite` AOT para NPU por SoC |

## Arquitectura y entrenamiento

El modelo subyacente es el Whisper Tiny original de OpenAI: un transformer encoder-decoder con atención estándar que consume representaciones log-mel de 80 bins (ventana Slaney, 16 kHz, 30 s) y genera tokens BPE. El entrenamiento original se realizó con supervisión débil a gran escala sobre cientos de miles de horas de audio con transcripciones ruidosas, lo que le confiere robustez ante acentos, ruido de fondo y dominio variable. No se dispone en la información proporcionada de detalles sobre el proceso de cuantización más allá de que es cuantización dinámica INT8.

La innovación de este empaquetado es de ingeniería de despliegue: el fichero `.litertlm` integra el grafo `.tflite`, el `tokenizer.json` comprimido y el protobuf `Speech2TextMetadata` (resampler a 16 kHz y configuración del front-end log-mel), de modo que el host no necesita implementar preprocesado ni detokenización. Además se ofrecen variantes `.tflite` compiladas AOT para aceleradores NPU de Qualcomm Snapdragon (SM8450 a SM8850, SA8255, SA8295) y MediaTek Dimensity (MT6877 a MT6993, MT8171, MT8188, MT8189) mediante los compiladores NeuroPilot y QNN de LiteRT.

## Capacidades

- Transcripción de voz a texto con puntuación y capitalización automáticas.
- Procesamiento de audio de longitud arbitraria mediante ventanas de 30 s con solapamiento configurable y alineación de costuras.
- Soporte multilingüe: 99 idiomas en el vocabulario, seleccionables mediante `decode_start_token_ids`; por defecto inglés.
- Acepta WAV mono o multicanal a cualquier frecuencia de muestreo (remuestreo automático a 16 kHz mono).
- Streaming de segmentos confirmados y no confirmados a stdout o fichero.
- Ejecución totalmente en dispositivo, sin Python ni red.
- No dispone de tool calling, capacidades de agente, visión ni audio de salida: es exclusivamente ASR.

## Casos de uso

- Subtitulado en tiempo real en apps móviles: el modelo procesa ventanas de 30 s con streaming de segmentos, adecuado para generar subtítulos con latencia baja en Android o iOS sin enviar audio a la nube.
- Dictado por voz offline: integración en aplicaciones de notas o mensajería que requieren privacidad total, ya que el bundle de 41,8 MB se ejecuta localmente sin conexión.
- Transcripción de reuniones en dispositivos de recursos limitados: el solapamiento configurable y la alineación de costuras permiten transcribir grabaciones de más de 30 s de forma coherente.
- Asistentes de voz embebidos: con inferencia en CPU ARM64 o NPU Snapdragon/Dimensity, encaja en dispositivos de gama media con presupuesto de memoria reducido.
- Indexación y búsqueda de audio en el borde: transcripción local de archivos de audio para alimentar índices de búsqueda sin coste de API ni transferencia de datos.
- Aplicaciones de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en tiempo real, con despliegue multiplataforma (Android, iOS, macOS, Linux, C++).
- Prototipado rápido de pipelines ASR: la variante FP32 `.tflite` sirve de baseline de referencia y las variantes NPU permiten comparar latencia por SoC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el bundle INT8 ocupa 41,8 MB en disco; la variante FP32 de referencia, 151 MB. El consumo en memoria en ejecución no se detalla en la información disponible.
- GPU recomendadas: no se especifican; el backend recomendado es CPU (`--backend=cpu`), con soporte de GPU en las variantes `.tflite`.
- Cabe en cualquier GPU de consumo y en dispositivos móviles; no requiere GPU dedicada.
- Aceleración NPU: variantes AOT para Qualcomm Snapdragon (SM8450, SM8550, SM8650, SM8750, SM8850, SA8255, SA8295) y MediaTek Dimensity (MT6877, MT6878, MT6879, MT6897, MT6983, MT6985, MT6989, MT6991, MT6993, MT8171, MT8188, MT8189).
- Despliegue: LiteRT-LM Omni (`OmniEngine` / `omni_runner`) para `.litertlm`; LiteRT SDK para `.tflite`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (audio) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-tiny LiteRT-LM (esta ficha) | ~39 M | 30 s por ventana | `.litertlm`, `.tflite` INT8/FP32, NPU | Apache 2.0 | Hugging Face |
| openai/whisper-tiny (original) | ~39 M | 30 s por ventana | PyTorch (safetensors/bin) | Apache 2.0 | Hugging Face |
| openai/whisper-base | ~74 M | 30 s por ventana | PyTorch | Apache 2.0 | Hugging Face |
| openai/whisper-small | ~244 M | 30 s por ventana | PyTorch | Apache 2.0 | Hugging Face |

La ventaja diferencial de esta variante frente al checkpoint original es el empaquetado autocontenido y la cuantización INT8 para despliegue móvil; en precisión de transcripción se espera un comportamiento cercano al Whisper Tiny original, aunque no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Precisión limitada por el tamaño: al ser la variante Tiny, la tasa de error es mayor que en modelos Base, Small o Medium, especialmente con acentos marcados, ruido o vocabulario técnico.
- Idioma por defecto inglés: sin especificar `decode_start_token_ids`, transcribe en inglés; el multilingüismo requiere configuración explícita.
- Riesgo de alucinación: como todo modelo ASR generativo, puede producir texto plausible no presente en el audio, sobre todo en silencios o segmentos ruidosos.
- Ventana fija de 30 s: audios más largos dependen del solapamiento y la alineación de costuras, con posible pérdida o duplicación en las uniones.
- Sesgos: heredados del entrenamiento original de Whisper con supervisión débil; no se documentan análisis de sesgo específicos en esta variante.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los runtimes LiteRT/LiteRT-LM.
- Dependencia del ecosistema LiteRT: el formato `.litertlm` y las variantes NPU requieren el runtime de Google y compilación AOT por SoC; no es portable a otros motores de inferencia sin conversión.
- Repositorio con muy poca tracción (128 descargas, 0 likes) y sin documentación de validación propia: tratar como empaquetado de conveniencia, no como modelo auditado.

## Enlaces

- Hugging Face: https://huggingface.co/NoxNotreve/whisper-tiny
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper: https://arxiv.org/abs/2212.04356
- LiteRT-LM Omni: https://github.com/google-ai-edge/LiteRT-LM/tree/main/omni
- LiteRT: https://github.com/google-ai-edge/LiteRT
- Ejemplo ASR con LiteRT SDK: https://github.com/google-ai-edge/LiteRT/tree/main/litert/samples/asr
- App de ejemplo speech_recognition: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/speech_recognition
- Guía de compilación LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/getting-started/build-and-run.md
