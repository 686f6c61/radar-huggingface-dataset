# yeshh008/yulabs-telugu-stt-v10

## Resumen

YuLabs Telugu STT v10 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla Whisper large-v3-turbo de OpenAI, especializado en telugu (codigo de idioma `te`). Lo publica el usuario yeshh008 bajo el paraguas del proyecto YuLabs, con licencia MIT y formato safetensors. El modelo resuelve la transcripcion de audio en telugu con un tamano de 808,9 millones de parametros, lo que lo situa en la gama de los Whisper turbo (arquitectura encoder-decoder transformer con decodificacion reducida respecto a large-v3).

El propio autor advierte en la model card de que este checkpoint no es el modelo final: recomienda usar `yeshh008/yulabs-telugu-stt` para produccion, que obtiene un WER de 21,62 en FLEURS y 27,91 en IndicVoices, frente a 22,61 y 28,12 respectivamente en esta version v10. La relevancia de este checkpoint es, por tanto, documental y de trazabilidad del entrenamiento (aproximadamente 1 punto porcentual de WER de diferencia respecto al modelo final), mas que como artefacto listo para desplegar.

El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 3,2 GB, coherente con pesos en safetensors de un modelo de ~809 M de parametros en precision alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) large-v3-turbo, ajustado sobre `openai/whisper-large-v3-turbo` |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper large-v3-turbo trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (solo se indica safetensors en el repo) |
| Idiomas soportados | telugu (`te`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder transformer de la familia Whisper en el que el decodificador tiene menos capas que en large-v3 (de ahi el sufijo "turbo" y el recuento de ~809 M de parametros frente a los ~1.550 M de large-v3). La tarea es automatic-speech-recognition (`automatic-speech-recognition` en el pipeline de Hugging Face) y el ajuste se ha realizado especificamente para telugu.

La model card indica que se trata de un checkpoint intermedio de una campana de entrenamiento denominada "IndicVoices-heavy", lo que sugiere que el conjunto de datos de ajuste esta dominado por IndicVoices (dataset de habla indico). No se proporcionan en la informacion disponible el numero de tokens, horas de audio, composicion exacta del dataset, ni si hubo tecnicas de RLHF/DPO o decodificacion especulativa. Tampoco se detalla la estrategia de congelacion de capas ni hiperparametros de entrenamiento; el autor remite a la model card del modelo principal para los detalles completos.

## Capacidades

- Transcripcion de voz a texto (ASR) en telugu, con salida de texto en ese idioma.
- Reconocimiento de audio en ventanas de 30 segundos, propio de la arquitectura Whisper.
- Posible traduccion de audio a texto en ingles (capacidad nativa de Whisper), aunque no se documenta en la model card si se ha preservado tras el ajuste.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de ASR.
- No se documenta vision ni audio multimodal mas alla del propio ASR.
- Capacidad multilingue limitada al telugu en la practica, segun la etiqueta `language: [te]` y el ajuste especifico.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en telugu: el modelo convierte grabaciones de soporte telefonico en texto para analisis de calidad, busqueda y cumplimiento, aprovechando el ajuste especifico sobre habla indico (IndicVoices).
- Subtitulado de contenido audiovisual en telugu: generacion de subtitulos para videos, podcasts o clases grabadas, con un WER de referencia de ~22-28 % que exige revision humana en produccion.
- Accesibilidad para personas con discapacidad auditiva: transcripcion de reuniones o sesiones formativas en telugu a texto en tiempo casi real.
- Entrada de voz para aplicaciones en telugu: dictado y comandos de voz en interfaces moviles o web dirigidas a usuarios telugu-parlantes.
- Analisis de encuestas y entrevistas cualitativas: transcripcion de entrevistas de campo en telugu para investigacion social o de mercado.
- Archivado y busqueda de audio historico: indexacion de archivos de radio o television en telugu para recuperacion por texto.
- Evaluacion comparativa de modelos ASR: este checkpoint v10 sirve como punto de referencia intermedio frente al modelo final `yulabs-telugu-stt` en experimentos de ablation.

## Benchmarks y rendimiento

| Test set | WER % (v10, este checkpoint) | WER % (modelo final `yulabs-telugu-stt`) |
|---|---|---|
| FLEURS te test (471 clips) | 22,61 | 21,62 |
| IndicVoices te valid (500 clips) | 28,12 | 27,91 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~3,2 GB de pesos (808,9 M de parametros x 4 bytes), mas overhead de activaciones y buffers de audio.
- VRAM estimada en FP16/BF16: ~1,6 GB de pesos; en cuantizacion de 8 bits, ~0,8 GB; en 4 bits, ~0,4 GB (estimaciones a partir del numero de parametros; el repo no publica cuantizaciones).
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 sin problemas en FP16.
- GPU recomendadas para produccion de alto throughput: A100, H100, L40S o RTX 4090.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica de forma estandar a Whisper, TGI no soporta Whisper de forma nativa; llama.cpp y Ollama no son opciones tipicas para Whisper; alternativas habituales son faster-whisper y whisper.cpp si se convierte a GGUF/CT2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeshh008/yulabs-telugu-stt-v10 (este) | ~809 M | ventanas de 30 s (Whisper) | telugu | MIT | Hugging Face |
| yeshh008/yulabs-telugu-stt (final) | ~809 M (mismo base) | ventanas de 30 s (Whisper) | telugu | MIT | Hugging Face |
| openai/whisper-large-v3-turbo (base) | ~809 M | ventanas de 30 s (Whisper) | multilingue (99 idiomas) | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | ventanas de 30 s (Whisper) | multilingue (99 idiomas) | MIT | Hugging Face |

El modelo final de YuLabs es la alternativa directa recomendada por el propio autor, con 0,99 puntos menos de WER en FLEURS y 0,21 puntos menos en IndicVoices. Frente al Whisper large-v3-turbo original de OpenAI, este checkpoint sacrifica cobertura multilingue a cambio de un ajuste especifico en telugu; no se dispone de datos comparativos de WER del modelo base en telugu en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no el modelo final: el autor recomienda explicitamente usar `yeshh008/yulabs-telugu-stt` para produccion.
- Tasa de error elevada para produccion sin revision humana: WER de 22,61 % en FLEURS y 28,12 % en IndicVoices, lo que implica que aproximadamente 1 de cada 4-5 palabras puede ser incorrecta.
- Especializado solo en telugu: no se garantiza un rendimiento aceptable en otros idiomas, aunque la arquitectura base sea multilingue.
- Riesgo de alucinacion en ASR: Whisper puede generar texto plausible en segmentos con silencio o ruido; no se documenta mitigacion en la model card.
- Sesgos potenciales derivados del dataset IndicVoices (dominio, acentos y calidad de grabacion concretos); no se documenta analisis de sesgos.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda verificar la licencia del modelo base (MIT) y de los datasets de entrenamiento.
- No se documentan cuantizaciones oficiales ni versiones GGUF/CT2, por lo que el despliegue optimizado requiere conversion propia.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-v10
- Modelo final recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (OpenAI): no disponible en la informacion proporcionada
- Repositorio YuLabs: no disponible en la informacion proporcionada
