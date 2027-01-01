# yashimosh/sorani-asr-rawatalk

## Resumen

`sorani-asr-rawatalk` es un modelo de reconocimiento automático del habla (ASR) para kurdo sorani (kurdo central, código `ckb`), desarrollado por el usuario de Hugging Face `yashimosh` como un ajuste fino adicional del modelo `RawaHazhar/sorani-asr`. Se basa en la arquitectura wav2vec2-bert (w2v-BERT) con unos 605,76 millones de parámetros y una cabeza CTC para la transcripción directa de audio a texto sin tokenizador externo. El modelo está pensado para transcripción de audio en kurdo sorani en condiciones acústicas variadas, incluyendo conversación, ruido de sala, eco y diálogo de películas.

El problema que aborda es la escasez de sistemas ASR de calidad para kurdo sorani, una lengua de bajos recursos. El ajuste adicional incorpora unas 116 horas de audio transcrito por personas provenientes de tres corpus (CORDI, Zainab Sorani Kurdish Speech Corpus y FLEURS `ckb_iq`), con un 60 % de los clips alterados mediante eco simulado, distancia y sonido real de sala para mejorar la robustez acústica. En la evaluación publicada sobre 870 clips no usados en entrenamiento, el modelo reduce el error medio de palabras por 100 de 51,3 (modelo base) a 39,9.

Es relevante ahora porque demuestra una mejora medible sobre el modelo base en un dominio poco cubierto, además de publicar el código, los resultados y un sistema combinado que integra varios motores. La versión es de reciente creación (enero de 2027) y cuenta con 0 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert (w2v-BERT) con cabeza CTC (Wav2Vec2BertForCTC) |
| Parametros totales | 605.758.350 (aprox. 606 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; la ventana de entrada depende de la longitud del clip y del extractor de características w2v-BERT) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; cuantizaciones GGUF/ONNX no publicadas en la informacion disponible) |
| Idiomas soportados | kurdo sorani (kurdo central, `ckb`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Tarea | automatic-speech-recognition (ASR) |
| Modelo base | RawaHazhar/sorani-asr |
| Datasets citados | google/fleurs, CORDI, Zainab Sorani Kurdish Speech Corpus |
| Tamano del repo | 1,2 GB |
| Biblioteca | transformers |
| Endpoints compatible | si |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-bert (w2v-BERT), una arquitectura de tipo transformer con autoatención sobre representaciones de audio y una cabeza CTC (Connectionist Temporal Classification) para la salida de texto. El modelo se inicializa a partir de `RawaHazhar/sorani-asr`, que segun la model card es un w2v-BERT de 600 M con licencia MIT. Sobre esa base se realiza un ajuste fino adicional con datos especificos de kurdo sorani.

El entrenamiento adicional utiliza aproximadamente 116 horas de audio transcrito manualmente, compuesto por tres fuentes: 82 horas de diálogo de películas de CORDI (CC BY-SA 4.0, de Sina Ahmadi y colaboradores), 24 horas del Zainab Sorani Kurdish Speech Corpus (CC BY 4.0, de Zainab Salih Ageed y Sarkar Hasan Ahmed) y 10 horas del split de entrenamiento `ckb_iq` de FLEURS (CC BY 4.0, de Google). El 60 % de los clips se modificaron con eco simulado, efecto de distancia y sonido de sala real extraido de grabaciones privadas sin habla detectada. No se indica el uso de RLHF ni de DPO. Para la decodificacion, la model card menciona el uso de un modelo de lenguaje de 5 gramos procedente de `RawaHazhar/sorani-asr`, implementado en los scripts `pipeline/letter_scores.py` y `pipeline/ctc_lm.py` del repositorio.

## Capacidades

- Transcripcion de voz a texto en kurdo sorani (kurdo central) mediante CTC.
- Robustez acustica mejorada frente a eco, distancia y ruido de sala gracias al aumento de datos.
- Evaluacion publicada en cinco dominios: conversacion, sala, eco, noticias y peliculas.
- Compatible con endpoints de Hugging Face y con la API `Wav2Vec2BertForCTC` de `transformers`.
- Decodificacion asistida con modelo de lenguaje de 5 gramos (opcional, via scripts del repositorio).
- No escribe puntuacion segun la model card.
- No se reportan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de archivos de audio en kurdo sorani: carga con `Wav2Vec2BertForCTC.from_pretrained` y procesa un clip de audio en el pipeline de ASR de `transformers`; la robustez a eco y sala lo hace adecuado para grabaciones no controladas.
- Subtitulado de contenido audiovisual en kurdo sorani: el modelo se evalua especificamente en dominio de peliculas (61,9 palabras erróneas por 100 en films), por lo que puede servir como primera pasada de subtitulado a revisar por humanos.
- Protocolizacion de conversaciones grabadas: su mejor resultado en el dominio de conversacion (34,2 palabras erróneas por 100) permite generar borradores de transcripcion de entrevistas o charlas que despues se corrigen manualmente.
- Transcripcion de noticias y boletines en kurdo sorani: con 20,9 palabras erróneas por 100 en el dominio de noticias, es el dominio donde el modelo rinde mejor y puede integrarse en flujos de archivo periodistico.
- Sistema combinado con otros motores ASR: el repositorio del autor describe un pipeline que combina este modelo con otros motores; la model card indica que es su mejor motor individual, y el sistema completo baja el error medio a 36,7.
- Investigacion sobre ASR de bajos recursos en kurdo central: el modelo y los scripts de decodificacion sirven como base de referencia y comparacion en experimentos academicos.

## Benchmarks y rendimiento

La model card publica una tabla con "palabras erroneas por 100" (menor es mejor) sobre 870 clips que no se usaron en entrenamiento, con decodificacion asistida por modelo de lenguaje de 5 gramos:

| Sistema | Conversacion | Sala | Eco | Noticias | Peliculas | Media |
|---|---|---|---|---|---|---|
| Este modelo | 34,2 | 36,4 | 45,9 | 20,9 | 61,9 | 39,9 |
| RawaHazhar/sorani-asr (original) | 45,2 | 49,0 | 65,3 | 22,5 | 74,4 | 51,3 |
| Sistema completo | 32,6 | 33,8 | 43,6 | 17,1 | 56,6 | 36,7 |

No se han publicado resultados de benchmarks estandar (WER/CER sobre FLEURS u otros, ni MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: unos 1,2 GB solo de pesos (aproximadamente 606 M de parametros); con activaciones y buffers de atencion, entre 2 y 4 GB segun la longitud del clip.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; NVIDIA A100, H100, L4 o RTX 3090/4090 lo ejecutan con holgura. En FP32 el requisito de pesos sube a unos 2,4 GB.
- Consumo en GPU de usuario: si, cabe en GPUs de consumo como RTX 3060/3070/4070/4080/4090 y en graficas integradas o CPU para clips cortos, aunque la latencia sera mayor.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; endpoints de inferencia de Hugging Face (el modelo figura como endpoints compatible). No se publican configuraciones para vLLM, llama.cpp, Ollama ni TGI (estos no soportan de forma nativa wav2vec2-bert; no disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (palabras erroneas por 100, media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yashimosh/sorani-asr-rawatalk | 605,8 M | no disponible | 39,9 | CC BY-SA 4.0 | Hugging Face |
| RawaHazhar/sorani-asr | ~600 M (w2v-BERT) | no disponible | 51,3 | MIT | Hugging Face |
| Sistema completo (pipeline del autor) | no disponible | no disponible | 36,7 | no disponible | GitHub (yashimosh/sorani-asr-bakeoff) |

No se dispone de datos de otros modelos ASR de kurdo sorani en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de evaluacion: los clips de test de conversacion, sala y eco provienen del mismo corpus y de los mismos transcriptores que parte de los datos de entrenamiento, por lo que las cifras en esos dominios favorecen al modelo, segun la propia model card.
- No genera puntuacion: el texto de salida carece de signos de puntuacion.
- Las palabras extranjeras se transcriben con letras kurdas y los nombres propios salen a menudo incorrectos.
- Es salida automatica: la model card advierte de que debe revisarse antes de publicar o actuar sobre ella; existe riesgo de errores de transcripcion y alucinacion en pasajes ruidosos.
- Restricciones de licencia: la licencia es CC BY-SA 4.0, lo que obliga a atribuir las fuentes (CORDI, Zainab Sorani Kurdish Speech Corpus, FLEURS y el modelo base) y a compartir derivados bajo la misma licencia. Ademas, el audio de CORDI proviene de peliculas y series cuyos derechos pertenecen a terceros, por lo que hay que comprobarlo antes de un uso comercial.
- Idioma: solo kurdo sorani (`ckb`); no se reporta soporte para otros dialectos kurdos como kurmanji (`kmr`) o sureño.
- Adopcion: 0 descargas y 0 likes en el Hub en la fecha de consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashimosh/sorani-asr-rawatalk
- Modelo base: https://huggingface.co/RawaHazhar/sorani-asr
- Repositorio con codigo, resultados y pipeline: https://github.com/yashimosh/sorani-asr-bakeoff
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Corpus CORDI (citado en la model card, sin enlace directo): no disponible
- Zainab Sorani Kurdish Speech Corpus (citado en la model card, sin enlace directo): no disponible
