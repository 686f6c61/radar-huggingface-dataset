# OrisTeam/Isolde

## Resumen

Isolde es un modelo de lenguaje de tipo encoder basado en arquitectura BERT, desarrollado por OrisTeam y publicado en Hugging Face bajo la licencia `oris-research-license`. Con 16.872.704 parámetros (aproximadamente 16,9 millones), se trata de un modelo compacto orientado a la extracción de características (*feature-extraction*) y al modelado de lenguaje enmascarado (*masked-language-modeling*), especializado exclusivamente en el idioma polaco (`pl`).

El modelo se distribuye en formato `safetensors` con código personalizado (`custom_code`) y está etiquetado con los identificadores `oris`, `oflow` y `oflow-0.2`, lo que sugiere que forma parte de un ecosistema o framework propietario de OrisTeam denominado OFlow. Su pipeline principal es la extracción de características, lo que lo hace adecuado para tareas de representación vectorial de texto, clasificación, similitud semántica y *retrieval* en aplicaciones en lengua polaca.

La relevancia de Isolde es limitada pero específica: cubre un nicho de modelos encoder pequeños para polaco, un idioma con menor cobertura que el inglés o el castellano en el ecosistema open source. No obstante, su acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, y su licencia de investigación condiciona el uso comercial. El repositorio es de 0,1 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), con código personalizado (`custom_code`) |
| Parametros totales | 16.872.704 (~16,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (`pl`) |
| Licencia | `oris-research-license` (licencia de investigación propietaria) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Isolde es un encoder transformer de la familia BERT, según indican las etiquetas del repositorio (`bert`, `encoder`, `masked-language-modeling`). Con 16,9 millones de parámetros, se sitúa en el rango de los modelos BERT diminutos o *tiny*, pensados para inferencia rápida y despliegue en entornos con recursos limitados. El modelo emplea código personalizado (`custom_code`), lo que implica que su carga en `transformers` requiere confiar en la implementación remota del autor o instalar dependencias específicas del framework OFlow.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (atención lineal, decodificación especulativa, etc.). Las etiquetas `oflow` y `oflow-0.2` apuntan a que el modelo se integra en una versión 0.2 de un framework propio de OrisTeam, pero no se detalla su funcionamiento. Toda la información sobre el proceso de entrenamiento debe considerarse **no disponible** más allá de lo inferido por las etiquetas.

## Capacidades

- Extracción de características: genera representaciones vectoriales (embeddings) de texto en polaco para tareas de similitud semántica, *clustering* y *retrieval*.
- Modelado de lenguaje enmascarado: predice tokens enmascarados, útil para *fine-tuning* en tareas de clasificación y etiquetado.
- Comprensión de texto en polaco: al estar entrenado exclusivamente en `pl`, su cobertura multilingüe es nula o no documentada.
- No se documenta soporte de *tool calling* ni *function calling*.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo *thinking*.
- Capacidad de generación de texto: no aplicable como modelo generativo autónomo; es un encoder, no un decoder.

## Casos de uso

- Búsqueda semántica en polaco: usar los embeddings de Isolde para indexar documentos y consultas, permitiendo recuperación por similitud vectorial en un motor como FAISS o Qdrant, aprovechando su naturaleza de encoder.
- Clasificación de textos polacos: *fine-tuning* de la cabeza de clasificación sobre las representaciones del encoder para moderación de contenido, categorización de tickets o análisis de sentimiento en corpus en polaco.
- Deduplicación y agrupamiento de documentos: calcular embeddings y aplicar *clustering* para agrupar noticias o registros similares en pipelines de datos en lengua polaca.
- Extracción de entidades y etiquetado de secuencias: adaptar el modelo con una cabeza token-classification para NER en polaco, aprovechando el preentrenamiento enmascarado.
- Reranking en sistemas de recomendación: emplear las representaciones para puntuar pares consulta-documento en un segundo estadio de ranking dentro de un buscador en polaco.
- Prototipado en entornos con recursos limitados: su tamaño de 16,9 M de parámetros permite ejecución en CPU y GPUs de gama baja para experimentos de investigación, siempre que se acepten las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,9 M de parámetros ≈ 68 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, NVIDIA GTX/RTX de cualquier generación, Apple Silicon y GPUs integradas.
- Cabe en consumer GPU: sí, en todas las GPUs consumer actuales y en la mayoría de sistemas embebidos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado), potencialmente ONNX Runtime o TorchScript si se exporta; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; por el tamaño, se espera latencia de milisegundos en CPU para secuencias cortas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrisTeam/Isolde | 16,9 M | no disponible | pl | `oris-research-license` (investigación) | Gated en HF |
| HerBERT (allegro) | ~100 M | 512 tokens | pl | CC BY 4.0 | Abierto en HF |
| Polish RoBERTa (dkleczek) | ~100 M | 512 tokens | pl | MIT | Abierto en HF |
| XLM-RoBERTa base | ~278 M | 512 tokens | 100 idiomas | MIT | Abierto en HF |

Isolde es sustancialmente más pequeño que las alternativas encoder para polaco, lo que reduce coste de inferencia pero también su capacidad de representación. HerBERT y Polish RoBERTa son las referencias habituales para tareas encoder en polaco y cuentan con licencias permisivas, mientras que Isolde restringe el uso comercial y exige aceptar condiciones de acceso.

## Limitaciones y advertencias

- Licencia `oris-research-license`: restringe el uso comercial; es necesario revisar los términos exactos antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la integración automatizada y a la reproducibilidad.
- Código personalizado (`custom_code`): la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y supone un riesgo de seguridad y de mantenimiento.
- Idioma único: solo polaco; no se documenta capacidad multilingüe ni transferencia a otros idiomas.
- Sesgos conocidos: no documentados; al ser un modelo de nicho con escasa documentación, no se han publicado análisis de sesgo.
- Riesgo de alucinación: no aplica como modelo generativo, pero las representaciones pueden ser poco fiables en dominios no cubiertos por el entrenamiento.
- Limitación de contexto: no disponible; no se puede planificar su uso en documentos largos sin verificar experimentalmente la longitud máxima soportada.
- Madurez: 0 descargas y 1 like en el momento de la consulta, sin benchmarks publicados; no recomendable como dependencia crítica en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/OrisTeam/Isolde
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
