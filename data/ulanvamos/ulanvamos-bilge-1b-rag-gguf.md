# ulanvamos/ulanvamos-bilge-1b-rag-gguf

## Resumen

`ulanvamos/ulanvamos-bilge-1b-rag-gguf` (publicado como TRFlow-Bilge-1B-RAG GGUF) es una conversion comunitaria a formato GGUF del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado por TÜBİTAK BİLGEM y orientado exclusivamente al turco. El modelo genera representaciones vectoriales de 2048 dimensiones destinadas a busqueda semantica local y pipelines de RAG sobre `llama.cpp`.

Se trata de una conversion no oficial: el autor, la cuenta de Hugging Face `ulanvamos`, empaqueta los pesos completos de 16 capas y 1.268.058.144 parametros con el pre-tokenizador nativo `bilge` de `llama.cpp` (`tokenizer.ggml.pre = "bilge"`), de modo que pueda ejecutarse en inferencia local sin dependencias de frameworks Python pesados. El repositorio ocupa 4,6 GB e incluye tres cuantizaciones (Q4_K_M, IQ4_XS y Q3_K_M) de entre 682 MB y 793 MB.

Su relevancia practica radica en que el turco cuenta con pocos modelos de embeddings abiertos de tamano medio (1,27B) y bien adaptados a infraestructura local. Esta conversion permite montar un indice vectorial en una GPU de consumo o incluso en CPU mediante `llama-server --embedding`, integrandolo en la aplicacion de escritorio TRFlow (`tr-autocomplete`) o en cualquier servidor compatible con la API de embeddings de `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas con salida de embedding de 2048 dimensiones (detalles internos de atencion no disponibles) |
| Parametros totales | 1.268.058.144 (1,27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 512` |
| Tipos de cuantizacion | Q4_K_M (793 MB), IQ4_XS (737 MB), Q3_K_M (682 MB) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | TÜBİTAK Bilge Community License 1.0 (`bilge-community-1.0`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base `BILGEM-AI/Bilge-embedding-1B` es un encoder de tipo transformer con 1.268.058.144 parametros, 16 capas y embeddings de 2048 dimensiones, disenado para `feature-extraction` y produccion de vectores densos. La model card de la conversion comunitaria no documenta la configuracion completa de atencion (cabezas, dimensiones por cabeza, funcion de activacion) ni la funcion de pooling recomendada internamente; el ejemplo de despliegue contempla `--pooling mean`.

No se dispone de informacion sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, uso de datos sinteticos o tecnicas de contraste), ni sobre si se aplico RLHF, DPO u otro ajuste posterior al preentrenamiento. La conversion en si es mecanica: los tensores del modelo base se cuantizan con los metodos estandar K-quants e I-quants de `llama.cpp` y se emparejan con el pre-tokenizador `bilge` nativo de `llama.cpp`, una pieza clave para que la tokenizacion turca coincida con la del modelo original.

## Capacidades

- Generacion de embeddings densos de 2048 dimensiones para textos en turco (`pipeline_tag: feature-extraction`).
- Busqueda semantica y recuperacion de informacion (retrieval) para construir pipelines de RAG locales.
- Inferencia integrable en `llama.cpp` mediante `llama-server --embedding` o la libreria `llama-cpp`.
- Integracion directa en la aplicacion de escritorio TRFlow (`tr-autocomplete`), pestana Hafıza & RAG, con descarga y seleccion de cuantizacion en un clic.
- No es un modelo generativo: no produce texto, no soporta tool calling ni modos de razonamiento o etiquetas think.
- Sin capacidades multimodales (no vision, no audio).
- Soporte multilingue limitado al turco; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Busqueda semantica local en turco: indexar una base documental propia (manuales, normativas, documentacion interna) y recuperar fragmentos por similitud coseno sin enviar datos a la nube, aprovechando que el modelo cabe en ~800 MB en Q4_K_M.
- RAG sobre documentacion tecnica interna: generar embeddings de chunks de documentos y alimentar un LLM generativo en local mediante contrastive retrieval, con la ventaja de que la cuantizacion Q3_K_M permite ejecutarlo en CPU si no hay GPU.
- Autocompletado asistido en el editor: TRFlow usa este modelo como componente de recuperacion de contexto para rellenar codigo y texto en turco, seleccionando dinamicamente la cuantizacion segun la memoria disponible.
- Chatbots de atencion al cliente en turco: construir la capa de recuperacion de una base de conocimiento de preguntas frecuentes y delegar la generacion de respuesta a un LLM distinto, manteniendo el control y la privacidad de las consultas.
- Clasificacion y deduplicacion de contenido turco: usar los vectores de 2048 dimensiones para agrupar tickets, correos o articulos por similitud, detectando duplicados o categorizando sin entrenar un clasificador especifico.
- Servidor de embeddings compartido: desplegar `llama-server --embedding` en una maquina con GPU y exponer la API a varias aplicaciones internas, unificando la tokenizacion turca con el pre-tokenizador `bilge` nativo.
- Prototipado rapido de sistemas RAG en investigacion: al estar en GGUF, se puede algorítmicamente fijar la cuantizacion y comparar calidad de recuperacion entre Q3_K_M, IQ4_XS y Q4_K_M con la misma API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB para IQ4_XS y Q3_K_M, y en torno a 0,8 GB para Q4_K_M en carga pura de pesos; con cabeceras de contexto y buffers de `llama-server` el consumo tipico ronda 1-2 GB.
- Cabe en GPU de consumo sin problema: cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) y en la mayoria de iGPU modernas con memoria unificada.
- Tambien puede ejecutarse integramente en CPU, aunque con menor rendimiento; el ejemplo de la model card usa `--port 8089 -c 512 -ngl 99`, es decir, carga completa en GPU.
- Opciones de despliegue: `llama.cpp` (`llama-server --embedding --pooling mean`), el binding de `llama-cpp` y la aplicacion TRFlow; vLLM, TGI u Ollama no se mencionan como soportados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa. A continuacion se resumen las alternativas referenciadas por el autor:

| Modelo | Parametros | Formato | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| `ulanvamos-bilge-1b-rag-gguf` (este modelo) | 1,27B, 16 capas | GGUF (Q4_K_M, IQ4_XS, Q3_K_M) | Embeddings turco para RAG local | `bilge-community-1.0` | Conversion comunitaria completa |
| `ulanvamos/TRFlow-Bilge-Mini-13L-RAG-GGUF` | No disponible (13 capas podadas) | GGUF | Variante podada y destilada para autocompletado | No disponible en la informacion | Mas rapida, menor huella |
| `ulanvamos/TRFlow-Bilge-5B-WSP-GGUF` | 5B (autor) | GGUF | LLM de autocompletado | No disponible en la informacion | No es un modelo de embeddings |
| `BILGEM-AI/Bilge-embedding-1B` | 1,268,058,144 | Pesos originales (no GGUF) | Embeddings turco | `bilge-community-1.0` | Modelo base; requiere framework Python |

## Limitaciones y advertencias

- Conversion no oficial: no es un lanzamiento de TÜBİTAK ni de TÜBİTAK BİLGEM; el autor lo declara explicitamente. Para uso en produccion conviene validar frente al modelo base original.
- Licencia `bilge-community-1.0`: es una licencia comunitaria "other", no una licencia permisiva estandar (Apache 2.0, MIT). Debe revisarse el texto completo en bilge.gov.tr/license antes de cualquier uso comercial y cumplir la atribucion obligatoria ("Built with Bilge — https://bilge.gov.tr/license").
- Solo turco: no hay evidencia de calidad de recuperacion en otros idiomas; usarlo con textos en castellano o ingles puede degradar seriamente el retrieval.
- Modelo de embeddings, no generativo: no debe emplearse para responder preguntas por si mismo ni para tareas de generacion o tool calling.
- La cuantizacion a Q3_K_M puede degradar la calidad de los vectores frente al modelo en precision completa; no se aportan metricas de evaluacion de recuperacion por cuantizacion.
- La longitud de contexto no esta documentada; el ejemplo de despliegue usa un contexto de 512 tokens, aunque el transformer puede admitir secuencias mas largas. Conviene probar empiricamente antes de indexar chunks largos.
- Riesgo de sesgo heredado del corpus de entrenamiento del modelo base, no documentado en la informacion disponible.
- Riesgo de alucinacion: no aplica directamente al ser un encoder, pero los fragmentos recuperados pueden contener errores del corpus indexado si este no se cura.
- Sin benchmarks publicados: no es posible comparar cuantitativamente la calidad de embeddings con alternativas como Multilingual-E5 o mBERT turco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ulanvamos/ulanvamos-bilge-1b-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community 1.0: https://www.bilge.gov.tr/license/
- Aplicacion TRFlow (`tr-autocomplete`): https://github.com/ulanvamos/tr-autocomplete
- Variante podada 13L: https://huggingface.co/ulanvamos/TRFlow-Bilge-Mini-13L-RAG-GGUF
- LLM de autocompletado 5B: https://huggingface.co/ulanvamos/TRFlow-Bilge-5B-WSP-GGUF
