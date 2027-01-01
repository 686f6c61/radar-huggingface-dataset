# sepsy070716/Qwen3.6-35B-A3B-AMQ5.1-PD1

## Resumen

Qwen3.6-35B-A3B-AMQ5.1-PD1 es una cuantización de tipo Mixture of Experts (MoE) del modelo Qwen3.6-35B-A3B, publicada por el usuario sepsy070716 en Hugging Face y orientada a inferencia en Apple Silicon mediante MLX. El paquete aplica una combinación de ZipfSplitSwitchMLP (160 expertos "hot" en 4 bits g64 y 96 expertos "cold" en 2 bits g64) y Ridge-GPTQ, junto con un módulo de decodificación especulativa denominado AMQ-PD 1.0 con rollback O(1) sobre GatedDeltaNet y un drafter DFlash2. El repositorio ocupa 18,4 GB y se distribuye en seis shards safetensors, incluyendo un ViT de 27 capas para visión.

La relevancia de esta ficha está en que muestra una ruta de compresión agresiva para modelos MoE multimodal en hardware de consumo: frente a la versión stock de Qwen3.6 en 4 bits (19,53 GB), esta cuantización reduce el peso a 17,72 GB (-1,17 GB) y, según los benchmarks publicados por el autor en un M4 con 32 GB de memoria unificada, mejora el prefill de 5K en un 26,4 %, reduce el pico de RAM MLX en 1,69 GiB y sube GSM8K de 56/100 a 66/100. El modelo mantiene capacidades de visión (ViT de 27 capas con 495 tensores y paridad BF16 con cos_sim >= 0,9973) y tool routing, por lo que se posiciona como una alternativa eficiente para despliegues locales de VLMs sobre Apple Silicon.

La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text. La información sobre idiomas soportados no está disponible en la model card; sí aparecen evidencias de uso en coreano en los benchmarks del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (GatedDeltaNet + MLP con switch por expertos) con vision encoder ViT de 27 capas; cuantizacion ZipfSplitSwitchMLP + Ridge-GPTQ; runtime MLX para Apple Silicon |
| Parametros totales | 35B (segun el nombre del modelo Qwen3.6-35B-A3B); recuento de parametros no verificado en la informacion disponible |
| Parametros activos | 3B (segun el nombre del modelo, no verificado) |
| Longitud de contexto | No disponible (los benchmarks mencionan prefill de 5K y tareas de 5K, pero no se especifica la ventana maxima) |
| Tipos de cuantizacion | ZipfSplitSwitchMLP con expertos hot en 4 bits g64 (n_hot=160) y cold en 2 bits g64 (n_cold=96); Ridge-GPTQ; ViT con 8-bit g64 Clipped-LSQ y tensores BF16 |
| Idiomas soportados | No disponibles en la model card; los benchmarks reportan pruebas en coreano e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards: 5 de LLM + model-vision.safetensors); libreria MLX |

## Arquitectura y entrenamiento

Se trata de un VLM MoE con backbone de tipo Qwen3.6 (etiquetas qwen3_5_moe y qwen3.6) al que se le ha aplicado una cuantizacion selectiva por expertos: los 160 expertos mas activos (hot) se mantienen en 4 bits con grupo de 64, mientras que los 96 menos activos (cold) se comprimen a 2 bits g64. El ajuste de los pesos se realiza con Ridge-GPTQ. Adicionalmente, el paquete usa ungated delta net / GatedDeltaNet con un mecanismo de rollback O(1) sin replay, que el autor denomina AMQ-PD 1.0, y se acompaña de un drafter especulativo DFlash2 (y DFlash8 en algun benchmark) para acelerar decodificacion.

La parte visual es un ViT Qwen3-VL de 27 capas con M-RoPE intercalado, 81 lineales de bloque (qkv, proj, fc1) en 8 bits g64 Clipped-LSQ y 252 tensores (patch_embed, pos_embed, merger, linear_fc2, norms, biases) en BF16, todo en un unico model-vision.safetensors de 495 tensores. El autor declara paridad BF16 con cos_sim >= 0,9973 y logits de texto bit-exactos entre with_vision=True y with_vision=False, lo que indica que la rama visual no degrada la generacion text-only.

No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3.6-35B-A3B (numero de tokens, composicion, RLHF/DPO). Los datos publicados corresponden unicamente a la cuantizacion y a los benchmarks de calibracion.

## Capacidades

- Generacion de texto y razonamiento multi-turno en modo conversacional.
- Razonamiento matematico (benchmark GSM8K n=100: 66/100 greedy y 60,33 % +- 0,58 % en 3 semillas).
- Tool routing / function calling (30/30 en routing de texto y 29/30 en routing de voz en el Stage 3 del autor).
- Capacidades de vision: preguntas sobre imagenes (OCR de facturas 4/4, bar_chart 8/8, gradient_edges 2/2, korean_chart_qa 4/4) con TTFT ~1,0-1,2 s y ~42-43 tok/s en decodificacion M=1.
- Capacidades multilingues: los benchmarks demuestran uso en coreano e ingles; otros idiomas no estan documentados.
- Decodificacion especulativa con DFlash2 y DFlash8 (tasa de aceptacion 67-79 % segun tarea) y MTP opcional en AMQ-PD 2.0.
- Modo cjk-guard para evitar fugas de caracteres CJK en respuestas en otros idiomas.
- No se mencionan capacidades de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal en local: el modelo procesa imagenes (facturas, capturas, graficos) junto con texto y mantiene conversaciones multi-turno; los benchmarks muestran 4/4 aciertos en OCR de facturas y bar_chart 8/8 con TTFT ~1 s, lo que lo hace adecuado para desklets de soporte en Apple Silicon.
- Generacion de codigo asistida con tool calling: el routing de herramientas (texto 100 %, voz 96,7 %) y la decodificacion especulativa con DFlash8 (79,6 tok/s en coding_lru_py) permiten integrarlo en asistentes de IDE o pipelines de CI/CD que invocan funciones externas.
- Analisis de documentos financieros o informes con tablas: el modelo resuelve charts e imagenes con precision alta y mantiene el texto en el idioma solicitado gracias al cjk-guard, util en banca o seguros con requisitos de privacidad local.
- Investigacion academica sobre cuantizacion MoE: el repositorio incluye el codigo completo de calibracion (qwen36_calib.py, kernels_zipf.py, zipf_moe.py) y los JSONs de benchmarks verificados, lo que lo convierte en una referencia reproducible para estudiar ZipfSplitSwitchMLP y Ridge-GPTQ.
- Prototipado de agentes con memoria: la combinacion de prefill 244,9 tok/s a 5K y pico de RAM 18,58 GiB permite mantener contexto largo en una maquina de 32 GB, adecuado para asistentes que cargan conversaciones extensas.
- Evaluacion de decodificacion especulativa: los dos modos AMQ-PD 1.0 y 2.0 con benchmark de speedup (hasta 1,92x en 5k_korean_letter) sirven para estudios de throughput en LLMs locales.
- Despliegue en equipos de desarrollo con Apple Silicon M4 de 32 GB: el paquete cabe en memoria unificada con pico 17,81 GiB, por lo que permite uso diario sin GPU dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple Silicon M4 con 32 GB de memoria unificada.

| Metrica | Stock Qwen3.6 4-bit (19,53 GB) | Qwen3.6 AMQ 5.1 (17,722 GB) |
|---|---:|---:|
| Stage 1 coreano (bruto / con `--cjk-guard`) | 24/24 | 23/24 / 24/24 (cjk=0, loop=0) |
| Stage 2 prefill 5K (media 3 ejecuciones) | 193,8 tok/s | 244,9 tok/s (+26,4 %) |
| Stage 2 pico MLX RAM 5K | 20,264 GiB | 18,582 GiB (-1,68 GiB) |
| Stage 2 5K coreano carta / explicar (M=1) | 15,84 / 16,93 tok/s | 18,17 / 18,71 tok/s |
| Stage 2 5K estabilidad | 18/18 (100 %) | 18/18 (100 %) |
| Stage 3 tool routing (texto / voz) | no disponible | 30/30 (100 %) / 29/30 (96,7 %) |
| Stage 4 GSM8K n=100 greedy, max=256 | 56/100 (eos=48, 1409,8 s) | 66/100 (+10,0 pp, eos=60, 1078,6 s) |
| Stage 4 GSM8K 3 semillas | no disponible | 60,33 % +- 0,58 % (61/60/60, cjk=0) |
| Stage 4 pico MLX RAM | 18,507 GiB | 16,820 GiB (-1,69 GiB) |

| Tarea (speculative, pico 19,02 GiB) | AMQ-PD 1.0 | AMQ-PD 2.0 (con MTP+PLD) | Drafter activo |
|---|---:|---:|---|
| json_schema | 84,28 tok/s | 86,12 tok/s | DFlash8 78,6 % |
| coding_lru_py | 79,56 tok/s | 79,15 tok/s | DFlash8 67,2 % |
| korean_tech | 32,61 tok/s | 47,59 tok/s (1,46x) | MTP 81,6 % |
| 5k_korean_letter | 15,09 tok/s | 28,93 tok/s (1,92x) | MTP 52,8 % |
| 5k_korean_explain | 18,59 tok/s | 24,85 tok/s (1,34x) | MTP 70,3 % |
| 5k_code_gen | 31,32 tok/s | 37,56 tok/s (1,20x) | PLD 71,4 % |

| Tarea de QA sobre imagen (196 img tok) | Aciertos | TTFT | Decode (M=1) | Fugas CJK |
|---|---:|---:|---:|---:|
| ocr_invoice | 4/4 | 1,18 s | 42,77 tok/s | 0 |
| bar_chart | 8/8 | 1,01 s | 43,41 tok/s | 0 |
| color_grid (cap 180 tok) | 1/3 (4x4 correcto) | 1,13 s | 42,80 tok/s | 0 |
| gradient_edges | 2/2 | 1,04 s | 42,59 tok/s | 0 |
| korean_chart_qa | 4/4 | 1,06 s | 42,24 tok/s | 0 |

## Requisitos de hardware

- VRAM / memoria unificada: el paquete pesa 17,72 GB y el repo 18,4 GB. Los benchmarks reportan pico MLX de 16,82-18,58 GiB segun tarea y 17,81 GiB con vision activa (active=16,51 GiB sin vision, 17,10 GiB con vision).
- Plataforma recomendada: Apple Silicon con Metal; los datos verificados corresponden a un M4 con 32 GB de memoria unificada.
- GPU CUDA: el stack es MLX, por lo que no se soporta inferencia en GPU NVIDIA en este repo; no se mencionan requisitos para A100, H100 ni RTX 4090.
- Consumer GPU: no aplica directamente por depender de MLX; en Mac con 32 GB cabe holgadamente y en un Mac de 24 GB puede quedar muy justo.
- Opciones de despliegue: cargador propio del repo (`runtime.amq5.qwen36_loader.load_qwen36_amq51` y `load_qwen36_amq51_vlm`), funcion `generate_qwen36_vlm_greedy` para vision, y los modulos de decodificacion especulativa (`runtime/amq_pd/`, `runtime/amq3/`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: prefill 5K 244,9 tok/s; decodificacion M=1 18,17-18,71 tok/s en contexto 5K y ~42-43 tok/s en QA de imagen con 196 tokens; decodificacion especulativa hasta 86,12 tok/s en json_schema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AMQ5.1-PD1 (esta ficha) | 35B MoE (3B activos, segun nombre) | no disponible | GSM8K 66/100; prefill 5K 244,9 tok/s; vision VLM | Apache 2.0 | MLX / Apple Silicon |
| Qwen3.6 4-bit stock (referencia del autor) | 35B MoE | no disponible | GSM8K 56/100; prefill 5K 193,8 tok/s | Apache 2.0 | MLX |
| Qwen3-VL (familia) | variable | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | MLX / CUDA |
| Qwen3.6-35B-A3B-AMQ6-PD2 (variante del mismo autor) | 35B MoE | no disponible | no disponible en la informacion | Apache 2.0 | MLX |

## Limitaciones y advertencias

- Recuento de parametros no verificado: los 35B y 3B activos provienen del nombre del modelo; la propia repo card advierte que el conteo de parametros no esta verificado y no deben inferirse tamanos de pesos ni VRAM a partir de el.
- Contexto maximo no documentado: los benchmarks usan hasta 5K tokens; no se especifica la ventana real del modelo.
- Idiomas no documentados oficialmente: la model card no enumera idiomas soportados; los benchmarks evidencian coreano e ingles y el autor incluye un cjk-guard para evitar fugas de caracteres CJK en otros idiomas, lo que sugiere riesgo residual de mezcla de idiomas.
- Riesgo de alucinacion: no hay datos publicados de evaluaciones de factualidad; como VLM, puede alucinar texto en imagenes o malinterpretar graficos (por ejemplo, color_grid solo 1/3 con cap de 180 tokens).
- Rendimiento de cuantizacion: la cuantizacion AMQ 5.1 no supera el stock en Stage 1 coreano sin cjk-guard (23/24 frente a 24/24), lo que indica ligeras regresiones en tareas especificas y sensibilidad al guard.
- Restricciones de licencia: Apache 2.0 declarada por el autor de la cuantizacion; debe verificarse la licencia del Qwen3.6-35B-A3B base, no incluida en la informacion proporcionada.
- Dependencia de hardware y runtime propietario: el paquete solo funciona con MLX en Apple Silicon; no hay soporte CUDA ni conversiones GGUF publicadas en la informacion disponible.
- Codigo de runtime sin empaquetar: los scripts (`runtime/amq5/...`) se cargan por ruta local, sin versionado ni documentacion de API publica; requiere integrar el codigo del repo manualmente.
- El benchmark de vision usa 196 tokens de imagen y caps especificos; el comportamiento con imagenes de mayor resolucion no esta documentado.
- La variante AMQ-PD 2.0 (MTP+PLD) reporta mejores tasas en tareas coreanas y de codigo largo, pero AMQ-PD 1.0 (esta ficha) obtiene ligeras ventajas en json_schema y coding_lru_py; la eleccion depende del caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ5.1-PD1
- Variante relacionada (drafter MTP 4-bit): https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ6-PD2
- No se han incluido en la informacion proporcionada mas enlaces (paper, blog, demo o repositorio externo).
