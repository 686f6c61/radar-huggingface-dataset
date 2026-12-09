# veripazari/Kara-Kumru-v1.0-2B

## Resumen

Kara-Kumru-v1.0-2B es un modelo de lenguaje de 2.375 millones de parametros (2B) especializado en turco, desarrollado originalmente por AlicanKiraz0 y archivado por VeriPazari. Se trata de un fine-tune del modelo base vngrs-ai/Kumru-2B, optimizado especificamente para tareas de comprension del turco: respuesta a preguntas, resumen, traduccion, generacion de texto y conversacion. Su relevancia radica en que, con solo 2B de parametros, supera en la media del benchmark turco Cetvel (37.56) a modelos mucho mayores como Llama-3.3-70B-Instruct (36.25), lo que lo convierte en una opcion atractiva para despliegue en hardware de consumo.

El modelo emplea una arquitectura transformer decoder-only (etiquetada como "mistral" en los tags de Hugging Face) y esta disenado para ejecutarse en una unica GPU de consumo, Mac Mini o incluso dispositivos moviles. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

La ficha se basa en la informacion publicada en el repositorio de Hugging Face y en la model card del autor. Los datos de benchmarks proceden del model-index declarado por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag "mistral") |
| Parametros totales | 2.375.138.304 (2,38B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (mencionado en la model card para llama.cpp/Ollama); otras no disponibles |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF para cuantizacion |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 2.375 millones de parametros, derivado del modelo base vngrs-ai/Kumru-2B mediante fine-tuning supervisado. Los tags de Hugging Face lo etiquetan como "mistral", lo que sugiere que la arquitectura subyacente sigue el diseno de Mistral (atencion con ventana deslizante, posiblemente). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada.

El fine-tuning se ha orientado a tareas especificas del turco: respuesta a preguntas (QA), resumen (SUM), traduccion automatica (MT), correccion gramatical (GEC), comprension lectora de opcion multiple (MCQA), inferencia de lenguaje natural (NLI) y clasificacion de texto (TC). El autor declara mejoras notables en TQuAD (+11,27 F1) y en resumen (+1,67 ROUGE-1 en tr-wikihow-summ), lo que indica un entrenamiento centrado en la comprension y generacion en turco. No se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en turco e ingles con soporte de plantilla de chat (chat template).
- Respuesta a preguntas extractiva y generativa en turco (TQuAD, XQuAD-tr, MKQA-tr).
- Resumen de documentos en turco (WikiLingua-tr, MLSUM-tr, XLSum-tr).
- Traduccion turco-ingles (WMT-tr-en).
- Correccion gramatical y de estilo en turco (GECTurk).
- Comprension lectora de opcion multiple (EXAMS-tr, Belebele-tr).
- Inferencia de lenguaje natural (NLI-tr) y clasificacion de texto (noticias, etiquetado).
- Razonamiento basico y sentido comun (XCOPA-tr, Turkish PLU).
- Soporte de conversacion multi-turno mediante plantilla de chat.
- No se menciona soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo puede gestionar conversaciones multi-turno gracias a su plantilla de chat y su buen rendimiento en QA (32,54 en Cetvel), adecuado para responder preguntas frecuentes y resolver incidencias basicas en centros de soporte turcos.
- Resumen automatico de documentos y noticias: con la mejor puntuacion de resumen del benchmark Cetvel (32,55), es util para generar resumenes de articulos, informes o correos en turco, reduciendo el tiempo de lectura en entornos corporativos.
- Traduccion turco-ingles en entornos con recursos limitados: aunque su MT es modesto (10,58 BLEU), puede emplearse para traduccion de textos internos o pre-traduccion en flujos de trabajo donde no se requiera calidad profesional.
- Correccion gramatical y de estilo: con 64,96 en GEC, puede integrarse en herramientas de edicion de textos en turco para detectar errores ortograficos y gramaticales en articulos, tesis o publicaciones.
- Despliegue en dispositivos de borde (edge): al caber en una unica GPU de consumo, Mac Mini o movil, es adecuado para asistentes locales sin conexion, como aplicaciones de notas o chat offline en turco.
- Clasificacion y moderacion de contenido: su capacidad en NLI y clasificacion de texto permite filtrar comentarios, detectar discurso de odio (OffensEval-tr) o categorizar noticias (news_cat) en plataformas turcas.
- Generacion de contenido educativo: puede emplearse para crear preguntas de examen (EXAMS-tr) o material de estudio en turco, dado su rendimiento en comprension lectora y QA.
- Investigacion en PLN turco: como modelo pequeno y de licencia permisiva, sirve de base para experimentos academicos y fine-tuning adicional en tareas especificas del turco.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark Cetvel Turkish LLM Benchmark (no verificados de forma independiente):

| Metrica | Kara-Kumru-v1.0-2B | Llama-3.3-70B | Kumru-2B (base) | Cambio vs base |
|---|---:|---:|---:|---:|
| Media | 37,56 | 36,25 | 31,98 | +5,58 |
| QA | 32,54 | 23,97 | 6,50 | +26,04 |
| SUM | 32,55 | 18,15 | 18,67 | +13,88 |
| MT | 10,58 | 19,99 | 7,10 | +3,48 |
| GEC | 64,96 | 30,10 | 66,34 | -1,38 |
| MCQA | 42,02 | 60,70 | 39,69 | +2,33 |
| NLI | 33,86 | 37,10 | 37,97 | -4,11 |
| TC | 46,39 | 63,73 | 47,57 | -1,18 |

Resultados detallados por tarea (seleccion):

| Tarea | Metrica | Modelo base | Kara-Kumru | Diferencia |
|---|---|---:|---:|---:|
| tquad | f1 | 39,38 | 50,66 | +11,27 |
| xquad_tr | f1 | 31,46 | 39,27 | +7,81 |
| wmt-tr-en-prompt | bleu | 6,17 | 10,58 | +4,42 |
| xfact_tr | acc_norm | 40,83 | 44,38 | +3,55 |
| mkqa_tr | f1 | 5,29 | 7,70 | +2,41 |
| tr-wikihow-summ | rouge1 | 25,18 | 26,84 | +1,67 |
| wiki_lingua_tr | rouge1 | 24,44 | 26,04 | +1,60 |
| mlsum_tr | rouge1 | 42,11 | 43,55 | +1,44 |
| exams_tr | acc_norm | 31,55 | 32,57 | +1,02 |
| turkish_plu | acc_norm | 47,78 | 48,13 | +0,35 |
| ironytr | acc_norm | 50,00 | 50,00 | 0,00 |
| offenseval_tr | acc_norm | 79,71 | 79,71 | 0,00 |
| sts_tr | acc_norm | 11,75 | 11,75 | 0,00 |
| trclaim19 | acc_norm | 60,10 | 60,10 | 0,00 |
| xlsum_tr | rouge1 | 34,49 | 33,78 | -0,71 |
| nli_tr | acc | 35,31 | 33,86 | -1,46 |
| xcopa_tr | acc | 63,20 | 61,60 | -1,60 |
| gecturk_generation | exact_match | 68,39 | 64,96 | -3,43 |
| belebele_tr | acc_norm | 29,22 | 25,78 | -3,44 |
| news_cat | acc_norm | 38,80 | 32,40 | -6,40 |

Posicion en la tabla de clasificacion Cetvel:

```
#1  Kumru-7B                   41,58  (7B)
#2  Kara-Kumru-v1.0-2B         37,56  (2B)  <- este modelo
#3  Llama-3.3-70B-Instruct     36,25  (70B)
#4  Kumru-2B                   31,98  (2B)
#5  gemma-3-27b-it             27,73  (27B)
#6  gemma-3-12b-it             27,60  (12B)
#7  Qwen2-72B-Instruct         26,07  (72B)
```

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4,8 GB (2,38B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- En cuantizacion GGUF de 4 bits: aproximadamente 1,5-2 GB de VRAM, apto para GPUs de consumo basicas.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); para cuantizacion 4-bit basta con 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas de gama media y alta; el autor indica que funciona en una unica GPU de consumo, Mac Mini o movil.
- Opciones de despliegue: transformers (con device_map="auto"), llama.cpp, Ollama (via GGUF), text-generation-inference (TGI, tag endpoints_compatible), vLLM (compatible con arquitectura Mistral, aunque no confirmado explicitamente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media Cetvel | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Kara-Kumru-v1.0-2B | 2,38B | No disponible | 37,56 | Apache 2.0 | Hugging Face |
| Kumru-2B (base) | 2B | No disponible | 31,98 | No disponible | Hugging Face |
| Kumru-7B | 7B | No disponible | 41,58 | No disponible | Hugging Face |
| Llama-3.3-70B-Instruct | 70B | 128K (tipico) | 36,25 | Llama 3.3 Community License | Hugging Face |

Kara-Kumru-v1.0-2B supera a Llama-3.3-70B-Instruct en la media de Cetvel (37,56 vs 36,25) con 35 veces menos parametros, y mejora en 5,58 puntos a su modelo base Kumru-2B. Queda por debajo de Kumru-7B (41,58), que lidera la tabla. En tareas como MT, MCQA, NLI y TC, Llama-3.3-70B sigue siendo superior, lo que indica que el fine-tune esta muy orientado a QA y resumen en turco.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- El rendimiento en traduccion automatica es bajo (10,58 BLEU), muy por debajo de Llama-3.3-70B (19,99), por lo que no es adecuado para traduccion profesional.
- En tareas de clasificacion de noticias (news_cat) y Belebele-tr el modelo empeora respecto al base (-6,40 y -3,44 respectivamente), lo que sugiere cierta especializacion que puede penalizar tareas no vistas.
- La longitud de contexto no esta documentada; se desconoce si soporta conversaciones muy largas o documentos extensos.
- El modelo esta optimizado para turco; su rendimiento en ingles es limitado y no se recomienda para tareas multilingues generales.
- Riesgo de alucinacion inherente a los modelos de 2B, especialmente en preguntas factuales fuera del dominio de entrenamiento.
- No se documentan sesgos especificos, pero al entrenarse sobre datos turcos puede reflejar sesgos culturales y linguisticos de dichas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor original es AlicanKiraz0 y el repositorio archivado por VeriPazari; conviene verificar la procedencia de los datos de entrenamiento para cumplimiento normativo.
- No se menciona soporte de tool calling ni de agentes, por lo que no es adecuado para flujos agenticos complejos sin desarrollo adicional.

## Enlaces

- Modelo en Hugging Face (archivo VeriPazari): https://huggingface.co/veripazari/Kara-Kumru-v1.0-2B
- Modelo original de AlicanKiraz0: https://huggingface.co/AlicanKiraz0/Kara-Kumru-v1.0-2B
- Modelo base vngrs-ai/Kumru-2B: https://huggingface.co/vngrs-ai/Kumru-2B
- Benchmark Cetvel (GitHub): https://github.com/vngrs-ai/cetvel
- Plataforma VeriPazari: https://veripazari.com.tr
