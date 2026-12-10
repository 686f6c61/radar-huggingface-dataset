# vitalyff/Qwen3-Reranker-4B-GGUF

## Resumen

Qwen3-Reranker-4B-GGUF es la conversión a formato GGUF del modelo Qwen/Qwen3-Reranker-4B, un reranker especializado desarrollado por el equipo Qwen de Alibaba. Un reranker es un modelo que, dada una consulta y un conjunto de pasajes candidatos, asigna una puntuación de relevancia a cada par consulta-pasaje para reordenarlos; se usa habitualmente como segunda etapa en pipelines de recuperación aumentada por generación (RAG), después de un retriever inicial. Este repositorio, publicado por el usuario vitalyff, no modifica los pesos del modelo original: solo los convierte a formato GGUF para su uso con llama.cpp.

El modelo base cuenta con 4.021.789.696 parámetros (aproximadamente 4B) y una cabeza de clasificación binaria que emite la probabilidad de "sí" (relevante) frente a "no" (no relevante). La conversión conserva esa cabeza (matriz de 2560 × 2) y la plantilla de prompt de reranking por defecto. Se ofrece en dos variantes: f16 (7,7 GB) y Q4_K_M (2,4 GB), esta última con una degradación de calidad declarada inferior al 1 % en los casos de prueba del autor.

Su relevancia práctica radica en que permite desplegar un reranker de 4B en hardware modesto mediante llama.cpp, con un endpoint compatible con la API de reranking (`/v1/rerank`) servido por `llama-server --reranking`. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen3) con cabeza de clasificación binaria para reranking |
| Parámetros totales | 4.021.789.696 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | f16 y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Reranker-4B, un transformer decoder de la familia Qwen3 adaptado a la tarea de ranking de texto. La conversión a GGUF reconoce la arquitectura como reranker y conserva las filas "yes"/"no" de la capa de salida como cabeza clasificadora (`cls.output.weight`, dimensiones 2560 × 2). El pooling de ranking termina con una softmax, de modo que la puntuación devuelta es la probabilidad de "yes" en el rango 0 a 1, no un logit. El modelo incorpora una plantilla de prompt de reranking con la instrucción por defecto "Given a web search query, retrieve relevant passages that answer the query".

La conversión se realizó con `convert_hf_to_gguf.py --outtype f16` en el commit `b1b770d90` de llama.cpp. No se han modificado los pesos, solo el formato. La variante Q4_K_M se generó con `llama-quantize ... Q4_K_M`, reduciendo el tamaño de 7,7 GB a 2,4 GB. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Ranking de pasajes: asigna una puntuación de relevancia (probabilidad de "yes", entre 0 y 1) a cada par consulta-pasaje.
- Reordenación en pipelines RAG: recibe los candidatos de un retriever y los reordena por relevancia para mejorar la calidad del contexto entregado al generador.
- Servicio vía API compatible: `llama-server --reranking` expone el endpoint `/v1/rerank`.
- Plantilla de instrucción configurable: incluye un prompt por defecto orientado a búsqueda web, modificable según el caso de uso.
- Multilingüismo: no disponible en la información proporcionada.
- Tool calling / function calling: no aplicable (modelo de ranking, no generativo).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Segunda etapa de RAG: tras una búsqueda vectorial o léxica que devuelve decenas de fragmentos, el reranker puntúa cada par consulta-fragmento y permite seleccionar los más relevantes antes de pasarlos al modelo generador, reduciendo ruido en el contexto.
- Búsqueda documental interna: en un corpus de manuales o políticas de empresa, reordenar los resultados de un buscador básico para que los documentos más pertinentes aparezcan primero.
- Atención al cliente con base de conocimiento: dado un ticket del usuario, reordenar los artículos de ayuda candidatos y presentar al agente o al generador solo los tres o cinco más relevantes.
- Evaluación de calidad de recuperación: usar las puntuaciones del reranker como métrica para comparar configuraciones de chunking, embeddings o índices vectoriales en un pipeline de evaluación offline.
- Filtrado de candidatos en motores de búsqueda vertical: reordenar resultados de un buscador de productos, inmuebles o publicaciones científicas según la consulta del usuario.
- Despliegue en hardware modesto: la variante Q4_K_M (2,4 GB) permite ejecutar el reranker en una GPU de consumo o incluso en CPU mediante llama.cpp, integrándolo en servicios con presupuesto de memoria limitado.
- Deduplicación y selección de contexto en agentes: cuando un agente acumula múltiples resultados de herramientas de búsqueda, el reranker ayuda a priorizar qué fragmentos incluir en la ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona únicamente que, en los casos de calidad de búsqueda de lustre-scout, la variante Q4_K_M se mantiene dentro del 1 % del f16 en calidad de ranking.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,7 GB para la variante f16 y 2,4 GB para Q4_K_M (tamaño de pesos; hay que añadir la memoria de activaciones y del contexto, que depende de la longitud de las secuencias).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para f16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4); para Q4_K_M basta con GPUs de 4 GB o menos, o ejecución en CPU.
- Cabe en GPU de consumo: sí, en ambas variantes; Q4_K_M con margen amplio en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp (`llama-server --reranking`), y por extensión cualquier stack que consuma GGUF compatible con llama.cpp. vLLM, TGI u Ollama no están confirmados en la información disponible para este repositorio concreto.
- Latencia y throughput: no disponibles. Al ser un modelo de 4B con salida de clasificación binaria, la generación es mínima (una puntuación por par), por lo que la latencia vendrá dominada por el procesamiento del prompt (consulta + pasaje).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-4B-GGUF (este) | 4,02B | no disponible | GGUF (f16, Q4_K_M) | Apache 2.0 | Reranker con endpoint `/v1/rerank` en llama.cpp |
| Qwen3-Reranker-4B (base) | 4,02B | no disponible | safetensors | Apache 2.0 | Modelo original; requiere transformers u otro runtime compatible |
| BGE-reranker-v2-m3 | no disponible en la información proporcionada | no disponible | safetensors, ONNX | MIT (según información pública del modelo) | Reranker multilingüe ampliamente usado en RAG |
| Cohere Rerank | propietario | no disponible | API | comercial | Servicio gestionado, sin pesos descargables |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto ni responde preguntas; solo puntúa pares consulta-pasaje.
- La puntuación es una probabilidad de "yes" tras softmax, no un logit; los umbrales de corte deben calibrarse para cada caso de uso.
- No se dispone de información sobre sesgos del modelo base, idiomas soportados ni cobertura multilingüe.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de puntuaciones erróneas en dominios muy alejados de los datos de entrenamiento del modelo base.
- La calidad de la variante Q4_K_M puede degradarse ligeramente respecto a f16; el autor reporta menos del 1 % de diferencia en sus pruebas, pero no hay benchmarks públicos que lo confirmen.
- La longitud máxima de contexto no está documentada en la información disponible; secuencias largas pueden requerir ajustes de memoria.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Reranker-4B por si hubiera términos adicionales.
- El repositorio tiene pocas descargas (764) y ningún "like"; no hay evidencia de validación independiente de la conversión más allá de la declaración del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vitalyff/Qwen3-Reranker-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- llama.cpp (repositorio del conversor y runtime): https://github.com/ggml-org/llama.cpp
