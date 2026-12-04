# nvidia/Nemotron-3.5-Embed-1B-BF16

## Resumen

Nemotron-3.5-Embed-1B-BF16 es un modelo de embeddings multimodal y multilingue desarrollado por NVIDIA, disenado especificamente para recuperacion de informacion (retrieval) en flujos de pregunta-respuesta sobre corpus documentales. A diferencia de un LLM generativo, su funcion es convertir texto, imagenes de paginas de documento o combinaciones imagen-texto en vectores densos de tamano fijo que permiten busqueda semantica y construccion de indices vectoriales para RAG.

El modelo parte de una arquitectura transformer con un codificador de vision Pixtral inicializado desde Ministral-3-3B-Instruct-2512-BF16 y un componente de lenguaje inicializado desde Nemotron-3-Embed-1B-BF16, con 1.554.710.528 parametros totales en pesos BF16 (repo de 3,1 GB). Se distribuye bajo licencia OpenMDW-1.1 y esta pensado tanto para uso comercial como no comercial.

Su relevancia actual radica en que cubre un hueco practico: un unico modelo de ~1,5B parametros que resuelve recuperacion sobre documentos escaneados (texto, tablas, graficos e infografias) y sobre texto plano en 34 idiomas, con un espacio de embeddings de texto compartido con Nemotron-3-Embed-1B. Esto simplifica las arquitecturas RAG que hasta ahora requerían pipelines separados de OCR, embedding de texto y embedding de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (bi-encoder) con codificador de vision Pixtral y componente de lenguaje |
| Parametros totales | 1.554.710.528 (~1,55B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (version publicada); existe variante NVFP4 en el ecosistema Nemotron 3.5 Embed |
| Idiomas soportados | 34 idiomas evaluados en texto (incluye espanol, ingles, arabe, chino, hindi, portugues, ruso, etc.) y 18 idiomas evaluados en imagen |
| Licencia | OpenMDW-1.1 (modelos base Ministral bajo Apache 2.0) |
| Formato de pesos | safetensors (BF16) |
| Libreria | sentence-transformers, transformers, vLLM |
| Pipeline | visual-document-retrieval |
| Tipo de salida | vector de embedding denso de tamano fijo |

## Arquitectura y entrenamiento

El modelo es un bi-encoder que combina un codificador de vision Pixtral (inicializado desde Mistralai/Ministral-3-3B-Instruct-2512-BF16) con un componente de lenguaje inicializado desde NVIDIA/Nemotron-3-Embed-1B-BF16. La entrada puede ser texto (consulta o texto OCR de una pagina o seccion) o la imagen RGB de una pagina de documento, y la salida es un unico vector de embedding.

El entrenamiento se basa en destilacion desde el modelo profesor Nemotron-3.5-Embed-8B-BF16, usando una combinacion de perdida de distancia coseno (COS) y error cuadratico medio (MSE) sobre datos multilingues de retrieval de texto e imagen. El componente de lenguaje se mantuvo congelado durante la destilacion, lo que hace que el modelo comparta exactamente el mismo espacio de embeddings de texto que Nemotron-3-Embed-1B. El codificador de vision y la proyeccion multimodal se ajustaron finamente sobre datasets de imagen y de imagen-texto combinados. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de embeddings densos para texto, imagen de documento y entrada combinada imagen-texto.
- Recuperacion de documentos escaneados que contienen texto, tablas, graficos e infografias.
- Busqueda semantica multilingue en 34 idiomas para texto y 18 para imagen.
- Soporte de flujos RAG y RAG agentico sobre grandes corpus documentales.
- Compatibilidad con sentence-transformers, transformers y vLLM para despliegue.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso por si mismo; su rol es la fase de recuperacion dentro de un pipeline mayor.
- No se documentan capacidades de audio ni de video en la informacion disponible.

## Casos de uso

- RAG sobre documentacion corporativa escaneada: se indexan las paginas como imagenes con el modelo y se recuperan ante consultas de texto, evitando depender de un pipeline OCR separado.
- Busqueda semantica en bases de conocimiento multilingues: al cubrir 34 idiomas, permite consultar en espanol un corpus en ingles, aleman o japones dentro del mismo espacio vectorial.
- Recuperacion de informacion financiera: las paginas con tablas y graficos se embeben directamente como imagen, lo que preserva la estructura visual que el OCR plano pierde.
- Atencion al cliente con base documental: se construye un indice vectorial de manuales y FAQs y se recuperan los fragmentos relevantes para alimentar a un LLM generativo en la respuesta.
- Extraccion de conocimiento en entornos legales o regulatorios: recuperacion de clausulas y anexos a partir de PDFs escaneados con maquetacion compleja.
- Sistemas de busqueda interna para investigadores: indexacion de papers con figuras y tablas, permitiendo consultas que combinan texto e imagen de referencia.
- Deduplicacion y clustering de documentos: los embeddings permiten agrupar paginas similares o detectar duplicados en repositorios grandes.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que, entre modelos de tamano comparable, Nemotron-3.5-Embed-1B-BF16 alcanza resultados state-of-the-art en multiples benchmarks de retrieval multilingue y multimodal, pero no se incluyen las cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB solo para pesos; con overhead de activaciones y procesamiento de imagenes conviene reservar 6-8 GB.
- La variante NVFP4 del ecosistema Nemotron 3.5 Embed reduce el footprint de pesos de forma significativa, aunque no se dispone de cifras exactas en la informacion proporcionada.
- GPU recomendadas: A100, H100, L40S para despliegues de alto throughput; RTX 4090 y RTX A6000 son suficientes para inferencia en BF16.
- Cabe en GPU de consumo: si, cualquier GPU con 8 GB o mas de VRAM puede ejecutar el modelo en BF16.
- Opciones de despliegue: sentence-transformers, transformers, vLLM. La model card menciona vLLM como libreria soportada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-1B-BF16 | ~1,55B | Texto + imagen | 34 (texto) / 18 (imagen) | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Embed-8B-BF16 | no disponible | Texto + imagen | no disponible | OpenMDW-1.1 | Hugging Face |
| Nemotron-3-Embed-1B-BF16 | no disponible | Solo texto | no disponible | no disponible | Hugging Face |

La informacion disponible no permite comparar con modelos de otros fabricantes (por ejemplo, embeddings multimodales de terceros), por lo que la comparativa se limita a la propia familia Nemotron. El modelo de 1B comparte espacio de embeddings de texto con Nemotron-3-Embed-1B, lo que facilita migraciones sin reindexar el corpus de texto.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas por si mismo, solo recupera.
- Riesgo de alucinacion indirecta: si el retrieval devuelve fragmentos irrelevantes, el LLM que consuma esos embeddings puede generar respuestas incorrectas.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- El rendimiento en idiomas fuera de los 34 evaluados (texto) y 18 (imagen) no esta garantizado.
- La licencia OpenMDW-1.1 permite uso comercial, pero conviene revisar sus terminos completos antes de desplegar en produccion; los modelos base Ministral estan bajo Apache 2.0.
- El modelo se distribuye en BF16; el uso de cuantizaciones adicionales (GGUF, INT8) no esta documentado oficialmente y podria degradar la calidad de los embeddings.
- No se han publicado cifras de benchmarks en la informacion disponible, por lo que las afirmaciones de state-of-the-art deben validarse con evaluaciones propias.
- La fecha de creacion del repositorio (2026-10-07) y la fecha de release indicada en la model card (2026-10-20) son coherentes entre si, pero el modelo es reciente y el ecosistema de herramientas en torno a el puede estar aun madurando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Blog de NVIDIA sobre retrieval agentico: https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo base Ministral-3-3B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo base Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Nemotron-3-Embed-1B-BF16: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Nemotron-3.5-Embed-8B-BF16: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-NVFP4
