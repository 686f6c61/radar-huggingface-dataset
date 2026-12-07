# the6543/pupil

## Resumen

Pupil es un modelo publicado en Hugging Face por el usuario the6543 bajo licencia MIT. Se distribuye en formato GGUF y esta etiquetado como `feature-extraction`, es decir, esta orientado a la extraccion de representaciones vectoriales (embeddings) mas que a la generacion de texto. El repositorio ocupa aproximadamente 0,5 GB y, segun los metadatos de safetensors, contiene 452.240.384 parametros totales, lo que lo situa en la categoria de modelos pequenos (del orden de 450 millones de parametros).

La model card publicada es practicamente vacia: solo incluye la declaracion de licencia MIT, sin informacion sobre arquitectura, datos de entrenamiento, contexto, idiomas ni capacidades. Tampoco se han publicado resultados de benchmarks, demos ni documentacion adicional. El modelo acumula cero descargas y cero likes en el momento de redactar esta ficha, y no consta pipeline declarado.

Por tanto, se trata de un artefacto de pesos sin documentacion tecnica asociada. Cualquier uso en produccion exigiria una evaluacion empirica propia por parte del equipo que lo adopte, ya que la informacion disponible no permite verificar su calidad, procedencia de los datos ni comportamiento. Esta ficha refleja exclusivamente lo que puede confirmarse a partir de los metadatos del repositorio, marcando como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 452.240.384 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo contiene pesos en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (tamano del repo: 0,5 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. El unico dato estructural disponible es el recuento de parametros (452.240.384) y la etiqueta `feature-extraction`, que sugiere un uso como extractor de embeddings, posiblemente un encoder tipo transformer o un modelo derivado de una arquitectura encoder-only. El formato de publicacion es GGUF, habitual en el ecosistema llama.cpp para inferencia en CPU y GPU de consumo.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, idiomas), sobre si se aplicaron tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas concretas. La model card no incluye ninguna seccion de entrenamiento ni referencias a papers. No es posible, por tanto, evaluar la calidad o la procedencia de los pesos a partir de la documentacion.

## Capacidades

- Extraccion de caracteristicas: la etiqueta `feature-extraction` indica que el modelo esta pensado para generar embeddings a partir de texto de entrada.
- Generacion de texto: no confirmada; la etiqueta de pipeline no corresponde a generacion y no hay documentacion que la respalde.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el artefacto puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.

## Casos de uso

- Busqueda semantica sobre documentacion interna: si el modelo funciona como encoder, podria generar embeddings de fragmentos de texto y consultas para un indice vectorial, permitiendo recuperacion por similitud coseno en lugar de coincidencia lexica.
- Clasificacion de textos por similitud: usar los embeddings como caracteristicas de entrada para un clasificador ligero (regresion logistica o un MLP pequeno) en tareas de moderacion o etiquetado de tickets.
- Deduplicacion de contenidos: calcular embeddings de articulos o registros y agrupar los vectores cercanos para detectar duplicados o near-duplicates en un corpus.
- Prototipado en local con llama.cpp: al estar en GGUF y ocupar 0,5 GB, permite experimentar en un portatil sin GPU dedicada, util para validar una idea antes de invertir en un modelo mayor.
- Clustering de resenas o feedback de usuarios: agrupar opiniones por tematica a partir de las representaciones generadas, para priorizar areas de producto.
- Filtrado previo en pipelines RAG: usar el modelo como recuperador rapido de primera etapa en CPU y reservar un modelo mayor para el reranking, reduciendo coste computacional.

En todos los casos, la idoneidad real depende de una evaluacion empirica que el autor no ha documentado; los escenarios anteriores asumen que el modelo cumple la funcion de encoder que su etiqueta declara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 452 millones de parametros, en cuantizacion de 8 bits el modelo ronda los 0,45 GB de pesos y en 4 bits alrededor de 0,25 GB; sumando overhead de contexto y runtime, un presupuesto de 1-2 GB de memoria es razonable, aunque no hay mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM deberia bastar; tarjetas como RTX 3060, RTX 4060 o superiores son mas que suficientes. Para lotes grandes, A100 o H100 aportarian throughput, aunque el modelo es lo bastante pequeno para no necesitarlas.
- GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp y Ollama son las rutas naturales al estar en GGUF; vLLM o TGI solo si se convierte a safetensors y el modelo resulta ser un transformer compatible, lo cual no esta confirmado.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| the6543/pupil | 452 M | no disponible | MIT | practicamente nula | GGUF en HF |
| BGE-small-en-v1.5 | ~33 M | 512 tokens | MIT | completa, con benchmarks MTEB | safetensors y GGUF |
| all-MiniLM-L6-v2 | ~22 M | 256 tokens | Apache 2.0 | completa, con benchmarks | safetensors y ONNX |
| E5-small-v2 | ~33 M | 512 tokens | MIT | completa, con benchmarks | safetensors |

La comparativa se ofrece a titulo orientativo: los tres alternativos son encoders de embeddings ampliamente documentados y evaluados en MTEB, mientras que Pupil no publica ni arquitectura ni resultados, por lo que no es posible establecer una comparacion de rendimiento fiable. En tamano, Pupil es aproximadamente un orden de magnitud mayor que los encoders pequenos habituales, lo que en principio permitiria representaciones mas ricas, pero sin datos que lo confirmen.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card tecnica, paper ni demo; la evaluacion de calidad recae por completo en quien lo adopte.
- Procedencia de los datos desconocida: al no documentarse el corpus de entrenamiento, no puede descartarse la presencia de sesgos, datos personales o material con derechos de terceros en los pesos.
- Riesgo de alucinacion: no aplica de forma directa si el modelo solo genera embeddings, pero si se usa para generacion sin validacion previa el riesgo es alto e impredecible.
- Idiomas: se desconoce que lenguas cubre; no hay garantia de buen comportamiento en castellano.
- Contexto: se desconoce la ventana maxima; usar secuencias largas sin verificar puede degradar las representaciones.
- Licencia MIT: permite uso comercial y modificacion, pero no exime de responsabilidad sobre el contenido de los pesos ni sobre posibles reclamaciones de terceros.
- Madurez: cero descargas y cero likes indican que el modelo no ha sido validado por la comunidad; no se recomienda para produccion sin una evaluacion interna exhaustiva.
- Reproducibilidad: sin informacion de versionado ni de proceso de entrenamiento, no es posible reproducir los resultados ni auditar el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/the6543/pupil
