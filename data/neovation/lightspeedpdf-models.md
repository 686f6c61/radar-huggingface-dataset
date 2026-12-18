# neovation/lightspeedpdf-models

## Resumen

LightSpeedPDF AI models es un repositorio de archivos GGUF empaquetados por neovation para el asistente de IA offline de la aplicación LightSpeedPDF. No es un modelo entrenado desde cero, sino una colección de cuantizaciones derivadas de tres modelos de la familia Qwen3 de Alibaba Cloud: Qwen3-1.7B (chat ligero), Qwen3-4B (chat de mayor calidad) y Qwen3-Embedding-0.6B (recuperación para documentos largos). La inferencia se ejecuta localmente con llama.cpp, sin envío de datos a servidores externos.

El interés del repositorio radica en su enfoque de despliegue: ofrece una cuantización Q4_K_M de Qwen3-1.7B que el autor original no publica (Qwen solo distribuye Q8_0 para ese tamaño), generada con `llama-quantize --allow-requantize`. Esto reduce el peso del modelo de chat ligero a 1,03 GiB, lo que facilita su ejecución en equipos con recursos limitados.

El repositorio ocupa 4,2 GB en total, está bajo licencia Apache 2.0 y acumula 394 descargas. Su propósito es servir como conjunto de pesos listo para usar en un pipeline de RAG local sobre PDF, combinando un modelo de chat y un modelo de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3); detalles no disponibles en la informacion proporcionada |
| Parametros totales | 1,7B (Qwen3-1.7B), 4B (Qwen3-4B), 0,6B (Qwen3-Embedding-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (chat 1.7B y 4B), Q8_0 (embeddings 0.6B) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: redistribuye pesos de Qwen3 en formato GGUF. Qwen3-1.7B y Qwen3-4B son modelos de chat de la familia Qwen3, y Qwen3-Embedding-0.6B es un modelo de embeddings orientado a recuperación de información. La model card no detalla la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La única intervención técnica documentada es la recuantización de Qwen3-1.7B: Qwen publica únicamente Q8_0 para ese tamaño, y neovation generó un Q4_K_M mediante `llama-quantize --allow-requantize Qwen3-1.7B-Q8_0.gguf Qwen3-1.7B-Q4_K_M.gguf Q4_K_M`. Los archivos de Qwen3-4B y Qwen3-Embedding-0.6B se distribuyen sin modificar. La model card incluye hashes SHA-256 de los tres archivos para verificación de integridad.

## Capacidades

- Generación de texto conversacional mediante Qwen3-1.7B (modo ligero) y Qwen3-4B (modo de mayor calidad).
- Recuperación de información sobre documentos largos mediante Qwen3-Embedding-0.6B, pensado para RAG sobre PDF.
- Ejecución completamente local con llama.cpp, sin dependencia de red ni envío de datos a servidores.
- Dos perfiles de chat seleccionables por tamaño y calidad (1,7B frente a 4B).
- Capacidades de razonamiento, código, matemáticas y multilingüismo heredadas de Qwen3: no detalladas en la model card, por lo que no se confirman en esta ficha.
- Soporte de tool calling y agentes: no documentado en la información proporcionada.

## Casos de uso

- Asistente de preguntas y respuestas sobre PDF en local: el pipeline combina Qwen3-Embedding-0.6B para indexar y recuperar fragmentos del documento y Qwen3-1.7B o 4B para generar la respuesta, todo con llama.cpp y sin conexión.
- Procesamiento de documentos confidenciales: al ejecutarse íntegramente en el equipo del usuario, es adecuado para contratos, informes médicos o documentación interna que no puede salir de la organización.
- Búsqueda semántica dentro de un visor de PDF: el modelo de embeddings de 0,6B en Q8_0 (610 MiB) permite construir un índice vectorial local y recuperar pasajes relevantes por similitud.
- Despliegue en equipos modestos: la cuantización Q4_K_M de 1,03 GiB de Qwen3-1.7B permite ofrecer chat local en portátiles sin GPU dedicada.
- Modo de alta calidad bajo demanda: Qwen3-4B en Q4_K_M (2,33 GiB) se usa cuando se requiere mayor fidelidad en las respuestas, a costa de más memoria y latencia.
- Integración en aplicaciones de escritorio: al ser archivos GGUF estándar, se pueden cargar con llama.cpp o bindings (llama-cpp-python, Ollama) dentro de una app de escritorio sin infraestructura de servidor.
- Verificación de integridad en producción: los hashes SHA-256 publicados permiten validar los pesos antes de desplegarlos en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según tamaño del archivo GGUF):
  - Qwen3-1.7B Q4_K_M: 1,03 GiB de pesos; aproximadamente 1,5-2 GB de memoria total con overhead de contexto.
  - Qwen3-4B Q4_K_M: 2,33 GiB de pesos; aproximadamente 3-4 GB de memoria total.
  - Qwen3-Embedding-0.6B Q8_0: 610 MiB de pesos; aproximadamente 1 GB de memoria total.
- GPU recomendadas: no especificadas en la información proporcionada. Por tamaño, cualquiera con 4 GB o más de VRAM puede ejecutar los modelos de chat; el modelo de embeddings cabe en GPUs de 2 GB.
- Cabe en GPU de consumo: sí, los tres archivos caben en GPUs de consumo como RTX 3060, RTX 4060 o superiores; el modelo de 1,7B también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (mencionado explícitamente en la model card), y por compatibilidad GGUF, Ollama, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LightSpeedPDF (Qwen3-1.7B Q4_K_M) | 1,7B | no disponible | GGUF | Apache 2.0 | Recuantizado desde Q8_0; 1,03 GiB |
| Qwen/Qwen3-1.7B-GGUF (oficial) | 1,7B | no disponible | GGUF | Apache 2.0 | Solo Q8_0 publicado; mayor peso |
| Qwen/Qwen3-4B-GGUF (oficial) | 4B | no disponible | GGUF | Apache 2.0 | Archivo Q4_K_M sin modificar |
| Qwen/Qwen3-Embedding-0.6B-GGUF (oficial) | 0,6B | no disponible | GGUF | Apache 2.0 | Archivo Q8_0 sin modificar |

La diferencia principal frente a los repositorios oficiales de Qwen es la disponibilidad de una versión Q4_K_M de Qwen3-1.7B, que reduce el peso a aproximadamente la mitad respecto al Q8_0 oficial. Los otros dos archivos son copias directas de los pesos oficiales.

## Limitaciones y advertencias

- No es un modelo propio: las capacidades, sesgos y riesgos de alucinación son los de los modelos Qwen3 subyacentes, no evaluados en esta ficha.
- La model card no documenta idiomas soportados, longitud de contexto, benchmarks ni comportamiento de tool calling; conviene consultar las fichas oficiales de Qwen3 antes de usarlo en producción.
- La cuantización Q4_K_M de Qwen3-1.7B es una recuantización desde Q8_0, lo que introduce pérdida adicional de precisión frente al original.
- El modelo de embeddings está pensado para recuperación; no debe usarse como modelo generativo.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos (LICENSE-Qwen3.txt y NOTICE.txt).
- El repositorio está orientado a la aplicación LightSpeedPDF; no se documenta soporte ni mantenimiento fuera de ese contexto.
- Riesgo de alucinación inherente a modelos de 1,7B y 4B en tareas de razonamiento complejo; el modo de 4B reduce pero no elimina este riesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neovation/lightspeedpdf-models
- Qwen3-1.7B GGUF oficial: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Qwen3-4B GGUF oficial: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Qwen3-Embedding-0.6B GGUF oficial: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF
