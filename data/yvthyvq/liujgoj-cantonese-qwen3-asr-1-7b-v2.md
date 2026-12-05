# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V2

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V2 es un modelo de reconocimiento automatico del habla (ASR) especializado en cantonés, desarrollado por el usuario Yvthyvq a partir de un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B. Su particularidad es que no transcribe el habla cantonesa a caracteres chinos, sino a romanizacion en ortografia Liujgoj (una variante de romanizacion del cantonés), lo que lo hace util para tareas de transliteracion fonetica, corpus linguisticos y documentacion del cantonés.

El modelo resuelve un problema muy concreto: la conversion automatica de audio en cantonés a una representacion romanizada estandarizada, algo que los sistemas ASR genericos no cubren de forma nativa. Se entreno con aproximadamente 48.466 pares audio-romanizacion (~40 horas de audio) durante 3 epocas en una NVIDIA A800 de 80 GB, con un coste computacional muy reducido (unas 2,5 horas de entrenamiento).

Con 2.038.052.480 parametros reales (etiquetado comercialmente como 1.7B), licencia Apache 2.0 y soporte para chino y cantonés, es relevante ahora porque demuestra como un ajuste fino ligero sobre un modelo ASR moderno puede crear capacidades de nicho (romanizacion cantonesa) con recursos modestos, y porque publica metricas WER detalladas sobre corpus audiovisuales reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (derivada de Qwen3-ASR-1.7B); detalles internos no disponibles |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (se recomienda segmentar audio > 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | zh (chino), yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,2 GB |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Tipo de ajuste | Full fine-tuning (todos los parametros) |
| Salida | Prefijo `language Chinese<asr_text>` seguido de romanizacion Liujgoj |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-ASR-1.7B, un sistema de reconocimiento automatico del habla de la familia Qwen3. No se detallan en la informacion disponible los componentes internos (encoder de audio, decoder, mecanismo de atencion ni longitud de contexto nativa); lo unico confirmado es que se trata de un modelo transformer orientado a ASR y que el ajuste se realizo sobre la totalidad de los parametros, no mediante adaptadores tipo LoRA.

El entrenamiento uso aproximadamente 48.466 pares de audio y transcripcion romanizada (~40 horas de audio cantones), con 3 epocas, batch size 8, acumulacion de gradientes 4 (batch efectivo 32), learning rate 2e-5, optimizador AdamW y precision bfloat16 sobre una NVIDIA A800 de 80 GB, completandose en unas 2 horas y 30 minutos. Los datos provienen de corpus de dialogo cantones de peliculas (ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj y ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj) limpiados y transliterados a la ortografia Liujgoj. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de audio en cantonés a romanizacion Liujgoj (ortografia romanizada del cantonés).
- Reconocimiento de habla en chino y cantonés (idiomas declarados en la model card).
- Salida con formato fijo: prefijo `language Chinese<asr_text>` seguido de la transcripcion romanizada; el prefijo puede recortarse en postprocesado.
- Procesamiento de audio segmentado; funciona mejor con fragmentos cortos (inferior a 30 segundos).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla del propio ASR.
- No se documenta capacidad multilingue mas alla de chino y cantonés; el autor advierte que otros idiomas o formatos de transcripcion pueden dar resultados pobres.

## Casos de uso

- Documentacion linguistica del cantonés: convertir grabaciones de habla cantonesa en corpus romanizados (Liujgoj) para estudios foneticos y lexicograficos, aprovechando que el modelo produce directamente la ortografia romanizada en lugar de caracteres.
- Subtitulado fonetico de material audiovisual: generar pistas de romanizacion para peliculas o series en cantonés, segmentando el audio en fragmentos inferiores a 30 segundos para evitar truncamientos.
- Creacion de datasets de entrenamiento ASR: usar el modelo para pre-anotar grandes volumenes de audio cantones en romanizacion, que luego se revisan manualmente (el WER del 14-17 % hace necesaria la revision humana).
- Busqueda y recuperacion sobre archivos de audio: indexar contenido hablado en cantonés mediante transcripcion romanizada para permitir busquedas por texto en archivos de audio historicos.
- Investigacion en transliteracion: comparar la salida romanizada del modelo con transcripciones humanas para estudiar errores sistematicos de conversion fonetica en cantonés.
- Prototipos de asistentes de voz para comunidades cantonesas: integrar el modelo como capa ASR en un pipeline que despues convierta la romanizacion a caracteres o a otra representacion, dado su bajo coste de inferencia (modelo de ~2B parametros).
- Ensenanza de la romanizacion cantonesa: generar transcripciones de referencia para materiales didacticos de ortografia Liujgoj a partir de audios de ejemplo.

## Benchmarks y rendimiento

Los unicos datos publicados son tasas de error de palabras (WER) sobre corpus audiovisuales del proyecto CanCLID/zoengjyutgaai, evaluados por el propio autor:

| Corpus de prueba | Tokens de referencia (N) | Correctos (C) | Sustituciones (S) | Omisiones (D) | Inserciones (I) | WER | Precision |
|---|---|---|---|---|---|---|---|
| 《鹿鼎记》 primeros 1013 audios | 16.842 | 14.785 | 1.713 | 344 | 349 | 14,29 % | 85,71 % |
| 《鹿鼎记》 audios 222-231 | 34.049 | 29.230 | 4.152 | 667 | 986 | 17,05 % | 82,95 % |
| 《三国演义》 primera tanda (148-57) | 35.363 | 30.440 | 3.973 | 950 | 707 | 15,92 % | 84,08 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de ~2.038 millones de parametros en bfloat16, la estimacion teorica de pesos es de unos 4 GB, mas el overhead del encoder de audio y del runtime; en la practica se recomienda al menos 8-12 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA A800 80 GB; para inferencia deberia ser suficiente una GPU de gama media-alta. No se especifican modelos concretos probados.
- GPU de consumo: por tamano (2B parametros), es plausible que quepa en GPUs de consumo con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), aunque no hay confirmacion oficial.
- Opciones de despliegue: no se documentan en la model card. Al estar en formato safetensors y derivar de Qwen3-ASR, cabria esperar compatibilidad con frameworks de inferencia que soporten la arquitectura del modelo base; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo (3 epocas, ~40 horas de audio) tardo unas 2,5 horas en una A800, lo que da una idea del orden de magnitud del coste computacional, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Salida | Licencia | Contexto | WER publicado |
|---|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V2 | 2.038 M | zh, yue | Romanizacion Liujgoj | Apache 2.0 | no disponible | 14,29-17,05 % (corpus propio) |
| Qwen/Qwen3-ASR-1.7B (base) | ~1,7B (nominal) | multilingue (segun modelo base) | Texto en caracteres | Apache 2.0 (segun base) | no disponible | no disponible |
| Otros ASR cantoneses | no disponible | yue | Caracteres chinos | variable | no disponible | no disponible |

La comparacion directa con alternativas especializadas en cantonés no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el formato de salida (romanizacion en lugar de caracteres) y el ajuste especifico al dominio de dialogo cinematografico cantones.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en transcripcion de cantonés a romanizacion Liujgoj; su rendimiento en otros idiomas o en otros formatos de transcripcion (por ejemplo caracteres chinos) puede ser deficiente, segun advierte el autor.
- La salida incluye siempre el prefijo `language Chinese<asr_text>`, que debe recortarse en postprocesado.
- Para audios superiores a 30 segundos pueden producirse truncamientos u omisiones; se recomienda segmentar la entrada.
- La precision depende de la calidad del audio, el ruido de fondo y la velocidad del habla; los WER publicados (14-17 %) implican que la salida requiere revision humana en practicamente cualquier uso en produccion.
- Los benchmarks son autoinformados por el autor sobre corpus concretos (dialogos de peliculas), por lo que pueden no generalizar a otros dominios (conversacion espontanea, acentos regionales, audio telefonico).
- No se documentan sesgos especificos, pero al entrenarse sobre dialogos de peliculas cabe esperar un sesgo hacia registros y vocabulario de ese dominio.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en ASR, los errores de sustitucion e insercion (1.713 y 349 en el primer test) indican que el modelo puede generar palabras que no se pronunciaron.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda citar tambien el modelo base Qwen3-ASR segun indica el autor.
- El modelo tiene muy poca traccion (158 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validacion independiente de sus resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V2
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset de entrenamiento 1: https://huggingface.co/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Dataset de entrenamiento 2: https://huggingface.co/Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Corpus de evaluacion CanCLID/zoengjyutgaai: no se proporciona URL directa en la model card
- Resultados de evaluacion (archivos Excel citados en la model card): V2测试结果(LDG).xlsx, result_wer(v2).xlsx, 第二批asr转写结果.xlsx, 鹿鼎记第二批修订内容.xlsx, 鹿鼎记第二批result_wer.xlsx, 《三国演义》第一批转写结果.xlsx, 《三国演义》第一批修订内容.xlsx, 《三国演义》第一批result_wer.xlsx (referenciados por nombre, sin URL directa en la informacion disponible)
