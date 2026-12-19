# techniquea2z/omniasr-ctc-1b-v2-kreyol

## Resumen

Omniasr-ctc-1b-v2-kreyol es un conjunto de adaptadores LoRA para reconocimiento automático del habla (ASR) en criollo haitiano (kreyòl), desarrollado por el usuario techniquea2z sobre el modelo base hf-audio/omniasr-ctc-1b-v2 de Meta (arquitectura Omnilingual ASR, licencia Apache 2.0). No es un modelo independiente: los pesos base no se modifican ni se incluyen en el repositorio, que solo contiene el adaptador (`adapter.safetensors`) y un `model.json` con la lista de letras, la configuración LoRA y el historial de validación.

El adaptador añade LoRA de rango 32 y alpha 64 sobre las capas de atención y feed-forward de los 48 bloques del encoder, además de una capa de salida específica de 28 clases para el alfabeto kreyòl (clase 0 = blank CTC, clase 1 = separador de palabra). El entrenamiento se realizó sobre 45,0 horas y 33.730 clips en dos pasadas, combinando 36,2 horas de Radio Haïti-Inter (transcritas por el modelo de los autores del corpus) y 8,9 horas de CMU Haitian Creole speech data (transcritas por personas).

Su relevancia radica en que el criollo haitiano es un idioma con recursos ASR muy limitados; este adaptador ofrece una vía de bajo coste (0,1 GB de pesos) para añadir reconocimiento de voz en kreyòl a un modelo multilingüe existente, con WER de 10,5% en lectura de prompts y 16,8% en emisión de radio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer CTC (base Omnilingual ASR) con adaptadores LoRA en atención y feed-forward de 48 bloques + capa de salida de 28 clases |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 32 y alpha 64; los pesos base de 1B no se incluyen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato de adaptador LoRA en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Criollo haitiano (ht / kreyòl) |
| Licencia | other (see-model-card); base Apache 2.0; datos CMU con copyright 2010; Radio Haïti-Inter con posible CC BY 4.0 o CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (adaptador LoRA, no PEFT; cada adaptador `b @ a` escalado por `alpha / rank` se suma a la capa base) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer con salida CTC (Connectionist Temporal Classification) de aproximadamente 1.000 millones de parámetros, parte de la familia Omnilingual ASR de Meta. El adaptador añade LoRA de rango 32 y alpha 64 a las capas de atención y feed-forward de los 48 bloques del encoder, y sustituye la capa de salida del modelo base por una capa de 28 clases adaptada al alfabeto kreyòl. El formato no es PEFT estándar: cada adaptador se aplica como `b @ a` escalado por `alpha / rank` sobre la capa base correspondiente.

El entrenamiento utilizó 45,0 horas de audio en 33.730 clips, con 2 pasadas y selección del checkpoint con mejor puntuación de validación. La composición del dataset fue: 36,2 horas de Radio Haïti-Inter (Havard et al., 2025), transcritas automáticamente por el modelo de los autores del corpus, y 8,9 horas de CMU Haitian Creole speech data, transcritas manualmente. Se eliminaron los clips de entrenamiento de CMU que repetían el texto de un clip de test, y ningún clip de test fue usado en entrenamiento. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento automático del habla en criollo haitiano (kreyòl) a partir de audio.
- Salida en minúsculas, sin puntuación ni dígitos.
- Decodificación CTC con clase blank (clase 0) y separador de palabra (clase 1).
- Adaptación ligera sobre un modelo base multilingüe de 1B mediante LoRA, sin modificar los pesos originales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento.
- Capacidad multilingüe limitada al criollo haitiano; los pasajes en francés se transcriben con ortografía kreyòl.

## Casos de uso

- Transcripción de emisiones de radio en criollo haitiano: el modelo está entrenado mayoritariamente con Radio Haïti-Inter (36,2 de 45 horas), por lo que es adecuado para transcribir boletines y programas de radio con un WER de referencia del 16,8% en ese dominio.
- Subtitulado y archivado de contenido audiovisual en kreyòl: permite generar transcripciones en minúsculas sin puntuación que después pueden postprocesarse para añadir puntuación y mayúsculas.
- Sistemas de atención al ciudadano en Haití: integrado en un pipeline ASR + NLU, puede transcribir consultas habladas en kreyòl para su clasificación posterior, aunque la ausencia de puntuación y dígitos limita la extracción de entidades numéricas.
- Investigación lingüística y creación de corpus: el adaptador facilita la transcripción de grabaciones de campo en kreyòl para construir datasets anotados, con la cautela de que los nombres propios suelen aparecer mal escritos.
- Evaluación comparativa de ASR de bajos recursos: sirve como referencia reproducible (WER 10,5% en CMU, 16,8% en radio) para comparar con otros adaptadores o modelos en criollo haitiano.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un base de 1B, puede cargarse sobre el modelo base en una GPU consumer y ajustarse a dominios específicos con LoRA adicionales.

## Benchmarks y rendimiento

| Conjunto de test | Referencias escritas por | Clips | WER | Tasa de error de letras |
|---|---|---|---|---|
| CMU Haitian Creole speech (prompts leídos) | personas | 399 | 10,5% | 2,4% |
| Radio Haïti-Inter (emisión) | modelo de los autores del corpus | 400 | 16,8% | 4,9% |
| Habla natural (Zilora) | personas | 30 | 27,6% | 5,5% |

Notas: el texto se compara en minúsculas y sin puntuación. La puntuación de Radio Haïti-Inter mide acuerdo con otro modelo, no precisión real. El conjunto de habla natural es demasiado pequeño para dar una cifra firme. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,1 GB y el modelo base es de 1B parámetros, por lo que en fp16 requeriría aproximadamente 2 GB de VRAM más overhead de activaciones y audio.
- GPU recomendadas: no disponible en la documentación; por tamaño del base (1B), cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en fp16 (estimación no confirmada por el autor).
- Opciones de despliegue: no disponible; al ser un adaptador LoRA no PEFT sobre un modelo CTC, requiere cargar el base hf-audio/omniasr-ctc-1b-v2 y aplicar manualmente los adaptadores (`b @ a` escalado por `alpha / rank`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER criollo haitiano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| techniquea2z/omniasr-ctc-1b-v2-kreyol | Base 1B + LoRA r32 | No disponible | 10,5% (CMU), 16,8% (radio) | other (see-model-card) | Hugging Face |
| hf-audio/omniasr-ctc-1b-v2 (base) | 1B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos ASR en kreyòl | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada. El único punto de comparación directo es el modelo base, que no incluye la capa de salida kreyòl ni los adaptadores LoRA y cuyo rendimiento en criollo haitiano no se documenta.

## Limitaciones y advertencias

- La salida es siempre en minúsculas, sin puntuación ni dígitos, lo que limita su uso directo en producción sin postprocesado.
- Los pasajes en francés se transcriben con ortografía kreyòl, lo que puede generar errores en contenido bilingüe.
- Los nombres de personas y lugares suelen aparecer mal escritos.
- La mayor parte del entrenamiento proviene de una sola emisora de radio (Radio Haïti-Inter), por lo que otros acentos y grabaciones de baja calidad pueden obtener peores resultados.
- El WER de Radio Haïti-Inter (16,8%) mide acuerdo con el modelo de los autores del corpus, no precisión frente a transcripción humana.
- El conjunto de habla natural (Zilora) tiene solo 30 clips, insuficiente para una estimación firme (27,6% WER).
- Restricciones de licencia: la licencia del adaptador es "other (see-model-card)"; los datos de CMU tienen copyright 2010 y CMU no respalda este modelo; Radio Haïti-Inter figura como CC BY 4.0 en la página del dataset pero como CC BY-NC-SA 4.0 en el paper (LREC 2026), lo que puede restringir el uso comercial. Verificar los términos aplicables antes de cualquier uso comercial.
- El adaptador no está en formato PEFT estándar, lo que exige una carga manual de los pesos LoRA sobre el modelo base.
- El modelo base no se incluye en el repositorio; es necesario descargarlo por separado (revisión `9e5b822c`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/techniquea2z/omniasr-ctc-1b-v2-kreyol
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-1b-v2
- Dataset Radio Haïti-Inter: https://doi.org/10.5281/zenodo.17818122
- Paper Radio Haïti-Inter (LREC 2026): https://aclanthology.org/2026.lrec-1.241/
