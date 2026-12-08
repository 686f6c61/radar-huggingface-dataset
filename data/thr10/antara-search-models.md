# thr10/antara-search-models

## Resumen

Antara search models es un repositorio publicado por el usuario thr10 que recoge dos modelos pequenos de busqueda multilingue convertidos a cuantizacion de 8 bits para el framework MLX de Apple. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada de dos pesos ya existentes: el modelo de embeddings `intfloat/multilingual-e5-small` (licencia MIT) y el cross-encoder reranker `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` (licencia Apache 2.0). El objetivo es ofrecer una pila completa de recuperacion (retrieval + reranking) que funcione de forma eficiente en hardware Apple Silicon mediante MLXEmbedders y MLXRerankers.

Ambos modelos comparten la arquitectura BERT base con 12 capas y una dimension oculta de 384, lo que los situa en la gama de modelos ligeros de busqueda semantica. La unica modificacion respecto a los originales es la precision de los pesos: las capas lineales y la tabla de embeddings de palabras usan cuantizacion afina de 8 bits con grupo de 64, mientras que el resto de tensores permanece en 16 bits. El autor reporta que los vectores del modelo e5 mantienen un coseno de al menos 0.9999 respecto a los originales de 32 bits, y que los logits del reranker difieren como maximo 0.125 sin alterar el pasaje mejor clasificado en las pruebas realizadas.

La relevancia de este repositorio es practica: permite desplegar busqueda semantica multilingue y reranking en portatiles y equipos de sobremesa con chip Apple sin depender de CUDA ni de servicios en la nube. El tamano total del repo es de 0.3 GB, con aproximadamente 125 MB por cada carpeta de modelo cuantizado. No obstante, el repositorio no incluye benchmarks propios de calidad de recuperacion, solo la verificacion de fidelidad numerica frente a los originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), dos modelos independientes: bi-encoder de embeddings y cross-encoder reranker |
| Parametros totales | no disponible (modelos de 384 dimensiones ocultas y 12 capas; recuento exacto no publicado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los modelos originales de la familia e5-small y MiniLM aceptan tipicamente 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | 8 bits afino (group size 64) en capas lineales y tabla de embeddings; resto en 16 bits |
| Idiomas soportados | multilingue (heredado de multilingual-e5-small y mmarco-mMiniLMv2); lista concreta no disponible |
| Licencia | mixta: MIT (e5-q8) y Apache 2.0 (reranker-q8); la model card declara `license: other` con nombre `mit-and-apache-2.0` |
| Formato de pesos | safetensors con cuantizacion MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo nuevo. `e5-q8/` deriva de `intfloat/multilingual-e5-small` en la revision `614241f`, un bi-encoder BERT que produce embeddings de frase mediante mean pooling y normalizacion, con el esquema de prefijos `query: ` y `passage: ` propio de la familia E5. `reranker-q8/` deriva de `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` en la revision `1427fd6`, un cross-encoder MiniLM de 12 capas y 384 dimensiones entrenado sobre datos mMARCO para puntuar pares consulta-pasaje.

La innovacion tecnica es exclusivamente de despliegue: cuantizacion afina de 8 bits en MLX aplicada a las capas lineales y a la tabla de embeddings, manteniendo el resto en 16 bits. El autor documenta la fidelidad frente a los originales en 32 bits: coseno mayor o igual a 0.9999 para los embeddings y desviacion maxima de 0.125 en los logits del reranker, con el mismo pasaje top en todas las preguntas de prueba. No se aportan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponde a las model cards de los modelos fuente.

## Capacidades

- Generacion de embeddings de frase multilingues para busqueda semantica densa (modelo e5-q8), con prefijos obligatorios `query: ` y `passage: `, mean pooling y normalizacion.
- Reranking de pares consulta-pasaje mediante cross-encoder (modelo reranker-q8), pensado para reordenar los resultados de una primera fase de recuperacion.
- Recuperacion multilingue: ambos modelos heredan el soporte multilingue de sus originales, aunque la lista exacta de idiomas no se detalla en la model card.
- Integracion nativa con MLXEmbedders y MLXRerankers para pipelines de busqueda en Apple Silicon.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo thinking; son modelos de representacion y puntuacion, no generativos.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica local en aplicaciones macOS e iOS: indexar documentos con e5-q8 y consultar con el prefijo `query: `, aprovechando la cuantizacion de 8 bits para mantener el indice en memoria en equipos con RAM limitada.
- Reranking en dos fases: recuperar candidatos con el bi-encoder y reordenarlos con reranker-q8, una arquitectura clasica de retrieval que mejora la precision del top-k sin reindexar el corpus.
- Asistentes de documentacion interna: desplegar un buscador sobre manuales tecnicos o wikis corporativas en un portatil Apple, sin enviar datos a servicios externos.
- Busqueda multilingue en catalogos de productos: usar el soporte multilingue heredado de e5-small para consultas en varios idiomas sobre descripciones en otro idioma.
- Prototipado rapido de sistemas RAG en local: usar ambos modelos como capa de recuperacion antes de un modelo generativo, con la ventaja de que el repo completo ocupa 0.3 GB.
- Filtrado y deduplicacion de contenido: calcular embeddings de pasajes y agrupar por similitud coseno para detectar duplicados o contenido casi identico en corpus pequenos y medianos.
- Evaluacion de pipelines de busqueda en CI: al ser modelos ligeros y deterministas en su fidelidad frente a los originales, sirven como referencia estable en pruebas de regresion de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de recuperacion (BEIR, MIRACL, mMARCO u otros) en la informacion disponible. El autor solo reporta metricas de fidelidad frente a los originales en 32 bits:

| Metrica | Modelo | Resultado reportado |
|---|---|---|
| Similitud coseno frente al original | e5-q8 | mayor o igual a 0.9999 |
| Diferencia maxima de logits | reranker-q8 | 0.125 |
| Coincidencia de pasaje top | reranker-q8 | mismo pasaje en todas las preguntas de prueba |

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 125 MB por modelo en disco; en memoria, el modelo de 8 bits con resto en 16 bits requiere del orden de unos cientos de MB, aunque no se publica una cifra exacta.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac moderno con memoria unificada; incluso los modelos base de 8 GB pueden ejecutar ambos modelos simultaneamente.
- Opciones de despliegue: MLXEmbedders y MLXRerankers (libreria `mlx`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es safetensors cuantizado para MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| antara-search-models (e5-q8 + reranker-q8) | no disponible (BERT 384 dim, 12 capas) | no disponible | MIT + Apache 2.0 | safetensors MLX 8 bits | Hugging Face, 0 descargas |
| intfloat/multilingual-e5-small (original) | no disponible (BERT small) | no disponible | MIT | safetensors 32 bits | Hugging Face, ampliamente usado |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (original) | no disponible (MiniLM 384 dim, 12 capas) | no disponible | Apache 2.0 | safetensors | Hugging Face |
| BAAI/bge-small-en-v1.5 (alternativa de embeddings) | no disponible | no disponible | MIT | safetensors, GGUF | Hugging Face |

La ventaja de antara-search-models frente a los originales es el menor uso de memoria y la integracion con MLX; su desventaja es la ausencia de benchmarks propios y de soporte fuera del ecosistema Apple.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier sesgo o limitacion de los modelos fuente (multilingual-e5-small y mmarco-mMiniLMv2) se hereda sin cambios.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de recuperar pasajes irrelevantes si el corpus o los prefijos `query: `/`passage: ` no se usan correctamente.
- La lista concreta de idiomas soportados no se detalla; el soporte multilingue es una herencia declarada, no verificada en la model card.
- La longitud de contexto no se especifica en la informacion disponible; conviene consultar las model cards de los originales antes de indexar documentos largos.
- Licencia mixta: cada carpeta tiene su propia licencia (MIT para e5-q8, Apache 2.0 para reranker-q8); el campo `license: other` del repo puede complicar la interpretacion automatica por parte de herramientas.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni historial de mantenimiento; la fecha de creacion indicada (2026-12-08) es futura respecto a la mayoria de referencias, lo que sugiere que el artefacto puede no estar validado por la comunidad.
- Dependencia exclusiva de MLX: no es portable a CUDA, ROCm ni CPU convencional sin reconvertir los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thr10/antara-search-models
- Modelo fuente de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo fuente del reranker: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Framework MLX: no se proporciona enlace en la informacion disponible
- Paper o blog del autor: no disponible
