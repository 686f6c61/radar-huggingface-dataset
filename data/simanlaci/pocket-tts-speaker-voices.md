# simanlaci/pocket-tts-speaker-voices

## Resumen

Pocket TTS speaker voices es un repositorio de ficheros de voz de referencia (voice prompts) para el sistema de síntesis de voz Pocket TTS, desarrollado por Kyutai. Cada fichero `<speaker>.safetensors` contiene un único tensor `audio_prompt` de forma `[1, T, 1024]` en precisión F32, que corresponde a los latentes Mimi de una grabación corta proyectados al espacio del modelo de flujo de Pocket TTS, replicando el formato de los ficheros de prompt nativos del propio sistema.

El repositorio lo publica el usuario simanlaci bajo licencia CC0-1.0 y no contiene pesos de un modelo de lenguaje ni de un modelo generativo completo, sino material auxiliar de condicionamiento acústico. Su función es proporcionar voces de referencia listas para usar con Pocket TTS, de modo que un desarrollador pueda fijar la identidad vocal de la síntesis sin necesidad de grabar ni procesar su propio audio de referencia.

En el momento de la consulta el repositorio no registra descargas ni likes, su tamaño es de 0.0 GB y la única voz documentada en la model card es `philip.safetensors`, derivada de la grabación `voices/david_cole.flac` del proyecto Voice-Zero (una lectura de LibriVox de David Cole, del volumen *Celebration of Dialects and Accents, Vol 1*, pista 11). No se dispone de información sobre arquitectura, tamaño de parámetros ni contexto del modelo Pocket TTS subyacente en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene tensores de prompt de voz, no un modelo completo; el sistema destino es Pocket TTS de Kyutai, arquitectura no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los tensores se almacenan en F32) |
| Idiomas soportados | no disponible |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (un tensor `audio_prompt` de forma `[1, T, 1024]`, F32, por fichero) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: contiene ficheros de condicionamiento para Pocket TTS. Cada fichero `<speaker>.safetensors` almacena un tensor `audio_prompt` de forma `[1, T, 1024]` en F32. Según la model card, ese tensor son los latentes Mimi de una grabación corta proyectados al espacio del modelo de flujo de Pocket TTS, exactamente igual que los ficheros de prompt propios del sistema. La dimensión 1024 corresponde al canal de representación latente y `T` a la longitud temporal de la secuencia de latentes, que depende de la duración del audio de origen.

El único fichero documentado, `philip.safetensors`, se genera a partir de `voices/david_cole.flac` del proyecto Voice-Zero, una lectura de dominio público de LibriVox (David Cole, *Celebration of Dialects and Accents, Vol 1*, pista 11). No se especifica en la información disponible el procedimiento exacto de extracción de latentes Mimi ni la proyección al espacio del flow model, más allá de la descripción general de la model card. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO, porque no se trata de un modelo entrenado.

## Capacidades

- Proporciona voces de referencia para el sistema de síntesis de voz Pocket TTS de Kyutai.
- Permite fijar una identidad vocal concreta en la generación de audio sin grabar audio propio.
- Formato compatible con los ficheros de prompt nativos de Pocket TTS (tensor `audio_prompt` `[1, T, 1024]`, F32).
- Voz documentada: `philip`, derivada de una lectura de LibriVox en dominio público.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es material auxiliar de TTS.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio bidireccional, etc.).

## Casos de uso

- Síntesis de voz con identidad fija en aplicaciones de lectura en voz alta: cargar `philip.safetensors` como `audio_prompt` en Pocket TTS para narrar textos con una voz estable entre sesiones.
- Generación de audiolibros y contenido narrado: la voz de origen es una lectura de LibriVox en dominio público, lo que facilita su uso en proyectos de narración sin fricciones de licencia.
- Pruebas de integración de Pocket TTS: usar el fichero como prompt de referencia para validar que el pipeline de inferencia carga correctamente tensores `[1, T, 1024]` en F32.
- Prototipado de asistentes de voz: emplear la voz como condicionamiento acústico en demos de conversión texto-a-voz antes de decidir si se graba una voz propia.
- Evaluación comparativa de voces: combinar este fichero con otros prompts de voz para comparar timbres y estabilidad en el mismo sistema TTS.
- Docencia y experimentación con modelos TTS open source: servir de ejemplo mínimo de cómo se estructura un prompt de voz para Pocket TTS (tensor único, latentes Mimi proyectados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio solo contiene tensores de prompt de voz, no un modelo generativo.
- GPU recomendadas: no disponible para este repositorio; dependerán de los requisitos de Pocket TTS, que no se detallan en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el sistema destino es Pocket TTS (librería `pocket-tts`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| simanlaci/pocket-tts-speaker-voices | Prompts de voz para Pocket TTS | safetensors (`audio_prompt` `[1, T, 1024]`, F32) | CC0-1.0 | Hugging Face, 0 descargas |
| Ficheros de prompt nativos de Pocket TTS (kyutai/pocket-tts) | Prompts de voz de referencia del sistema | safetensors (mismo esquema) | no disponible en la información proporcionada | Hugging Face |
| Voice-Zero (OwenTyme) | Grabaciones de voz de origen (p. ej. `david_cole.flac`) | FLAC | no disponible en la información proporcionada | GitHub |

No se dispone de datos de rendimiento (MOS, latencia, similitud de voz) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un TTS completo: es un conjunto de tensores de condicionamiento; sin Pocket TTS no produce audio.
- Solo se documenta una voz (`philip`); el resto de posibles ficheros no aparecen descritos en la model card.
- El repositorio figura con tamaño 0.0 GB y 0 descargas, por lo que la disponibilidad efectiva del fichero no está verificada.
- La licencia CC0-1.0 afecta al repositorio; conviene comprobar por separado la licencia de Pocket TTS y de la grabación de origen (LibriVox) antes de un uso comercial.
- No se documentan idiomas soportados ni sesgos de la voz; la calidad y el acento dependen del audio de origen.
- No hay información sobre alucinaciones, restricciones de contexto ni caveats de producción del sistema TTS subyacente.
- El campo de fecha de creación (2026-12-07) es posterior a la fecha habitual de consulta; verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/simanlaci/pocket-tts-speaker-voices
- Pocket TTS (Kyutai): https://huggingface.co/kyutai/pocket-tts
- Voice-Zero (OwenTyme): https://github.com/OwenTyme/voice-zero
