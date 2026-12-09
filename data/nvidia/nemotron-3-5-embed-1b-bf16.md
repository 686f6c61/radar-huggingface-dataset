# nvidia/Nemotron-3.5-Embed-1B-BF16

## Resumen

Nemotron-3.5-Embed-1B-BF16 es un modelo de embeddings densos desarrollado por NVIDIA para recuperación multimodal y multilingüe de preguntas y respuestas. Su función es convertir en vectores de tamaño fijo tanto fragmentos de texto como imágenes de páginas de documento (con tablas, gráficos e infografías), de modo que una consulta en texto pueda recuperar el documento relevante desde una base de datos vectorial. Es, por tanto, la pieza central de pipelines de RAG y búsqueda semántica sobre corpus heterogéneos.

El modelo se construye sobre una arquitectura transformer que combina un codificador visual Pixtral inicializado desde mistralai/Ministral-3-3B-Instruct-2512-BF16 y un modelo de lenguaje inicializado desde nvidia/Nemotron-3-Embed-1B-BF16, con un total de 1.554.710.528 parámetros (1,55B). Se ha destilado del modelo profesor Nemotron-3.5-Embed-8B-BF16, lo que le permite heredar parte de su calidad de recuperación con un coste de inferencia mucho menor.

Su relevancia actual radica en que cubre simultáneamente recuperación de texto multilingüe (evaluado en 34 idiomas) y recuperación visual de documentos (evaluado en 18 idiomas), con licencia OpenMDW-1.1 que permite uso comercial, y con despliegue soportado en transformers y vLLM. Comparte espacio de embeddings de texto con Nemotron-3-Embed-1B-BF16, lo que facilita migraciones sin reindexar el corpus textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder con codificador visual Pixtral y modelo de lenguaje |
| Parametros totales | 1.554.710.528 (1,55B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (version publicada); NVFP4 disponible en variante separada |
| Idiomas soportados | Multilingue; 34 idiomas evaluados en texto (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi) y 18 en imagen |
| Licencia | OpenMDW-1.1 (modelos base Ministral bajo Apache 2.0) |
| Formato de pesos | safetensors (BF16); variante NVFP4 en repo separado |

## Arquitectura y entrenamiento

El modelo es un bi-encoder transformer que empareja un codificador visual Pixtral, inicializado desde Ministral-3-3B-Instruct-2512-BF16, con un modelo de lenguaje inicializado desde Nemotron-3-Embed-1B-BF16. La entrada puede ser texto (consulta, texto OCR de una página o fragmento de documento) o una imagen RGB de una página de documento; la salida es un vector denso de tamaño fijo. El codificador visual y la proyección multimodal se ajustaron finamente sobre datos de imagen y de imagen-texto combinados.

El entrenamiento se basa en destilación desde el profesor Nemotron-3.5-Embed-8B-BF16, utilizando una pérdida combinada de distancia coseno (COS) y error cuadrático medio (MSE) sobre datos multilingües de recuperación de texto e imagen. El componente de lenguaje se mantuvo congelado durante la destilación, por lo que el modelo conserva exactamente el mismo espacio de embeddings de texto que Nemotron-3-Embed-1B-BF16 y añade capacidades de recuperación visual. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de embeddings densos de texto para recuperación semántica y búsqueda.
- Generación de embeddings de imágenes de páginas de documento (texto, tablas, gráficos, infografías).
- Embeddings multimodales combinados de imagen y texto en una misma entrada.
- Recuperación multilingüe de texto evaluada en 34 idiomas, incluido Hinglish.
- Recuperación de imágenes de documento evaluada en 18 idiomas.
- Soporte de flujos RAG y RAG agéntico sobre grandes corpus.
- Integración con sentence-transformers, transformers y vLLM.
- Compatibilidad de espacio de embeddings de texto con Nemotron-3-Embed-1B-BF16.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.

## Casos de uso

- RAG sobre documentación técnica escaneada: se indexan las páginas como imágenes y se recuperan mediante consultas de texto, evitando depender de un OCR perfecto y capturando tablas y diagramas que el OCR degradaría.
- Búsqueda semántica multilingüe en bases de conocimiento corporativas: una consulta en español puede recuperar documentos en inglés, japonés o árabe gracias a los 34 idiomas evaluados en texto.
- Recuperación de informes financieros con tablas: el modelo embebe la página completa y permite localizar la tabla relevante ante preguntas sobre cifras concretas.
- Atención al cliente con base de conocimiento mixta: se combinan artículos de texto y capturas o manuales en imagen en un único índice vectorial, simplificando la arquitectura del sistema.
- RAG agéntico en pipelines multi-paso: el modelo actúa como recuperador dentro de un agente que reformula consultas y necesita recuperar evidencias visuales y textuales de forma iterativa.
- Moderación y duplicados de documentos: el embedding de página permite detectar documentos duplicados o casi duplicados, incluidos los que solo difieren en formato visual.
- Migración desde Nemotron-3-Embed-1B-BF16: al compartir espacio de embeddings de texto, se puede añadir recuperación visual sin reindexar el corpus textual existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma resultados state-of-the-art entre modelos de tamaño comparable en varios benchmarks multilingües y multimodales de recuperación, pero no incluye las cifras en el texto proporcionado; deben consultarse en el informe técnico arXiv:2612.02850.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 3,1 GB solo para pesos (tamaño del repo), más memoria para activaciones y lote; en la práctica, reservar al menos 8 GB para inferencia cómoda con lotes pequeños.
- Variante NVFP4: reduce el peso de los pesos aproximadamente a una cuarta parte del BF16, adecuada para GPUs con soporte de FP4.
- GPU recomendadas: A100, H100 y L40S para indexación a gran escala; RTX 4090 y RTX 5090 para desarrollo y despliegue en consumer.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; con NVFP4, en tarjetas de gama media con soporte FP4.
- Opciones de despliegue: sentence-transformers, transformers y vLLM (soportado explícitamente); llama.cpp y Ollama no están indicados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-1B-BF16 | 1,55B | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Embed-8B-BF16 | 8B (aproximado por nombre) | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3-Embed-1B-BF16 | 1B (aproximado por nombre) | no disponible | Solo texto | no disponible | Hugging Face |

El modelo de 8B es el profesor de destilación y ofrece mayor calidad a mayor coste; el de 1B de la generación anterior comparte espacio de embeddings de texto pero carece de recuperación visual. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto, solo vectores; debe combinarse con un LLM para tareas de respuesta.
- Riesgo de recuperación errónea en documentos visualmente densos o de baja resolución; la calidad del embedding de imagen depende de la legibilidad de la página.
- La longitud de contexto no está documentada, lo que impide planificar con precisión el troceado de documentos largos.
- Los idiomas evaluados son 34 en texto y 18 en imagen; el rendimiento fuera de ese conjunto no está garantizado.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo de lenguaje, puede heredar sesgos de sus datos de entrenamiento.
- Licencia OpenMDW-1.1: permite uso comercial, pero conviene revisar sus términos completos antes de desplegar en producción; los modelos base Ministral están bajo Apache 2.0.
- La destilación desde un profesor de 8B implica una brecha de calidad respecto a este, especialmente en dominios poco representados.
- Para producción, validar el recall en el dominio concreto antes de sustituir un pipeline existente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-NVFP4
- Modelo de 8B: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Modelo de 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Modelo de texto previo: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Modelo base Ministral 3B: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo base Ministral 8B: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Blog de NVIDIA: https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval
- Informe técnico: https://arxiv.org/abs/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
