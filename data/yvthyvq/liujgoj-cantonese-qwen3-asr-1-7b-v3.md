# Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3

## Resumen

Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 es un modelo de reconocimiento automatico del habla (ASR) especializado en cantonés, desarrollado por el usuario Yvthyvq mediante un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-ASR-1.7B. Su particularidad principal es que no transcribe el cantonés a caracteres chinos, sino a una ortografía romanizada propia denominada "Liujgoj" (romanizacion de cantonés basada en el sistema de romanizacion del autor). El modelo resuelve el problema de generar transcripciones foneticas legibles y procesables en texto plano para audio en cantonés, algo poco cubierto por los ASR multilingues genericos.

El modelo cuenta con aproximadamente 2.038 millones de parametros (2.038.052.480 segun los metadatos del Hub, es decir, unos 2,04 mil millones), un tamano de repositorio de 4,1 GB y pesos en formato safetensors. Se entrenó sobre unas 55.231 parejas de audio-transcripcion en cantonés (aproximadamente 52 horas de audio) durante 3 epocas, empleando el script `qwen3_asr_sft.py`. Su relevancia actual radica en que ofrece un punto de partida abierto (licencia Apache 2.0) para pipelines de ASR en cantonés con salida romanizada, un nicho con escasa oferta de modelos publicos.

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos del Hub; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3-ASR-1.7B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 2.038.052.480 (~2,04 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Chino (zh) y cantonés (yue); salida en ortografía romanizada Liujgoj |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta (tipo de transformer, mecanismo de atencion, capas, cabezas) no se detalla en la informacion proporcionada; el modelo hereda la arquitectura del base Qwen/Qwen3-ASR-1.7B, orientado a reconocimiento automatico del habla. El ajuste fue de parametros completos (full fine-tuning), no un adaptador LoRA, lo que implica que todos los pesos del modelo base fueron actualizados.

El entrenamiento se realizo sobre aproximadamente 55.231 pares de audio y transcripcion romanizada en cantonés, con un total de unas 52 horas de audio, durante 3 epocas, mediante el script `qwen3_asr_sft.py`. Los datos provienen de corpus propios del autor (varios datasets de peliculas y series en cantonés limpiados y transliterados a la ortografia Liujgoj) y de un corpus de dialogo cantonés de multiples peliculas. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible. El autor advierte que parte del error (WER) proviene de la segmentacion de palabras (tokenizacion) al evaluar la salida romanizada.

## Capacidades

- Reconocimiento automatico del habla en cantonés con salida en ortografía romanizada Liujgoj.
- Transcripcion de audio en chino (zh) y cantonés (yue), segun los idiomas declarados.
- Generacion de texto a partir de audio en un solo paso (pipeline automatic-speech-recognition).
- Salida en texto plano romanizado, adecuada para procesamiento posterior sin dependencia de caracteres chinos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio de salida ni modo de pensamiento (etiquetas think); no disponibles en la informacion proporcionada.
- Capacidad multilingue limitada a chino y cantonés segun los metadatos.

## Casos de uso

- Transcripcion de contenido audiovisual en cantonés: el modelo convierte audio de peliculas, series o videos en texto romanizado, util para subtitulado y archivo de contenido en cantonés con ortografia fonetica uniforme.
- Subsanar la falta de ASR en cantonés: en aplicaciones donde los ASR multilingues genericos confunden cantonés con mandarin, este modelo ofrece transcripcion especifica al dialecto yue.
- Busqueda y recuperacion de audio: al generar transcripciones romanizadas se pueden indexar ficheros de audio y permitir busqueda por texto en pipelines de archivo.
- Procesamiento de dialogos para investigacion linguistica: el corpus de entrenamiento proviene de dialogos de peliculas; el modelo puede transcribir conversaciones y facilitar estudios foneticos sobre cantonés.
- Alimentacion de sistemas de traduccion o TTS: la salida romanizada sirve como entrada intermedia para pipelines que traduzcan o sinteticen voz en cantonés.
- Accesibilidad y documentacion de entrevistas: transcripcion de entrevistas o grabaciones en cantonés para generar actas o notas, con la ventaja de usar un modelo de 2,04 mil millones de parametros desplegable en hardware moderado.
- Validacion de calidad en produccion: uso como segundo ASR para comparar transcripciones y detectar segmentos de baja confianza en pipelines de doble transcripcion.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a evaluaciones de WER sobre audio del corpus CanCLID/zoengjyutgaai:

| Conjunto de prueba | N (palabras estandar) | C (correctas) | S (sustituciones) | D (omisiones) | I (inserciones) | WER | Precision |
|---|---|---|---|---|---|---|---|
| 《鹿鼎记》 (1013 audios) | 16842 | 14769 | 1728 | 345 | 406 | 14,72 % | 85,28 % |
| 《三国演义》 (audio 1) | 4238 | 3942 | 246 | 50 | 35 | 7,81 % | 92,19 % |

El autor indica que parte del WER se debe a la segmentacion de palabras (tokenizacion) al comparar la salida romanizada y muestra ejemplos de lineas concretas con WER por linea del 23,53 % y 46,15 %. No se informan comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; por el tamano del modelo (~2,04 mil millones de parametros, repositorio de 4,1 GB) se puede inferir que en precision completa requiere del orden de 8-10 GB de VRAM, aunque esta cifra no esta publicada por el autor.
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; no se documenta el despliegue en GPU consumer concretas.
- Opciones de despliegue: no se listan vLLM, llama.cpp, Ollama ni TGI en la informacion; el autor referencia los scripts `qwen3_asr_sft.py` (entrenamiento) y `test_inference.py` (inferencia) del ecosistema Qwen3-ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3 | ~2,04 mil millones | No disponible | WER 14,72 % (LDG) / 7,81 % (SGYY) | Apache 2.0 | Hugging Face (103 descargas) |
| Qwen/Qwen3-ASR-1.7B (base) | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros ASR especificos de cantonés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de referencias de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; el modelo se entreno con corpus de peliculas y series, lo que puede sesgar el dominio hacia registro coloquial y dialogos.
- Riesgo de alucinacion: no se cuantifica en la informacion; como todo ASR, puede generar transcripciones inventadas en audio ruidoso o con acentos no vistos.
- Limitaciones de contexto y de idioma: solo se declara soporte de chino y cantonés; la salida se limita a la ortografía romanizada Liujgoj, no a caracteres chinos estandar, y no se indica longitud maxima de audio por inferencia.
- Restricciones de licencia: Apache 2.0, compatible con uso comercial, siempre que se cumplan las condiciones de la licencia (atribucion y aviso de cambios); el autor solicita citar tambien el modelo base Qwen3-ASR.
- Caveat de produccion: el WER del 14,72 % en el conjunto LDG es elevado para aplicaciones sensibles; se recomienda validar sobre audio propio. El autor reconoce que parte del error proviene de la segmentacion de palabras, por lo que la metrica puede no reflejar exactamente la calidad fonetica.
- El modelo no cuenta con likes ni evaluaciones independientes (0 likes, 103 descargas), y la model card esta mayoritariamente en cantonés, lo que dificulta la revision por auditores externos.
- No se publican datos sobre cuantizaciones, por lo que el despliegue en entornos con poca VRAM queda sin guia oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-ASR-1.7B-V3
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Corpus citados en la model card (referencias como texto, sin URL directa): Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj, Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj, Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj, Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj
- Corpus de referencia de evaluacion: CanCLID/zoengjyutgaai (mencionado por nombre, sin URL directa en la informacion)
- Scripts citados: qwen3_asr_sft.py y test_inference.py (sin URL directa en la informacion)
