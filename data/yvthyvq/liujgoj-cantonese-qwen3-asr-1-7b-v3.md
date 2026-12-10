# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 es un modelo de reconocimiento automatico del habla (ASR) especializado en cantonés, desarrollado por el usuario Yvthyvq mediante un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B del equipo Qwen. Su particularidad es que no transcribe el cantonés a caracteres chinos, sino que lo convierte directamente a la ortografia romanizada Liujgoj (una variante de romanizacion del cantonés), lo que lo hace util para tareas de transliteracion fonetica, linguistica computacional y preservacion de la pronunciacion cantonesa.

El modelo cuenta con aproximadamente 2.038 millones de parametros (2,03 mil millones) almacenados en formato safetensors, con un repositorio de 4,1 GB. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y esta pensado para los idiomas chino (zh) y cantonés (yue). Aunque no se han publicado resultados de benchmarks comparativos amplios, el autor reporta un WER del 14,72% (precision del 85,28%) sobre un conjunto de prueba de 1.013 audios de la obra «Lu Ding Ji» del corpus CanCLID/zoengjyutgaai.

Su relevancia actual radica en que aborda una tarea poco cubierta por los modelos ASR generalistas: la transcripcion fonetica romanizada del cantonés, un idioma con escasa representacion en herramientas de voz de codigo abierto. El modelo es de nicho, con cero descargas y cero likes en el momento de la consulta, y su model card esta redactada principalmente en cantonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-ASR), ajuste fino completo |
| Parametros totales | 2.038.052.480 (aprox. 2,04 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | zh, yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un modelo de reconocimiento automatico del habla de la familia Qwen3, y se ha sometido a un ajuste fino de todos los parametros (full fine-tuning) durante 3 epocas. El conjunto de entrenamiento consta de aproximadamente 55.231 pares de audio y transcripcion romanizada en Liujgoj, equivalentes a unas 52 horas de voz cantonesa. Los datos provienen de corpus de dialogo cantones extraidos de peliculas y series, limpiados y transliterados a la ortografia Liujgoj, segun los datasets acreditados por el autor (ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj, ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj, ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj y ZoengjYvthgaaij-Lukhdingrgei-Liujgoj, este ultimo sin incluir el contenido de test).

No se documenta en la informacion disponible el numero total de tokens de audio procesados, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la adaptacion del decodificador ASR para emitir directamente romanizacion Liujgoj en lugar de caracteres chinos, lo que exige que el modelo aprenda la correspondencia fonema-grafema de esa ortografia concreta. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de voz cantonesa a texto romanizado en ortografia Liujgoj (no a caracteres chinos).
- Reconocimiento automatico del habla (pipeline automatic-speech-recognition).
- Soporte de los idiomas chino (zh) y cantonés (yue).
- Salida fonetica romanizada util para estudios de pronunciacion y transliteracion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla del propio ASR.
- Capacidad multilingue limitada a los idiomas declarados (zh, yue).

## Casos de uso

- Transliteracion fonetica de material audiovisual cantones: el modelo convierte dialogos de peliculas o series a romanizacion Liujgoj, lo que facilita la busqueda fonetica y el analisis linguistico sin depender de la escritura china.
- Investigacion linguistica del cantonés: permite generar corpus romanizados de forma automatica para estudios de fonologia, tono y variacion dialectal, partiendo de grabaciones reales.
- Preservacion y ensenanza del cantonés: util para crear materiales didacticos que muestren la pronunciacion romanizada junto al audio, apoyando a estudiantes que no dominan los caracteres chinos.
- Generacion de subtitulos foneticos: integrable en flujos de postproduccion para producir subtitulos en Liujgoj de contenido cantones, con un WER reportado del 14,72%.
- Sistemas de busqueda por pronunciacion: al emitir romanizacion, el modelo permite indexar audio cantones por como suena, no por como se escribe, habilitando busquedas foneticas en archivos de audio.
- Analisis de dialectos y comparacion de corpus: sirve para transcribir entrevistas o grabaciones de campo en cantonés y comparar la salida romanizada con transcripciones manuales para validar la calidad del reconocimiento.
- Prototipado de asistentes de voz para comunidades cantonesas: aunque el modelo no esta orientado a dialogo, su salida romanizada puede alimentar etapas posteriores de procesamiento del lenguaje.

## Benchmarks y rendimiento

El autor reporta resultados sobre un conjunto de prueba de 1.013 audios de la obra «Lu Ding Ji» del corpus CanCLID/zoengjyutgaai:

| Metrica | Valor |
|---|---|
| Total de palabras de referencia (N) | 16.842 |
| Palabras correctas (C) | 14.769 |
| Sustituciones (S) | 1.728 |
| Omisiones (D) | 345 |
| Inserciones (I) | 406 |
| WER global | 14,72% |
| Precision global | 85,28% |

El autor senala que parte del WER proviene de la segmentacion de palabras y muestra ejemplos de lineas con WER del 23,53% y del 46,15%, lo que indica variabilidad considerable segun el fragmento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de aproximadamente 4,1 GB en el repositorio, se estima un consumo en torno a 4-5 GB en precision completa (fp16/bf16) para los pesos, mas memoria adicional para el procesamiento de audio y el contexto.
- GPU recomendadas: una GPU consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) deberia ser suficiente para inferencia en fp16; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en fp16; con cuantizacion a 8 bits o 4 bits podria reducirse el requisito, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo safetensors con pipeline automatic-speech-recognition, seria desplegable mediante frameworks de inferencia compatibles con Transformers, aunque no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 | 2,04 B | no disponible | zh, yue | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B (base) | 1,7 B (nominal) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper large-v3 (referencia ASR generalista) | 1,55 B | 30 s de audio | multilingue | MIT | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad. El modelo base Qwen3-ASR-1.7B es el referente directo, y Whisper large-v3 se incluye como alternativa ASR generalista ampliamente usada, si bien no esta especializada en romanizacion cantonesa.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay validacion externa de su calidad.
- El WER del 14,72% se ha medido sobre un unico conjunto de prueba (1.013 audios de una obra concreta) y muestra alta variabilidad por linea (hasta 46,15% en un ejemplo), por lo que la precision en otros dominios o acentos puede degradarse.
- La salida es romanizacion Liujgoj, no caracteres chinos; no es adecuado para tareas que requieran texto en escritura china estandar.
- Riesgo de alucinacion y de errores de segmentacion de palabras, que el propio autor reconoce como fuente parcial del WER.
- Idiomas limitados a chino y cantonés; no se documenta soporte de otros idiomas ni de cambio de codigo.
- No se documentan sesgos conocidos, pero el entrenamiento con dialogos de peliculas y series puede introducir sesgos de dominio (registro coloquial, vocabulario cinematografico).
- Licencia Apache 2.0 permite uso comercial, pero el autor solicita citar el modelo base Qwen3-ASR-1.7B; conviene verificar las condiciones del corpus de origen (CanCLID y datasets del autor) para usos derivados.
- No se documentan opciones de cuantizacion ni soporte confirmado en frameworks de inferencia de alto rendimiento, lo que puede complicar el despliegue en produccion.
- La model card esta redactada principalmente en cantonés, lo que puede dificultar su evaluacion por parte de equipos no familiarizados con el idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Corpus de referencia CanCLID/zoengjyutgaai: no disponible (mencionado en la model card sin enlace directo)
- Dataset Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj
- Dataset Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj
- Dataset Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj
- Dataset Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj: https://huggingface.co/datasets/Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj
