# Phoonnx/pockettts-en-kyutai-2026_10-7m-unicode

## Resumen

pockettts-en-kyutai-2026_10-7m-unicode es un modelo de síntesis de voz (text-to-speech) de Kyutai, concretamente la variante `english_7m_2026-10` de su familia Pocket TTS, empaquetada en formato ONNX por Phoonnx para su uso con la librería de TTS homónima. El modelo resuelve la conversión de texto en inglés a audio inteligible con un coste computacional muy reducido: el bundle completo en fp32 ocupa 67,3 MB y requiere unos 295 MiB de memoria pico en CPU, lo que lo sitúa en la categoría de TTS ultraligero apto para dispositivos de borde y asistentes locales.

La relevancia de este paquete es fundamentalmente de ingeniería: no introduce una arquitectura nueva, sino que exporta a ONNX los pesos originales de Kyutai junto con el encoder Mimi del bundle VelvetVoice, y los integra en el ecosistema phoonnx (Python y OVOS). El nombre "7m" alude a los 7 millones de parámetros del modelo, y el sufijo "unicode" indica que el front-end de texto utiliza los codepoints Unicode directamente como entrada, sin fonemización lingüística.

El modelo está pensado para síntesis de frases cortas en inglés con 27 voces predefinidas, y su factor de tiempo real medido (1,423 en CPU de portátil con 4 hilos) lo hace viable para lectura de notificaciones, respuestas de asistentes y generación de audio bajo demanda sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai), exportada a ONNX |
| Parámetros totales | 7 M (según nomenclatura del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (único publicado en el bundle) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (`flow_lm_main.onnx`, `text_conditioner.onnx`, `flow_lm_flow.onnx`, `mimi_decoder.onnx`, `mimi_encoder.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, un sistema de síntesis neuronal que combina un modelo de flujo condicionado por texto (`flow_lm_main` y `flow_lm_flow`), un codificador de texto (`text_conditioner`) y un códec neuronal Mimi (`mimi_encoder` y `mimi_decoder`) para producir formas de onda. La exportación a ONNX separa estas etapas en grafos independientes, lo que permite cargar solo los componentes necesarios según el flujo (síntesis o clonación/condicionamiento de voz).

El front-end de texto no emplea fonemización: phoonnx delega en `scriptconv` con el `UnicodeCodepointPhonemizer`, que convierte directamente los codepoints Unicode del texto en la secuencia de entrada del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o ajuste fino con preferencias. La model card tampoco detalla innovaciones como decodificación especulativa o atención lineal; el interés técnico está en el reducido tamaño (7 M de parámetros) y en el pipeline ONNX listo para CPU.

## Capacidades

- Síntesis de voz en inglés a partir de texto plano, con salida en WAV.
- 27 voces predefinidas bajo el espacio de nombres `pockettts/en/7m/` (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, daan, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Entrada de texto basada en codepoints Unicode (sin fonemización dependiente del idioma).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en CPU sin GPU, con memoria pico de 295 MiB.
- No se documentan capacidades de clonación de voz zero-shot, control de emociones, multilingüismo, tool calling ni razonamiento; el modelo es exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` con la voz `pockettts/en/7m/alba` y sintetiza respuestas del asistente en CPU sin depender de servicios en la nube, gracias a su memoria pico de 295 MiB.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: con un factor de tiempo real de 1,423 en CPU de portátil, es adecuado para convertir mensajes cortos en audio bajo demanda sin bloquear la interfaz.
- Sistemas embebidos y dispositivos de borde: el bundle fp32 de 67,3 MB cabe en almacenamiento limitado y se ejecuta en CPU con 4 hilos, lo que permite integrarlo en Raspberry Pi o routers domésticos.
- Generación de audio para pruebas automatizadas: el pipeline ONNX y las 27 voces permiten producir fixtures de audio reproducibles en CI sin GPU ni servicios externos.
- Accesibilidad: lectura en voz alta de contenido en inglés en lectores de pantalla o aplicaciones de apoyo, con voces variadas para ajustar el timbre al usuario.
- Prototipado rápido de productos de voz: al instalarse con `pip install --pre phoonnx`, un equipo puede validar flujos de TTS en inglés antes de migrar a modelos mayores, usando la misma API de `TTSModelManager`.

## Benchmarks y rendimiento

La model card solo publica métricas de eficiencia y una comprobación de inteligibilidad, no benchmarks estándar de TTS (MOS, MCD, etc.):

| Métrica | Valor | Condiciones |
|---|---|---|
| Precisión | fp32 | Bundle completo |
| Tamaño en disco | 67,3 MB | 5 ficheros ONNX |
| Memoria pico | 295 MiB | Proceso nuevo, una frase sintetizada 3 veces |
| Factor de tiempo real (RTF) | 1,423 | CPU de portátil, 4 hilos, cuota de CPU; mediana de 3 ejecuciones |
| Word error rate (ASR) | 0,000 | Frase de comprobación reconocida por un reconocedor |

No se han publicado resultados de benchmarks comparativos (MOS, similitud de hablante, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU (295 MiB de memoria pico en RAM).
- GPU: no se requieren; no se documenta soporte GPU para esta exportación ONNX.
- CPU: funciona en CPU de portátil con 4 hilos; RTF de 1,423 en esas condiciones.
- Consumer GPU: irrelevante para este modelo; cualquier CPU moderna es suficiente.
- Despliegue: `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un TTS de 7 M).
- Latencia y throughput: RTF 1,423 implica que sintetizar un segundo de audio requiere aproximadamente 1,4 segundos de cómputo en la CPU de referencia; el throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pockettts-en-kyutai-2026_10-7m-unicode | 7 M | en | ONNX | cc-by-4.0 | Bundle fp32 de 67,3 MB, RTF 1,423 en CPU |
| Piper (variantes en) | ~5-20 M según voz | multi | ONNX | MIT (mayoría) | TTS ligero para CPU, ampliamente usado en asistentes locales |
| Coqui TTS (modelos pequeños) | variable | multi | PyTorch | MPL 2.0 / otras | Requiere más recursos y dependencias Python pesadas |
| Kokoro | ~82 M | en y otros | PyTorch/ONNX | Apache 2.0 | Mayor calidad declarada, más pesado que Pocket TTS |

La comparación se basa en características públicas de cada familia; no se dispone de benchmarks cruzados en la información proporcionada, por lo que no se pueden comparar métricas de calidad objetivas.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documenta multilingüismo ni detección de idioma.
- El front-end usa codepoints Unicode sin fonemización, lo que puede degradar la pronunciación de siglas, números y palabras extranjeras; la normalización depende de `scriptconv`.
- No se publican métricas de calidad perceptual (MOS) ni de similitud de hablante; la única validación es un WER de 0,000 en una frase de comprobación.
- Solo se distribuye en fp32; no hay versiones cuantizadas (int8, fp16) en el bundle, aunque el tamaño ya es reducido.
- El modelo se apoya en pesos Mimi del bundle VelvetVoice de terceros (YatharthS), lo que añade una dependencia de licencia cc-by-4.0 que debe respetarse en la atribución.
- Licencia cc-by-4.0: permite uso comercial con atribución; el código de Kyutai pocket-tts es MIT, pero los pesos y el bundle Mimi requieren citar a los autores.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan sesgos de voz, cobertura de acentos ni robustez ante texto ruidoso; conviene evaluar las 27 voces antes de desplegar en producción.
- El modelo está empaquetado para phoonnx; usarlo fuera de esa librería requiere cargar manualmente los cinco grafos ONNX y replicar el pipeline de `scriptconv`.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/pockettts-en-kyutai-2026_10-7m-unicode
- Modelo upstream: https://huggingface.co/kyutai/pocket-tts
- Colección Pocket TTS para phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
- Bundle VelvetVoice (YatharthS): https://huggingface.co/YatharthS/VelvetVoice/tree/926c179f
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Scripts de conversión a ONNX: https://github.com/TigreGotico/phoonnx/tree/dev/scripts/conversion/pockettts
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
