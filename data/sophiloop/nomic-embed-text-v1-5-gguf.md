# sophiloop/nomic-embed-text-v1.5-GGUF

## Resumen

`nomic-embed-text-v1.5-GGUF` es un espejo (mirror) del repositorio oficial de Nomic AI para la version cuantizada en GGUF de `nomic-embed-text-v1.5`, un modelo de embeddings de texto de 137 millones de parametros disenado para tareas de recuperacion de informacion, busqueda semantica y RAG. El autor del repositorio, `sophiloop`, mantiene esta copia byte a byte para que su aplicacion SoPhi Companion pueda descargar los pesos desde una fuente bajo su control, tal como indica la propia model card.

El modelo original de Nomic AI combina una arquitectura transformer con atencion rotatoria (RoPE) y un contexto de hasta 8192 tokens, lo que lo hace adecuado para indexar documentos largos y fragmentos de codigo. La version GGUF permite ejecutar inferencia en CPU y GPU de consumo mediante `llama.cpp` y sus derivados, sin necesidad de infraestructura dedicada.

La relevancia actual radica en que los modelos de embeddings cuantizados en GGUF son una pieza habitual en pipelines de RAG locales y en aplicaciones de escritorio, donde el coste de inferencia y la portabilidad pesan mas que la maxima precision. Este repositorio concreto, sin embargo, tiene 0 descargas y 0 likes, por lo que su uso practico depende de que el consumidor apunte explicitamente a el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia BERT/Nomic Embed) con atencion rotatoria |
| Parametros totales | 136.727.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo upstream declara 8192 tokens) |
| Tipos de cuantizacion | no disponible (formato GGUF; el repo ocupa 0.1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `nomic-embed-text-v1.5`, un encoder transformer de 137 millones de parametros publicado por Nomic AI. Emplea atencion rotatoria (RoPE) para extender el contexto hasta 8192 tokens y se entrena con un objetivo de representacion contrastiva para generar embeddings de frase y documento. La version 1.5 introduce mejoras sobre la 1.0 en tareas de recuperacion y permite truncar o matryoshka-embeddings, es decir, reducir la dimensionalidad del vector sin reentrenar.

Esta ficha corresponde exclusivamente al mirror en GGUF creado por `sophiloop`. La model card no incluye informacion sobre dataset de entrenamiento, numero de tokens, tecnicas de RLHF/DPO ni innovaciones adicionales; esos detalles deben consultarse en la pagina upstream de Nomic AI. El unico dato tecnico adicional aportado por el autor es que los archivos son una copia byte a byte del commit `0188c9bf409793f810680a5a431e7b899c46104c` del repositorio oficial.

## Capacidades

- Generacion de embeddings de texto para similitud semantica, recuperacion y clustering.
- Feature extraction: el pipeline declarado en los metadatos es `feature-extraction`.
- Soporte de contexto largo (hasta 8192 tokens en el modelo upstream), adecuado para fragmentos extensos.
- Embeddings de dimensionalidad reducible (matryoshka) en el modelo original.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No soporta tool calling ni comportamiento de agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio: el modelo puede indexar documentos del usuario y responder consultas por similitud coseno sin enviar datos a la nube, gracias al formato GGUF y a su tamano de 137 M de parametros.
- Pipelines de RAG en CPU: al ejecutarse con `llama.cpp`, permite construir un indice vectorial en equipos sin GPU dedicada, con un coste de memoria inferior a 1 GB en cuantizaciones de 4 bits.
- Clasificacion y deduplicacion de documentos: los embeddings generados sirven para agrupar articulos, tickets o correos por tematica y detectar duplicados en grandes volumenes.
- Recomendacion de contenido: calcular similitud entre consultas y catalogo de articulos o productos para sugerir resultados relacionados en un motor de busqueda interno.
- Moderacion y filtrado: comparar mensajes entrantes contra una lista de patrones problematicos mediante similitud semantica, sin necesidad de un LLM generativo.
- Integracion en SoPhi Companion: el proposito declarado del mirror es servir de fuente controlada de descarga para esta aplicacion, lo que lo convierte en un caso de uso de distribucion reproducible.
- Evaluacion comparativa de embeddings: util como baseline ligero frente a modelos mas grandes en estudios de recuperacion, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del mirror no incluye metricas y remite a la pagina upstream de Nomic AI para obtenerlas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizaciones de 4 bits (Q4_K_M) para 137 M de parametros; alrededor de 0,5-0,6 GB en pesos mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y tambien en CPU.
- Opciones de despliegue: `llama.cpp`, `llama-cpp-python`, Ollama (mediante Modelfile), y servidores compatibles con la API de embeddings de llama.cpp. vLLM y TGI no soportan GGUF de forma nativa para embeddings.
- Latencia y throughput: no disponibles en la informacion proporcionada. En CPU moderna se espera del orden de decenas de milisegundos por fragmento de 512 tokens, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| sophiloop/nomic-embed-text-v1.5-GGUF (este) | 137 M | no disponible (upstream 8192) | Apache 2.0 | GGUF | Mirror, 0 descargas |
| nomic-ai/nomic-embed-text-v1.5 | 137 M | 8192 | Apache 2.0 | safetensors | Repositorio oficial |
| nomic-ai/nomic-embed-text-v1.5-GGUF | 137 M | 8192 | Apache 2.0 | GGUF | Repositorio oficial |
| BAAI/bge-small-en-v1.5 | 33 M | 512 | MIT | safetensors, GGUF | Repositorio oficial |

La diferencia principal entre este mirror y el repositorio oficial de Nomic AI es unicamente la procedencia: los pesos son identicos byte a byte. Frente a `bge-small-en-v1.5`, el modelo de Nomic ofrece un contexto mucho mayor (8192 frente a 512) a cambio de un tamano cuatro veces superior.

## Limitaciones y advertencias

- Es un mirror no oficial: la confianza en los pesos depende de que el autor haya mantenido la copia byte a byte, algo que la model card afirma pero no verifica de forma independiente.
- El repositorio tiene 0 descargas y 0 likes, lo que reduce la probabilidad de que haya sido auditado por la comunidad.
- No es un modelo generativo: no debe usarse para responder preguntas ni generar texto, solo para producir embeddings.
- La model card no documenta idiomas soportados ni sesgos conocidos; el modelo upstream esta orientado principalmente a ingles.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones erroneas si el dominio del corpus difiere del de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene conservar el aviso de licencia original de Nomic AI.
- Para produccion se recomienda descargar desde el repositorio oficial `nomic-ai/nomic-embed-text-v1.5-GGUF` salvo que exista una razon concreta para usar este mirror.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sophiloop/nomic-embed-text-v1.5-GGUF
- Repositorio upstream en GGUF: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF
- Commit referenciado: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF/tree/0188c9bf409793f810680a5a431e7b899c46104c
- Modelo original (safetensors): https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
