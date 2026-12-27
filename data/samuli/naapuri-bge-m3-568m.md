# samuli/naapuri-bge-m3-568M

## Resumen

naapuri-bge-m3-568M es un modelo de embeddings para recuperación de información (búsqueda semántica) en finlandés e inglés, desarrollado por el usuario samuli a partir de BAAI/bge-m3. Convierte consultas y documentos en vectores densos de 1024 dimensiones de modo que los textos con significado similar quedan próximos en el espacio vectorial. El nombre remite al término finlandés "naapuri" (vecino), en alusión a la búsqueda del vecino más cercano.

El modelo tiene 567.754.752 parámetros (568M) y se distribuye mediante sentence-transformers con pesos en safetensors. Está afinado específicamente sobre pares pregunta-pasaje en finlandés, convirtiéndose en una alternativa especializada para motores de búsqueda y sistemas RAG en ese idioma, donde los modelos multilingües genéricos rinden peor.

Su relevancia actual radica en que mantiene la arquitectura XLM-RoBERTa de bge-m3, pero descarta las salidas sparse y multi-vector de este último y conserva solo los vectores densos, ofreciendo una mejora media de nDCG@10 de 0,825 frente a 0,801 de bge-m3 base en la batería de evaluación del autor. La licencia MIT facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, según tags de Hub) |
| Parametros totales | 567.754.752 (568M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8192 tokens; la model card indica que los resultados se obtuvieron con lecturas de 512 tokens y que el afinado se realizó con textos de como máximo 384 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Finés (fi) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (biblioteca sentence-transformers) |

Nota adicional: la dimensión del vector de embeddings es 1024 según la model card, y el tamaño del repositorio en el Hub es de 2,3 GB.

## Arquitectura y entrenamiento

El modelo se basa en BAAI/bge-m3 (modelo marcado como base_model:finetune en el Hub), con arquitectura XLM-RoBERTa de 568 millones de parámetros. A diferencia de bge-m3 original, que produce vectores densos, sparse y multi-vector, esta versión conserva únicamente la salida densa de 1024 dimensiones. Las consultas y los documentos se codifican del mismo modo, sin prefijos de instrucción.

El afinado se realizado sobre pares pregunta-pasaje en finlandés. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas como RLHF o DPO. Sí documenta un comportamiento relevante de la ventana de contexto: aunque el modelo puede leer hasta 8192 tokens, el ajuste se hizo con textos de 384 tokens como máximo; en documentos largos (FSLDR), ampliar la lectura a 8192 tokens eleva el nDCG@10 de 0,361 a 0,500, y puntuar cada documento por su mejor ventana de 512 tokens alcanza 0,852, a costa de almacenar un vector por ventana.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para similitud semántica y recuperación de pasajes.
- Codificación conjunta de consultas y documentos sin prefijos, lo que simplifica la integración.
- Recuperación monomultilingüe finés-inglés, incluyendo búsqueda cruzada (en→fi y fi→en).
- Búsqueda en documentos largos hasta 8192 tokens (con las consideraciones sobre ventana descritas arriba).
- Similitud entre frases y detección de paráfrasis en finlandés.
- Compatible con text-embeddings-inference y endpoints del Hub (tags endpoints_compatible y text-embeddings-inference).
- No produce salidas sparse ni multi-vector; no es un modelo generativo, por lo que no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda documental en finlandés (RAG): indexar un corpus en finlandés con vectores de 1024 dimensiones y recuperar pasajes relevantes para preguntas del usuario; el nDCG@10 de 0,943 en Belebele fi y 0,765 en MIRACL fi lo hacen adecuado para pipelines de recuperación previa a un LLM.
- Búsqueda bilingüe finés-inglés: consultas en inglés sobre documentación en finlandés (Belebele en→fi, 0,932) o pregunta en finlandés sobre pasajes en inglés (Belebele fi→en, 0,921); útil en organizaciones con contenido mixto.
- Atención al cliente sobre FAQs: la evaluación en sukkela-questions (0,933 natural, 0,903 keywords) indica buen rendimiento recuperando respuestas de una base de preguntas frecuentes a partir de consultas naturales o palabras clave.
- Búsqueda en documentos legales y catálogos: Finlex (0,708) y títulos de Finna (0,792) muestran que el modelo es usable para bases de documentación legal finlandesa y catálogos bibliotecarios, con rendimiento superior a bge-m3 en ambos (0,690 y 0,749).
- Deduplicación y agrupación de textos en finlandés: el nDCG@10 de 0,913 en el corpus de paráfrasis de Turku permite detectar documentos o frases duplicadas y agrupar contenido semánticamente equivalente en corpus de noticias, formularios o registros administrativos.
- Búsqueda de contenido web largo: con longitud de contexto ampliada a 8192 tokens (FSLDR, 0,500) o puntuación por ventanas de 512 tokens (0,852), el modelo puede recuperar fragmentos relevantes dentro de páginas web extensas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (nDCG@10, búsqueda densa, documentos leídos hasta 512 tokens; todas las métricas marcadas como no verificadas en el model-index):

| Dataset | nDCG@10 |
|---|---|
| Belebele fi (question → passage) | 0,943 |
| Belebele en (question → passage) | 0,960 |
| Belebele en→fi (English question → Finnish passage) | 0,932 |
| Belebele fi→en (Finnish question → English passage) | 0,921 |
| MIRACL fi (corpus reducido) | 0,765 |
| WebFAQ fi | 0,800 |
| FSLDR fi (dev queries, 10k distractores) | 0,361 |
| Turku paraphrase corpus (sentence → paraphrase) | 0,913 |
| sukkela-questions (natural) | 0,933 |
| sukkela-questions (keywords) | 0,903 |
| sukkela-questions (paraphrased) | 0,795 |

Resultados comparativos publicados en la model card (todas las métricas obtenidas por el autor con el mismo script):

| Modelo | Parámetros | Media | Belebele | MIRACL* | WebFAQ | FSLDR* | Finlex lay | Finna titles |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| naapuri-bge-m3-568M | 568M | 0,825 | 0,943 | 0,765 | 0,800 | 0,361 | 0,708 | 0,792 |
| bge-m3 | 568M | 0,801 | 0,933 | 0,774 | 0,799 | 0,338 | 0,690 | 0,749 |
| naapuri-hplt-127M | 127M | 0,764 | 0,908 | 0,592 | 0,770 | 0,393 | 0,722 | 0,796 |
| multilingual-e5-base | 278M | 0,741 | 0,917 | 0,734 | 0,761 | 0,310 | 0,495 | 0,679 |
| gte-multilingual-base | 305M | 0,738 | 0,897 | 0,736 | 0,702 | 0,293 | 0,626 | 0,685 |
| multilingual-e5-small | 118M | 0,694 | 0,883 | 0,730 | 0,713 | 0,284 | 0,460 | 0,656 |
| sukkela-33M (estático) | 33M | 0,685 | 0,885 | 0,489 | 0,647 | no disponible | no disponible | no disponible |

Nota: la model card marca con asterisco MIRACL y FSLDR como datos con matices (MIRACL con corpus reducido; FSLDR con consultas dev y 10k distractores). En MIRACL fi y FSLDR, bge-m3 y naapuri-hplt-127M superan al modelo en algunos valores.

## Requisitos de hardware

- Inferencia en precisión completa (fp32): aproximadamente 2,3 GB de VRAM solo para pesos (568M parámetros), en línea con el tamaño del repositorio (2,3 GB).
- Estimación orientativa en precisión reducida: alrededor de 1,1-1,2 GB con fp16/bf16 y 0,6-0,9 GB con cuantización de 8 o 4 bits; la model card no publica cifras específicas de cuantización.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar el modelo en fp16/bf16; RTX 4090, A100 o H100 permiten procesar lotes grandes con holgura. El modelo cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) incluso en fp32 para lotes moderados.
- Despliegue: la model card indica compatibilidad con text-embeddings-inference y con los endpoints del Hub (tags endpoints_compatible y text-embeddings-inference). También es utilizable con sentence-transformers directamente; no se especifican otras opciones en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 medio (batería del autor) | Licencia | Idiomas |
|---|---:|---|---:|---|---|
| naapuri-bge-m3-568M | 568M | Hasta 8192 tokens (ajuste con 384) | 0,825 | MIT | fi, en |
| BAAI/bge-m3 | 568M | Hasta 8192 tokens | 0,801 | MIT | Multilingüe (incluye FI/EN) |
| naapuri-hplt-127M | 127M | No disponible | 0,764 | No disponible en la información | fi, en |
| intfloat/multilingual-e5-base | 278M | No disponible | 0,741 | MIT (según Hub; no disponible en la información) | Multilingüe |
| Alibaba-NLP/gte-multilingual-base | 305M | No disponible | 0,738 | No disponible en la información | Multilingüe |

Puntos clave: naapuri-bge-m3-568M supera a bge-m3 en la mayoría de tareas finlandesas (paráfrasis 0,913 vs 0,901; SQ natural 0,933 vs 0,888; Finlex 0,708 vs 0,690), aunque bge-m3 conserva la ventaja en MIRACL fi (0,774 vs 0,765) y en FSLDR (0,338 vs 0,361, ambos muy bajos). Frente a modelos más pequeños (naapuri-hplt-127M, multilingual-e5-small), el modelo de 568M obtiene medias notablemente superiores a costa de un mayor uso de VRAM.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo afinado en finlandés e inglés, el rendimiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación: no aplica en el sentido generativo (el modelo no produce texto), pero los resultados de recuperación pueden contener pasajes irrelevantes; FSLDR muestra un nDCG@10 bajo (0,361 con 512 tokens), por lo que la búsqueda en páginas web largas requiere estrategias de ventana o contexto ampliado.
- Limitaciones de contexto: el ajuste se hizo con textos de hasta 384 tokens; leer hasta 8192 tokens es posible pero está fuera de la distribución de entrenamiento. Los resultados publicados se basan en lecturas de 512 tokens.
- Solo vectores densos: no ofrece salidas sparse ni multi-vector de bge-m3, lo que descarta estrategias híbridas basadas en esas representaciones.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las obligaciones de atribución al redistribuir el modelo o trabajos derivados.
- Caveat para producción: las métricas del model-index están marcadas como no verificadas y MIRACL/FSLDR tienen matices (corpus reducido, 10k distractores); conviene reproducirlas sobre el dominio propio antes de desplegar.
- El modelo no codifica instrucciones ni prefijos; si el pipeline dependía de prefijos tipo "query:"/"passage:" de otros modelos, debe adaptarse, ya que la model card indica que consultas y documentos se codifican igual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Modelo comparable naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- Modelo comparable sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- Modelo comparable multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo comparable gte-multilingual-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Modelo comparable multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
