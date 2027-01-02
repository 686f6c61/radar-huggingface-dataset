# Tryll/tinyasr-ko-sherpa-onnx-int8

## Resumen

TinyASR-ko-sherpa-onnx-int8 es una conversión a ONNX con cuantización dinámica int8 del checkpoint en coreano de TinyASR, un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Telegram Messenger. La publicación corre a cargo de Tryll y no constituye una versión oficial de TinyASR. El objetivo del modelo es ofrecer inferencia ASR en coreano dentro del ecosistema sherpa-onnx, con un grafo ligero por idioma y pesos compartidos almacenados como datos externos de ONNX.

El modelo deriva de la revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7` del repositorio base. Se exportó con una versión modificada de `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, adaptada para leer el número de salidas de duración desde los pesos y aceptar los formatos TZF4 y Zipformer TZF7. La cuantización se realizó mediante cuantización dinámica int8 de ONNX Runtime, manteniendo el decodificador recurrente en float32.

Es relevante para desarrolladores que necesitan un modelo ASR coreano desplegable en entornos con recursos limitados usando sherpa-onnx, con licencia Apache-2.0 y un tamaño de repositorio de aproximadamente 0,1 GB. Requiere una compilación de sherpa-onnx con soporte para TinyASR posterior a la versión 2.0.4 y decodificación `greedy_search`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR de TinyASR; la model card menciona formatos TZF4 y Zipformer TZF7 y un decodificador recurrente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinámica (ONNX Runtime); decodificador recurrente en float32 |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`*.weights`), grafos separados por idioma (`encoder.ko.onnx`, `decoder.ko.onnx`, `joiner.ko.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la información disponible. La model card indica que se trata de una conversión ONNX int8 del checkpoint coreano de TinyASR, exportada con un script de sherpa-onnx modificado para leer el número de salidas de duración desde los pesos y admitir los formatos TZF4 y Zipformer TZF7. El decodificador es recurrente y se mantiene en float32 durante la cuantización.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá de la exportación y cuantización mencionadas. El checkpoint de origen tiene SHA-256 `a1f5fc11fbc3a370d5abb2e7c1e827d029091cd56b7a11e9b00385eea2cf8eb4`.

## Capacidades

- Reconocimiento automático del habla en coreano (pipeline `automatic-speech-recognition`).
- Inferencia offline mediante sherpa-onnx con decodificación `greedy_search`.
- Ejecución con pesos compartidos entre grafos mediante datos externos de ONNX, manteniendo todos los archivos en una misma carpeta.
- Cuantización int8 para reducir el tamaño y los requisitos de cómputo respecto al checkpoint en float32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- No se documenta soporte multilingüe más allá del coreano.

## Casos de uso

- Transcripción offline en coreano en dispositivos con recursos limitados: el modelo en int8 y formato ONNX puede ejecutarse mediante sherpa-onnx sin necesidad de GPU, lo que resulta adecuado para aplicaciones de escritorio o embebidas.
- Integración en pipelines de subtitulado: se puede invocar `sherpa-onnx-offline` con los archivos `encoder.ko.onnx`, `decoder.ko.onnx`, `joiner.ko.onnx` y `tokens.txt` para generar transcripciones de audio coreano.
- Procesamiento por lotes de grabaciones en servidores sin acelerador: la cuantización int8 reduce el consumo de memoria y permite procesar archivos de audio en CPU.
- Aplicaciones de dictado por voz en coreano: el tamaño reducido del repositorio (aproximadamente 0,1 GB) facilita su distribución junto con la aplicación.
- Búsqueda y indexación de contenido en audio coreano: la transcripción previa permite indexar grabaciones para búsqueda textual posterior.
- Prototipado de asistentes de voz en coreano: sirve como componente ASR en una arquitectura mayor de reconocimiento y respuesta, siempre que se añadan los módulos de comprensión y síntesis.
- Evaluación comparativa de conversiones ONNX int8: útil para medir la degradación de precisión frente al checkpoint float32 de TinyASR en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella en memoria es reducida y compatible con ejecución en CPU.
- GPU recomendadas: no se especifican; el despliegue documentado es offline con sherpa-onnx y decodificación `greedy_search`, orientado a CPU.
- Compatibilidad con GPU de consumo: no se documenta, aunque el tamaño reducido sugiere que cabría en cualquier GPU de consumo; no hay confirmación en la información proporcionada.
- Opciones de despliegue: sherpa-onnx (compilación posterior a 2.0.4 con soporte TinyASR) mediante `sherpa-onnx-offline`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-ko-sherpa-onnx-int8 | No disponible | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (Tryll) |
| TinyASR (checkpoint ko float32) | No disponible | No disponible | Sin benchmarks publicados en la información disponible | Apache-2.0 | Hugging Face (TelegramMessenger/TinyASR) |
| Otros modelos ASR en coreano | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el checkpoint original de TinyASR en float32, del que este modelo es una conversión ONNX int8. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano; no se documenta ningún otro idioma.
- Es una conversión no oficial realizada por Tryll; no cuenta con el respaldo de Telegram Messenger.
- Requiere una compilación de sherpa-onnx con soporte para TinyASR posterior a la versión 2.0.4 y el modo de decodificación `greedy_search`.
- Los pesos se almacenan como datos externos de ONNX (`*.weights`) y deben mantenerse junto a los grafos en una misma carpeta; mover archivos de forma individual rompe la carga.
- La cuantización int8 puede degradar la precisión respecto al checkpoint float32; no se publican métricas que cuantifiquen esa pérdida.
- No se dispone de información sobre sesgos, tasas de alucinación ni limitaciones de duración de audio.
- La licencia Apache-2.0 permite uso comercial, pero debe cumplirse con los términos de la licencia del repositorio TinyASR en la revisión indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tryll/tinyasr-ko-sherpa-onnx-int8
- Repositorio base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint coreano float32: https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/ko/model.safetensors
- Licencia: https://huggingface.co/Tryll/tinyasr-ko-sherpa-onnx-int8/blob/main/LICENSE
