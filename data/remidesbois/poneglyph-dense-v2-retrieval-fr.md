# Remidesbois/poneglyph-dense-v2-retrieval-fr

## Resumen

Poneglyph Dense v2 es un modelo de recuperación densa en francés desarrollado por el usuario Remidesbois, orientado a la búsqueda de páginas del manga One Piece a partir de descripciones vagas o imprecisas de escenas. Se trata de un bi-encoder de un solo vector que codifica consultas y descripciones textuales de páginas en vectores de 768 dimensiones normalizados L2, comparados mediante producto escalar (similitud coseno). No procesa imágenes en ningún caso: recupera páginas a partir de sus descripciones textuales.

El modelo se afina a partir de lightonai/mLateOn (arquitectura ModernBERT) y funciona como recuperador de primera etapa: busca en toda la colección de páginas y devuelve candidatos que luego ordena un reranker de interacción tardía (poneglyph-mlateon-v2-retrieval-fr). Incluye formato Sentence Transformers completo (safetensors, capas de pooling y proyección, tokenizador) y un codificador de consultas ONNX en FP32 pensado para servir en CPU sin PyTorch, con tabla de embeddings en FP16 separada y mapeable en memoria.

Su relevancia radica en la combinación de tolerancia a lenguaje informal (erratas, abreviaturas tipo SMS, apodos, ausencia de nombres propios) y despliegue ligero en CPU vía ONNX, con licencia Apache 2.0 y un total de 306.941.184 parámetros de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder denso de un vector sobre ModernBERT (base lightonai/mLateOn), con pooling medio, proyección lineal 768 → 768 sin sesgo ni activación y normalización L2 |
| Parametros totales | 306.941.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 600 tokens para documentos; 64 tokens para consultas (marcadores incluidos); la longitud máxima por defecto del modelo es la de documento (600) |
| Tipos de cuantizacion | FP32 (safetensors y ONNX de consultas) y FP16 (tabla de embeddings ONNX); no se distribuyen cuantizaciones GGUF ni de otro tipo |
| Idiomas soportados | Francés (fr) para consultas; los documentos incluyen una frase breve de búsqueda en inglés además del texto en francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (query_fp32.onnx) y numpy (.npy, FP16) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso: consulta y documento pasan por el mismo codificador (ModernBERT heredado de lightonai/mLateOn) y se reducen a un único vector de 768 dimensiones mediante pooling medio sobre todos los tokens no relleno (incluidos `<bos>`, el marcador y `<eos>`), una capa lineal 768 → 768 sin sesgo ni activación y normalización L2. La similitud entre consulta y documento se calcula por producto escalar sobre vectores normalizados, equivalente a coseno.

Cada lado usa prefijos distintos: `[Q] ` para consultas y `[D] ` para documentos, añadidos por `encode_query` y `encode_document`. El entrenamiento se realizó con consultas en francés y documentos con una estructura fija: título en francés en una frase, frase corta de búsqueda en inglés, línea opcional de escena, etiqueta de página, arco, personajes y descripción en francés de la página. El modelo declarado como base es lightonai/mLateOn, y según la model card fue destilado del reranker de interacción tardía poneglyph-mlateon-v2-retrieval-fr (multi-vector). No se detallan en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO.

Para el despliegue en CPU sin PyTorch se incluye `onnx/query_fp32.onnx`, cuyos grafos reciben `inputs_embeds` en lugar de ids de token, ya que la tabla de embeddings se guarda aparte en FP16 (`onnx/embeddings_fp16.npy`, mapeable en memoria); pooling, proyección y normalización están dentro del grafo ONNX.

## Capacidades

- Recuperación de páginas de One Piece a partir de descripciones textuales de escenas en francés, permitiendo formular consultas vagas, con erratas, abreviaturas tipo SMS, apodos o sin nombres de personajes.
- Generación de embeddings de consulta y de documento (768 dimensiones, normalizados L2) para búsqueda densa de primera etapa.
- Tolerancia al ruido lingüístico en francés (ortografía informal, nicknames, ausencia de entidades nombradas).
- Similitud coseno para ordenar documentos por relevancia; las puntuaciones no son probabilidades y no hay umbral de relevancia calibrado.
- Soporte de texto en inglés limitado a frases cortas de búsqueda dentro de los documentos; no hay capacidades de visión, audio, tool calling ni agentes: el pipeline es `sentence-similarity` / `feature-extraction`.
- Compatible con Text Embeddings Inference (`text-embeddings-inference` y endpoints compatibles) y con ONNX Runtime + tokenizers para servir consultas en CPU.

## Casos de uso

- Búsqueda de escenas en un archivo de descripciones de páginas: el usuario describe de memoria una escena ("el capitán con sombrero de paja golpea a un noble en una subasta") y el modelo devuelve las páginas más próximas como recuperador de primera etapa, tolerando apodos y erratas gracias al entrenamiento con consultas informales en francés.
- Aplicación de lectura asistida para fans: integrar el bebé en una app donde el lector escribe un recuerdo difuso en francés y obtiene las páginas candidatas antes de que un reranker ordene los resultados.
- Indexación de wikis o bases de conocimiento de One Piece: generar vectores de documento para cada página descrita con la estructura de campos (título, arco, personajes, descripción) y construir un índice de búsqueda coseno.
- Búsqueda por personajes y arcos: al incluir campos de arco y personajes en los documentos, el modelo permite consultas sobre momentos concretos ("Zoro se sacrifica ante Kuma en Thriller Bark") manteniendo ordenación de candidatos por similitud semántica.
- Servicio en CPU sin PyTorch: usar `onnx/query_fp32.onnx` con ONNX Runtime y `tokenizers` para codificar consultas en entornos de bajo coste, reservando el modelo Sentence Transformers para generar e indexar los vectores de documento.
- Evaluación rápida de prototipos de búsqueda: ejecutar el par consulta/documento con `sentence-transformers` (versión probada 6.3.0) para validar la estrategia de recuperación antes de incorporar el reranker multi-vector.
- Filtrado previo en pipelines de QA o resumen de manga: usar el recuperador para reducir el corpus de páginas candidatas y pasar solo esas candidatas al reranker o a un generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2,1 GB (incluye safetensors, capas adicionales, ONNX y tabla de embeddings FP16).
- Inferencia con Sentence Transformers: 306.941.184 parámetros; en FP32 ocupa aproximadamente 1,2 GB de pesos, por lo que cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o superiores; en GPU de 8 GB también es viable para lotes pequeños.
- Servicio de consultas en CPU: con `onnx/query_fp32.onnx` y la tabla de embeddings FP16 mapeada en memoria solo se requiere CPU y ONNX Runtime más `tokenizers`, sin PyTorch.
- GPU recomendadas para indexación a gran escala: A100, H100 o RTX 4090 para generar muchos vectores de documento en lotes; una RTX 3090/4090 también es suficiente a este tamaño.
- Opciones de despliegue: Sentence Transformers (versión probada 6.3.0 con transformers 5.27.1), ONNX Runtime, Text Embeddings Inference (`text-embeddings-inference`), endpoints compatibles; no se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La longitud de consulta de 64 tokens y la de documento de 600 tokens acotan el coste de codificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poneglyph-dense-v2-retrieval-fr | Bi-encoder denso, un vector (768 dim.) | 306.941.184 | 64 tokens consulta / 600 documento | Apache 2.0 | Hugging Face (Remidesbois) |
| poneglyph-mlateon-v2-retrieval-fr | Reranker de interacción tardía (multi-vector) | no disponible | no disponible | no disponible en la informacion | Hugging Face (Remidesbois) |
| poneglyph-mlateon-retrieval-fr | Reranker de interacción tardía (multi-vector), versión anterior | no disponible | no disponible | no disponible en la informacion | Hugging Face (Remidesbois) |
| lightonai/mLateOn | Modelo base ModernBERT | no disponible | no disponible | no disponible | Hugging Face (lightonai) |

El modelo funciona en tándem con poneglyph-mlateon-v2-retrieval-fr, del que fue destilado y que actúa como reranker de los candidatos devueltos. No se dispone de datos comparativos de rendimiento con otros modelos de recuperación en francés en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en el sentido de coincidencias semánticas: las puntuaciones son similitudes coseno para ordenar, no probabilidades, y no existe umbral de relevancia calibrado.
- Exclusivo del dominio One Piece (páginas descritas textualmente) y del idioma francés para las consultas; no es un modelo de comprensión generalista ni multilingüe más allá de la frase corta en inglés que contienen los documentos.
- Trunca las consultas a 64 tokens y los documentos a 600 tokens; textos más largos se recortan si no se gestiona explícitamente.
- El repositorio no distribuye vectores de página, índices, descripciones, consultas ni páginas de manga; hay que construir el índice y las descripciones por cuenta propia.
- No procesa imágenes: la recuperación depende exclusivamente de la calidad de las descripciones textuales de las páginas.
- El ONNX de consultas espera `inputs_embeds` y una tabla de embeddings FP16 aparte; no es un grafo autónomo con ids de token, lo que exige seguir el procedimiento de carga descrito.
- Las consultas por defecto usan la longitud máxima de documento (600); es necesario aplicar `processing_kwargs` para imponer el límite de 64 tokens establecido en el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el contenido sobre One Piece y las descripciones de páginas pueden estar sujetos a derechos de terceros; no se distribuyen materiales del manga.
- Sin datos de benchmarks, sin estimaciones de latencia o throughput y sin información sobre sesgos más allá de lo mencionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-dense-v2-retrieval-fr
- Pesos safetensors: https://huggingface.co/Remidesbois/poneglyph-dense-v2-retrieval-fr/blob/main/model.safetensors
- Directorio de capa densa: https://huggingface.co/Remidesbois/poneglyph-dense-v2-retrieval-fr/tree/main/2_Dense
- Codificador de consultas ONNX: https://huggingface.co/Remidesbois/poneglyph-dense-v2-retrieval-fr/blob/main/onnx/query_fp32.onnx
- Tabla de embeddings FP16: https://huggingface.co/Remidesbois/poneglyph-dense-v2-retrieval-fr/blob/main/onnx/embeddings_fp16.npy
- Reranker pareja (v2): https://huggingface.co/Remidesbois/poneglyph-mlateon-v2-retrieval-fr
- Reranker anterior: https://huggingface.co/Remidesbois/poneglyph-mlateon-retrieval-fr
- Modelo base: https://huggingface.co/lightonai/mLateOn
