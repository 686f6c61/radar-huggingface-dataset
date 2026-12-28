# phong98753/confit-v2-jina-en-hr-golden

## Resumen
ConFit-v2-jina-en-hr-golden es un encoder BERT de 137 millones de parámetros derivado de `jinaai/jina-embeddings-v2-base-en`, ajustado por el usuario phong98753 con el código original de ConFit v2 para una tarea muy concreta: ordenar currículums frente a una oferta de empleo mediante similitud coseno entre embeddings de 768 dimensiones.

El modelo resuelve el problema de ranking resume–job en selección de personal: transforma CV y oferta en vectores comparables usando una única torre de encoder compartida, con cabeceras textuales específicas y una "hipotética respuesta" (HyRE) generada por un LLM que se concatena a la oferta durante el entrenamiento y la inferencia. Su relevancia es acotada pero clara para equipos de RRHH que quieran prototipar sistemas de ordenación de candidaturas con un modelo pequeño, desplegable en CPU o GPU consumer.

El ajuste se realizó sobre el dataset hr_golden v3 (1.426 pares etiquetados) con minería de negativos duros (RUM), y los resultados publicados muestran mejoras sustanciales en métricas de ranking frente al encoder base, aunque con un margen estadísticamente incierto en la discriminación de negativos duros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder bidireccional, Jina embeddings v2 base-en) |
| Parametros totales | 137.368.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; truncado configurado a 2.000 tokens para CV y 3.200 para oferta |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other ("see-licence-section"; el autor remite a la sección de licencia de la model card) |
| Formato de pesos | safetensors (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer bidireccional de arquitectura BERT con 137 millones de parámetros, inicializado desde `jinaai/jina-embeddings-v2-base-en`, que emplea atención con ventana deslizante para alcanzar 8.192 tokens de contexto. La capa de pooling es la media ponderada por la máscara de atención del `last_hidden_state`, seguida de normalización L2; la similitud se calcula como producto escalar, equivalente al coseno. El código de modelo se carga con `trust_remote_code` y requiere transformers 4.x (probado con 4.31.0 y 4.57.6), porque el código de Jina importa `transformers.onnx`, eliminado en transformers 5.

El ajuste fino siguió el procedimiento de ConFit v2: 10 épocas de calentamiento y después minería de negativos duros (RUM) con 10 épocas adicionales, con batch 4, acumulación de gradiente 2, tasa de aprendizaje 1e-5, temperatura 0,05 y semilla 42. Se seleccionó el checkpoint con menor pérdida de validación (época 7). Los datos son hr_golden v3: 1.426 pares etiquetados (1.022 de entrenamiento, 92 de validación y 312 de test), con 126 negativos duros etiquetados solo en test; los currículums provienen de Resume-Classification-Dataset (MIT declarado, aunque el autor advierte que los textos se extrajeron de Google Images, Bing Images y LiveCareer sin permiso explícito de los autores) y las ofertas de un dataset de Kaggle (ODC-By). En entrenamiento y test, cada oferta se acompaña de un currículum hipotético generado por GPT-6 Luna (razonamiento desactivado, temperatura 0) siguiendo el prompt de la tabla A7 del artículo de ConFit v2; no se midió la calidad sin ese currículum hipotético.

## Capacidades
- Extracción de características de texto (`feature-extraction`) en inglés, con embeddings de 768 dimensiones.
- Ranking de currículums frente a una oferta mediante similitud coseno.
- Ranking inverso de ofertas frente a un currículum.
- Procesamiento de entradas largas: hasta 2.000 tokens truncados para CV y 3.200 para oferta.
- Uso del prefijo de entrada específico (`Resume Content: section text_resume:` y `Job Information: section text_job:`) y de un currículum hipotético (HyRE) concatenado a la oferta.
- Compatibilidad con `text-embeddings-inference` y endpoints de Hugging Face.
- No dispone de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso
- Prototipado de ordenación de candidaturas en RRHH: el modelo convierte cada CV y oferta en vectores y devuelve una lista ordenada por similitud, pensada para que una persona revise el resultado.
- Filtrado asistido de currículums para una vacante concreta: usando los 3.200 tokens de contexto para la oferta y 2.000 para el CV, se pueden incluir requisitos y descriptores amplios sin truncar.
- Búsqueda semántica de candidatos en una base interna: indexar los CV en un vector store y recuperar los más próximos a una descripción de puesto.
- Recomendación inversa de ofertas a un candidato: la misma torre codifica el CV y se compara con un catálogo de ofertas para sugerir vacantes afines.
- Integración en pipelines de scraping y agregación de empleo: clasificación y clusterización de ofertas por similitud de requisitos.
- Investigación sobre ranking con negativos duros: el modelo, entrenado con minería RUM, sirve como referencia para experimentos de ConFit v2 en dominios de recursos humanos.
- Sistemas de RRHH con supervisión humana (human-in-the-loop) donde la puntuación se use solo como señal auxiliar de priorización, nunca como decisión automática.

## Benchmarks y rendimiento
Conjunto de test de 312 pares, una única semilla de entrenamiento. Las métricas de ranking están en porcentaje y sin intervalo de confianza.

| Modelo | Rank resume R@10 | nDCG@10 | Rank job R@10 | nDCG@10 |
|---|---|---|---|---|
| Encoder base, solo oferta | 38,71 | 19,83 | 32,14 | 16,44 |
| Encoder base, oferta + HyRE (otro LLM, GLM-5.3-flash) | 31,18 | 18,19 | 40,48 | 19,80 |
| **Este modelo, oferta + HyRE** | **56,99** | **31,13** | **61,31** | **34,73** |

| AUC [IC 95%, bootstrap sobre ofertas] | Positivo vs negativo fácil | Positivo vs negativo duro |
|---|---|---|
| Encoder base, solo oferta | 0,954 [0,923; 0,978] | 0,539 [0,469; 0,608] |
| Encoder base, oferta + HyRE | 0,974 [0,951; 0,990] | 0,526 [0,446; 0,603] |
| **Este modelo** | 0,942 [0,909; 0,967] | 0,593 [0,520; 0,666] |

En negativos duros la mejora sobre el base no es estadísticamente significativa (el intervalo de la diferencia contiene 0) y en negativos fáciles este modelo es ligeramente peor que el encoder base con HyRE (−0,032 [−0,057; −0,008]). El autor indica que el mismo código sobre el dataset AliYun quedó a ±5 puntos del artículo en las cuatro métricas @10.

## Requisitos de hardware
- VRAM/RAM para inferencia en float32: la carga por defecto genera una tabla de posiciones para 8.192 tokens y pico de más de 7 GB de RAM; pasar `max_position_embeddings=3200` en `from_pretrained` produce vectores idénticos para entradas hasta 3.200 tokens con unos 2,8 GB.
- GPU recomendadas: no disponibles en la documentación; por tamaño (137 M de parámetros, ~0,5 GB en safetensors), cabe sobradamente en RTX 4090, RTX 3090, A100 o H100, y también en CPU con ~3 GB de RAM si se limita el contexto a 3.200.
- Despliegue: librería transformers (versión 4.x) con `trust_remote_code`, `text-embeddings-inference` y endpoints de Hugging Face. No se documentan soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en este benchmark |
|---|---|---|---|---|---|
| ConFit-v2-jina-en-hr-golden | 137 M | 8.192 (truncado a 2.000/3.200) | other (remite a la model card) | Hugging Face, 0 descargas, 0 likes | R@10 resume 56,99; nDCG@10 31,13 |
| jinaai/jina-embeddings-v2-base-en | no disponible | 8.192 | no disponible | Hugging Face | Rank resume R@10 38,71; nDCG@10 19,83 (solo oferta) |
| Encoder base + HyRE generada por GLM-5.3-flash | no disponible | no disponible | no disponible | no aplica (referencia experimental) | Rank resume R@10 31,18; nDCG@10 18,19 |

No se han identificado en la información disponible otros modelos comparables específicos de ranking resume–job.

## Limitaciones y advertencias
- Uso previsto restringido a ordenar candidaturas con revisión humana; el autor prohíbe explícitamente su uso para rechazo o contratación automática.
- La selección automatizada de personal se considera de alto riesgo según el Reglamento de IA de la UE.
- Las puntuaciones dependen de la oferta: no debe fijarse un umbral constante de "cualificado" o "no cualificado".
- Solo una semilla de entrenamiento; los intervalos reflejan la variación de las ofertas de test, no la de entrenamiento.
- Rendimiento débil al distinguir negativos duros (candidatos que cumplen casi todos los requisitos); la mejora sobre el base en ese subconjunto no es estadísticamente concluyente.
- Ligeramente peor que el encoder base con HyRE en negativos fáciles.
- Solo inglés; no se han validado otros idiomas.
- Requiere transformers 4.x y `trust_remote_code`; no funciona con transformers 5.
- El prompt está fijado con un prefijo exacto y un currículum hipotético generado por GPT-6 Luna; cambiar el formato de entrada produce vectores fuera de la distribución de entrenamiento.
- Riesgo de sesgo derivado de los datos: currículums extraídos de Google Images, Bing Images y LiveCareer sin permiso explícito de sus autores, con nombres, correos y teléfonos reales; ofertas recogidas de LinkedIn.
- Licencia "other" con remisión a la sección de licencia de la model card; conviene revisarla antes de cualquier uso comercial.
- No sustituye a la evaluación humana ni a pruebas de equidad en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/phong98753/confit-v2-jina-en-hr-golden
- Código de ConFit v2: https://github.com/jasonyux/ConFit-v2 (commit 8022a9e)
- Modelo base: https://huggingface.co/jinaai/jina-embeddings-v2-base-en
- Dataset Resume-Classification-Dataset: https://github.com/noran-mohamed/Resume-Classification-Dataset
- Dataset Data Science Job Postings & Skills (2024): https://www.kaggle.com/datasets/asaniczka/data-science-job-postings-and-skills
