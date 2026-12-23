# Thermostatic/tlahtolli-embed-e5-large-preview

## Resumen

Tlahtolli-Embed-E5-Large es un modelo de embeddings de frases (feature-extraction) desarrollado por Thermostatic, especializado en alineación de textos paralelos (bitext mining) y similitud semántica para náhuatl y sus variantes, además de español e inglés. Se construye como un fine-tuning de `intfloat/multilingual-e5-large`, un transformer XLM-RoBERTa de 560 millones de parámetros, y se distribuye en formato safetensors con licencia Apache 2.0.

El problema que aborda es la práctica ausencia de modelos de embeddings competitivos para lenguas indígenas de México: los embedders multilingües genéricos como BGE-M3 o LaBSE rinden muy por debajo en tareas de alineación náhuatl-español. Según la model card, este modelo alcanza un F1 de alineador de documento completo del 91,51 % frente al 43,63 % de BGE-M3 y el 40,19 % de LaBSE, con una huella de 560 M de parámetros y unos 1,1 GB en disco.

Es relevante ahora porque forma parte de un ecosistema más amplio de cinco pilares para IA en náhuatl (traducción, estimación de calidad, síntesis de borradores, embeddings y alineación), y porque demuestra que un modelo de tamaño medio puede superar a alternativas más grandes en una tarea de baja recursos cuando se entrena con corpus auditados y sin fuga de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa (encoder), fine-tuning de `intfloat/multilingual-e5-large` |
| Parametros totales | 559.890.432 (~560 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso trunca a `max_length=256`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Náhuatl y variantes (`nah`, `nhe`, `nhw`, `azz`, `nlv`, `nhn`, `nci`, `ppl`), español (`es`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,1 GB |
| Pipeline | feature-extraction |
| Pooling | Mean pooling + normalizacion L2 (prefijo `query: ` segun `embed_meta.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa de 560 M de parámetros obtenido por fine-tuning del checkpoint `intfloat/multilingual-e5-large`. La inferencia sigue el esquema estándar de la familia E5: se antepone el prefijo `query: ` a cada texto, se aplica mean pooling sobre la última capa oculta ponderada por la máscara de atención y se normaliza el vector resultante con L2, de modo que la similitud coseno entre embeddings es directamente comparable.

Según la model card, el entrenamiento se realizó sobre corpus nahuas seculares auditados, con un 0 % de objetivos sintéticos en náhuatl y un 0 % de fuga de benchmarks, mediante deduplicación NFKD + INALI (`LeakGuardV4`) frente a todos los splits de desarrollo, test y contraste. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de alineación contrastiva específicas (como DPO o pérdidas de ranking), por lo que esos datos deben considerarse no disponibles.

La innovación principal es de dominio más que de arquitectura: el modelo está optimizado específicamente para alineación de bitext y recuperación cross-lingüe en náhuatl, una tarea en la que los embedders multilingües generalistas fallan por falta de cobertura de la lengua.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación cross-lingüe entre náhuatl, español e inglés.
- Bitext mining y alineación de documentos paralelos a nivel de frase y de documento completo.
- Recuperación de información (retrieval) en escenarios de baja recursos con náhuatl.
- Similitud coseno directa entre textos de distintos idiomas tras normalización L2.
- Soporte de múltiples variantes de náhuatl en las etiquetas del modelo (`nah`, `nhe`, `nhw`, `azz`, `nlv`, `nhn`, `nci`, `ppl`).
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Alineación de corpus paralelos náhuatl-español: el modelo permite emparejar frases y documentos completos con un F1 de alineador del 91,51 %, lo que lo hace adecuado para construir corpus de traducción a partir de documentos bilingües (actas, textos escolares, materiales INALI) sin anotación manual.
- Construcción de memorias de traducción y glosarios: generando embeddings de segmentos en ambos idiomas y recuperando el par más cercano por similitud coseno, se pueden extraer pares de frases candidatos para revisión humana.
- Recuperación de información en náhuatl: indexar documentos en náhuatl y consultar en español o inglés mediante búsqueda vectorial, útil para archivos históricos o repositorios comunitarios.
- Filtrado y deduplicación de corpus: detectar pares duplicados o casi duplicados entre documentos en náhuatl y español antes de entrenar otros modelos del ecosistema.
- Evaluación de calidad de traducciones: comparar el embedding de una traducción candidata con el de la referencia o el original para puntuar la fidelidad semántica en pipelines de QA.
- Búsqueda semántica en aplicaciones educativas: localizar materiales didácticos o ejercicios en náhuatl a partir de consultas en español, con un modelo de 560 M que cabe en CPU o en GPU de gama media.
- Clasificación y clustering de textos en náhuatl: agrupar documentos por temática o similitud usando los embeddings como características para modelos posteriores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto bloqueado `Meta BOUQuET test` (3.600 frases):

| Modelo | Tamano | Error `xSIM` ↓ | Margen `R@1` ↑ | Coseno `R@1` ↑ | `MRR` ↑ | F1 macro alineador documento completo ↑ | Precision / Recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tlahtolli-Embed-4B (Thermostatic) | 4B | 2,55 % | 97,45 % | 95,22 % | 98,34 % | 94,74 % | 95,30 % / 94,20 % |
| Tlahtolli-Embed-E5-Large (este modelo) | 560 M | 13,75 % | 86,25 % | 82,29 % | 90,01 % | 91,51 % | 96,23 % / 87,27 % |
| BAAI/bge-m3 | 568 M | 59,38 % | 40,62 % | 35,14 % | 46,54 % | 43,63 % | 67,32 % / 32,37 % |
| sentence-transformers/LaBSE | 471 M | 61,70 % | 38,30 % | 30,92 % | 44,52 % | 40,19 % | 71,09 % / 28,06 % |
| intfloat/multilingual-e5-large (base) | 560 M | 66,41 % | 33,59 % | 22,31 % | 40,45 % | 22,97 % | 41,32 % / 15,95 % |

La model card no detalla la metodología completa de cálculo de `xSIM` ni el desglose por variante de náhuatl; los resultados proceden exclusivamente de la información publicada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 1,1–1,3 GB de pesos más el overhead de activaciones; con `max_length=256` y lotes pequeños cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en `bfloat16` (RTX 3050, RTX 4060, T4, L4). Para procesamiento de corpus a gran escala, A100 o H100 permiten lotes grandes sin cuello de botella.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de gama media o alta; también funciona en CPU con un rendimiento razonable para alineación por lotes.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoTokenizer` (ejemplo oficial en la model card), `sentence-transformers` para pipelines de embeddings, y servidores de inferencia como TGI o vLLM para despliegue por lotes.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que está pensado para alineación rápida en CPU o VRAM baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 alineador (BOUQuET) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Tlahtolli-Embed-E5-Large | 560 M | No disponible | 91,51 % | Apache 2.0 | Hugging Face |
| BAAI/bge-m3 | 568 M | No disponible | 43,63 % | Licencia propia (MIT según el repositorio) | Hugging Face |
| sentence-transformers/LaBSE | 471 M | No disponible | 40,19 % | Apache 2.0 | Hugging Face |
| intfloat/multilingual-e5-large | 560 M | No disponible | 22,97 % | MIT | Hugging Face |

La ventaja de este modelo frente a las alternativas es específica de la tarea: en alineación náhuatl-español supera en más de 48 puntos de F1 a BGE-M3 y LaBSE con un tamaño de parámetros equivalente. Para tareas generales de embeddings multilingües fuera del dominio náhuatl, BGE-M3 y multilingual-e5-large tienen una cobertura más amplia de idiomas y una comunidad mucho mayor.

## Limitaciones y advertencias

- Es una versión preview: la model card la etiqueta como tal, por lo que el comportamiento puede cambiar en versiones posteriores.
- Sesgos conocidos: el entrenamiento se apoya en corpus nahuas seculares auditados, pero la model card no documenta análisis de sesgo por variante dialectal ni por género; el rendimiento puede variar entre las ocho variantes etiquetadas.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, por lo que no alucina en el sentido generativo; sin embargo, similitudes coseno altas no garantizan equivalencia semántica real y requieren umbrales calibrados por dominio.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el ejemplo de uso trunca a 256 tokens, lo que sugiere que textos más largos pueden perder información. El modelo está orientado a náhuatl, español e inglés; su rendimiento en otros idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar también la licencia del modelo base (`intfloat/multilingual-e5-large`, MIT).
- Caveat para producción: el repositorio tiene 46 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es mínima; los benchmarks publicados proceden únicamente del autor y no han sido replicados de forma independiente.
- El prefijo `query: ` y el esquema de mean pooling + L2 son obligatorios según `embed_meta.json`; usarlo sin el prefijo degrada la calidad de los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-embed-e5-large-preview
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Modelo insignia del ecosistema (4B): https://huggingface.co/Thermostatic/tlahtolli-embed-4b-preview
- Traductor náhuatl Qwen3.5 4B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Estimador de calidad (QE) 4B: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Juez 4B: https://huggingface.co/Thermostatic/tlahtolli-judge-4b-preview
- Sintetizador multi-borrador 4B: https://huggingface.co/Thermostatic/tlahtolli-synth-4b-preview
- Perfil del autor: https://huggingface.co/Thermostatic
