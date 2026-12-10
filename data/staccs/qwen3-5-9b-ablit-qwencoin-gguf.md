# staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF

## Resumen

Qwen3.5-9B-Ablit-Qwencoin-GGUF es una cuantizacion GGUF publicada por el usuario staccs (Jarett Dunn) a partir del modelo base DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF. Se trata de un derivado de la familia Qwen3.5 de 9B parametros, sometido a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) por parte de DavidAU y empaquetado aqui en cuatro cuantizaciones optimizadas para inferencia local con llama.cpp, junto con un proyector multimodal de vision en BF16.

El modelo se presenta como parte de la "flota QwenCoin", un conjunto de artefactos que el autor acompaña de shards de verificacion (Qwencoin y Leanify/1) orientados a validar el razonamiento de agentes. La model card describe un motor propio llamado TensorFold, del que afirma que sus loaders para ROCm, MLX y MPS estan en pull requests abiertas y que aun no ha generado tokens desde ningun checkpoint. El pipeline declarado es image-text-to-text, lo que indica soporte de entrada de imagen ademas de texto.

Es relevante ahora porque ofrece una via practica de ejecutar un modelo de 9B con Multi-Token Prediction (MTP) y vision en equipos de consumo (16 a 24 GB de memoria unificada o GPUs de 12 GB en adelante), con cuantizaciones que van de 6,29 GiB a 10 GiB. La licencia declarada es Apache-2.0, aunque el caracter "uncensored" del modelo base condiciona su uso responsable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con Multi-Token Prediction (MTP) nativo; pesos en formato GGUF para llama.cpp |
| Parametros totales | 456.010.480 (dato del campo safetensors del repo); la model card y el nombre indican 9B, discrepancia no resuelta en la informacion disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | hasta 65.536 tokens en la configuracion recomendada de llama-server (`-c 65536`) |
| Tipos de cuantizacion | IQ4_NL (6,29 GiB), Q4_K_M (6,50 GiB), Q6_K (8,16 GiB), Q8_0 (10,00 GiB); proyector de vision mmproj-BF16 (0,86 GiB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `model-qwencoin-circuits.safetensors` como shard auxiliar |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento original del modelo Qwen3.5 subyacente: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la cadena de derivacion: un modelo Qwen3.5 de 9B fue convertido por DavidAU en una variante "Heretic uncensored" mediante abliteration (supresion de la direccion de rechazo en los pesos), y despues staccs lo cuantizo a GGUF preservando la capacidad MTP.

La innovacion tecnica destacada es Multi-Token Prediction (MTP) nativo, que permite decodificacion especulativa mediante el flag `--spec-type draft-mtp` de llama.cpp, con velocidades declaradas de aproximadamente 40 a 56 tokens/s en la cuantizacion IQ4_NL. El autor añade shards de verificacion "weight-resident": Qwencoin (circuitos de verificacion Lean 4) y Leanify/1 (cuatro capas de validacion de razonamiento de agentes basadas en hashes SHA-256, juegos de forma exacta con `nash_step` y compuertas de custodia BIP340). La model card advierte que el modo "circuits" esta en estado `pending bake` y que no existe manifiesto `qwencoin-circuits.json`, por lo que estas capas no deben considerarse funcionales sin verificacion adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos y modo de razonamiento configurable (`--reasoning off` en los flags recomendados).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text con proyector mmproj-BF16).
- Decodificacion especulativa con Multi-Token Prediction (MTP) para acelerar la generacion.
- Comportamiento "uncensored" y "abliterated": menor tendencia a rechazar peticiones.
- Soporte declarado de shards de verificacion de razonamiento de agentes (Qwencoin, Leanify/1), en estado pendiente de integracion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener dialogos multi-turno con hasta 65.536 tokens de contexto, adecuado para ejecucion en un Mac con memoria unificada de 16 a 24 GB usando IQ4_NL.
- Procesamiento de documentos con imagenes: gracias al proyector mmproj-BF16, puede recibir capturas, diagramas o paginas escaneadas y responder en texto, util para extraccion de informacion en escritorio.
- Generacion de texto sin filtros para investigacion: el caracter abliterated lo hace apropiado para estudiar comportamiento de modelos sin mecanismos de rechazo, siempre en entornos controlados.
- Prototipado rapido con llama.cpp: los flags recomendados (`--jinja -fa on -ngl 99`) permiten levantar un servidor compatible con la API de OpenAI en una sola GPU de 12 GB o mas.
- Evaluacion de decodificacion especulativa: sirve como banco de pruebas para medir el impacto de MTP en throughput (36,2 tokens/s medidos en Strix Halo con Q4_K_M).
- Despliegue en hardware AMD o Apple Silicon: la model card declara compatibilidad con builds HIP, Vulkan y Metal, lo que facilita su uso en equipos sin CUDA.
- Experimentacion con verificacion de agentes: los shards Qwencoin y Leanify/1, aunque pendientes, permiten explorar flujos de validacion de razonamiento con hashes y juegos de forma exacta.

## Benchmarks y rendimiento

La model card solo aporta mediciones de velocidad, no de calidad. Se presentan a continuacion:

| Metrica | Valor | Entorno |
|---|---|---|
| Prefill (pp512) | 906 tokens/s | Strix Halo, llama-bench, HIP, Q4_K_M |
| Generacion (tg128) | 36,2 tokens/s | Strix Halo, llama-bench, HIP, Q4_K_M |
| Generacion con MTP | ~40 a 56 tokens/s | IQ4_NL, `--spec-type draft-mtp` (declarado por el autor) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas KV en fp16 a 8.192 tokens, 0,25 GiB): IQ4_NL 6,54 GiB; Q4_K_M 6,75 GiB; Q6_K 8,41 GiB; Q8_0 10,25 GiB.
- Cabe en GPU de consumo: todas las cuantizaciones entran en 24 GB (RTX 4090, RTX 3090) y en 12 GB o mas segun el autor; IQ4_NL es la recomendada para Macs de 16 a 24 GB y GPUs de 12 GB en adelante.
- GPUs recomendadas: RTX 4090, RTX 3090, A100, H100 para mayor throughput; el autor mide en un Strix Halo de 128 GB con pool HIP de 107,87 GiB.
- Opciones de despliegue: llama.cpp y llama-server (flags recomendados con `--jinja -fa on -ngl 99 -c 65536 -np 1 -ctk q8_0 -ctv q8_0 -b 2048 -ub 512 --reasoning off --spec-type draft-mtp`); builds HIP, Vulkan y Metal. ROCm, MLX y MPS via TensorFold estan en pull requests abiertas y sin tokens generados aun.
- Latencia y throughput: 36,2 tokens/s en generacion y 906 tokens/s en prefill sobre Strix Halo con Q4_K_M; el autor declara 40 a 56 tokens/s con MTP en IQ4_NL.

## Comparativa con modelos similares

La informacion disponible no incluye datos de benchmarks de calidad que permitan una comparacion rigurosa con alternativas. Se ofrece una comparacion estructural basica:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Ablit-Qwencoin-GGUF | 9B (declarado) | 65.536 | Apache-2.0 | GGUF | Abliterated, MTP, vision, solo ingles |
| Modelo base DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF | 9B (declarado) | no disponible | Apache-2.0 | GGUF | Origen de la cuantizacion, sin shards Qwencoin |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- El proceso de abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado, danino o ilegal; no es recomendable para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion inherente a los modelos de 9B, agravado por la ausencia de benchmarks de calidad publicados.
- Discrepancia entre el tamano declarado (9B) y el campo de parametros del repo (456.010.480); conviene verificar los pesos antes de dimensionar el hardware.
- El modo "circuits" de Qwencoin esta en estado `pending bake`: no hay manifiesto que cubra `model-qwencoin-circuits.safetensors`, por lo que no debe asumirse que la verificacion Lean 4 funciona.
- Los loaders de TensorFold para ROCm, MLX y MPS no han generado tokens desde ningun checkpoint; el soporte es solo prometido.
- La licencia Apache-2.0 se hereda del modelo base, pero el uso comercial de una variante uncensored exige revision legal y de politica de contenido propia.
- La informacion sobre tool calling, function calling y comportamiento agentico no esta documentada.
- El repositorio ocupa 37,2 GB, muy superior a la suma de las cuantizaciones listadas, lo que sugiere artefactos adicionales no detallados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Repositorio QwenCoin: https://github.com/staccDOTsol/qwencoin
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Servicio de inferencia: https://aichat.fyi
- Perfil del autor en Hugging Face: https://huggingface.co/staccs
- Perfil del autor en GitHub: https://github.com/staccDOTsol
- Espacio de trabajo del autor: https://huggingface.co/spaces/staccs/work
