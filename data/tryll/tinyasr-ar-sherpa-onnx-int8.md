# Tryll/tinyasr-ar-sherpa-onnx-int8

## Resumen

TinyASR ar for sherpa-onnx (int8) es una conversión a ONNX con cuantización int8 del checkpoint en árabe (`ar`) del modelo TinyASR de TelegramMessenger, publicada por el usuario Tryll. No se trata de una versión oficial de TinyASR, sino de una exportación orientada a despliegue en producción mediante el runtime sherpa-onnx, pensada para reconocimiento automático del habla (ASR) offline en árabe.

El objetivo de esta conversión es facilitar la integración del modelo en aplicaciones locales o embebidas: los pesos se exportan a formato ONNX con datos externos compartidos (`*.weights`) y se cuantizan dinámicamente a int8 con ONNX Runtime, reduciendo el tamaño del repositorio a aproximadamente 0,1 GB. La arquitectura subyacente corresponde al checkpoint original de TinyASR, un modelo de reconocimiento de voz de tipo encoder-decoder con joiner (esquema típico de los modelos transducer de sherpa-onnx), aunque los detalles concretos de arquitectura y número de parámetros no se especifican en la información disponible.

Su relevancia radica en que permite ejecutar ASR en árabe con un modelo compacto y un runtime ligero, sin depender de servicios en la nube, y con soporte para grafos separados por idioma que comparten los mismos pesos. La licencia Apache-2.0 facilita el uso comercial, siempre que se respeten las condiciones de la misma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo transducer encoder-decoder con joiner (formato TinyASR/sherpa-onnx); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (ONNX Runtime); el decoder recurrente permanece en float32 |
| Idiomas soportados | árabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`*.weights`), grafos separados `encoder.ar.onnx`, `decoder.ar.onnx`, `joiner.ar.onnx` y `tokens.txt` |

## Arquitectura y entrenamiento

La información disponible indica que este repositorio contiene una exportación ONNX del checkpoint `ar` de TinyASR (revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7`, SHA-256 `4efced53ab3ba3f745a074fdc67e69e4961c68cf28bf3bd194cbd443deea29c7`). La exportación se realizó con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, modificado para leer el número de salidas de duración desde los pesos y para aceptar los formatos TZF4 y Zipformer TZF7.

La cuantización se aplicó con cuantización dinámica int8 de ONNX Runtime, manteniendo el decoder recurrente en float32. Los pesos se almacenan una sola vez en archivos `*.weights` (datos externos de ONNX) y son compartidos por un grafo pequeño por idioma; es necesario mantener todos los archivos en una misma carpeta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en árabe.
- Decodificación mediante `greedy_search` en sherpa-onnx.
- Ejecución local con runtime sherpa-onnx (requiere una build con soporte de TinyASR posterior a la versión 2.0.4).
- Grafos separados por idioma que comparten los mismos pesos, lo que permite añadir otros idiomas sin duplicar el almacenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de audio en árabe en aplicaciones de escritorio o móviles: el modelo se integra mediante sherpa-onnx y procesa archivos WAV localmente sin conexión, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado offline de vídeos y grabaciones en árabe: al ejecutarse con un runtime ligero y un modelo de aproximadamente 0,1 GB, puede desplegarse en equipos sin GPU dedicada.
- Asistentes de voz embebidos en dispositivos con recursos limitados: la cuantización int8 reduce el consumo de memoria y permite ejecutar la inferencia en CPU.
- Sistemas de atención al cliente con transcripción previa: se puede usar como primer paso para convertir llamadas o mensajes de voz en árabe a texto antes de pasarlos a un modelo de lenguaje.
- Investigación y evaluación de ASR en árabe: sirve como referencia reproducible con checkpoint y hash documentados para comparar resultados con otras configuraciones de TinyASR.
- Pipelines de procesamiento por lotes en servidores: el formato ONNX y el soporte de sherpa-onnx facilitan la ejecución de transcripciones masivas mediante scripts de línea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB, por lo que el modelo es apto para ejecución en CPU y en GPUs de gama baja.
- GPU recomendadas: no se especifican; al ser un modelo compacto en ONNX int8, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna, aunque no se proporcionan datos concretos de consumo de memoria.
- Opciones de despliegue: sherpa-onnx (build posterior a 2.0.4) con `sherpa-onnx-offline` y `greedy_search`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio checkpoint original de TinyASR (`TelegramMessenger/TinyASR`) es la alternativa directa en float32, pero no se han facilitado datos comparativos de rendimiento, tamaño o licencia más allá de que este repositorio deriva de él y mantiene la licencia Apache-2.0.

## Limitaciones y advertencias

- Solo soporta árabe (`ar`); no se documentan otros idiomas en esta conversión.
- Es una conversión no oficial realizada por Tryll; no cuenta con el respaldo del equipo de TinyASR.
- La cuantización int8 dinámica puede introducir degradación en la precisión de la transcripción respecto al checkpoint original en float32; no se han publicado métricas que cuantifiquen esta diferencia.
- Requiere una build de sherpa-onnx con soporte de TinyASR posterior a la versión 2.0.4 y el uso de `greedy_search`; otras estrategias de decodificación no están documentadas.
- Todos los archivos (`encoder.ar.onnx`, `decoder.ar.onnx`, `joiner.ar.onnx`, `tokens.txt` y los `*.weights`) deben mantenerse en la misma carpeta para que los datos externos de ONNX se resuelvan correctamente.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado evaluaciones al respecto.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el archivo `LICENSE` incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-ar-sherpa-onnx-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original (revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7`): https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/ar/model.dequantized.safetensors
- Script de exportación de sherpa-onnx: `scripts/tiny_asr/export_onnx.py` (referenciado en la model card, sin URL directa proporcionada)
