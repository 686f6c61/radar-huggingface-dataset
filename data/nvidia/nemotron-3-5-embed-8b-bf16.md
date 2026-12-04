# nvidia/Nemotron-3.5-Embed-8B-BF16

## Resumen

Nemotron-3.5-Embed-8B-BF16 es un modelo de embeddings multimodal y multilingue desarrollado por NVIDIA, disenado especificamente para recuperacion de informacion (retrieval) en flujos de trabajo de RAG y busqueda semantica. A diferencia de un LLM generativo, su funcion es convertir texto, imagenes de paginas de documentos o combinaciones de ambos en vectores densos de tamano fijo, que se almacenan en una base de datos vectorial para su posterior recuperacion mediante consultas en texto.

El modelo se construye sobre una arquitectura transformer bi-encoder: el componente de lenguaje se inicializa a partir de Nemotron-3-Embed-8B-BF16 (que permanece congelado, preservando su precision en retrieval de texto) y el encoder de vision se inicializa desde Ministral-3-8B-Instruct-2512-BF16. Durante el ajuste fino solo se entrenaron el encoder de vision y el proyector multimodal, sobre datasets de imagenes y de imagen mas texto. El resultado es un modelo que comparte espacio de embeddings con su predecesor de texto, produciendo vectores de texto identicos.

Con 8.381.155.328 parametros y una longitud de contexto maxima de 32.768 tokens, el modelo cubre un caso de uso cada vez mas demandado: la recuperacion visual de documentos (paginas escaneadas con tablas, graficos e infografias) combinada con retrieval textual multilingue en 34 idiomas evaluados. Es relevante ahora porque elimina la necesidad de pipelines OCR separados para muchos casos de RAG documental, unificando texto e imagen en un unico espacio vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (encoder de vision + LLM congelado + proyector multimodal) |
| Parametros totales | 8.381.155.328 (8,38B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (esta variante); existe variante NVFP4 del mismo modelo |
| Idiomas soportados | 34 idiomas evaluados en texto (entre ellos espanol, ingles, arabe, chino, hindi, portugues, ruso, japones); 18 idiomas evaluados en imagen |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B bajo Apache 2.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,8 GB |
| Resolucion de imagen (longest edge) | 1.120 px por defecto, ampliable a 1.540 px |
| Tipo de pipeline | visual-document-retrieval |
| Libreria | sentence-transformers |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo bi-encoder. El componente LLM se inicializa desde Nemotron-3-Embed-8B-BF16 y se mantiene congelado durante el entrenamiento, lo que garantiza que los embeddings de texto sean identicos a los del modelo de texto original y que se preserve su precision en retrieval textual. El encoder de vision se inicializa desde Ministral-3-8B-Instruct-2512-BF16. Solo el encoder de vision y el proyector multimodal se ajustaron, sobre datasets de imagenes y de imagen mas texto.

La innovacion tecnica principal es la unificacion de texto e imagen en un mismo espacio de embeddings sin degradar el rendimiento textual previo: al congelar el LLM, el modelo hereda las capacidades multilingues de Nemotron-3-Embed-8B y anade recuperacion visual de paginas de documentos (texto, tablas, graficos e infografias). El modelo acepta consultas solo en texto, mientras que los documentos pueden ser imagen, texto o imagen mas texto. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni indica el uso de RLHF o DPO (no disponible).

## Capacidades

- Generacion de embeddings densos de tamano fijo a partir de texto, imagen de documento o combinacion imagen-texto.
- Recuperacion visual de documentos: paginas con texto, tablas, graficos e infografias.
- Retrieval textual multilingue evaluado en 34 idiomas, incluido el espanol.
- Retrieval de imagenes evaluado en 18 idiomas.
- Soporte de consultas en texto contra un corpus mixto de imagenes y fragmentos de texto.
- Integracion con flujos de RAG y RAG agentico.
- Compatible con sentence-transformers, transformers y vLLM.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso por si mismo; se usa como componente de recuperacion dentro de un pipeline mayor.

## Casos de uso

- RAG sobre corpus documental escaneado: el modelo vectoriza paginas de PDF como imagenes y permite recuperar la pagina relevante ante una consulta en texto, evitando pipelines OCR completos en documentos con tablas y graficos.
- Busqueda semantica multilingue: indexar un corpus en varios idiomas (incluido espanol) y consultar en cualquiera de los 34 idiomas evaluados, aprovechando el espacio de embeddings compartido.
- Recuperacion de informacion financiera: localizar paginas con tablas de resultados o graficos de evolucion a partir de una pregunta en lenguaje natural, gracias al soporte de imagenes con tablas y charts.
- Atencion al cliente sobre base documental: recuperar fragmentos de manuales, politicas o FAQs para alimentar un LLM generativo en un pipeline RAG, usando la ventana de 32.768 tokens para documentos largos.
- Busqueda en documentacion tecnica con diagramas: indexar manuales con esquemas e infografias y recuperar la pagina correcta ante consultas tecnicas.
- RAG agentico: servir como recuperador en agentes que alternan busquedas sobre texto e imagenes de documentos, integrándose via vLLM para despliegues de baja latencia.
- Deduplicacion y clustering de documentos: usar los embeddings para agrupar paginas similares o detectar duplicados en grandes repositorios mixtos.

## Benchmarks y rendimiento

La model card indica que el modelo alcanza resultados state-of-the-art en multiples benchmarks de retrieval multilingue y multimodal, pero no incluye en la informacion disponible las tablas numericas concretas (MMLU, HumanEval, GSM8K u otros). Los resultados detallados se remiten al blog post de NVIDIA.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,8 GB solo para pesos, mas overhead de activaciones y del encoder de vision; se recomienda al menos 24 GB para comodidad.
- Variante NVFP4: reduce el peso de los pesos de forma significativa; consultar la model card de Nemotron-3.5-Embed-8B-NVFP4 para cifras exactas (no disponible en esta ficha).
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090 (24 GB) puede alojar la variante BF16 con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090 y GPUs con 24 GB o mas para BF16; la variante NVFP4 amplia el rango de GPUs compatibles.
- Opciones de despliegue: sentence-transformers, transformers, vLLM; despliegue en Azure segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia |
|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-BF16 | 8,38B | 32.768 | Texto + imagen | OpenMDW-1.1 |
| Nemotron-3-Embed-8B-BF16 | 8B (no confirmado) | no disponible | Solo texto | no disponible |
| Nemotron-3.5-Embed-1B-BF16 | 1B (no confirmado) | no disponible | Texto + imagen | OpenMDW-1.1 |

La informacion disponible no incluye datos de rendimiento comparativo con modelos de terceros de la misma categoria (por ejemplo, embeddings multimodales de otros proveedores). No disponible.

## Limitaciones y advertencias

- Las consultas solo se aceptan en formato texto; no se pueden lanzar consultas en imagen.
- El LLM permanece congelado: el modelo no genera texto ni razona; es exclusivamente un recuperador.
- La resolucion de imagen por defecto es 1.120 px (ampliable a 1.540 px); documentos con texto muy pequeno pueden perder detalle.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la recuperacion puede devolver documentos irrelevantes si el corpus no esta bien representado; conviene validar con metricas de retrieval.
- Sesgos: la model card no documenta sesgos especificos; al heredar el LLM de Nemotron-3-Embed-8B, puede arrastrar los sesgos de sus datos de entrenamiento (no detallados).
- Cobertura idiomatica: 34 idiomas evaluados en texto y 18 en imagen; idiomas fuera de esas listas pueden tener rendimiento inferior.
- Licencia OpenMDW-1.1 para el modelo compuesto; el modelo base Ministral-3-8B esta bajo Apache 2.0. Verificar los terminos de OpenMDW-1.1 antes de uso comercial en produccion.
- El repositorio ocupa 16,8 GB, lo que condiciona el almacenamiento y la transferencia en despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Variante 1B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Variante 1B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-NVFP4
- Variante 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Modelo de texto predecesor: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Blog post de NVIDIA: https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
