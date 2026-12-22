# pythainlp/MaFaiTTS-v1

## Resumen

MaFaiTTS-v1 (มะไฟ TTS) es un modelo de síntesis de voz (text-to-speech) en tailandés e inglés desarrollado por pythainlp y publicado en Hugging Face. Está construido como un fine-tuning del modelo base openbmb/VoxCPM2 y se distribuye con la librería `voxcpm`, con pesos en formato safetensors y un total de 2.290.004.544 parámetros (aproximadamente 2,29 mil millones).

El modelo resuelve dos problemas concretos: la generación de voz en tailandés nativo con control de estilo mediante descripciones de voz en texto (voice design), y la clonación de voz zero-shot y cross-lingual a 48 kHz. Se entrenó sobre 29,91 horas de habla tailandesa grabada exclusivamente en estudio, lo que lo orienta a aplicaciones de producción donde la calidad de audio y el control fino del timbre son relevantes.

Su relevancia actual radica en que cubre una carencia habitual en los modelos TTS multilingües: el tailandés de alta calidad con control expresivo sin necesidad de traductores intermedios, y con licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para TTS (libreria voxcpm, base openbmb/VoxCPM2) |
| Parametros totales | 2.290.004.544 (aprox. 2,29 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y tailandes (clonacion cross-lingual tambien con japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 48 kHz |
| Tamano del repositorio | 5,0 GB |
| Modelo base | openbmb/VoxCPM2 |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

MaFaiTTS-v1 es un modelo de síntesis de voz basado en difusión, implementado sobre la librería `voxcpm` y derivado mediante fine-tuning de openbmb/VoxCPM2. Los metadatos del Hub indican 2.290.004.544 parámetros y pesos en safetensors, con un repositorio de 5,0 GB. La generación se controla mediante parámetros de inferencia como `cfg_value` (valor de classifier-free guidance) e `inference_timesteps` (número de pasos de difusión, con 10 pasos en los ejemplos de la model card).

El entrenamiento se realizó sobre 29,91 horas de habla tailandesa grabada únicamente en estudio. No se dispone de información sobre el número total de tokens, la composición detallada del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card destaca dos innovaciones funcionales: el voice design nativo en tailandés e inglés sin traductor intermedio (control de género, edad, tono, estilo anime, emociones como `angry`, `sad` y `happy`, estilo de presentador de noticias, documental y susurro mediante la sintaxis `(voice description)text`), y la clonación de voz zero-shot y cross-lingual a 48 kHz usando `reference_wav_path` o `prompt_wav_path` junto con `prompt_text`.

## Capacidades

- Generación de voz (text-to-speech) en tailandés e inglés a 48 kHz.
- Voice design nativo: control de género, edad, tono, estilo anime, emociones (`angry`, `sad`, `happy`), estilo de presentador de noticias, documental y susurro mediante descripciones entre paréntesis antes del texto.
- Clonación de voz zero-shot a partir de un audio de referencia (`reference_wav_path`).
- Clonación cross-lingual con audio de referencia y texto asociado (`prompt_wav_path` + `prompt_text`), con soporte mencionado para hablantes de tailandés, inglés y japonés.
- Control de la generación mediante `cfg_value` e `inference_timesteps`.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se mencionan capacidades de visión, audio de entrada distinto de la referencia de voz, ni modo de razonamiento.

## Casos de uso

- Locución de noticias y boletines en tailandés: el modelo permite generar voces con estilo de presentador de noticias mediante descripciones como `(ผู้ชายวัยกลางคน ... แบบผู้ประกาศข่าว)`, adecuado para medios que necesitan producción de audio recurrente sin locutor humano.
- Audiolibros y narración documental: el voice design con estilos de documental y control de edad y tono permite asignar voces consistentes a personajes o secciones de un libro.
- Atención al cliente en tailandés: la clonación zero-shot permite usar una voz corporativa concreta a partir de una grabación de referencia, manteniendo coherencia de marca en respuestas de voz.
- Doblaje y localización cross-lingual: la clonación cross-lingual con referencias en tailandés, inglés o japonés facilita doblar contenido manteniendo el timbre del hablante original.
- Contenido de entretenimiento y anime: el control de estilo anime y emociones (`angry`, `sad`, `happy`) sirve para producción de contenido de ficción, videojuegos o vídeos cortos.
- Asistentes de voz y accesibilidad: generación de avisos, lecturas de pantalla y mensajes de voz en tailandés con 48 kHz de calidad, útil en aplicaciones de accesibilidad y dispositivos de voz.
- Susurro y estilos expresivos para audiolibros de terror o ASMR: el estilo whisper documentado permite generar narraciones con ese registro sin grabación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2,29 mil millones de parámetros en safetensors (repositorio de 5,0 GB), una estimación orientativa en fp16 rondaría los 4,6 GB de pesos, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card muestra el uso mediante la librería `voxcpm` (`VoxCPM.from_pretrained("pythainlp/MaFaiTTS-v1", load_denoiser=False, optimize=False)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Los ejemplos usan `inference_timesteps=10` y `cfg_value=2.0`, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base openbmb/VoxCPM2 es el punto de partida del fine-tuning, pero no se han publicado métricas comparativas en la model card.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MaFaiTTS-v1 | 2.290.004.544 | No disponible | en, th | Apache-2.0 | Fine-tuning de VoxCPM2, 48 kHz, voice design y cloning |
| openbmb/VoxCPM2 | No disponible | No disponible | No disponible | No disponible | Modelo base declarado |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han identificado en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card. El entrenamiento se realizó con 29,91 horas de habla tailandesa de estudio, lo que puede limitar la diversidad de acentos, edades y registros cubiertos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis puede producir artefactos o pronunciaciones incorrectas en textos fuera del dominio de entrenamiento; no se documenta evaluación al respecto.
- Limitaciones de contexto o idioma: el modelo está orientado a tailandés e inglés; la clonación cross-lingual menciona japonés, pero no se detalla el alcance real por idioma. No se especifica longitud máxima de texto de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial. La model card recomienda realizar pruebas exhaustivas y evaluaciones de seguridad adaptadas al caso de uso antes de desplegar en producción.
- Caveats para producción: el modelo se publica con 0 descargas y 0 likes en el momento de la consulta, y la librería `voxcpm` es específica del ecosistema del modelo base. No se documentan requisitos de hardware, latencia ni métricas de calidad objetivas (MOS, WER), por lo que la evaluación previa al despliegue es imprescindible.
- Riesgo de uso indebido de la clonación de voz: la capacidad de clonación zero-shot exige controles de consentimiento y verificación de identidad en cualquier despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/pythainlp/MaFaiTTS-v1
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
