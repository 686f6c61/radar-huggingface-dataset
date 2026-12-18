# yeshh008/yulabs-telugu-stt-v6

## Resumen

YuLabs Telugu STT v6 es un checkpoint intermedio de un ajuste fino (fine-tuning) del modelo Whisper large-v3-turbo de OpenAI para reconocimiento automatico del habla (ASR) en telugu (codigo de idioma `te`). Lo publica el usuario yeshh008 bajo el paraguas del proyecto YuLabs, con licencia MIT y en formato safetensors.

El modelo parte de `openai/whisper-large-v3-turbo` (aproximadamente 809 millones de parametros) y se ha entrenado sobre datos en telugu, presumiblemente con mezcla de IndicVoices, Kathbath y FLEURS segun la nomenclatura de la model card ("IndicVoices 700 / Kathbath 200 / FLEURS 100", que sugiere proporciones o tamanos relativos de los conjuntos). El propio autor advierte de que este checkpoint no es la version final: recomienda usar `yeshh008/yulabs-telugu-stt` para produccion, con WER de 21,62 en FLEURS y 27,91 en IndicVoices.

Su relevancia es limitada pero concreta: cubre un nicho de ASR para una lengua india con pocos recursos (telugu), con un modelo de tamano medio (809 M parametros) que puede desplegarse en GPU de consumo y en infraestructura modesta, y con licencia permisiva (MIT) que facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de OpenAI, variante large-v3-turbo |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/ONNX) |
| Idiomas soportados | telugu (`te`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,2 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-large-v3-turbo |
| Descargas / likes | 5 / 0 |
| Fecha de creacion | 2026-12-17 |
| Fecha de actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder con atencion estandar (no se mencionan innovaciones como atencion lineal ni decodificacion especulativa en la informacion disponible). El modelo base tiene aproximadamente 809 millones de parametros, lo que lo situa en la gama media de la familia Whisper y lo hace mas ligero que large-v3 (1,55 B).

El entrenamiento es un fine-tuning del checkpoint base sobre datos en telugu. La model card cita "IndicVoices 700 / Kathbath 200 / FLEURS 100", lo que indica la mezcla de conjuntos empleada (IndicVoices, Kathbath y FLEURS) y probablemente sus proporciones o pesos relativos. No se especifica el numero total de tokens de audio, la duracion total de las horas de entrenamiento, ni si hubo etapas de RLHF/DPO o tecnicas de aumento de datos. Este checkpoint v6 es intermedio: el autor remite al modelo principal `yeshh008/yulabs-telugu-stt` para la version final.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en telugu, con salida de texto.
- Transcripcion de audio de hasta 30 segundos por ventana (ventana estandar de Whisper), con posibilidad de segmentacion para audios mas largos mediante el pipeline de ASR.
- Deteccion y transcripcion de un unico idioma (telugu); no se documenta soporte multilingue ni cambio automatico de idioma.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking".
- No se documenta vision, audio de entrada adicional ni capacidades multimodales mas alla del audio a texto.
- No se documenta marcas de tiempo (timestamps) ni diarizacion de hablantes en la informacion proporcionada.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en telugu: el modelo convierte grabaciones de audio en texto para su posterior analisis, clasificacion o archivado. Su tamano (809 M) permite ejecutarlo en una GPU de consumo y procesar lotes de llamadas sin infraestructura pesada.
- Subtitulado de videos y contenido audiovisual en telugu: se puede integrar en un pipeline de ASR que segmenta el audio en ventanas de 30 s y genera transcripciones para subtitulos, aprovechando la licencia MIT para uso comercial.
- Generacion de actas y notas de reuniones en telugu: transcripcion de reuniones o entrevistas para alimentar sistemas de resumen o busqueda documental, con la ventaja de que el modelo esta especializado en la lengua frente a Whisper generico.
- Accesibilidad para personas con discapacidad auditiva: conversion de audio en telugu a texto en tiempo casi real en aplicaciones moviles o web, dado el reducido numero de parametros que facilita el despliegue en servidores modestos.
- Procesamiento de encuestas y respuestas abiertas por voz: transcripcion de respuestas habladas en telugu para investigacion social o encuestas telefonicas, donde el WER de referencia (23,16 % en FLEURS) marca el nivel de error esperado.
- Datasets y anotacion automatica: generacion de transcripciones preliminares para corpus en telugu que luego se revisan manualmente, reduciendo el coste de anotacion en un idioma con pocos recursos.
- Integracion en asistentes de voz para mercados de habla telugu: como componente ASR dentro de un pipeline mayor (ASR -> LLM -> TTS), donde el modelo aporta la transcripcion de la entrada del usuario.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes (WER, porcentaje menor es mejor):

| Conjunto de test | WER (%) | Tamano |
|---|---|---|
| FLEURS te test | 23,16 | 471 clips |
| IndicVoices te valid | 30,39 | 500 clips |

Como referencia, el autor indica que el modelo final `yeshh008/yulabs-telugu-stt` obtiene FLEURS WER 21,62 y IndicVoices WER 27,91, es decir, este checkpoint v6 es peor en ambos conjuntos (23,16 frente a 21,62 en FLEURS; 30,39 frente a 27,91 en IndicVoices). No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos ASR en telugu) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,2 GB de pesos mas activaciones y buffers, en torno a 4-5 GB en total; en fp16/bf16 se reduce a unos 1,6-2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo es lo bastante pequeno para caber en GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en fp16; con cuantizacion a 8 bits o 4 bits (si se generan variantes GGUF/ONNX, no disponibles en el repo) cabria en GPUs aun mas modestas.
- Opciones de despliegue: al ser un modelo Whisper en safetensors, es compatible con las librerias habituales de Hugging Face Transformers (pipeline `automatic-speech-recognition`), y previsiblemente con servidores de inferencia como TGI, vLLM (soporte de Whisper) o Faster-Whisper si se convierte el checkpoint. No se documentan variantes GGUF para llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. No se han publicado mediciones de latencia ni de throughput en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER telugu (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuLabs Telugu STT v6 (este) | ~809 M | 30 s por ventana | 23,16 | MIT | Hugging Face (5 descargas) |
| YuLabs Telugu STT (final) | ~809 M (mismo base) | 30 s por ventana | 21,62 | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por ventana | no disponible | MIT | Hugging Face (oficial) |
| openai/whisper-large-v3 | ~1,55 B | 30 s por ventana | no disponible | MIT | Hugging Face (oficial) |

No se dispone de datos de WER en telugu para los modelos base de OpenAI ni para otros modelos ASR especificos de telugu en la informacion proporcionada, por lo que la comparativa cuantitativa se limita a los dos checkpoints de YuLabs.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no la version final: el propio autor recomienda usar `yeshh008/yulabs-telugu-stt` para produccion, con mejor WER en ambos conjuntos de evaluacion.
- El WER en IndicVoices (30,39 %) es alto: aproximadamente una de cada tres palabras puede contener errores en ese dominio, lo que limita su uso directo en produccion sin revision humana.
- Solo soporta telugu: no se documenta multilingue ni cambio de idioma; el audio en otros idiomas probablemente produzca transcripciones incorrectas o forzadas a telugu.
- Riesgo de alucinacion en ASR: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o ruido; no se documentan mecanismos de mitigacion en la ficha.
- Sesgos conocidos: no se detallan sesgos demograficos, de acento o de dominio en la informacion disponible; el entrenamiento con IndicVoices, Kathbath y FLEURS puede no representar todos los dialectos o registros del telugu.
- Licencia MIT: permisiva para uso comercial, pero el modelo base de OpenAI (Whisper) tambien es MIT, por lo que no se identifican restricciones adicionales conocidas en la informacion disponible.
- Repositorio con muy poca traccion (5 descargas, 0 likes, creado y actualizado en diciembre de 2026): no hay evidencia de validacion por la comunidad ni de mantenimiento continuado.
- No se documentan variantes cuantizadas ni formatos alternativos (GGUF, ONNX), lo que puede requerir conversion manual para despliegues en CPU o entornos con llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v6
- Modelo final recomendado por el autor: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
