# nvidia/Nemotron-3.5-Rerank-1B-BF16

## Resumen

Nemotron-3.5-Rerank-1B-BF16 es un modelo de reranking cross-encoder multimodal desarrollado por NVIDIA, disenado para mejorar la precision en sistemas de recuperacion de informacion (RAG) tanto clasicos como agenticos. El modelo recibe como entrada un par consulta-documento, donde el documento puede ser texto, imagen de pagina o una combinacion de ambos (incluyendo graficos, tablas e infografias), y devuelve un logit de relevancia que permite reordenar los candidatos recuperados en una primera fase de retrieval denso.

Arquitectura basada en un cross-encoder vision-lenguaje que combina un codificador visual derivado de Pixtral, una torre de lenguaje Ministral3 bidireccional y una cabeza de puntuacion lineal, con un total de 1.554.712.576 parametros (1,55B). El modelo se construyo sobre el checkpoint base Ministral-3-3B-Instruct-2512-BF16 y se entreno en dos fases: una primera de destilacion desde el modelo profesor Nemotron-3.5-Rerank-8B-BF16 sobre datos solo de texto, y una segunda sobre datos de imagen y mixtos imagen-texto.

Es relevante ahora porque cubre un hueco especifico en pipelines RAG multimodales: la mayoria de rerankers disponibles son solo de texto, mientras que este modelo evalua directamente paginas escaneadas y contenido visual. Soporta una longitud de contexto maxima de 32.768 tokens y ha sido evaluado en 34 idiomas para recuperacion de texto y 18 idiomas para recuperacion de imagenes, con licencia OpenMDW-1.1 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder vision-lenguaje (codificador visual Pixtral + torre de lenguaje Ministral3 bidireccional + cabeza de puntuacion lineal) |
| Parametros totales | 1.554.712.576 (1,55B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (version publicada); NVFP4 disponible en variante separada |
| Idiomas soportados | 34 idiomas evaluados en texto (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, hinglish, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi); 18 idiomas evaluados en imagen; puede soportar mas |
| Licencia | OpenMDW-1.1 (permite uso comercial y no comercial); modelos base bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes NVFP4 publicadas por separado |
| Entrada | Texto (string) e imagen (RGB); el documento puede ser imagen, texto o mixto |
| Salida | Lista de floats (un logit crudo por par consulta-documento; mayor valor = mayor relevancia) |
| Resolucion de imagen | `longest_edge` por defecto de 1.120 px, ampliable a 1.540 px |
| Tamano del repo | 9,3 GB |
| Libreria | sentence-transformers |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

El modelo es un cross-encoder multimodal: procesa conjuntamente la consulta y el documento (texto, imagen o ambos) y produce un unico logit de relevancia, en lugar de generar embeddings independientes como haria un bi-encoder. La torre de lenguaje es una variante bidireccional de Ministral3, adaptada para atencion completa sobre el par consulta-documento, y el codificador visual esta basado en Pixtral, lo que permite manejar imagenes de pagina completa con graficos, tablas e infografias. La cabeza de puntuacion lineal proyecta la representacion final a un escalar.

El entrenamiento se estructuro en dos etapas. En la primera, el modelo de 1B se destilo a partir del profesor Nemotron-3.5-Rerank-8B-BF16 sobre una mezcla de conjuntos de datos solo de texto, lo que transfiere la capacidad de ranking textual del modelo grande al pequeno. En la segunda etapa, el checkpoint resultante se entreno sobre datos de imagen y mixtos imagen-texto, incorporando la capacidad de reranking visual. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta optimizado para ejecutarse en sistemas acelerados por GPU NVIDIA mediante CUDA.

## Capacidades

- Reranking de relevancia consulta-documento para texto, imagenes y documentos mixtos (texto + imagen).
- Recuperacion visual de documentos: evalua paginas escaneadas, graficos, tablas e infografias directamente como imagen.
- Multilinguee: evaluado en 34 idiomas para texto y 18 para imagen, incluyendo espanol, ingles, arabe, chino, hindi, japones, coreano y la mayoria de lenguas europeas.
- Integracion en pipelines RAG clasicos y agenticos como etapa de reranking tras un retrieval denso.
- Salida de logits crudos que permite calibrar umbrales de relevancia y combinar con otras senales de ranking.
- Soporte de contexto largo (hasta 32.768 tokens) para documentos extensos.
- Compatible con `sentence-transformers`, `transformers` y `vLLM`.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.

## Casos de uso

- RAG multimodal sobre documentos escaneados: el modelo rerankea paginas de PDF con tablas y graficos directamente como imagen, evitando errores de OCR y mejorando la precision en dominios como finanzas o legal.
- Busqueda semantica empresarial: se usa como segunda etapa tras un retrieval denso para reordenar los candidatos y reducir falsos positivos antes de pasarlos al LLM generador.
- Atencion al cliente con base de conocimiento: permite seleccionar los fragmentos mas relevantes de manuales y FAQ multilingueses antes de que el modelo generativo componga la respuesta.
- Pipelines RAG agenticos: el reranker actua como herramienta de seleccion de evidencia en agentes que iteran sobre multiples fuentes documentales, mejorando la precision de cada paso de recuperacion.
- Recuperacion de informacion cientifica y tecnica: evalua figuras, diagramas y tablas de papers junto con el texto para priorizar los pasajes mas relevantes a una consulta tecnica.
- Busqueda en catalogos de producto con imagenes: rerankea resultados combinando descripcion textual y fotografia del producto para consultas mixtas.
- Moderacion y filtrado de contenido documental: puntua la relevancia de documentos candidatos en flujos de revision donde se necesita priorizar que material revisar primero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos (1,55B parametros x 2 bytes); con overhead de activaciones y codificador visual, se recomienda un minimo de 8-12 GB de VRAM para lotes pequenos.
- Variante NVFP4: reduce el peso de los pesos a aproximadamente 0,8 GB, permitiendo despliegue en GPUs consumer con 6-8 GB.
- GPU recomendadas: NVIDIA A100, H100, L40S para produccion de alto throughput; RTX 4090, RTX 6000 Ada y GPUs consumer de gama alta para desarrollo y despliegue en edge.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090, RTX 4070 Ti y superiores en BF16; en GPUs de 8 GB mediante la variante NVFP4.
- Opciones de despliegue: `sentence-transformers`, `transformers`, `vLLM` (soporte nativo segun tags del modelo), `torch.compile` y frameworks de serving compatibles con CUDA.
- Latencia y throughput: no disponible en la informacion proporcionada; depende del hardware, del tamano del lote y de la resolucion de imagen (`longest_edge` de 1.120 px por defecto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Idiomas | Licencia |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-1B-BF16 | 1,55B | 32.768 | Si (texto + imagen) | 34 (texto) / 18 (imagen) | OpenMDW-1.1 |
| Nemotron-3.5-Rerank-8B-BF16 | 8B (no disponible el numero exacto) | no disponible | Si | no disponible | OpenMDW-1.1 |
| Rerankers de texto tipo cross-encoder (p. ej. bge-reranker, Cohere Rerank) | variable | variable | No (solo texto) | variable | variable |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. La principal diferenciacion frente a rerankers de texto es la capacidad multimodal y la cobertura de 34 idiomas en texto.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de relevancia; no puede responder preguntas ni generar texto.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los logits pueden ser poco fiables fuera de la distribucion de entrenamiento (dominios muy especializados o idiomas no evaluados).
- La resolucion de imagen por defecto (1.120 px) puede perder detalle en documentos con tipografia muy pequena; se puede subir a 1.540 px a costa de mayor coste computacional.
- La cobertura de idiomas esta evaluada, no garantizada: los 34 idiomas de texto y 18 de imagen son los conjuntos de evaluacion, y el rendimiento puede degradarse en idiomas no incluidos.
- Licencia OpenMDW-1.1: aunque permite uso comercial, impone terminos especificos que deben revisarse antes de desplegar en produccion; los modelos base Ministral estan bajo Apache 2.0.
- El modelo esta optimizado para GPUs NVIDIA; el rendimiento en CPU u otros aceleradores puede ser significativamente peor.
- No se dispone de datos publicos de benchmarks en la informacion proporcionada, por lo que la evaluacion comparativa con alternativas queda pendiente.
- El modelo depende de un retrieval denso previo de calidad; un mal recall en la primera fase no se corrige con el reranking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-NVFP4
- Variante 8B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Variante 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-NVFP4
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo base Ministral-3-3B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Modelo base Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Sitio de NVIDIA: https://www.nvidia.com/
