# nuvoid/radiance-nemotron-3.5-embed-1b-bf16

## Resumen

`nuvoid/radiance-nemotron-3.5-embed-1b-bf16` es un contenedor en formato Radiance (RAD2) del modelo de embeddings `nvidia/Nemotron-3.5-Embed-1B-BF16`, convertido tal cual en BF16 sin cuantizacion mediante la herramienta `rad-convert` de `stilldeadcode/radiance:2.9.0`. El modelo original es un modelo de embeddings multimodal (texto e imagen segun su model card) desarrollado por NVIDIA, con aproximadamente 1.000 millones de parametros y una ventana de contexto de 32.768 tokens.

El contenedor esta pensado para servir el modelo a traves del motor Radiance 2.9.0, que lo expone mediante un endpoint compatible con la API `/v1/embeddings`. La arquitectura declarada en el checkpoint es `mistral3` (campo `model_type`), servida por el plugin `nemotron35_embed`. El modelo base deriva de `mistralai/Ministral-3-3B-Instruct-2512-BF16`, segun los avisos de origen incluidos en el repositorio.

Su relevancia es limitada y muy especifica: no es un modelo nuevo ni un fine-tuning, sino una conversion de formato para un motor de inferencia concreto. Resulta util unicamente para usuarios del ecosistema Radiance que quieran desplegar el modelo de embeddings de NVIDIA sin pasar por el checkpoint original en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral3` (segun `model_type` del checkpoint); plugin de servicio `nemotron35_embed` |
| Parametros totales | Aproximadamente 1B (segun el nombre del modelo; no se detalla en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (limite impuesto en la conversion con `--max-ctx 32768`) |
| Tipos de cuantizacion | Solo BF16; el plugin rechaza lineales cuantizadas ("quantised linears are not implemented yet"), por lo que no hay contenedor IQ8R |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (https://openmdw.ai/license/1-1/) |
| Formato de pesos | Radiance RAD2 (`.rad`), 2,90 GiB (3.115.814.912 bytes); sha256 `3d666cf0bcf3fa38968d8682c240be9703fef10ea7731759562ef7e3e704c458` |

## Arquitectura y entrenamiento

El checkpoint declara `model_type: mistral3`, lo que apunta a una arquitectura transformer de tipo Mistral. El modelo original es un modelo de embeddings multimodal que, segun la model card del contenedor, admite texto e imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La conversion se realizo con el comando `rad-convert <src> --max-spec 0 --max-ctx 32768 -o nemotron-3.5-embed-1b-bf16.rad` sobre el commit `ab4d88adee8bd90a9435da5cc3c44088d9e9faa1` de `nvidia/Nemotron-3.5-Embed-1B-BF16`. Los dos flags son obligatorios para esta arquitectura: `--max-spec 0` anula la capacidad especulativa por defecto porque el plugin sirve con TP1 sin drafting, y `--max-ctx 32768` fija el limite de contexto de embeddings. No se aplico cuantizacion de ningun tipo.

## Capacidades

- Generacion de embeddings de texto, con una ventana de hasta 32.768 tokens por entrada.
- Capacidad multimodal (texto e imagen) heredada del modelo original, segun la model card; el contenedor transporta el checkpoint tal cual.
- Servicio mediante API HTTP compatible con `/v1/embeddings` a traves de Radiance.
- Soporte de procesamiento por lotes configurable (`max-num-seqs: 32` en el ejemplo de despliegue).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo de embeddings, no un modelo generativo.
- Soporte multilingue: no disponible.

## Casos de uso

- Busqueda semantica sobre documentos largos: el limite de 32.768 tokens permite indexar articulos, informes o contratos completos en una sola pasada sin troceado agresivo, generando un unico vector representativo por documento.
- RAG (generacion aumentada por recuperacion): el endpoint `/v1/embeddings` de Radiance puede alimentar un pipeline de recuperacion vectorial junto a un modelo generativo desplegado en el mismo motor.
- Deduplicacion y clustering de contenido: calcular embeddings de un corpus y agrupar por similitud coseno para detectar duplicados o temas recurrentes en bases de conocimiento.
- Busqueda multimodal texto-imagen: si se confirma la capacidad multimodal del modelo original, puede usarse para recuperar imagenes a partir de consultas en lenguaje natural o viceversa.
- Clasificacion y enrutamiento de tickets: embeddings de incidencias de soporte para asignar automaticamente categorias o equipos mediante comparacion con prototipos.
- Moderacion y deteccion de contenido similar: comparar nuevas publicaciones contra un conjunto de referencia de contenido problematico mediante similitud de embeddings.
- Sistemas de recomendacion basados en contenido: representar articulos o productos como vectores y recomendar por proximidad semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para los pesos en BF16 (el archivo `.rad` ocupa 2,90 GiB), mas el overhead de activaciones y KV cache para entradas de hasta 32.768 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el despliegue de ejemplo usa `tp: 1` (una sola GPU). Para cargas concurrentes altas (`max-num-seqs: 32`) se recomienda una GPU de datacenter como A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090), siempre que se reserve memoria para el contexto.
- Opciones de despliegue: exclusivamente Radiance 2.9.0 con el plugin `nemotron35_embed` (el formato `.rad` no es compatible con vLLM, llama.cpp, Ollama ni TGI). Para esos motores habria que usar el checkpoint original `nvidia/Nemotron-3.5-Embed-1B-BF16` en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `nuvoid/radiance-nemotron-3.5-embed-1b-bf16` | ~1B | 32.768 tokens | Radiance RAD2 (BF16) | OpenMDW-1.1 | Conversion del modelo de NVIDIA para el motor Radiance |
| `nvidia/Nemotron-3.5-Embed-1B-BF16` | ~1B | 32.768 tokens | Safetensors (BF16) | OpenMDW-1.1 | Checkpoint original; compatible con motores estandar |
| `mistralai/Ministral-3-3B-Instruct-2512-BF16` | ~3B | No disponible | Safetensors | No disponible | Modelo base citado en los avisos de origen; es un modelo instruct, no de embeddings |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un contenedor de conversion, no un modelo entrenado por `nuvoid`; cualquier limitacion del modelo original de NVIDIA aplica igualmente.
- Solo funciona con Radiance 2.9.0 y el plugin `nemotron35_embed`; no es portable a otros motores de inferencia sin reconvertir desde el checkpoint original.
- No admite cuantizacion: el plugin rechaza lineales cuantizadas, por lo que el consumo de memoria no puede reducirse por debajo de BF16.
- El limite de contexto de 32.768 tokens esta fijado en la conversion y no puede ampliarse en este contenedor.
- La capacidad multimodal (texto e imagen) se menciona en la model card pero no se detalla como se expone a traves de la API de Radiance; conviene verificarla antes de usarla en produccion.
- Idiomas soportados no documentados; no hay garantia de rendimiento multilingue.
- La licencia OpenMDW-1.1 impone obligaciones de atribucion y avisos de origen (archivos `LICENSE` y `NOTICE`); es necesario revisar sus terminos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no aplica de forma directa al ser un modelo de embeddings, pero los sesgos del corpus de entrenamiento original pueden reflejarse en la similitud semantica calculada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-nemotron-3.5-embed-1b-bf16
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Modelo base citado: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Herramienta de conversion: `stilldeadcode/radiance:2.9.0` (referencia citada en la model card; no se proporciona URL)
