# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 es un modelo de reconocimiento automatico del habla (ASR) especializado en cantonés, desarrollado por el usuario Yvthyvq mediante un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B. Su particularidad es que no transcribe el cantonés a caracteres chinos, sino a una ortografia romanizada denominada Liujgoj (una variante de romanizacion del cantonés), lo que lo hace util para proyectos de transcripcion fonetica, corpus linguisticos y sistemas de romanizacion automatica.

El modelo cuenta con aproximadamente 2.038 millones de parametros (2,03 mil millones) y un repositorio de 4,1 GB en formato safetensors. Se entreno sobre unas 55.231 parejas de audio-romanizacion, equivalentes a unas 52 horas de voz, durante 3 epocas. La licencia es Apache 2.0, igual que la del modelo base, lo que permite uso comercial.

Es relevante porque cubre un nicho poco atendido: la transcripcion ASR de cantonés hacia romanizacion en lugar de caracteres, algo que los modelos ASR multilingues genericos no ofrecen de forma nativa. Con 42 descargas y 0 likes en el momento de la consulta, es un modelo de investigacion pequeno y reciente, orientado a un publico muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-ASR; detalles internos no disponibles) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Metodo de ajuste | Full fine-tuning (3 epocas) |
| Datos de entrenamiento | ~55.231 pares audio-romanizacion (~52 horas) |
| Metrica declarada | WER |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un modelo de reconocimiento automatico del habla de la familia Qwen3, y se somete a un ajuste fino completo de todos sus parametros. La model card no detalla la arquitectura interna del modelo base (tipo de encoder de audio, mecanismo de atencion o integracion con el decoder), por lo que esa informacion no esta disponible. El pipeline declarado es automatic-speech-recognition y la tarea se gestiona mediante el script `qwen3_asr_sft.py` mencionado por el autor.

El entrenamiento se realizo durante 3 epocas sobre un corpus propio de aproximadamente 55.231 pares de audio y transcripcion romanizada, con unas 52 horas de voz. Los datos provienen de varios datasets publicados por el mismo autor (ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj, ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj, ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj y ZoengjYvthgaaij-Lukhdingrgei-Liujgoj) y de un corpus de dialogo cantonés multicine limpiado y transliterado a la ortografia Liujgoj. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion principal es la adaptacion del modelo base a una salida romanizada en lugar de caracteres, lo que exige un corpus de transcripcion fonetica coherente.

## Capacidades

- Reconocimiento automatico del habla en cantonés con salida en romanizacion Liujgoj (no en caracteres chinos).
- Transcripcion de audio a texto fonetico, util para anotacion linguistica y corpus.
- Manejo de habla cantonés de dominios variados (dialogo de peliculas y series, segun los datasets de entrenamiento).
- Soporte de idiomas zh y yue, segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio de entrada distinto de voz ni modo thinking.
- Capacidad multilingue limitada: el modelo esta especializado en cantonés y no se declaran otros idiomas.

## Casos de uso

- Transcripcion fonetica de corpus linguisticos: el modelo convierte audio cantonés en romanizacion Liujgoj, lo que facilita la busqueda, el analisis fonetico y la comparacion entre variantes de pronunciacion sin depender de la segmentacion en caracteres chinos.
- Subtitulado romanizado para aprendizaje de cantonés: se puede usar para generar subtitulos en romanizacion que ayuden a estudiantes a asociar sonido y escritura fonetica, aprovechando que el modelo fue entrenado sobre dialogos reales de peliculas y series.
- Archivado y documentacion de material audiovisual en cantonés: permite indexar grabaciones por contenido fonetico, util en archivos de medios o proyectos de preservacion linguistica.
- Investigacion en ASR de bajos recursos: sirve como punto de partida para experimentos de ajuste fino con otras ortografias o variedades del cantonés, dado que es un modelo pequeno (2,03 mil millones de parametros) y de licencia permisiva.
- Generacion de datasets de entrenamiento: las transcripciones romanizadas pueden emplearse para crear pares audio-texto adicionales o para validar corpus existentes en proyectos de reconocimiento de voz.
- Prototipos de aplicaciones de dictado fonetico: en entornos donde se necesita una representacion romanizada de la voz (por ejemplo, herramientas de pronunciacion o diccionarios), el modelo ofrece una salida directa sin postprocesado de conversion de caracteres.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion sobre los primeros 1013 audios de la obra 《鹿鼎记》 del corpus CanCLID/zoengjyutgaai. Los datos son los siguientes:

| Metrica | Valor |
|---|---|
| Total de palabras de referencia (N) | 16.842 |
| Palabras correctas (C) | 14.769 |
| Sustituciones (S) | 1.728 |
| Omisiones (D) | 345 |
| Inserciones (I) | 406 |
| WER global | 14,72 % |
| Precision global (Accuracy) | 85,28 % |

El autor advierte de que parte del WER proviene de la segmentacion de palabras (tokenizacion), y muestra ejemplos de lineas con WER del 23,53 % y del 46,15 % atribuidos a diferencias de espaciado en la romanizacion. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 2,03 mil millones de parametros, una estimacion orientativa en fp16 seria de unos 4-5 GB de pesos, y en cuantizacion de 8 bits alrededor de 2-3 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que funcione en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente si, dado el tamano, pero no confirmado.
- Opciones de despliegue: el autor menciona el script `test_inference.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 | 2,03 mil millones | no disponible | zh, yue | Apache 2.0 | Salida en romanizacion Liujgoj; ajuste fino completo |
| Qwen/Qwen3-ASR-1.7B (base) | ~1,7 mil millones (nominal) | no disponible | no disponible | Apache 2.0 | Modelo base; salida estandar ASR |
| Otros ASR multilingues | no disponible | no disponible | varios | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparaciones de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo transcribe a romanizacion Liujgoj, no a caracteres chinos; no es adecuado si se espera salida en escritura china estandar.
- El WER global del 14,72 % incluye errores atribuidos a la segmentacion de palabras, lo que puede inflar la metrica; la precision real por caracter puede ser distinta.
- El corpus de entrenamiento proviene principalmente de dialogos de peliculas y series, por lo que el rendimiento en otros dominios (conversacion espontanea, terminologia tecnica, acentos regionales) no esta documentado.
- No se documentan sesgos especificos, pero al entrenarse sobre material audiovisual puede reflejar el lenguaje y los temas de esas fuentes.
- Riesgo de alucinacion en segmentos de audio ruidoso o con habla solapada: no cuantificado por el autor.
- No se documentan limitaciones de longitud de contexto ni de duracion maxima de audio.
- La licencia Apache 2.0 permite uso comercial, pero el autor pide citar el modelo base Qwen3-ASR en trabajos derivados.
- Modelo con muy poca adopcion (42 descargas, 0 likes en el momento de la consulta): no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Dataset ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Dataset ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj
- Dataset ZoengjYvthgaaij-Lukhdingrgei-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj
- Corpus de evaluacion CanCLID/zoengjyutgaai: https://huggingface.co/datasets/CanCLID/zoengjyutgaai
