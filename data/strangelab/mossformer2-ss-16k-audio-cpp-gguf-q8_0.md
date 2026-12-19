# strangelab/MossFormer2-SS-16K-audio.cpp-GGUF-Q8_0

## Resumen

MossFormer2-SS-16K-audio.cpp-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) del modelo de separación de fuentes de audio MossFormer2_SS_16K, originalmente publicado por alibabasglab y adaptado para la librería audio.cpp por el usuario strangelab. Su función es separar dos voces solapadas en una grabación mono de 16 kHz y devolver dos pistas WAV independientes, una por hablante. El modelo cuenta con 55.736.034 parámetros y un repositorio de 0,1 GB (el archivo Q8 ocupa 69 MB).

La relevancia de esta versión radica en que reduce un 38,15 % el tamaño de descarga frente al archivo F16 oficial (112 MB) manteniendo una calidad de separación prácticamente idéntica: la mejora media de SI-SDR sobre la mezcla mono es de 5,63 dB en Q8 frente a 5,62 dB en F16 y 5,60 dB en F32. Está pensada para su uso en pipelines de audio locales, con especial atención a Apple Silicon mediante Metal, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossFormer2 (modelo de separación de hablantes, audio-to-audio) |
| Parametros totales | 55.736.034 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de audio; los tests usan clips de 8 segundos) |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base admite F16 y F32 |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

El modelo base es MossFormer2_SS_16K, un sistema de separación de hablantes de la familia MossFormer2 desarrollado por el grupo de Alibaba (alibabasglab). La arquitectura MossFormer2 emplea mecanismos de atención con estado recurrente (recurrent attention) para modelar dependencias de largo alcance en audio, lo que permite separar voces solapadas en grabaciones de 16 kHz. Esta versión concreta es una cuantización Q8_0 generada para la librería audio.cpp, que permite ejecutar inferencia local en CPU y GPU (incluido Metal en Apple Silicon).

No se dispone de información detallada sobre el conjunto de datos de entrenamiento, el número de tokens o muestras, ni sobre el uso de técnicas de refinamiento (RLHF/DPO) en la información proporcionada. La model card únicamente documenta la evaluación realizada sobre el corpus HCRC Map Task (cinco conversaciones reservadas y diez mezclas construidas con el mismo material) y el proceso de cuantización a Q8.

## Capacidades

- Separación de dos hablantes en grabaciones mono de 16 kHz con voces solapadas.
- Generación de dos pistas WAV independientes (una por hablante) a partir de una mezcla.
- Procesamiento de clips cortos (los tests usan extractos de 8 segundos) y de archivos completos.
- Evaluación de calidad mediante SI-SDR (mejora media de 5,63 dB en Q8 con procesamiento de clip completo).
- Compatibilidad con la librería audio.cpp y ejecución en Apple Silicon con Metal.
- No dispone de soporte de tool calling, agentes, visión, razonamiento textual ni capacidades multilingües, al tratarse de un modelo exclusivamente de audio.

## Casos de uso

- Doblaje y postproducción de audio: separar las voces de dos hablantes solapados en una grabación para editar cada línea por separado, importando ambos WAV en el mismo instante de inicio.
- Limpieza de entrevistas y podcasts: aislar dos interlocutores que hablan a la vez para facilitar la transcripción posterior o la edición independiente de cada pista.
- Preprocesado para sistemas de reconocimiento de hablante: obtener pistas limpias por hablante antes de alimentar un modelo de diarización o verificación.
- Procesamiento local en Apple Silicon: ejecutar la separación en un Mac con Metal sin depender de servicios en la nube, gracias al tamaño reducido del archivo Q8 (69 MB).
- Pipelines de audio en producción con requisitos de tamaño: integrar el modelo en flujos donde el ancho de banda de descarga o el almacenamiento son limitados, aprovechando la reducción del 38 % frente a F16.
- Evaluación comparativa de modelos de separación: usar el archivo Q8 como referencia ligera para comparar frente a alternativas como TF-GridNet en tareas de separación a 8 kHz u 16 kHz.
- Prototipado de aplicaciones de accesibilidad: separar voces en grabaciones de reuniones para generar subtítulos o resúmenes por hablante.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index declarado por el autor (no verificados). La evaluación se realizó sobre HCRC Map Task: cinco conversaciones reservadas y diez mezclas construidas, con clips de 8 segundos, ejecutando audio.cpp en M4 Metal.

| Configuracion | Descarga | Ganancia media (dB) | Mejora sobre mezcla | Posibles intercambios de pista |
|---|---:|---:|---:|---:|
| Q8 mixed, clip completo | 69 MB | 5,63 | 14/20 | 5/20 |
| F16, clip completo | 112 MB | 5,62 | 14/20 | 5/20 |
| F32, clip completo | 223 MB | 5,60 | 14/20 | 5/20 |
| F32, ventanas por defecto | 223 MB | 0,68 | 10/20 | 13/20 |

Otros datos declarados:

| Metrica | Valor |
|---|---:|
| Reduccion de descarga Q8 frente a F16 | 38,15 % |
| Mejora media Q8 en 10 mezclas construidas (dB) | 10,01 |
| Mejora media F16 en 10 mezclas construidas (dB) | 10,03 |
| Mejora media F32 en 10 mezclas construidas (dB) | 10,03 |
| Mejora TF-GridNet a 8 kHz (dB) | 8,43 |
| Mejora Q8 a 8 kHz (dB) | 5,70 |
| TF-GridNet con entrada 16 kHz y salida 8 kHz restaurada (dB) | 6,02 |
| Clips con puntuacion Q8 superior en entradas originales de 16 kHz | 13/20 |

El autor indica que seis de los 20 clips obtuvieron una puntuacion peor que la entrada con Q8, que no se probó la velocidad ni grabaciones largas, y que el procesamiento de archivos completos puede requerir más memoria.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo Q8 ocupa 69 MB, por lo que el modelo es muy ligero y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; la evaluación se realizó en Apple Silicon M4 con Metal.
- Cabe en GPU consumer: sí, dado su tamaño reducido (69 MB en Q8).
- Opciones de despliegue: audio.cpp (librería principal), con build para macOS ARM64 con Metal (audio-v0.9.8-mr3-acemusic-bin-macos-arm64-metal.tar.gz, unos 46 MB adicionales). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que no probó la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (SI-SDR, dB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MossFormer2-SS-16K Q8 (este) | 55,7 M | clips de 8 s en tests | 5,63 (16 kHz, clip completo) | Apache 2.0 | GGUF en Hugging Face |
| MossFormer2-SS-16K F16 | 55,7 M | clips de 8 s en tests | 5,62 (16 kHz, clip completo) | Apache 2.0 | Hugging Face |
| TF-GridNet (audio.cpp) | no disponible | clips de 8 s en tests | 6,02 (16 kHz entrada, 8 kHz salida); 8,43 a 8 kHz | no disponible | Repositorio audio.cpp |

El autor señala que TF-GridNet (33 MB) obtuvo mayor ganancia media a 8 kHz, aunque Q8 puntuó mejor en 13 de 20 clips con entradas de 16 kHz; las pérdidas mayores en los otros siete clips situaron la media de Q8 por debajo de TF-GridNet.

## Limitaciones y advertencias

- Seis de los 20 clips evaluados obtuvieron una puntuacion peor que la mezcla de entrada con Q8.
- Posibles intercambios de pista en 5 de 20 clips; los números de hablante pueden cambiar durante una grabación.
- El procesamiento de archivos completos puede requerir más memoria; no se probaron grabaciones largas ni la velocidad de inferencia.
- El modelo está orientado a clips cortos (los tests usan extractos de 8 segundos) y a audio de 16 kHz.
- No se ha documentado el comportamiento con más de dos hablantes ni con ruido de fondo; el autor recomienda voice-isolator para eliminar ruido manteniendo ambas voces juntas.
- Los resultados de benchmarks están marcados como no verificados (verified: false) en el model-index.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Al ser un modelo de audio, no ofrece capacidades de texto, razonamiento ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/MossFormer2-SS-16K-audio.cpp-GGUF-Q8_0
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SS_16K
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Documentación de TF-GridNet en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/d6b1e19fcf02f825031b11e610f482010e424bb9/docs/models/tf_gridnet.md
- Ejemplo de audio de ClearerVoice-Studio: https://github.com/modelscope/ClearerVoice-Studio/tree/6b3774dc79c46ae8bed2a4fa5f706f0ac8c75c61/clearvoice/samples/path_to_input_wavs_ss
- Voice isolator (alternativa para eliminar ruido): https://huggingface.co/inworld/voice-isolator
