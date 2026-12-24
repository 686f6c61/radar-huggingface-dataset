# ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE

## Resumen

ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE es una version de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por ThakiCloud el 23 de diciembre de 2026. Se trata de un modelo MoE (Mixture of Experts) de 56.823.261.808 parametros totales con 3B de parametros activos, segun nomenclatura del modelo base, cuantizado especificamente para vLLM sobre NVIDIA Blackwell. Los expertos enrutados usan NVFP4 (4 bits en pesos y activaciones), las tablas de embeddings N-gram (PLE) estan en FP8 y el resto de componentes permanece en BF16.

El paquete completo ocupa 46.9 GB en disco, lo que equivale a 6.60 bits por peso, y necesita 23.21 GiB de memoria GPU para los pesos, un 65,0 % menos que la version BF16 (66.29 GiB). El autor reporta una diferencia de -0.05 puntos porcentuales en la media de cinco dominios frente a BF16 sobre 2.050 items evaluados, y un rendimiento aproximadamente un 37,2 % superior con 64 peticiones concurrentes (8.648 tokens/s frente a 6.303).

Es relevante para desarrolladores que despliegan modelos MoE grandes en hardware Blackwell y necesitan reducir huella de memoria y mejorar throughput sin perder precision apreciable. El checkpoint solo se ha probado en 1 x NVIDIA B200 con vLLM, y el modelo base lleva etiquetas think en su plantilla de chat (se pueden desactivar mediante `enable_thinking`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con expertos enrutados y expertos compartidos |
| Parametros totales | 56.823.261.808 (modelo original, incluyendo vision y MTP) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en la configuracion de despliegue recomendada) |
| Tipos de cuantizacion | NVFP4 W4A4 (grupo 16, escalas FP8 E4M3) en expertos enrutados; FP8 E4M3 en tablas N-gram PLE; BF16 en el resto; KV cache NVFP4 opcional |
| Idiomas soportados | en, ko, ja, zh, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria vllm) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE con 40 capas de expertos enrutados, 256 expertos por capa y proyecciones gate/up/down, segun la descripcion de archivos incluida en la model card. Ademas de los expertos enrutados, el modelo cuenta con expertos compartidos, router, embeddings, `lm_head`, un modulo MTP (Multi-Token Prediction) y componentes de vision, todos ellos mantenidos en BF16 en esta cuantizacion. Las tablas de embeddings N-gram (PLE) provienen de Qwen/Qwen4-35B-A3B-FP8 y ocupan 20,48 GB en FP8, residiendo en memoria host en lugar de memoria GPU.

La cuantizacion es mixta y selectiva: los expertos enrutados (40 capas x 256 expertos) ocupan 16,11 GB en pesos NVFP4 mas 2,01 GB en escalas FP8 E4M3; las tablas PLE son 20,48 GB; el resto en BF16 suma 8,26 GB. El checkpoint se construyo a partir de la revision `849378c8db0d4537b7c6731738147378729d8920` (2026-12-04), anterior a la actualizacion "Update MTP weights (1207)" de Qwen, por lo que conserva la cabeza MTP anterior y las evaluaciones se realizaron sin MTP. No se detallan en la informacion disponible datos de composicion del dataset de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de formato largo.
- Razonamiento matematico: evaluado en GSM8K, MGSM y matematicas multilingues.
- Conocimiento general: evaluado en MMLU y KMMLU.
- Generacion de codigo: evaluado en HumanEval y MBPP (pass@1).
- Capacidad multilingue en ingles, coreano, japones, chino y arabe (etiquetas oficiales del modelo).
- Modo de razonamiento configurable mediante plantilla de chat con etiquetas think (desactivado en las evaluaciones publicadas con `enable_thinking: false`).
- Soporte de prediccion multi-token (MTP) en el modelo, aunque no se ha probado en esta cuantizacion.
- Componentes de vision presentes en los pesos BF16 del repositorio.
- API compatible OpenAI a traves de vLLM (endpoint `/v1/chat/completions`).

## Casos de uso

- Despliegue de inferencia en NVIDIA Blackwell con vLLM: el checkpoint esta empaquetado para `vllm serve` con `--kv-cache-dtype nvfp4`, lo que reduce la memoria GPU a 23.21 GiB para pesos y permite una configuracion de 32.768 tokens de contexto.
- Servicio conversacional multilingue en produccion (aleman, coreano, japones, chino, arabe, ingles): el modelo ha sido evaluado en GSM8K, MMLU, HumanEval, MBPP, MGSM, KMMLU, KoBEST-BoolQ y generacion long-form, por lo que cubre tareas de chat y conocimiento en esos idiomas con degradacion acotada frente a BF16.
- Generacion de codigo en pipelines de desarrollo: el rendimiento en HumanEval y MBPP (88,67 frente a 87,33 de BF16 en la evaluacion interna) permite integrarlo en flujos de autocompletado y generacion de tests.
- Razonamiento matematico multilingue: los resultados en GSM8K (96,50) y MGSM (89,33) lo hacen adecuado para tutoria o resolucion asistida en varios idiomas.
- Servicios de alto throughput con 64 peticiones concurrentes: el autor reporta 8.648 tokens/s en B200, un 37,2 % mas que BF16, por lo que es util en servidores con cargas concurrentes elevadas.
- Evaluacion comparativa interna de cuantizaciones: el repositorio publica SHA256SUMS, revisiones exactas del modelo base y comparativa frente a NVIDIA/Qwen4-35B-A3B-NVFP4, lo que permite auditar el efecto de la cuantizacion en un entorno reproducible.
- Despliegue con memoria GPU restringida en Blackwell: al pasar de 66.29 GiB (BF16) a 23.21 GiB de pesos, el mismo modelo puede servirse en GPUs con menos memoria, siempre que se use vLLM compilado para Blackwell.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 2.050 items (GSM8K 400, MMLU 400, HumanEval 164 y MBPP 136, MGSM 300, KMMLU 300, KoBEST-BoolQ 100, generacion long-form 250), decodificacion greedy, modo thinking desactivado, semilla 0 y cachead KV NVFP4 en los tres modelos.

| Metrica | BF16 | Este modelo | NVIDIA NVFP4 |
|---|---|---|---|
| Bits por peso (modelo completo) | 16.0 | 6.60 | 6.60 |
| Media cinco dominios | 88.05 | 88.00 | 87.92 |
| Coreano | 79.25 | 77.50 | 77.75 |
| Throughput a 64 concurrentes (tok/s) | 6.303 | 8.648 | 8.777 |
| Memoria GPU para pesos | 66.29 GiB | 23.21 GiB | 23.2 GiB |

| Tarea | BF16 | Este modelo | NVIDIA NVFP4 | Diferencia frente a BF16 (IC 95 % pareado) |
|---|---|---|---|---|
| Matematicas | 96.50 | 96.50 | 97.75 | 0.00 [-1.75, +1.75] |
| Conocimiento | 87.50 | 88.00 | 85.75 | +0.50 [-2.25, +3.50] |
| Codigo (pass@1) | 87.33 | 88.67 | 87.00 | +1.33 [-1.67, +4.33] |
| Matematicas multilingues | 89.67 | 89.33 | 91.33 | -0.33 [-3.33, +2.67] |
| Coreano | 79.25 | 77.50 | 77.75 | -1.75 [-5.00, +1.75] |

El autor no reclama ventaja sobre el checkpoint de NVIDIA: la diferencia es +0.08 puntos porcentuales con IC 95 % de -1.22 a +1.35, que incluye cero. Todos los resultados, incluido BF16, usaron KV cache NVFP4; BF16 con KV cache BF16 no se midio.

## Requisitos de hardware

- VRAM para pesos: 23.21 GiB en GPU (reduccion del 65,0 % frente a 66.29 GiB de BF16).
- Memoria host adicional: 20.48 GB de tablas PLE FP8 residen en memoria host, no en GPU.
- GPU probada: 1 x NVIDIA B200 con driver 580.65.06; el modelo requiere soporte Blackwell para las operaciones NVFP4.
- GPUs recomendadas: B200 (probada); cualquier GPU NVIDIA Blackwell compatible con NVFP4. H200, RTX y otras no han sido probadas segun el autor.
- No se ha verificado su ejecucion en GPUs consumer. Dado el requisito de NVFP4 y de vLLM con `--kv-cache-dtype nvfp4`, no cabe asumir compatibilidad con GPUs no Blackwell.
- Opciones de despliegue: vLLM (probado con vllm 0.1.dev26393+gf247de72b, contenedor `vllm/vllm-openai` con digest `63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`, CUDA 13.2, PyTorch 2.14.0+cu132, transformers 5.24.1, compressed-tensors 0.20.1). No probado con Transformers, SGLang, TensorRT-LLM, llama.cpp, despliegue multi-GPU ni decodificacion especulativa MTP.
- Throughput: 8.648 tok/s con 64 peticiones concurrentes en B200. Latencia individual no disponible en la informacion proporcionada.
- Comando de referencia: `vllm serve ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE --trust-remote-code --max-model-len 32768 --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype=fp8`.

## Comparativa con modelos similares

| Modelo | Bits por peso | Media 5 dominios | Coreano | Memoria GPU pesos | Throughput 64 concurrentes | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE (este) | 6.60 | 88.00 | 77.50 | 23.21 GiB | 8.648 tok/s | apache-2.0 | safetensors (vLLM, compressed-tensors) |
| NVIDIA/Qwen4-35B-A3B-NVFP4 | 6.60 | 87.92 | 77.75 | 23.2 GiB | 8.777 tok/s | no disponible en la informacion | safetensors |
| ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4 | 6.60 | no disponible | no disponible | 23.21 GiB | no disponible | apache-2.0 | safetensors (tablas PLE en BF16, 67.4 GB) |
| ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16 | no disponible | no disponible | no disponible | no disponible | no disponible | apache-2.0 | safetensors (activaciones de 16 bits) |
| Qwen/Qwen4-35B-A3B (BF16) | 16.0 | 88.05 | 79.25 | 66.29 GiB | 6.303 tok/s | apache-2.0 (modelo base) | safetensors |

## Limitaciones y advertencias

- Perdida real en coreano: -1.75 pp frente a BF16 (IC 95 % -5.00 a +1.75); el autor advierte que no se puede descartar una perdida real en ese idioma.
- No es un modelo de 4 bits completo: "NVFP4" solo describe los pesos de expertos; el modelo completo usa 6.60 bits por peso y el resto (atencion, embeddings, router, lm_head, MTP, vision) permanece en BF16.
- Evaluacion limitada: 2.050 items, una sola ejecucion con semilla 0, greedy, thinking desactivado y KV cache NVFP4 en todos los modelos; BF16 con KV cache BF16 no se midio.
- Entorno probado unico: solo 1 x NVIDIA B200 con una version concreta de vLLM. No ha sido validado en H200, RTX, multi-GPU, SGLang, TensorRT-LLM, llama.cpp ni con decodificacion especulativa MTP.
- Checkpoint desactualizado respecto al modulo MTP: se construyo sobre la revision anterior a "Update MTP weights (1207)"; la cabeza MTP puede diferir de la version actual del modelo base y no se ha probado su funcionamiento.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio en el servidor.
- El uso de la funcion de razonamiento (etiquetas think) debe activarse o desactivarse explicitamente en la plantilla de chat; las evaluaciones se hicieron con `enable_thinking: false`.
- Riesgo de alucinacion y sesgos: no se han publicado analisis de sesgos ni tasas de alucinacion en la informacion disponible.
- Idiomas cubiertos oficialmente: en, ko, ja, zh, ar; no se documenta rendimiento en espanol.
- Licencia Apache 2.0 declarada, sin restricciones adicionales conocidas para uso comercial; verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de produccion.
- El checkpoint no ha sido probado con Transformers, de modo que la carga fuera de vLLM no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4-FP8PLE/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del modelo base (origen de tablas PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint NVFP4 de NVIDIA comparado: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Variante W4A4 con tablas PLE en BF16: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A4
- Variante W4A16: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-NVFP4-W4A16
