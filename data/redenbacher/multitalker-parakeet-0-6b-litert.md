# redenbacher/multitalker-parakeet-0.6b-litert

## Resumen

Multitalker Parakeet 0.6B LiteRT es una conversión a formato LiteRT/TFLite del modelo NVIDIA `multitalker-parakeet-streaming-0.6b-v1`, un sistema de reconocimiento automático del habla (ASR) en streaming diseñado para transcribir reuniones con múltiples hablantes. La particularidad del modelo es que transcribe a una persona cada vez, incluso cuando otros hablan por encima, utilizando las marcas de un modelo de diarización de hablantes como entrada auxiliar. El modelo tiene aproximadamente 0,6 mil millones de parámetros y procesa audio en chunks de 1,12 segundos con una ventana de lookahead de 13 frames.

El trabajo de conversión lo ha realizado el usuario `redenbacher`, que ha empaquetado los pesos originales de NVIDIA en grafos de tamaño fijo optimizados para las NPU de Qualcomm Snapdragon 8 Elite y Samsung Exynos 2500/2600, además de una variante genérica para GPU. La relevancia de esta ficha radica en que demuestra el despliegue de ASR multihablante de calidad en dispositivos móviles, con latencias de unos 50 ms por chunk en NPU, lo que habilita transcripción en tiempo real local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo RNN-T con cachés de atención (keys/values) y convolucionales; streaming con lookahead de 13 frames |
| Parametros totales | ~0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks de 1,12 s; caché de 70 slots) |
| Tipos de cuantizacion | f32 (grafos LiteRT/TFLite; no se listan cuantizaciones int8/int4) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | LiteRT / TFLite (grafos f32); `vocab.txt` con 1.024 piezas |
| Tamano del repo | 6,1 GB |
| Libreria | litert |
| Modelo base | nvidia/multitalker-parakeet-streaming-0.6b-v1 (revision 8749fc71fd6e2d88ef230159bbf2aea69b524ee1) |
| Pipeline | automatic-speech-recognition |
| Descargas | 44 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base es un sistema de ASR en streaming de NVIDIA con arquitectura encoder-decoder de tipo RNN-T (Recurrent Neural Network Transducer), con un encoder que procesa audio en chunks de 1,12 segundos y un decoder que emite tokens de forma greedy. La conversión de `redenbacher` introduce dos modificaciones técnicas destacables: el encoder almacena en caché las keys y values en lugar de las entradas de las capas, y cada LayerNorm escala su entrada por una potencia de dos (y su epsilon en consecuencia) para evitar desbordamientos en aritmética de 16 bits. El lookahead es de 13 frames. Los grafos se construyen sobre la conversión de Nemotron streaming ASR de `john-rocky/hf-to-litertlm` (Apache 2.0).

La entrada del encoder (`encode`) es un log-mel de 128 bandas de Slaney, 16 kHz, pre-énfasis 0.97, ventana Hann simétrica de 400 en FFT de 512, hop 160, centrado, potencia, con `ln(x + 2^-24)` sin normalizar. Además del mel, el encoder recibe dos señales de 14 frames: `spk` (1 donde habla la persona objetivo) y `bg` (lo mismo para el resto), que provienen de un modelo de diarización. El decoder (`decode`) consume un token (1024 = blank) y estados `h`, `c` de tamaño [2,1,640], y devuelve los logits de 14 frames. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; la model card solo indica que NVIDIA lista AMI como datos de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en streaming en inglés, con transcripción a una persona concreta cada vez.
- Transcripción robusta a solapamiento de voces (multitalker ASR): el modelo escribe lo que dice una persona aunque otros hablen por encima.
- Integración con marcas de diarización de hablantes (`spk` y `bg`) como entrada auxiliar.
- Decodificación greedy RNN-T con estado recurrente (h, c) y cachés de atención/convolución persistentes entre chunks.
- Ejecución en NPU de móviles (Qualcomm Snapdragon 8 Elite SM8750, Samsung Exynos 2500 E9955, Exynos 2600 E9965) y en GPU de otros teléfonos.
- No soporta tool calling, function calling, agentes ni capacidades multimodales (solo audio a texto).
- No hay modo thinking ni capacidades de visión o audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones en tiempo real en el dispositivo: el modelo procesa chunks de 1,12 s con ~50 ms de codificación en NPU, lo que permite transcribir reuniones multi-hablante localmente sin enviar audio a la nube, usando las marcas de un diarizador para separar a cada participante.
- Actas automáticas de reuniones (AMI meetings): con las marcas de diarización de Nemotron-3-Diarization, el modelo genera transcripciones por persona con una tasa de error de ~20,4 % en NPU, adecuada para borradores de actas que luego se revisan.
- Asistentes de voz en móvil con separación de hablantes: en un smartphone con Snapdragon 8 Elite o Exynos 2500, el modelo puede transcribir solo al usuario objetivo ignorando voces de fondo, gracias a la señal `spk`.
- Subtitulado en directo de conversaciones presenciales: el streaming por chunks y la caché de 70 slots permiten emitir texto incremental con latencia de decenas de milisegundos por chunk.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción local en el teléfono de conversaciones grupales, resaltando quién habla en cada momento.
- Pipelines de análisis de llamadas o entrevistas offline: procesar grabaciones por hablante con el grafo GPU genérico (`multitalker_parakeet_0.6b_f32.tflite`) en servidores o dispositivos sin NPU Qualcomm/Samsung.
- Prototipado de ASR multihablante en dispositivos edge: usar el grafo f32 genérico como referencia y comparar con las variantes compiladas para NPU antes de desplegar en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 10 minutos de dos reuniones AMI (IS1009a, TS3003a; un micrófono de mesa), con errores por persona incluyendo palabras asignadas al hablante equivocado, sin muletillas y con las marcas de Nemotron-3-Diarization:

| Entorno | Tasa de error (%) |
|---|---|
| PyTorch (referencia) | 20,7 |
| NPU de Galaxy Z Fold7 | 20,4 |

Latencias medidas:

| Dispositivo | Codificación por chunk | Paso de decodificación |
|---|---|---|
| Galaxy Z Fold7 (NPU) | ~50 ms | 1,2 ms |
| Galaxy Z Flip7 (NPU) | 54 ms | 5,6 ms |

Nota: NVIDIA lista AMI como dato de entrenamiento y estas dos reuniones están en la parte de test habitual, por lo que los resultados pueden no ser completamente fuera de dominio.

## Requisitos de hardware

- VRAM/RAM estimada: el repo pesa 6,1 GB en total, pero cada grafo TFLite f32 individual es de tamaño fijo; no se especifica el tamaño exacto por archivo. Al ser f32 y ~0,6B parámetros, se espera un peso en torno a 2,4 GB por grafo más cachés (k, v de [24,8,70,128] y conv de [24,1024,8]), aunque el dato exacto no está disponible.
- GPU/NPU recomendadas: NPU Qualcomm Snapdragon 8 Elite (SM8750), NPU Samsung Exynos 2500 (E9955), NPU Samsung Exynos 2600 (E9965, no probado), y GPU de otros teléfonos mediante el grafo f32 genérico.
- No cabe en GPU consumer de escritorio como objetivo principal: el despliegue está pensado para móviles con LiteRT 2.4.1; no se documenta soporte en A100, H100 ni RTX 4090.
- Opciones de despliegue: LiteRT 2.4.1 (runtime de Google), con compilación ahead-of-time para Qualcomm (QAIRT 2.52) y Samsung (Exynos AI LiteCore 1.3.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~50 ms por chunk de 1,12 s de audio en Galaxy Z Fold7 y 54 ms en Galaxy Z Flip7; paso de decodificación de 1,2 ms y 5,6 ms respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multitalker Parakeet 0.6B LiteRT (este) | ~0,6B | Streaming, chunk 1,12 s, lookahead 13 frames | ~20,4 % error en AMI (NPU) | NVIDIA Open Model License | Hugging Face (LiteRT/TFLite) |
| nvidia/multitalker-parakeet-streaming-0.6b-v1 | ~0,6B | Streaming, mismo esquema | 20,7 % error en AMI (PyTorch) | NVIDIA Open Model License | Hugging Face (pesos originales) |
| Nemotron streaming ASR (base de la conversión) | no disponible | Streaming | no disponible | Apache 2.0 (conversión hf-to-litertlm) | Repositorio john-rocky/hf-to-litertlm |

La comparativa se limita al modelo base y a la conversión de referencia, ya que no se dispone de datos de otros modelos multihablante comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- El grafo para Exynos 2600 (E9965) está marcado como no probado: el compilador de Samsung registró un aviso de discrepancia de forma en un nodo GATHER (1280 vs 640), por lo que debe compararse su salida con el grafo f32 genérico antes de usarlo.
- La tasa de error de ~20 % en AMI es alta para transcripción literal; el modelo está pensado para transcripción por hablante con marcas de diarización, no para ASR de precisión máxima.
- Los resultados de AMI pueden estar contaminados porque NVIDIA lista AMI como dato de entrenamiento y las reuniones evaluadas están en el test habitual.
- La licencia NVIDIA Open Model License impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El modelo requiere un diarizador externo que genere las señales `spk` y `bg`; sin él, no puede separar hablantes.
- Los grafos son de tamaño fijo y específicos por SoC; no hay una versión universal para cualquier NPU.
- El repo tiene 44 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente con datos en inglés (incluido AMI), puede degradarse con acentos no nativos o audio de baja calidad.

## Enlaces

- Hugging Face: https://huggingface.co/redenbacher/multitalker-parakeet-0.6b-litert
- Modelo base: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1
- Repositorio de conversión de referencia: https://github.com/john-rocky/hf-to-litertlm
- Licencia: archivo LICENSE en el repositorio de Hugging Face (NVIDIA Open Model License)
