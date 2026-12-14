# VladHong/Nanbeige4.3-3B-MLA-LowKV-GGUF

## Resumen

Nanbeige4.3-3B-MLA-LowKV-GGUF es la distribucion en formato GGUF del checkpoint VladHong/Nanbeige4.3-3B-MLA-LowKV, una conversion del modelo Nanbeige4.3-3B en la que se sustituye el mecanismo de atencion original por Multi-head Latent Attention (MLA) al estilo DeepSeek, con `kv_lora_rank=512` y `qk_rope_head_dim=64`. El objetivo de la conversion es reducir drasticamente el tamano de la cache KV durante la inferencia, manteniendo el esqueleto de 22 capas con dos pasadas del modelo original. El autor de la conversion es VladHong, no el equipo que entreno el modelo base.

La relevancia de esta publicacion es fundamentalmente de ingenieria: la forma 512+64 presenta K=576 y V=512 al kernel de inferencia, que coincide exactamente con la forma que los kernels CUDA flash-attention de llama.cpp soportan de forma nativa para DeepSeek. Una conversion anterior con forma 448+128 (K=576/V=448) caia a atencion en CPU en algunas GPU. El repositorio incluye los pesos en BF16 y Q4_K_M, una importance matrix para cuantizacion y un parche de 395 lineas que anade la arquitectura `nanbeige_mla` a llama.cpp master.

Se trata de un modelo de 3B (4.416.347.136 pesos segun metadatos del Hub), orientado a generacion de texto y conversacion, con soporte declarado de ingles y chino, licencia Apache 2.0 y un caveat critico: los GGUF no funcionan en una release estandar de llama.cpp, requieren aplicar el parche incluido. La conversion es con perdida y el autor remite al repositorio del checkpoint safetensors para conocer los limites medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-head Latent Attention (MLA) estilo DeepSeek; esqueleto de 22 capas con 2 pasadas (looped) |
| Parametros totales | 4.416.347.136 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y Q4_K_M (incluye importance matrix `nanbeige-512x64.imatrix`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 y Q4_K_M); el checkpoint base en safetensors |
| Parametros MLA | `kv_lora_rank=512`, `qk_rope_head_dim=64` (K=576, V=512) |
| Requiere parche | Si: `nanbeige_mla.patch` sobre llama.cpp master |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B y conserva su esqueleto de 22 capas recorridas en dos pasadas, pero reemplaza la atencion por Multi-head Latent Attention con `kv_lora_rank=512` y `qk_rope_head_dim=64`. MLA comprime las claves y valores en un espacio latente de baja dimension, lo que reduce el coste de memoria de la cache KV en contextos largos. La eleccion concreta de 512+64 no es arbitraria: produce K=576 y V=512, la forma que los kernels CUDA flash-attention de llama.cpp ya implementan para DeepSeek, evitando el fallback a CPU que sufria la variante 448+128.

El parche `nanbeige_mla.patch` (395 lineas) combina la maquinaria del esqueleto recorrido de `nanbeige` ya presente en llama.cpp upstream con las operaciones de atencion MLA de `deepseek2`, sin modificar ninguna arquitectura existente. El repositorio incluye los ficheros de tokenizer, configuracion, `configuration_nanbeigemla.py` y `modeling_nanbeigemla.py` copiados del release fuente. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en la informacion proporcionada; esos detalles corresponden al modelo Nanbeige original y no se documentan aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nanbeige4.3-3B, sin datos de benchmark publicados en esta ficha.
- Soporte multilingue limitado a ingles y chino segun los metadatos.
- Inferencia con cache KV comprimida gracias a MLA, lo que reduce el consumo de memoria en contextos largos.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware modesto: el fichero Q4_K_M ocupa 2,71 GB, lo que permite ejecutar el modelo en GPU de consumo con VRAM limitada una vez aplicado el parche a llama.cpp.
- Experimentacion con MLA: sirve como banco de pruebas para estudiar el comportamiento de la atencion MLA con `kv_lora_rank=512` en un modelo de 3B, comparando con la variante 448+128.
- Investigacion sobre cache KV: util para medir el ahorro de memoria en contextos largos frente a atencion estandar, ya que el autor documenta mediciones en el repositorio fuente.
- Prototipado de asistentes conversacionales en ingles y chino: el modelo cubre ambos idiomas y puede integrarse en pipelines de generacion de texto con llama.cpp.
- Evaluacion de kernels CUDA: permite verificar en produccion que la forma K=576/V=512 activa flash-attention nativo en GPU en lugar de caer a CPU.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales, sujeto a las limitaciones de la conversion con perdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos en la model card; solo documenta mediciones de cache KV en el repositorio del checkpoint safetensors, que no se detallan aqui.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M pesa 2,71 GB y el BF16 8,84 GB; a ello hay que sumar la cache KV comprimida por MLA y el overhead del runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA para los kernels flash-attention de llama.cpp; el autor menciona explicitamente que la forma 512+64 evita el fallback a CPU en algunas GPU.
- GPU de consumo: el Q4_K_M es apto para tarjetas con 6-8 GB de VRAM; el BF16 requiere al menos 12 GB para pesos mas cache y overhead.
- Opciones de despliegue: llama.cpp master con el parche `nanbeige_mla.patch` aplicado (compilacion con `-DGGML_CUDA=OFF` o con flags CUDA segun necesidad). No se garantiza compatibilidad con vLLM, TGI, Ollama ni otras releases estandar de llama.cpp sin el parche.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLA-LowKV-GGUF | 4.416.347.136 | No disponible | MLA (512+64) | Apache 2.0 | GGUF con parche |
| Nanbeige4.3-3B-MLA-LowKV (safetensors) | 4.416.347.136 | No disponible | MLA (512+64) | Apache 2.0 | Safetensors |
| Nanbeige4.3-3B original | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de 3B en la informacion proporcionada.

## Limitaciones y advertencias

- Los GGUF no funcionan en una release estandar de llama.cpp: es obligatorio aplicar `nanbeige_mla.patch` sobre llama.cpp master y recompilar.
- La conversion a MLA es con perdida; el autor remite al README del checkpoint safetensors para conocer los limites medidos, que no se detallan en esta ficha.
- La variante anterior 448+128 (K=576/V=448) cae a atencion en CPU en algunas GPU; usar la forma 512+64 para evitar ese problema.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- No se documentan sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la conversion con perdida y la dependencia de un parche no oficial implican riesgo de mantenimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/VladHong/Nanbeige4.3-3B-MLA-LowKV-GGUF
- Checkpoint safetensors fuente: https://huggingface.co/VladHong/Nanbeige4.3-3B-MLA-LowKV
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche incluido en el repo: `nanbeige_mla.patch` (395 lineas)
