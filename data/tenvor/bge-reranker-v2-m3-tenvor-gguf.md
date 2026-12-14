# Tenvor/BGE-Reranker-v2-m3-Tenvor-GGUF

## Resumen

BGE-Reranker-v2-m3-Tenvor-GGUF es una conversión a formato GGUF del modelo BGE-Reranker-v2-m3 desarrollado originalmente por BAAI (Beijing Academy of Artificial Intelligence). Se trata de un cross-encoder disenado para reranking: recibe un par consulta-documento y devuelve una puntuacion de relevancia que permite reordenar los resultados de un sistema de recuperacion de informacion. La conversion y cuantizacion a Q8_0 la ha realizado Tenvor Compute LLC con llama.cpp, sin aplicar fine-tuning ni adaptadores sobre los pesos originales.

El modelo base emplea la arquitectura XLM-RoBERTa-large, con aproximadamente 568 millones de parametros, y hereda el vocabulario multilingue de XLM-RoBERTa. Es un componente habitual en pipelines RAG (retrieval-augmented generation) como segunda etapa de ranking tras una recuperacion inicial por embeddings. Esta version GGUF permite ejecutar el reranker en CPU o en GPU con llama.cpp, lo que facilita su despliegue en entornos sin infraestructura de servido especializada.

La relevancia de esta publicacion es practica: ofrece los pesos originales en un formato portable y verificable (incluye hashes SHA256 y un fichero de procedencia), manteniendo la licencia Apache 2.0 del modelo base. El repositorio ocupa 0,6 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa-large |
| Parametros totales | 567.753.729 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible (heredado del vocabulario XLM-RoBERTa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base BGE-Reranker-v2-m3 es un cross-encoder construido sobre XLM-RoBERTa-large. A diferencia de un bi-encoder, procesa conjuntamente la consulta y el documento candidato en una sola pasada del transformer, lo que permite capturar interacciones token a token entre ambos y producir una puntuacion de relevancia mas precisa, a costa de un mayor coste computacional por par evaluado. Esta version concreta no introduce cambios en la arquitectura: Tenvor Compute LLC se limita a convertir y cuantizar los pesos originales a Q8_0 mediante llama.cpp, sin fine-tuning ni adaptadores.

El modelo base fue entrenado por BAAI y deriva de BGE-M3 (licencia MIT). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card de esta conversion documenta unicamente el proceso de cuantizacion, los hashes de los ficheros, la revision del codigo fuente y las versiones de dependencias empleadas, ademas de verificaciones funcionales limitadas en CPU (el pasaje relevante puntua por encima de uno no relacionado). El tokenizador incorpora cuatro tokens de envoltura por par consulta-documento, uno mas que una version candidata anterior de Tenvor, por lo que debe usarse el vocabulario emparejado.

## Capacidades

- Reranking de pasajes: puntua la relevancia de cada documento candidato respecto a una consulta y permite ordenar los resultados de una busqueda.
- Cross-encoding consulta-documento: modela la interaccion conjunta entre ambos textos, no solo representaciones independientes.
- Multilingue: hereda el vocabulario XLM-RoBERTa del modelo base, orientado a cobertura de multiples idiomas (sin lista explicita en la informacion disponible).
- Integracion en pipelines RAG: actua como segunda etapa de ranking tras la recuperacion por embeddings.
- Ejecucion via llama.cpp: compatible con el ecosistema GGUF para inferencia en CPU y GPU.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de puntuacion (feature-extraction).

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los N documentos mas similares por embedding, el modelo reordena los candidatos por relevancia real antes de pasarlos al LLM generador, mejorando la precision del contexto inyectado.
- Busqueda documental interna: en un buscador corporativo, se usa como segunda etapa para ordenar los resultados de una busqueda lexica o vectorial por pertinencia a la consulta del usuario.
- Atencion al cliente con base de conocimiento: permite seleccionar los fragmentos de documentacion mas relevantes para cada pregunta antes de construir la respuesta, reduciendo el ruido en el contexto.
- Filtrado de resultados en motores de busqueda vertical: en portales de productos, articulos o jurisprudencia, ordena los candidatos recuperados por una primera etapa segun su adecuacion a la consulta.
- Evaluacion de calidad de recuperacion: sirve como componente para medir y comparar la calidad de distintos indices o estrategias de recuperacion en experimentos offline.
- Despliegue en entornos con CPU: al estar cuantizado a Q8_0 en GGUF, puede ejecutarse en servidores sin GPU para tareas de reranking de baja concurrencia o en pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las verificaciones realizadas son comprobaciones funcionales limitadas y no una evaluacion de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: con 568 millones de parametros en Q8_0 (aproximadamente 1 byte por parametro), el modelo ocupa en torno a 0,6 GB de pesos; el consumo real depende de la longitud de las secuencias procesadas y del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre puede alojar el modelo; para alto throughput se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo de esta conversion); tambien puede servirse con wrappers compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| BGE-Reranker-v2-m3-Tenvor-GGUF (este) | 567,8 M | GGUF Q8_0 | Apache 2.0 | Conversion cuantizada del original, sin fine-tuning |
| BAAI/bge-reranker-v2-m3 | 567,8 M | safetensors (original) | Apache 2.0 | Modelo base de referencia, requiere framework de inferencia estandar |
| BGE-M3 | no disponible | safetensors | MIT | Modelo de embeddings multilingue del que deriva el base; tarea distinta (bi-encoder) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para contrastar la calidad de reranking frente a alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de relevancia; no puede responder preguntas ni mantener conversaciones.
- Riesgo de sesgo heredado: al derivar de XLM-RoBERTa y de los datos de entrenamiento de BAAI, puede reflejar sesgos presentes en esos corpus; no se documentan analisis de sesgo en la informacion disponible.
- Verificacion limitada: la model card advierte que las comprobaciones realizadas son funcionales y no una evaluacion de precision; no hay garantia de calidad medida.
- Tokenizador especifico: incluye cuatro tokens de envoltura por par consulta-documento; usar un vocabulario distinto puede degradar las puntuaciones.
- Idiomas: aunque el vocabulario es multilingue, no se ofrece una lista explicita de idiomas soportados ni evaluaciones por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion (THIRD_PARTY_NOTICES.txt y LICENSE) en las copias distribuidas.
- Contexto maximo: no documentado en la informacion disponible; conviene validar la longitud maxima de secuencia antes de usarlo en produccion con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tenvor/BGE-Reranker-v2-m3-Tenvor-GGUF
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Revision concreta del modelo base citada: https://huggingface.co/BAAI/bge-reranker-v2-m3/tree/953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e
- BGE-M3: https://huggingface.co/BAAI/bge-m3
- XLM-RoBERTa-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp citada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
