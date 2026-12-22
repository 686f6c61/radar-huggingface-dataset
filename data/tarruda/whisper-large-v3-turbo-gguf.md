# tarruda/whisper-large-v3-turbo-gguf

## Resumen

`tarruda/whisper-large-v3-turbo-gguf` es una conversion a formato GGUF del modelo OpenAI Whisper large-v3-turbo, empaquetada para su uso con el runtime llamp.cpp (perfil de reconocimiento de voz). El autor, tarruda, distribuye en un unico archivo el encoder, el decoder, el tokenizer y los filtros mel, con una seleccion de tensores cuantizados a Q8_0. El modelo base es `openai/whisper-large-v3-turbo`, con 808.904.208 parametros segun los metadatos del Hub.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR multilingue de Whisper en entornos ligeros mediante GGUF, sin depender del stack original de PyTorch. El paquete esta orientado exclusivamente a la tarea de transcripcion (automatic-speech-recognition), segun indica la model card. La licencia declarada es MIT, heredada del modelo base de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR), segun el modelo base |
| Parametros totales | 808.904.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (tensores seleccionados) |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0.9 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper large-v3-turbo de OpenAI: un modelo de reconocimiento automatico del habla con encoder y decoder transformer, entrenado para transcripcion multilingue. Esta version GGUF no modifica la arquitectura, sino que empaqueta encoder, decoder, tokenizer y filtros mel en un unico archivo y cuantiza tensores seleccionados a Q8_0 para reducir el peso del repositorio a 0,9 GB.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales en esta conversion mas alla de la cuantizacion Q8_0 y el empaquetado para llamp.cpp.

## Capacidades

- Transcripcion de audio multilingue (tarea automatic-speech-recognition).
- Empaquetado completo en un unico GGUF: encoder, decoder, tokenizer y filtros mel.
- Compatible con el perfil de reconocimiento de voz de llamp.cpp.
- Cuantizacion Q8_0 en tensores seleccionados para reducir el tamano.
- No incluye otras tareas de Whisper (traduccion, deteccion de idioma o timestamps) segun la model card, que indica que el paquete habilita solo la tarea de transcripcion.
- No se documenta soporte de tool calling, agentes, vision ni audio adicional.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede convertir audio en texto en varios idiomas usando el perfil ASR de llamp.cpp, con un unico archivo GGUF de 0,9 GB facil de desplegar.
- Subtitulado de contenido audiovisual: se puede integrar en un pipeline de procesado de video para generar transcripciones en local sin depender de APIs externas.
- Procesado de audio en dispositivos con recursos limitados: la cuantizacion Q8_0 y el formato GGUF permiten ejecutar la inferencia en entornos donde no es viable cargar el modelo original en precision completa.
- Sistemas de accesibilidad: transcripcion en tiempo casi real de conversaciones para generar texto en pantalla, aprovechando el soporte multilingue de Whisper.
- Archivado y busqueda de audio: transcripcion masiva de grabaciones para indexar contenido y habilitar busqueda por texto.
- Integracion en aplicaciones de escritorio o CLI: al estar empaquetado para llamp.cpp, se puede embarcar en herramientas locales sin el stack de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,9 GB en disco; con cuantizacion Q8_0 la inferencia deberia caber en GPUs consumer de 4-8 GB de VRAM, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano del archivo, pero sin datos confirmados.
- Opciones de despliegue: llamp.cpp (perfil de reconocimiento de voz), segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tarruda/whisper-large-v3-turbo-gguf | 808.904.208 | no disponible | GGUF (Q8_0) | MIT | Conversion para llamp.cpp, solo transcripcion |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | safetensors (modelo base) | MIT | Modelo original de OpenAI, todas las tareas de Whisper |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | safetensors | MIT | Version no turbo, mas pesada |

## Limitaciones y advertencias

- El paquete habilita unicamente la tarea de transcripcion; no cubre traduccion ni otras tareas de Whisper.
- La cuantizacion Q8_0 puede introducir una ligera perdida de precision frente al modelo base en precision completa.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; Whisper en general puede alucinar texto en silencios o audio ruidoso.
- La lista concreta de idiomas soportados no esta disponible en la ficha del Hub.
- La licencia MIT permite uso comercial, pero se recomienda revisar los terminos del modelo base de OpenAI.
- El runtime requerido es llamp.cpp; no se indica compatibilidad con otros motores GGUF como llama.cpp u Ollama.
- El modelo tiene muy pocas descargas (17) y 0 likes, por lo que su validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tarruda/whisper-large-v3-turbo-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
