# SaarAI/AfriqueQwen3.5-4B-mlg-sft

## Resumen

AfriqueQwen3.5-4B-mlg-sft es un ajuste fino supervisado (SFT) de parametros completos sobre el modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por SaarAI para mejorar el rendimiento en malgache (mg). Se trata del primer modelo de malgache de esta serie de adaptaciones africanas, entrenado con LLaMA-Factory y publicado bajo licencia CC-BY-4.0. El modelo resuelve el problema de la baja calidad de los modelos multilingues genericos en malgache, un idioma de bajos recursos con escasa representacion en los corpus de preentrenamiento.

Con 4.539 millones de parametros, el modelo hereda la arquitectura Qwen3.5 del modelo base, incluyendo capacidades de procesamiento de imagen-texto (image-text-to-text) segun los tags del repositorio. El entrenamiento se realizo sobre el dataset SaarAI/mlg-post-training con 576.271 filas de entrenamiento, cubriendo tareas de traduccion en-mlg, respuesta a preguntas, seguimiento de instrucciones, generacion de texto y chat, entre otras.

El checkpoint publicado corresponde al paso 35.000 (epoca 1,94 de 3 planificadas), seleccionado por tener la menor perdida de evaluacion (0,8970) frente a los pesos finales sobreajustados. Los resultados en benchmarks muestran mejoras notables respecto al modelo base, especialmente en Belebele (+26,1 puntos) y Global MMLU malgache (+15,1 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con capacidades image-text-to-text |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (cutoff de entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bf16 puro) |
| Idiomas soportados | malgache (mg), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer decoder-only con capacidades multimodales (image-text-to-text) segun los tags del repositorio. El ajuste fino fue de parametros completos (full-finetune) en una sola GPU H100 de 80GB, con pesos en bf16 puro, optimizador AdamW de 8 bits y kernels Liger, sin DeepSpeed. Se utilizo la plantilla `qwen3_5_nothink` con longitud de corte de 4096 tokens y lotes agrupados por longitud.

El entrenamiento uso una tasa de aprendizaje de 1e-5 con programacion coseno sobre 3 epocas y un 3% de calentamiento, con tamano de lote efectivo de 32 (16 x 2 de acumulacion de gradientes). Se planificaron 54.027 pasos (18.009 por epoca) con una duracion total de 24,6 horas. El dataset de entrenamiento fue SaarAI/mlg-post-training con 576.271 filas de entrenamiento (sin muestreo) y 2.000 filas de validacion. Las tareas principales son traduccion en<->mlg (unas 223.000 filas), respuesta a preguntas, seguimiento de instrucciones, continuacion de texto y chat; las tareas secundarias incluyen generacion, titulos, articulos, poemas, resumen, chat de codigo, dialogo, simplificacion de texto, vinculacion de eventos, identificacion de parafrasis, razonamiento matematico, clasificacion de sentimiento y tema, etiquetado POS y NER. No se filtraron las licencias de las fuentes (uso de investigacion).

## Capacidades

- Generacion de texto y conversacion multi-turno en malgache e ingles.
- Traduccion bidireccional en<->mlg con mejoras medibles en BLEU y chrF.
- Respuesta a preguntas y comprension lectora (Belebele, SIB).
- Razonamiento en dominios STEM, humanidades, ciencias sociales y otros (Global MMLU).
- Seguimiento de instrucciones y continuacion de texto.
- Generacion de titulos, articulos y poemas.
- Resumen de texto y simplificacion.
- Dialogo y chat de codigo.
- Razonamiento matematico basico.
- Clasificacion de sentimiento y tema, etiquetado POS y NER.
- Capacidades multimodales image-text-to-text (heredadas del modelo base, segun tags).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la plantilla de entrenamiento es `qwen3_5_nothink`, es decir, thinking deshabilitado durante el ajuste.

## Casos de uso

- Traduccion automatica en produccion en<->mlg: el modelo mejora el BLEU de 20,7 a 24,7 en mlg->en y de 13,7 a 15,5 en en->mlg respecto al base, por lo que es adecuado para pipelines de localizacion de contenido hacia malgache con revision humana.
- Atencion al cliente en malgache: puede gestionar conversaciones multi-turno con contexto de hasta 4096 tokens, suficiente para historiales de soporte tipicos, y responde en el idioma del usuario.
- Generacion de contenido editorial: produccion de titulos, articulos y poemas en malgache para medios digitales o editoriales, aprovechando las tareas de generacion incluidas en el entrenamiento.
- Resumen de documentos: sintesis de textos largos en malgache o ingles, util para boletines, informes y actas, con la ventaja de un modelo de 4B que cabe en hardware modesto.
- Educacion y tutoria: respuesta a preguntas de conocimiento general y razonamiento STEM (43,9 en Global MMLU STEM malgache), adecuado para asistentes de estudio en entornos con recursos limitados.
- Procesamiento de lenguaje natural para investigacion: etiquetado POS, NER, clasificacion de sentimiento y tema, e identificacion de parafrasis en malgache, tareas para las que escasean modelos especializados.
- Moderacion y analisis de contenido: clasificacion de tema y sentimiento en textos en malgache para plataformas que operan en Madagascar.

## Benchmarks y rendimiento

Resultados de lm-eval 0.4.13 en tareas de malgache, plantilla de chat, thinking deshabilitado, maximo 512 tokens nuevos, semilla 42. Tareas AfroBench (Belebele, SIB, NTREX) solo con prompt 1.

| Tarea | Metrica | Items | Base | Este modelo | Diferencia |
|---|---|---:|---:|---:|---:|
| belebele_plt_prompt_1 | acc | 900 | 48,2 | 74,3 | +26,1 |
| sib_plt_prompt_1 | acc | 204 | 77,5 | 77,0 | -0,5 |
| global_mmlu_full_mg | acc | 14.042 | 31,9 | 46,9 | +15,1 |
| global_mmlu_full_mg_stem | acc | 3.153 | 24,2 | 43,9 | +19,7 |
| global_mmlu_full_mg_humanities | acc | 4.705 | 33,1 | 41,1 | +7,9 |
| global_mmlu_full_mg_social_sciences | acc | 3.077 | 34,3 | 52,0 | +17,7 |
| global_mmlu_full_mg_other | acc | 3.107 | 35,3 | 53,8 | +18,6 |
| global_piqa_parallel_cloze_plt_latn | acc | 103 | 33,0 | 32,0 | -1,0 |
| global_piqa_nonparallel_cloze_plt_latn | acc | 100 | 56,0 | 56,0 | +0,0 |
| ntrex_eng_Latn-mlg_Latn_prompt_1 | BLEU | 1.997 | 13,7 | 15,5 | +1,8 |
| ntrex_eng_Latn-mlg_Latn_prompt_1 | chrF | 1.997 | 49,0 | 50,6 | +1,6 |
| ntrex_mlg_Latn-eng_Latn_prompt_1 | BLEU | 1.997 | 20,7 | 24,7 | +4,0 |
| ntrex_mlg_Latn-eng_Latn_prompt_1 | chrF | 1.997 | 47,4 | 51,2 | +3,7 |

Precision media sobre 5 tareas (Belebele, SIB, Global MMLU completo y los dos conjuntos Global PIQA): base 49,3, este modelo 57,3 (+7,9 puntos). Los resultados de AfroBench solo con prompt 1 no son comparables con la tabla de clasificacion de AfroBench, que promedia varios prompts. FLORES no se ejecuto por estar el dataset restringido en Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de ~4,5B parametros: en bf16 requiere aproximadamente 9-10 GB de VRAM solo para pesos; en cuantizacion de 8 bits unos 5-6 GB; en 4 bits unos 3-4 GB (estimaciones genericas, no confirmadas por el autor).
- GPU de entrenamiento: 1x H100 80GB (documentado por el autor).
- GPU recomendadas para inferencia: no documentadas por el autor. Por tamano, una RTX 4090 (24 GB) o A100 40GB serian suficientes en bf16; GPU consumer de 8-12 GB requeririan cuantizacion.
- Cabe en GPU consumer: previsiblemente si, con cuantizacion, en tarjetas con 6 GB o mas (no confirmado por el autor).
- Opciones de despliegue: transformers (libreria declarada); compatible con endpoints (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriqueQwen3.5-4B-mlg-sft (este) | 4.539 M | no disponible (entrenado a 4096) | SFT malgache sobre Qwen3.5 | CC-BY-4.0 | Hugging Face |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (base) | ~4.539 M (heredado) | no disponible | Instruct multilingue 50 idiomas africanos | no disponible | Hugging Face |
| AfriqueQwen3.5-4B-kin-sft-v3 (misma serie) | ~4.539 M (heredado) | no disponible | SFT kinyarwanda | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en las mismas tareas: la serie kinyarwanda, amharica y zulu se evaluo en un conjunto distinto (AfriMGSM, AfriMMLU, AfriXNLI, InjongoIntent, MasakhaPOS) sin version en malgache, por lo que sus medias no son comparables. El modelo base si se compara directamente en la tabla de benchmarks de esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. El entrenamiento no filtro las licencias de las fuentes (uso de investigacion), lo que puede introducir sesgos y restricciones de los datasets originales.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad especificas.
- Sobreajuste: el checkpoint publicado es el paso 35.000 (epoca 1,94); los pesos posteriores mostraron aumento de la perdida de evaluacion (0,9167-0,9183) mientras la perdida de entrenamiento seguia bajando.
- Limitaciones de contexto: la longitud de contexto nativa no esta documentada; el entrenamiento uso un corte de 4096 tokens. Entradas mas largas pueden degradar el rendimiento.
- Limitaciones de idioma: solo malgache e ingles declarados; el rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el autor advierte que las licencias de los datasets fuente no se filtraron y deben verificarse antes de cualquier uso comercial.
- Solapamiento potencial de benchmarks no verificado: los datos de entrenamiento incluyen sib200 (681 filas) y aya_PIQA_T (9.920 filas), lo que podria inflar los resultados en SIB y PIQA.
- Comparabilidad de benchmarks: los resultados de AfroBench solo usan prompt 1 y no son comparables con la tabla de clasificacion de AfroBench.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso; thinking deshabilitado en la plantilla de entrenamiento.
- Solo 197 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-mlg-sft
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Modelo hermano (kinyarwanda): https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-kin-sft-v3
- LLaMA-Factory (repositorio de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Dataset de entrenamiento: SaarAI/mlg-post-training (referenciado en la model card; no se proporciona URL directa)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
