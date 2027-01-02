# Tryll/tinyasr-tr-az-sherpa-onnx-int8

## Resumen

Tryll/tinyasr-tr-az-sherpa-onnx-int8 es una conversión a ONNX con cuantización int8 del checkpoint tr-az de TinyASR, un modelo de reconocimiento automático del habla (ASR) publicado por TelegramMessenger. La ficha corresponde a una exportación no oficial creada por Tryll, orientada específicamente al despliegue con sherpa-onnx, el runtime de inferencia en C++/ONNX de k2-fsa. El modelo cubre dos idiomas: azerbaiyano (`az`) y turco (`tr`).

El problema que resuelve es el de disponer de un ASR ligero, multilingüe para el par turco-azerbaiyano, ejecutable en CPU sin dependencias de GPU ni de frameworks pesados. Al estar cuantizado a int8 y exportado a ONNX con pesos compartidos entre grafos por idioma, el repositorio ocupa unos 0,1 GB, lo que permite integrarlo en dispositivos de borde, servidores modestos o aplicaciones de escritorio.

Su relevancia es acotada pero concreta: es una de las pocas opciones abiertas con licencia Apache-2.0 para ASR en turco y azerbaiyano con formato listo para sherpa-onnx. No se trata de un modelo nuevo entrenado por Tryll, sino de una reempaquetadura del checkpoint oficial de TinyASR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR tipo Zipformer/TinyASR (transductor encoder-decoder-joiner); formatos TZF4 y Zipformer TZF7 aceptados en la exportación |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del pipeline de sherpa-onnx) |
| Tipos de cuantización | int8 dinámico de ONNX Runtime; el decoder recurrente permanece en float32 |
| Idiomas soportados | azerbaiyano (`az`), turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`*.weights`), más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es TinyASR, un sistema de reconocimiento de voz de tipo transductor con encoder, decoder y joiner, en la línea de Zipformer. La exportación a ONNX se realizó con `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, modificado para leer el número de salidas de duración desde los pesos y para aceptar los formatos TZF4 y Zipformer TZF7. La cuantización se aplicó con cuantización dinámica int8 de ONNX Runtime, dejando el decoder recurrente en float32 para preservar estabilidad numérica.

Los pesos se almacenan una sola vez en archivos `*.weights` (datos externos de ONNX) y se comparten entre un grafo pequeño por idioma (`encoder.az.onnx`, `decoder.az.onnx`, `joiner.az.onnx` y sus equivalentes `tr`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el checkpoint de origen es el `tr-az` de TinyASR en la revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7`.

## Capacidades

- Reconocimiento automático del habla offline en azerbaiyano y turco.
- Decodificación mediante `greedy_search` en sherpa-onnx (build posterior a 2.0.4 con soporte de TinyASR).
- Ejecución en CPU sobre ONNX Runtime, sin necesidad de GPU.
- Selección de idioma por conjunto de grafos (`az` o `tr`) en tiempo de carga.
- No se documentan capacidades de puntuación, diarización, traducción, tool calling ni agentes.

## Casos de uso

- Subtitulado offline de audio en turco o azerbaiyano: el modelo procesa archivos WAV con `sherpa-onnx-offline` y genera transcripciones sin conexión, adecuado para archivos de medios en entornos sin acceso a la nube.
- Integración en aplicaciones de escritorio o móviles con sherpa-onnx: al ser ONNX int8 de unos 0,1 GB, puede embeberse en clientes nativos que ya usan sherpa-onnx para otros modelos ASR.
- Transcripción de llamadas o notas de voz en centros de atención en turco: el bajo consumo de recursos permite procesar lotes en servidores CPU sin GPU dedicada.
- Pipelines de investigación lingüística sobre azerbaiyano: permite transcribir corpus de audio para estudios comparativos entre variedades túrquicas.
- Prototipado de asistentes de voz locales: combinado con TTS de sherpa-onnx, forma una cadena completa de voz a texto y texto a voz en CPU.
- Indexación de archivos de audio archivísticos: la licencia Apache-2.0 y el tamaño reducido permiten desplegar el modelo en infraestructura propia para búsqueda por contenido en grabaciones históricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en despliegue CPU; el repositorio ocupa aproximadamente 0,1 GB en disco.
- GPU: no es necesaria; puede ejecutarse en CPU. No se documentan requisitos de GPU concretos.
- Cabe en cualquier equipo con CPU moderna; no requiere GPU de consumo.
- Opciones de despliegue: sherpa-onnx (build posterior a 2.0.4) con `sherpa-onnx-offline`, modo `greedy_search`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tryll/tinyasr-tr-az-sherpa-onnx-int8 | az, tr | ONNX int8 (sherpa-onnx) | Apache-2.0 | Hugging Face |
| TelegramMessenger/TinyASR (checkpoint tr-az original) | az, tr | safetensors float32 | Apache-2.0 | Hugging Face |
| Otros modelos ASR de sherpa-onnx (p. ej. Zipformer multilingüe) | variable | ONNX | variable | Hugging Face / k2-fsa |

No se dispone de datos comparativos de rendimiento entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial de Tryll; no está respaldada ni mantenida por el equipo de TinyASR.
- Requiere una versión de sherpa-onnx posterior a 2.0.4 con soporte explícito de TinyASR; versiones anteriores no cargarán los grafos.
- Todos los archivos (`*.onnx`, `*.weights`, `tokens.txt`) deben permanecer en la misma carpeta porque los pesos se comparten mediante datos externos de ONNX.
- Solo cubre azerbaiyano y turco; no hay soporte para otros idiomas.
- La cuantización int8 dinámica puede introducir una degradación de precisión frente al checkpoint float32 original, no cuantificada en la información disponible.
- No se han publicado métricas de error (WER/CER) ni evaluaciones de sesgo.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos; conviene revisar el archivo `LICENSE` incluido.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-tr-az-sherpa-onnx-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint tr-az de referencia: https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/tr-az/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
