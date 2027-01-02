# Saystroke/moonshine-streaming-tiny-gguf

## Resumen

Moonshine Streaming Tiny es un modelo de reconocimiento automático del habla (ASR) orientado a transcripción en streaming, es decir, capaz de emitir texto parcial mientras el usuario sigue hablando. Este repositorio concreto es una conversión a GGUF Q8_0 del modelo original `UsefulSensors/moonshine-streaming-tiny`, redistribuida por Saystroke para su uso con el runtime `transcribe.cpp` integrándolo en la aplicación de dictado local Saystroke.

El modelo tiene 44 millones de parámetros y ocupa 50,5 MB en disco en cuantización Q8_0, lo que lo hace apto para transcripción en tiempo real en hardware muy modesto, incluidos equipos de sobremesa sin GPU dedicada. Su relevancia radica en que cubre el caso de uso de dictado y subtitulado continuo en local, con salida incremental, sin depender de APIs en la nube y con una huella de memoria mínima.

La conversión mantiene las puntuaciones de calidad del cuantizado precedente de Handy, con un 4,52 % de tasa de error de palabra (WER) en LibriSpeech test-clean. El modelo solo soporta inglés y su licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de speech-to-text del linaje Moonshine; el repositorio es una conversión GGUF) |
| Parámetros totales | 44M (44.054.721 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; no se expone ventana en tokens) |
| Tipos de cuantización | Q8_0 (único archivo publicado en este repositorio) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `moonshine-streaming-tiny-Q8_0.gguf`, SHA-256 `930e4622ad3a24158b91406c30c977fa6a26b34cb32d6ac3e57cfb23383a869e`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo original: se indica únicamente que pertenece al linaje Moonshine de UsefulSensors, está etiquetado como `speech-to-text` y `streaming`, y que el pipeline es `automatic-speech-recognition`. No se especifican número de capas, tipo de encoder/decoder, ni si emplea atención lineal u otras optimizaciones propias de modelos de audio en streaming.

Tampoco se documentan en esta ficha los datos de entrenamiento (tokens, composición del corpus, técnicas de alineación o ajuste). El repositorio de Saystroke es una redistribución sin cambios del cuantizado GGUF de Handy, por lo que las decisiones de entrenamiento y cuantización provienen del modelo ascendente `UsefulSensors/moonshine-streaming-tiny` y de la conversión intermedia de Handy.

## Capacidades

- Reconocimiento automático del habla en inglés con salida en tiempo real (texto parcial durante el dictado).
- Transcripción en streaming: emite resultados incrementales mientras se recibe el audio, apto para subtitulado y dictado continuo.
- Ejecución local sin conexión, con inferencia en el propio equipo del usuario (la aplicación Saystroke indica que la inferencia local se ejecuta en el ordenador).
- Integración con el runtime `transcribe.cpp` a través del formato GGUF.
- Soporte limitado al inglés (`en`); no consta multilingüismo.
- No consta soporte de tool calling, agentes, visión ni otras modalidades distintas del audio a texto.

## Casos de uso

- Dictado de texto en el escritorio: integrado en aplicaciones como Saystroke, el modelo convierte voz en texto en tiempo real con 50,5 MB de peso en disco, ideal para equipos sin GPU.
- Subtitulado en directo de reuniones o grabaciones: la naturaleza de streaming permite mostrar texto parcial a medida que avanza el audio, reduciendo la latencia percibida en comparación con un modelo de transcripción por lotes.
- Transcripción de notas de voz y grabaciones cortas: con 44M de parámetros y un WER de 4,52 % en LibriSpeech test-clean, es adecuado para audio limpio de inglés de un solo hablante.
- Asistentes de voz locales y privados: al ejecutarse en local con `transcribe.cpp`, evita enviar audio a servicios externos, útil en contextos con requisitos de privacidad.
- Accesibilidad y control por voz: entrada de comandos por voz en aplicaciones de escritorio donde se requiere baja huella de memoria y respuesta inmediata.
- Pipelines de transcripción embebidos en herramientas de línea de comandos: el formato GGUF y el runtime `transcribe.cpp` permiten integrar el modelo en utilidades de procesamiento de audio ligeras.
- Prototipado de aplicaciones ASR: por su tamaño reducido, sirve como baseline para evaluar latencia y calidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Evaluación | Word error rate |
|---|---:|
| LibriSpeech test-clean | 4,52 % |

Las puntuaciones provienen de las mediciones ascendentes citadas por el autor del cuantizado (Handy) para esta misma cuantización; Saystroke indica explícitamente que no ha reproducido de forma independiente estos resultados. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/ RAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 50,5 MB; el autor indica que debe reservarse memoria adicional para el motor (`transcribe.cpp`) y los búferes de audio.
- Cabe en cualquier GPU de consumo e incluso en CPU: con 44M de parámetros y cuantización Q8_0, no requiere GPU dedicada.
- GPU recomendadas: no aplica de forma específica; cualquier GPU moderna es suficiente, y el caso de uso principal es la inferencia en CPU.
- Opciones de despliegue: runtime `transcribe.cpp` (indicado por el autor) y la aplicación Saystroke; no se documentan otras opciones como vLLM, llama.cpp u Ollama en esta ficha.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el diseño de streaming implica emisión de texto parcial, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-streaming-tiny-gguf (este) | 44M | no disponible | WER 4,52 % en LibriSpeech test-clean (Q8_0) | MIT | GGUF para `transcribe.cpp` |
| UsefulSensors/moonshine-streaming-tiny (original) | 44M | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| handy-computer/moonshine-streaming-tiny-gguf | 44M | no disponible | WER 4,52 % en LibriSpeech test-clean (fuente de las mediciones) | no disponible en esta ficha | GGUF |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otra familia (por ejemplo, Whisper u otros modelos ASR); no disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para transcripción en castellano u otros idiomas.
- El WER de 4,52 % corresponde a LibriSpeech test-clean (audio limpio de un solo hablante); el rendimiento en audio con ruido, acentos marcados, varios hablantes o micrófonos de baja calidad no está documentado y previsiblemente será peor.
- Riesgo de errores de transcripción y alucinación en segmentos de silencio o audio ambiguo, habitual en modelos ASR pequeños.
- Los resultados de calidad no han sido reproducidos de forma independiente por Saystroke; se basan en mediciones ascendentes.
- El modelo tiene su propia licencia, separada de la licencia MIT de la aplicación Saystroke; el repositorio indica licencia MIT, pero conviene verificar los términos del modelo original `UsefulSensors/moonshine-streaming-tiny`.
- La conversión GGUF está pensada para `transcribe.cpp`; la compatibilidad con otros runtimes GGUF (llama.cpp u otros) no está garantizada ni documentada.
- Al ser una cuantización Q8_0, puede existir una pequeña pérdida de precisión frente a los pesos originales en precisión completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/moonshine-streaming-tiny-gguf
- Archivo GGUF: https://huggingface.co/Saystroke/moonshine-streaming-tiny-gguf/resolve/main/moonshine-streaming-tiny-Q8_0.gguf
- Licencia en el repositorio: https://huggingface.co/Saystroke/moonshine-streaming-tiny-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/moonshine-streaming-tiny-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/UsefulSensors/moonshine-streaming-tiny
- Conversión GGUF de Handy (fuente de las mediciones): https://huggingface.co/handy-computer/moonshine-streaming-tiny-gguf
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
