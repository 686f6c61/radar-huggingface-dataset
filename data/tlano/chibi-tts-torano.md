# tlano/chibi-tts-torano

## Resumen

chibi-tts-torano es un modelo de síntesis de voz (text-to-speech) en japonés, de un solo hablante, derivado mediante ajuste fino de `simulacra-inc/chibi-tts`. Lo publica el usuario tlano en Hugging Face y encapsula una única voz denominada `torano`, pensada para aplicaciones de lectura en voz alta en escritorio y entornos de realidad virtual.

El modelo es extremadamente ligero: unos 4,53 millones de parámetros y un tamaño de pesos de aproximadamente 17,3 MB, con salida a 24 kHz y capacidad de inferencia en CPU. Esta combinación lo hace adecuado para aplicaciones de consumo donde no hay GPU disponible, como herramientas de lectura de chat o lectores de pantalla.

Su relevancia radica en que demuestra un flujo de trabajo de destilación de voz en un modelo de TTS muy pequeño: la voz de referencia se generó de forma sintética con Irodori-TTS v4.1-Small (MIT), sin grabaciones de personas reales, lo que simplifica las consideraciones de derechos de imagen y voz en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de TTS derivado de chibi-tts; se distribuye en formato safetensors) |
| Parametros totales | 4.532.683 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos nativos en safetensors, ~17,3 MB) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `simulacra-inc/chibi-tts`, un sistema de text-to-speech ligero, y ha sido ajustado finamente para aislar un único hablante (`torano`). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de optimización como RLHF o DPO; esa información no está disponible.

El dato técnico destacable es el origen de la voz: la referencia para el ajuste fino se generó sintéticamente a partir de descripciones de texto con Irodori-TTS v4.1-Small (licencia MIT). No se usaron grabaciones de personas reales como datos de entrenamiento. Asimismo, la salida se produce a 24 kHz y el modelo está preparado para ejecutarse en CPU. La model card menciona que las atribuciones de datos y modelos upstream están recogidas en el campo `data` de `config.json`.

## Capacidades

- Síntesis de voz en japonés a partir de texto, en modo de un solo hablante (`torano`) a 24 kHz.
- Conversión de texto a fonética de lectura mediante el lector auxiliar `chibi-yomi` (arquitectura `chibi_tts.text.reader`), necesario para la inferencia.
- Inferencia en CPU sin necesidad de GPU.
- Integración con la aplicación ToraSpeech para lectura de escritorio y pseudo-cambio de voz orientado a VRChat.
- No se documentan capacidades de clonación de voz, control de emociones, soporte multilingüe ni otras modalidades (visión, audio de entrada).
- No se documenta soporte de tool calling ni de agentes, por tratarse de un modelo de TTS.

## Casos de uso

- Lectura en voz alta de mensajes de chat en escritorio: mediante ToraSpeech o la API Python `chibi_tts.infer`, el modelo sintetiza en japonés los mensajes recibidos con una voz fija, aprovechando la inferencia en CPU para no depender de GPU.
- Aplicaciones para VRChat: ToraSpeech lo emplea como pseudo-cambio de voz para leer texto y emitir la voz `torano` en el juego, con un modelo de 17,3 MB fácil de distribuir.
- Asistentes locales sin GPU: en equipos de usuario final o portátiles, el modelo puede generar avisos, notificaciones o respuestas de un asistente en japonés por debajo de los 20 MB de huella en disco.
- Prototipado y evaluación de pipelines de TTS: el precio reducido y la licencia Apache 2.0 lo hacen útil como bloque base para experimentos de ajuste fino de hablante o integración en frameworks de TTS.
- Generación de audio para pruebas de interfaz en japonés: permite producir mensajes cortos de demostración con una voz consistente sin depender de servicios en la nube ni de derechos de voz de personas reales.
- Narración de contenido breve en japonés (notificaciones, alertas, microtutoriales) en aplicaciones web o de escritorio, donde el tamaño del modelo permite empaquetarlo junto a la aplicación.
- Integración en sistemas de accesibilidad que requieran salida de voz en japonés en hardware modesto, siempre que se precalcule la fonética con `chibi-yomi`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; los pesos ocupan aproximadamente 17,3 MB en safetensors, por lo que la huella de memoria es muy reducida y el modelo está preparado para CPU.
- GPU recomendadas: no disponibles. No se especifican requisitos de GPU; la model card indica explícitamente capacidad de inferencia en CPU.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; no se indican modelos concretos ni métricas para tarjetas como RTX 4090 o similares.
- Opciones de despliegue: librería `chibi-tts` (Python, con `chibi_tts.infer.load` y `speak`, y el lector `chibi-yomi`), y la aplicación ToraSpeech, que carga el modelo desde `models/tts/chibi-tts-torano/`. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Uso en CPU |
|---|---|---|---|---|---|
| chibi-tts-torano (este modelo) | 4,53 M | No disponible | Japones | Apache 2.0 | Sí, según model card |
| simulacra-inc/chibi-tts (base) | No disponible | No disponible | No disponible | Apache 2.0 | No especificado |
| Irodori-TTS v4.1-Small (fuente de la voz sintética) | No disponible | No disponible | No disponible | MIT | No especificado |

No se dispone de más modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés y un único hablante (`torano`); no permite cambiar de voz ni de idioma.
- La voz se entrenó a partir de audio sintético generado por Irodori-TTS v4.1-Small, por lo que sus características dependen de la calidad de ese sistema de origen.
- No hay datos públicos de benchmarks de calidad de voz (MOS, WER) ni de latencia en la información disponible.
- Riesgo de alucinación y errores de pronunciación en japonés no documentado; en TTS el equivalente son errores de lectura o entonación, pero no se proporcionan métricas.
- Para usarlo es necesario el lector `chibi-yomi` y sus recursos `words.tsv`, que no están incluidos en el paquete del modelo según la model card.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la atribución de los datos y modelos upstream recogida en `config.json` y en la documentación de `simulacra-inc/chibi-tts`.
- No se documentan mecanismos de control de prosodia, emoción o velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/tlano/chibi-tts-torano
- Repositorio de la base chibi-tts: https://github.com/simulacra-inc/chibi-tts
- Modelo base en Hugging Face: `simulacra-inc/chibi-tts`
- Modelo de origen de la voz sintética: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Aplicación ToraSpeech: https://github.com/tlano-z/ToraSpeech
