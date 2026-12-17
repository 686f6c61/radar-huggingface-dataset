# pujiimr/Qwen4-35B-A3B-WiSP-4bit

## Resumen

Qwen4-35B-A3B-WiSP-4bit es una distribucion pre-cuantizada en 4 bits (group=128) del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario pujiimr dentro del ecosistema del runtime WiSP (wisp-runtime). No es un modelo nuevo: es un ExpertStore empaquetado para servir el modelo base Qwen4-35B-A3B, un Mixture-of-Experts de 57B parametros totales (32B en expertos MoE, 20B en embeddings N-gram por capa o PLE y 5B en atencion hibrida) con aproximadamente 3B parametros activos por token, segun la nomenclatura A3B.

El problema que resuelve es de despliegue: el modelo base en FP8 no cabe comodamente en una GPU consumer de 24 GB, mientras que esta version 4-bit mantiene todos los expertos MoE empaquetados en un pool GPU de 15,9 GiB y deja los 20B parametros PLE en RAM de CPU, logrando servir hasta 40 usuarios concurrentes con continuous batching en 22,79 GiB de VRAM. Su relevancia practica es permitir inferencia de un MoE de 57B en una unica GPU de 24 GB con API compatible con OpenAI.

La arquitectura combina 30 capas Gated DeltaNet (atencion lineal recurrente) con 10 capas de atencion completa QSA, y la cuantizacion 4-bit se aplica solo a los expertos MoE mediante el formato propietario WiSP ExpertStore, ligado al runtime Triton del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida: 30 capas Gated DeltaNet + 10 capas de atencion completa QSA, con Per-Layer N-gram Embeddings (PLE) |
| Parametros totales | 57B (32B expertos MoE + 20B PLE + 5B atencion hibrida) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 81.920 tokens en el pool KV compartido (1280 paginas) |
| Tipos de cuantizacion | 4-bit con group=128 para expertos MoE; INT8 para SharedPagedKV; FP8 en el modelo base de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | WiSP ExpertStore (libreria wisp-runtime); el modelo base se distribuye en FP8 |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 57B parametros con 10.240 expertos en total, combinado con una arquitectura hibrida de atencion: 30 capas Gated DeltaNet, que emplean estados recurrentes y convoluciones conv1d con pooling por slot, y 10 capas de atencion completa con QSA (atencion con KV cache compartida y paginada en INT8). Los Per-Layer N-gram Embeddings (PLE, ~20B parametros) se mantienen en RAM de CPU con una latencia de lookup inferior a 0,1 ms y 0 GiB de VRAM, lo que reduce drasticamente la huella de memoria en GPU.

El artefacto publicado no incluye entrenamiento propio: deriva por cuantizacion del checkpoint Qwen/Qwen4-35B-A3B-FP8. La innovacion tecnica principal esta en el runtime WiSP: empaquetado de los 10.240 expertos en un pool 4-bit de 15,9 GiB, kernels Triton fusionados (`conv1d_silu_update4_batched`), CUDA Graphs por bucket de batch (`B ∈ {1, 5, 10, 20, 40}`) y un KV cache paginado compartido de 1280 paginas (81.920 tokens). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de activacion dispersa (~3B parametros activos).
- Razonamiento de contexto largo: el pool KV de 81.920 tokens permite conversaciones y documentos extensos.
- Servicio concurrente con continuous batching para hasta 40 usuarios simultaneos.
- API compatible con OpenAI con streaming SSE, segun la documentacion del runtime.
- Decodificacion restringida mediante xgrammar (grammar-constrained decoding) en el stack de despliegue.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo agente: no documentados explicitamente en la model card.
- Vision y audio: no disponibles; el modelo es exclusivamente de texto segun la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 81.920 tokens de contexto gracias al SharedPagedKV, y el continuous batching de 40 usuarios permite atender picos de trafico en una sola GPU de 24 GB.
- Asistentes de codigo en produccion: el modelo base Qwen4-35B-A3B esta orientado a generacion de codigo y razonamiento; con decodificacion restringida via xgrammar se pueden imponer esquemas JSON o sintaxis validas en pipelines de CI/CD.
- Procesamiento de documentos largos: analisis y resumen de contratos, informes o expedientes de decenas de miles de tokens aprovechando la ventana de 81.920 tokens.
- Backend de chat self-hosted: el servidor OpenAI-compatible del runtime permite sustituir APIs comerciales en aplicaciones existentes sin cambios de codigo en el cliente.
- Evaluacion de modelos y prototipado de investigacion: el bajo coste de despliegue (una GPU de 24 GB) facilita experimentar con un MoE de 57B en entornos academicos o de laboratorio.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse on-premise en una unica GPU, los datos no salen de la infraestructura del cliente.
- Razonamiento multi-paso con lotes grandes: el throughput agregado de 125-138 tok/s con 10-20 usuarios concurrentes lo hace adecuado para tareas batch de generacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de throughput y latencia medidas en NVIDIA A100 con la API OpenAI SSE del runtime:

| Usuarios concurrentes | Throughput agregado | p50 TTFT | VRAM | Errores |
|---:|---:|---:|---:|---:|
| 1 | 46,3 tok/s decode (56,8 tok/s single-graph) | 0,50-1,27 s | 22,7 GiB | 0 |
| 5 | 88,0 tok/s | 0,79 s | 22,7 GiB | 0 |
| 10 | 125,6 tok/s | 1,56 s | 22,7 GiB | 0 |
| 20 | 138,2 tok/s | 2,84 s | 22,8 GiB | 0 |
| 40 | 129,7 tok/s | 5,42 s | 22,8 GiB | 0 |

## Requisitos de hardware

- VRAM estimada: 22,7-22,8 GiB en el escenario medido (40 usuarios, A100), incluyendo el pool 4-bit de expertos (15,9 GiB) y el KV cache INT8 paginado.
- GPU recomendadas: NVIDIA A100 (medida oficialmente); cualquier GPU con >= 24 GB de VRAM deberia ser candidata, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU consumer de 24 GB (p. ej., RTX 3090/4090) segun la model card ("single 24 GB GPU ready"), siempre que se disponga de RAM de CPU suficiente para los ~20B parametros PLE.
- Opciones de despliegue: runtime propietario wisp-runtime (scripts/serve_qwen4.py) con continuous batching y API compatible con OpenAI; requiere `transformers>=5.27.1`, xgrammar, fastapi y uvicorn. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT p50 de 0,50-1,27 s con 1 usuario y 5,42 s con 40 usuarios; decode de 46,3 tok/s en single user y hasta 138,2 tok/s agregados con 20 usuarios, segun las mediciones en A100.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Qwen4-35B-A3B ni de sus alternativas en la informacion proporcionada, por lo que no es posible comparar calidad. A nivel estructural:

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-WiSP-4bit (este) | 57B totales / ~3B activos | 81.920 tokens (pool KV) | Apache 2.0 | wisp-runtime (ExpertStore 4-bit) |
| Qwen4-35B-A3B-FP8 (base) | 57B totales / ~3B activos | no disponible | Apache 2.0 | FP8 (requiere runtime compatible) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto depende exclusivamente de wisp-runtime, un runtime propietario del mismo autor; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Requiere descargar por separado el modelo base Qwen/Qwen4-35B-A3B-FP8 (config y pesos no-expertos) ademas del ExpertStore 4-bit.
- La cuantizacion 4-bit (group=128) de los expertos puede introducir perdida de calidad frente al modelo FP8 original; no se han publicado evaluaciones comparativas.
- Los 20B parametros PLE residen en RAM de CPU: el despliegue necesita memoria de sistema suficiente y una interfaz CPU-GPU con latencia baja.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026: es un artefacto muy reciente y sin validacion comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del runtime wisp-runtime, que se distribuye en un repositorio separado.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no deben asumirse en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pujiimr/Qwen4-35B-A3B-WiSP-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio del runtime: https://github.com/imronpuji/wisp-runtime
- Paper, blog o demo: no disponible
