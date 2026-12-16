# nuvoid/radiance-nomic-embed-text-v2-moe-bf16

## Resumen

`nuvoid/radiance-nomic-embed-text-v2-moe-bf16` es un contenedor de pesos en formato Radiance (RAD2) del modelo de embeddings `nomic-ai/nomic-embed-text-v2-moe`, publicado originalmente por Nomic AI bajo licencia Apache-2.0. No es un modelo nuevo: es una conversion del checkpoint oficial a la arquitectura `nomicbert` que sirve el motor de inferencia Radiance 2.9.0, realizada con la receta `nomic-embed-v2-moe-bf16.recipe` y la herramienta `rad-convert` de `stilldeadcode/radiance:2.9.0`.

El modelo subyacente es un encoder de texto con arquitectura tipo MoE (mixture of experts) disenado para generar representaciones vectoriales densas de frases y documentos, util en busqueda semantica, RAG y clustering. Esta conversion concreta se publica en BF16 sin cuantizacion, porque el plugin `nomicbert` de Radiance 2.9.0 solo implementa GEMMs en BF16 (`gemm_nt`, `moe_gemm`) y carece de ruta de kernel int8, por lo que no es posible generar un contenedor IQ8R todavia.

Su relevancia es acotada: el repo tiene 0 descargas y 0 likes, y su interes se limita a usuarios del ecosistema Radiance que quieran servir el modelo de embeddings de Nomic sin pasar por el formato original de Hugging Face. El artefacto principal ocupa 914,83 MiB (959.270.912 bytes) y el repo completo 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nomicbert` (encoder transformer con capas MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo de Radiance usa `max-model-len: 512`) |
| Tipos de cuantizacion | BF16 unicamente (sin ruta int8 en el plugin `nomicbert` de Radiance 2.9.0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), BF16; lineales, tablas de tokens y de token-type en BF16, normas y sesgos en f32 |

## Arquitectura y entrenamiento

La model card de esta conversion no documenta el entrenamiento del modelo original: solo describe el proceso de conversion. El checkpoint fuente es `nomic-ai/nomic-embed-text-v2-moe` en el commit `1066b6599d099fbb93dfcb64f9c37a7c9e503e85`, convertido el 16 de diciembre de 2026 con la receta estandar `nomic-embed-v2-moe-bf16.recipe`.

Tecnicamente, la conversion castea los tensores f32 del checkpoint original a BF16 (los que sirve el plugin: lineales, tablas de tokens y de token-type), manteniendo normas y sesgos en f32. La arquitectura declarada en el contenedor es `nomicbert`, con soporte de operaciones `gemm_nt` y `moe_gemm`. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio diseno MoE del modelo fuente.

## Capacidades

- Generacion de embeddings de texto densos para frases y documentos, orientados a recuperacion y similitud semantica.
- Servido mediante API HTTP compatible con el endpoint `/v1/embeddings` de Radiance (puerto 8084 en el ejemplo).
- Soporte de procesamiento por lotes configurable (`max-num-seqs: 32` en la configuracion de ejemplo).
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en corpus internos: el modelo genera embeddings de consultas y documentos para un indice vectorial; se sirve con `max-model-len: 512` y lotes de hasta 32 secuencias, adecuado para fragmentos cortos de documentacion o tickets.
- Recuperacion aumentada (RAG): como encoder de recuperacion en pipelines que necesitan representaciones densas de chunks de texto antes de pasarlos a un LLM generador.
- Deduplicacion y clustering de documentos: calcular similitud coseno entre embeddings para agrupar articulos, correos o incidencias duplicadas.
- Clasificacion zero-shot por prototipos: comparar el embedding de un texto contra embeddings de etiquetas descriptivas para asignar categorias sin entrenamiento supervisado.
- Moderacion y filtrado por similitud: indexar ejemplos de contenido no deseado y detectar entradas cercanas en el espacio de embeddings.
- Sistemas de recomendacion basados en contenido: representar items (descripciones de producto, articulos) y recuperar los mas similares a la historial de un usuario.
- Evaluacion de calidad de respuestas en pipelines de LLM: medir similitud semantica entre respuesta generada y referencia para metricas automaticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas (MTEB, MMLU ni similares) y la busqueda web realizada no aporta datos sobre el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor BF16 ocupa 914,83 MiB, por lo que se necesita aproximadamente 1 GB de VRAM mas el overhead del runtime de Radiance y de los buffers de activacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: exclusivamente el motor Radiance 2.9.0 mediante el plugin `nomicbert` (formato `.rad`). No se mencionan conversiones a GGUF, vLLM, TGI, Ollama ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La configuracion de ejemplo fija `tp: 1`, `max-num-seqs: 32` y `max-model-len: 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvoid/radiance-nomic-embed-text-v2-moe-bf16 | no disponible | no disponible | RAD2 (BF16) | Apache-2.0 | Hugging Face, 0 descargas |
| nomic-ai/nomic-embed-text-v2-moe | no disponible | no disponible | safetensors (checkpoint original) | Apache-2.0 | Hugging Face, modelo fuente |
| Otros modelos de embeddings de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el checkpoint original de Nomic AI, del que esta conversion deriva directamente. No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo de embeddings: no genera texto, por lo que no sirve para tareas generativas, razonamiento ni codigo.
- Conversion no oficial: el repo pertenece a un usuario tercero (`nuvoid`), no a Nomic AI; la fidelidad de la conversion depende de la receta `nomic-embed-v2-moe-bf16.recipe` y de Radiance 2.9.0.
- Sin cuantizacion disponible: al no existir ruta int8 en el plugin `nomicbert`, no se puede reducir el peso por debajo de BF16 en este motor.
- Dependencia de un runtime concreto: el formato `.rad` solo es utilizable con Radiance 2.9.0 o superior con el plugin `nomicbert`; no es portable a vLLM, llama.cpp u otros servidores sin reconversion.
- Contexto limitado en la configuracion de ejemplo: `max-model-len: 512`; textos mas largos requeriran ajustar la configuracion o fragmentar.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue sin consultar la model card del modelo original.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes poco fiables en dominios muy especializados o con textos muy cortos.
- Licencia Apache-2.0: permite uso comercial con atribucion; la conversion hereda la licencia del modelo fuente.
- Repo sin traccion: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-nomic-embed-text-v2-moe-bf16
- Modelo fuente: https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe
- Motor Radiance (referenciado en la model card): `stilldeadcode/radiance:2.9.0`
- Resultado de busqueda web proporcionado (no relacionado con el modelo): https://bsc.news/post/cryptonomics-whats-the-difference-between-proof-of-work-and-proof-of-stake
