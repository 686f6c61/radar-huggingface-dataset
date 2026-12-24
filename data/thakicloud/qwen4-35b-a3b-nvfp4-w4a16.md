# ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16

## Resumen

Qwen4-35B-A3B-NVFP4-W4A16 es una cuantizacion weight-only del modelo base Qwen/Qwen4-35B-A3B, publicada por ThakiCloud como Research Preview v0.1. Solo los pesos de los expertos enrutados del MoE se almacenan en NVFP4 (FP4 E2M1 con grupo de 16 y escala FP8); el resto de componentes —atencion, expertos compartidos, router, embeddings, `lm_head`, la tabla de embeddings N-gram (PLE), la cabeza MTP y el tower de vision— permanece en BF16. Se construye con la receta NVFP4 estandar de `llmcompressor`, por lo que es una reproduccion de metodos existentes, no un algoritmo nuevo.

El checkpoint ocupa 67,4 GB, de los cuales unos 41 GB corresponden a la tabla PLE en BF16. La memoria de pesos medida en GPU al cargar es de 23,2 GiB, frente a 66,29 GiB en BF16, con una media efectiva de aproximadamente 9,5 bits por parametro sobre el total. El modelo conserva las capacidades del base (generacion de texto, vision, tool calling, modo de razonamiento) y esta pensado para despliegues con vLLM que necesiten reducir huella de memoria sin salir del ecosistema Qwen4.

Su relevancia actual radica en que demuestra un esquema mixto NVFP4/W4A16 aplicado a un MoE de gran escala con decodificacion especulativa nativa (MTP), ofreciendo throughput comparable o superior al BF16 en un unico B200 a cambio de una degradacion de logits medible pero sin perdida de precision apreciable en el conjunto de desarrollo interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mixture-of-experts y MTP), incluye tower de vision |
| Parametros totales | 40.717.134.483 (pesos en registro); el checkpoint original tiene 56,8 B de parametros |
| Parametros activos | no disponible (modelo base con nomenclatura A3B) |
| Longitud de contexto | no disponible como spec oficial; el comando de ejemplo usa `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 weight-only para expertos enrutados (W4A16); FP8/NVFP4-PLE planeados como follow-up |
| Idiomas soportados | en, ko, ja, zh, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compatible con `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE del tipo Qwen4, con expertos enrutados en 40 capas y 256 expertos por capa (gate, up y down), lo que supone 30.720 lineares cuantizados. La cuantizacion se aplico unicamente a esos lineares mediante el esquema `nvfp4-pack-quantized`: pesos a 4 bits FP4 E2M1 con grupo de 16 y escala FP8, sin calibracion porque las activaciones se mantienen en 16 bits (weight-only). El resto del grafo —atencion, expertos compartidos, router, embeddings, `lm_head`, tabla PLE, cabeza MTP y tower de vision— se mantiene en BF16. El kernel MoE observado en vLLM es `MarlinExperts [w=nvfp4, a=none]`, ruta weight-only.

La unica innovacion destacable respecto al base es el mantenimiento de la cabeza MTP (multi-token prediction) en BF16 para habilitar decodificacion especulativa nativa sin pesos adicionales; la clave `mtp.*` se excluye de la cuantizacion via `quantization_config.ignore`. No se ha publicado informacion sobre datos de entrenamiento, tokens, composicion del dataset ni procesos de RLHF/DPO, porque este repositorio solo modifica los pesos y la configuracion del base.

## Capacidades

- Generacion de texto en modo chat y modo de razonamiento (`--reasoning-parser qwen4`, etiquetas think).
- Vision: pipeline `image-text-to-text`, con el tower de vision conservado en BF16.
- Tool calling y function calling nativos (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Agentes multi-paso y tareas con encadenamiento de herramientas.
- Multilingue en ingles, coreano, japones, chino y arabe.
- Decodificacion especulativa nativa mediante MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`).
- Cache KV en NVFP4 e indexador KV en FP8 (flags de vLLM empleadas en las mediciones).
- No se documenta soporte de audio ni de vision en tiempo real.

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre ingles, coreano, japones, chino y arabe, y el despliegue en vLLM con `--max-model-len 16384` permite conversaciones multi-turno de contexto medio sin superar la memoria de una unica B200.
- Agentes con tool calling: la combinacion de parser de tool calling en vLLM y modo de razonamiento hace viable construir flujos de agente que invoquen APIs externas y validen resultados en varias iteraciones.
- Analisis de documentos con imagenes: el tower de vision en BF16 permite usar el pipeline `image-text-to-text` para resumir o extraer datos de capturas, facturas o formularios.
- Generacion de codigo en pipelines de CI/CD: el modelo expone function calling y razonamiento, y puede servirse con throughput sostenido (miles de tokens/s a concurrencia alta) en un nodo B200 para revisar, corregir o generar codigo en lote.
- Despliegue en entornos con memoria limitada: gracias a los 23,2 GiB de pesos en GPU, frente a los 66,29 GiB del BF16, encaja en configuraciones con tensor parallelism 1 sin perder la cabeza MTP.
- Investigacion en cuantizacion: como Research Preview con configuracion reproducible y metricas KL/top-1 publicadas, sirve para estudios de degradacion de logits en MoE cuantizados.
- Traduccion y resumen multilingue de soporte interno: el conjunto de idiomas soportados cubre los casos habituales de empresas con mercados asiaticos y de Oriente Medio.
- Generacion asistida con especulacion: los factores medidos de hasta 1,36x frente a BF16 a concurrencia 64 con MTP1 lo hacen apto para cargas de generacion intensiva donde el coste por token importa.

## Benchmarks y rendimiento

Conjunto de desarrollo interno (965 items, conocimiento y tool calling, multilingue; no es un benchmark publico):

| Configuracion | Precision | Delta vs BF16 |
|---|---|---|
| BF16 | 84,56 % | - |
| W4A16 | 84,46 % | -0,10 pp |

Metricas de degradacion de logits (400 secuencias, KL top-64 truncada sobre logits del profesor):

| Comparacion | KL_topk | Top-1 agreement | Perplejidad |
|---|---|---|---|
| BF16 vs BF16 | 0,0099 | 98,1 % | - |
| W4A16 vs BF16 | 0,0907 | 89,6 % | +1,42 % |

Throughput en un NVIDIA B200 (driver 580.65.06), prompts DEV, prefix caching desactivado, mediana de 3 ejecuciones (dispersion <= 3 %):

| Configuracion | c=1 | c=8 | c=64 |
|---|---|---|---|
| BF16 | 352 | 1.507 | 4.162 |
| W4A16 | 294 | 1.459 | 4.195 |
| BF16 + MTP1 | 471 | 1.972 | 5.552 |
| W4A16 + MTP1 | 428 | 2.018 | 5.653 |

## Requisitos de hardware

- Memoria de pesos en GPU al cargar: 23,2 GiB (BF16: 66,29 GiB). La tabla PLE de 41 GB no esta residente en GPU en el setup medido; el uso de memoria host no se midio.
- GPU recomendada: NVIDIA B200, unica GPU sobre la que se han publicado mediciones.
- Consumer GPU: no disponible; no se han publicado pruebas en RTX 4090 ni similares. La cuantizacion solo deja en 4 bits los expertos enrutados, por lo que el resto de pesos sigue en BF16 y una GPU consumer probablemente no tenga capacidad suficiente.
- Despliegue: vLLM con `--trust-remote-code --tensor-parallel-size 1 --max-model-len 16384 --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --reasoning-parser qwen4 --enable-auto-tool-choice --tool-call-parser qwen4`. Verificado solo con la imagen `vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`.
- Decodificacion especulativa: `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`; 1 token es el valor recomendado, 3 tambien carga pero reduce mas la capacidad KV.
- Throughput medido: hasta 4.195 tokens/s a c=64 en W4A16 y 5.653 tokens/s con MTP1; a c=1, 294 y 428 tokens/s respectivamente.
- Capacidad KV: 4,62 M tokens en BF16 frente a 3,67 M tokens con 1 token MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-W4A16 | 40,72 B registrados (56,8 B efectivos del base) | no disponible (ejemplo a 16.384) | 84,46 % en dev interno; 4.195 tok/s c=64 | Apache-2.0 | Hugging Face, vLLM (build concreto) |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8 B | no disponible | 84,56 % en dev interno; 4.162 tok/s c=64 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B variantes FP8/NVFP4-PLE | no disponible | no disponible | no disponible | no disponible | mencionadas como existentes |

No se dispone de datos para otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Research Preview: no hay afirmacion de no-inferioridad estadistica ni evaluacion independiente a gran escala; no debe describirse como lossless.
- Degradacion de logits real y medible (KL 0,0907 frente a 0,0099 del suelo BF16-BF16), aunque sin efecto apreciable en la precision del conjunto de desarrollo.
- Mediciones realizadas en un unico B200 con salidas cortas; comportamiento en contexto largo y con presion de KV no ha sido probado.
- El uso de MTP reduce la capacidad KV (de 4,62 a 3,67 M tokens con 1 token).
- Verificado con un unico build de vLLM; compilaciones sin soporte para MoE NVFP4 de Qwen4 pueden fallar al cargar.
- Tamano de archivo superior (67,4 GB) por mantener la PLE en BF16; existen variantes FP8/NVFP4-PLE de terceros mas pequenas.
- El uso de memoria host no se ha medido; el setup asume PLE fuera de GPU.
- Comparativa truncada a 8.192 tokens: 47 items truncados tanto en BF16 como en W4A16, por lo que no introduce sesgo en el delta, pero limita la validez para contextos largos.
- Calidad por idioma no validada independientemente; los diferenciales por idioma estan dentro del ruido de muestra pequena.
- Las ratios de throughput con MTP provienen de trabajos separados, no de un experimento emparejado, y la preservacion de calidad de MTP solo se comprobo a concurrencia <= 13.
- Licencia Apache-2.0 heredada del base, sin restricciones adicionales conocidas, pero sujeta a los terminos y avisos del repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card en coreano: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16/blob/main/MODEL_CARD.ko.md
