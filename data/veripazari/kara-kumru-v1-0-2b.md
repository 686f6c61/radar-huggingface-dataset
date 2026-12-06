# veripazari/Kara-Kumru-v1.0-2B

## Resumen

Kara-Kumru-v1.0-2B es un ajuste fino (fine-tuning) del modelo turco vngrs-ai/Kumru-2B, un transformer decoder-only de aproximadamente 2.375 millones de parametros. Lo desarrolla originalmente AlicanKiraz0 y esta archivado en el repositorio de VeriPazari (veripazari) con el objetivo de contribuir al ecosistema de IA en lengua turca. El modelo esta especializado en tareas de comprension del turco: respuesta a preguntas, resumen y traduccion, manteniendo el soporte bilingue turco-ingles.

Su relevancia radica en que, con solo 2B de parametros, declara superar en el benchmark turco Cetvel a modelos mucho mayores como Llama-3.3-70B-Instruct (37.56 frente a 36.25 de media), y alcanza los mejores resultados de QA y resumen de toda la tabla. Esto lo posiciona como una opcion atractiva para despliegue en el borde (edge) o en una unica GPU de consumo, donde modelos de 70B no caben.

La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 4.8 GB en formato safetensors y esta pensado para integrarse con la libreria transformers y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 2.375.138.304 (aprox. 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona GGUF para llama.cpp/Ollama, pero no detalla variantes) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de vngrs-ai/Kumru-2B, un transformer decoder-only de unos 2B de parametros entrenado para turco. Sobre esa base se aplica un ajuste fino supervisado orientado a tareas de comprension y generacion en turco, segun indica la model card. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset (la model card solo indica "custom") ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no reside en la arquitectura, sino en el ajuste: el autor reporta mejoras notables en tareas concretas como TQuAD (+11.27 F1), xquad_tr (+7.81 F1) y wmt-tr-en-prompt (+4.42 BLEU) respecto al modelo base. Tambien se menciona compatibilidad con text-generation-inference y con endpoints, lo que facilita su despliegue como servicio. No se han publicado detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones internas.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con plantilla de chat (apply_chat_template).
- Respuesta a preguntas (QA) sobre contexto, con resultados destacados en TQuAD y xquad_tr.
- Resumen extractivo y abstractivo en turco (mlsum_tr, wiki_lingua_tr, tr-wikihow-summ).
- Traduccion turco-ingles (tarea wmt-tr-en-prompt).
- Razonamiento de opcion multiple (MCQA) y comprension de lectura (belebele_tr, xcopa_tr).
- Inferencia de lenguaje natural (NLI) y clasificacion de texto (analisis de sentimiento, deteccion de ofensas, ironytr).
- Correccion gramatical y de errores (gecturk_generation).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno y responder preguntas frecuentes con la plantilla de chat, aprovechando su buen rendimiento en QA. Es adecuado por su tamano reducido, que permite desplegarlo en una sola GPU.
- Resumen automatico de documentos turcos: articulos de noticias (mlsum_tr), guias (tr-wikihow-summ) y articulos de Wikipedia (wiki_lingua_tr) pueden resumirse con el modelo, que declara el mejor SUM del leaderboard Cetvel.
- Traduccion turco-ingles en pipelines ligeros: para traduccion de textos cortos o de soporte, el modelo ofrece BLEU de 10.58 en wmt-tr-en-prompt, util en entornos con recursos limitados.
- Correccion gramatical y de estilo: con GEC de 64.96, puede integrarse en herramientas de edicion de textos turcos para detectar y corregir errores.
- Clasificacion y moderacion de contenido: las tareas de offenseval_tr (79.71) y deteccion de ironia permiten usarlo en filtros de comentarios o moderacion de foros en turco.
- Despliegue en el borde (edge): al caber en una GPU de consumo o incluso en un Mac Mini, es apto para asistentes locales sin conexion, prototipos y demos interactivas.
- Educacion y tutoria: respuesta a preguntas de comprension lectora (TQuAD, xquad_tr) para generar preguntas y respuestas sobre textos academicos en turco.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark Cetvel Turkish LLM Benchmark (no verificados de forma independiente):

| Metrica | Kara-Kumru-v1.0-2B | Llama-3.3-70B | Kumru-2B (base) | Delta vs base |
|---|---:|---:|---:|---:|
| Media (Average) | 37.56 | 36.25 | 31.98 | +5.58 |
| QA | 32.54 | 23.97 | 6.50 | +26.04 |
| SUM | 32.55 | 18.15 | 18.67 | +13.88 |
| MT | 10.58 | 19.99 | 7.10 | +3.48 |
| GEC | 64.96 | 30.10 | 66.34 | -1.38 |
| MCQA | 42.02 | 60.70 | 39.69 | +2.33 |
| NLI | 33.86 | 37.10 | 37.97 | -4.11 |
| TC | 46.39 | 63.73 | 47.57 | -1.18 |

Desglose por tarea (seleccion de las mas relevantes):

| Tarea | Metrica | Base | Kara-Kumru | Delta |
|---|---|---:|---:|---:|
| tquad | f1 | 39.38 | 50.66 | +11.27 |
| xquad_tr | f1 | 31.46 | 39.27 | +7.81 |
| wmt-tr-en-prompt | bleu | 6.17 | 10.58 | +4.42 |
| xfact_tr | acc_norm | 40.83 | 44.38 | +3.55 |
| mkqa_tr | f1 | 5.29 | 7.70 | +2.41 |
| tr-wikihow-summ | rouge1 | 25.18 | 26.84 | +1.67 |
| wiki_lingua_tr | rouge1 | 24.44 | 26.04 | +1.60 |
| mlsum_tr | rouge1 | 42.11 | 43.55 | +1.44 |
| exams_tr | acc_norm | 31.55 | 32.57 | +1.02 |
| nli_tr | acc | 35.31 | 33.86 | -1.46 |
| xcopa_tr | acc | 63.20 | 61.60 | -1.60 |
| gecturk_generation | exact_match | 68.39 | 64.96 | -3.43 |
| belebele_tr | acc_norm | 29.22 | 25.78 | -3.44 |
| news_cat | acc_norm | 38.80 | 32.40 | -6.40 |

Posicion en el leaderboard Cetvel segun el autor: primero Kumru-7B (41.58), segundo Kara-Kumru-v1.0-2B (37.56), tercero Llama-3.3-70B-Instruct (36.25), cuarto Kumru-2B (31.98).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4.8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 6-8 GB en total).
- En cuantizacion de 8 bits: alrededor de 2.5-3 GB de VRAM.
- En cuantizacion de 4 bits (si se genera GGUF): alrededor de 1.5-2 GB.
- GPU recomendadas: NVIDIA RTX 3060/4060 (12 GB o 8 GB), RTX 4090, A100 o H100 para mayor throughput. Cabe en GPUs de consumo de gama media.
- Despliegue: transformers (ejemplo oficial con AutoModelForCausalLM), text-generation-inference (TGI), llama.cpp u Ollama si se dispone de version GGUF. La model card menciona Ollama, aunque no se confirma que exista el artefacto publicado.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tambien puede ejecutarse en Mac Mini o dispositivos moviles segun el autor, aunque sin datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media Cetvel | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Kara-Kumru-v1.0-2B | 2B | no disponible | 37.56 | Apache 2.0 | Hugging Face (veripazari) |
| vngrs-ai/Kumru-2B (base) | 2B | no disponible | 31.98 | no disponible en la informacion | Hugging Face |
| Kumru-7B | 7B | no disponible | 41.58 | no disponible en la informacion | Hugging Face |
| Llama-3.3-70B-Instruct | 70B | no disponible | 36.25 | Llama 3.3 Community License | Hugging Face |

La comparativa se limita a los modelos presentes en el leaderboard Cetvel citado por el autor. No se dispone de datos comparativos con otros modelos turcos especializados fuera de esa tabla.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El rendimiento en tareas distintas a QA y resumen es desigual: en news_cat cae 6.40 puntos respecto al base y en belebele_tr 3.44 puntos, lo que sugiere degradacion en ciertas tareas de comprension.
- El modelo esta especializado en turco; su rendimiento en ingles no se detalla y podria ser limitado pese a declarar soporte bilingue.
- La longitud de contexto no se especifica, lo que dificulta planificar su uso en documentos largos.
- No se documenta el dataset de ajuste fino, por lo que no puede evaluarse el riesgo de sesgos ni de contaminacion de datos.
- Riesgo de alucinacion inherente a los modelos generativos de 2B, especialmente en preguntas factuales fuera del dominio de entrenamiento.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base vngrs-ai/Kumru-2B antes de un uso comercial, ya que no se detalla en la informacion disponible.
- El modelo esta archivado por VeriPazari; el repositorio original es de AlicanKiraz0, por lo que la trazabilidad de actualizaciones puede depender del autor original.
- No hay evidencia de soporte de tool calling ni de modo de razonamiento extendido, por lo que no es adecuado para pipelines de agentes complejos sin validacion previa.

## Enlaces

- Modelo en Hugging Face (archivo VeriPazari): https://huggingface.co/veripazari/Kara-Kumru-v1.0-2B
- Repositorio original del autor: https://huggingface.co/AlicanKiraz0/Kara-Kumru-v1.0-2B
- Modelo base: https://huggingface.co/vngrs-ai/Kumru-2B
- Benchmark Cetvel: https://github.com/vngrs-ai/cetvel
- Plataforma VeriPazari: https://veripazari.com.tr
