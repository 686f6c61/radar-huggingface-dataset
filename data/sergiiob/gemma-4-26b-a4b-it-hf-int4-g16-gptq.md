# SergiioB/gemma-4-26B-A4B-it-HF-INT4-G16-GPTQ

## Resumen

`SergiioB/gemma-4-26B-A4B-it-HF-INT4-G16-GPTQ` es una cuantizacion GPTQ en formato propietario `hf_int4_g16` del modelo `google/gemma-4-26B-A4B-it`, un transformer de tipo Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El checkpoint lo publica el desarrollador independiente SergiioB y esta pensado especificamente para ejecutarse sobre GPUs Intel Arc (arquitectura Xe2 / Battlemage) mediante los runners `xe-serve` y `vllm-hf-int4-g16-xpu`.

El problema que resuelve es la falta de soporte nativo de pesos INT4 empaquetados en hardware Intel Arc dentro del ecosistema vLLM estandar. El autor define un formato de empaquetado propio que almacena ocho pesos INT4 en un unico `int32` (`q_pack`), junto con escalas de grupo de 16 elementos, y aporta kernels Xe2 DPAS y una extension de vLLM para servir el modelo tanto en modo texto como multimodal.

La relevancia actual radica en que demuestra que un MoE de 26B puede servirse en una unica GPU de consumo profesional Intel (Arc Pro B70 de 32 GB) a 86 tok/s en decodificacion con prompts cortos y 58 tok/s con contexto de 7.271 tokens, manteniendo una divergencia KL de 0,045 frente a la referencia BF16, un 68 % inferior a la cuantizacion RTN ingenua. El checkpoint ocupa 15,8 GB en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26.000 millones (logicos); 4.782.254.926 elementos fisicos en safetensors por el empaquetado INT4 8x |
| Parametros activos | Aproximadamente 4.000 millones por token (segun nomenclatura A4B) |
| Longitud de contexto | 32.768 tokens por defecto; configurable hasta 131.072 en `xe-serve` (`--max-seq`) |
| Tipos de cuantizacion | INT4 con grupo de 16 (`hf_int4_g16/2`); dense linears en W4A8 y expertos en W4A16 en modo `auto`; embeddings, routers, norms y `layer_scalar` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors con empaquetado INT4 propietario (`q_pack` int32), GPTQ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Google con 26B parametros totales y 4B activos, disenado para activar solo un subconjunto de expertos por token. La cuantizacion se ha realizado con GPTQ secuencial de Hessiana completa (`full_h_uncentered_gptq_v1`) sobre un corpus envolvente con chat template, con `eval_start_pos = 19` y `--min-expert-tokens auto = 2816`. Se cuantizaron las 205 capas lineales densas y las 11.520 matrices de expertos enrutados, aplicando rotaciones Hadamard Had128 y Had64 para reducir el error de cuantizacion.

El checkpoint conserva en BF16 los embeddings, los routers, las capas de normalizacion y el `layer_scalar`. El formato `hf_int4_g16/2` (`xe2_dpas_native_v1`) empaqueta ocho pesos INT4 en un `int32`, lo que explica que el badge de Hugging Face muestre solo unos 7B de elementos fisicos pese a contener los pesos completos de 26B. El autor verifica la integridad byte a byte: 35.923 de 35.923 tensores y 10 de 10 ficheros no-peso coinciden bit a bit con el manifiesto SHA-256.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con muestreo recomendado `temperature 1.0`, `top_p 0.95`, `top_k 64`.
- Generacion de codigo: la bateria de evaluacion incluye pruebas de codigo (2/2 superadas) y la perplexity en dominio Code es de 12,15 frente a 12,17 en BF16.
- Tool calling / function calling: soportado en vLLM XPU con `--enable-auto-tool-choice --tool-call-parser gemma4`; la bateria reporta 7/12 en pruebas de herramientas.
- Razonamiento multi-paso y agentes: soportado a traves del servidor compatible con OpenAI (`/v1/chat/completions`, streaming).
- Capacidades multimodales: el runner `vllm-hf-int4-g16-xpu` sirve el modelo con soporte multimodal completo; `xe-serve` es solo texto.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de decodificacion especulativa Suffix-4 (`--suffix-draft 4`), que eleva el throughput de 98,1 a 118,9 tok/s en tareas de matematicas.
- KV cache configurable: `auto`, `fp8` (desaconsejado en esta plataforma) o `int8-shared` para GPUs de 16 GB.

## Casos de uso

- Asistencia de codigo en estaciones de trabajo con GPU Intel Arc: el modelo puede generar funciones, refactorizar y explicar codigo con perplexity en dominio Code practicamente identica a BF16 (12,15 frente a 12,17), lo que permite usarlo como copiloto local sin depender de la nube.
- Servicio de chat autoalojado en una unica Arc Pro B70: con 32.768 tokens de contexto y 86 tok/s en decodificacion con prompts cortos, es viable para equipos pequenos que necesiten un asistente conversacional con soberania de datos.
- Procesamiento de documentos largos: con contexto de hasta 131.072 tokens (sujeto a VRAM) y 58 tok/s a 7.271 tokens de entrada, se puede usar para resumir informes, contratos o bases de codigo extensas.
- Agentes con tool calling: la integracion con `--enable-auto-tool-choice` y el parser `gemma4` permite construir pipelines de agentes que invoquen APIs externas, consulten bases de datos o ejecuten calculos.
- Razonamiento matematico asistido: el modo Suffix-4 eleva el throughput a 118,9 tok/s en tareas de matematicas, adecuado para tutoria o resolucion de problemas paso a paso.
- Despliegue en hardware de 16 GB: con `--kv-dtype int8-shared --max-seq 8192` el modelo cabe en una Arc Pro B50, habilitando inferencia de un MoE de 26B en una GPU de gama de entrada profesional.
- Evaluacion y prototipado de cuantizacion: al incluir manifiestos SHA-256 y scripts de verificacion, sirve como referencia reproducible para investigadores que estudien el impacto de GPTQ frente a RTN en MoE.

## Benchmarks y rendimiento

Calidad frente a BF16 (offline, causal, con chat template):

| Armazon | WT2 KL | WT2 PPL | WT2 top-1 | Code KL | Code PPL | Code top-1 | OOD Chat KL | OOD Chat PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 0,0000 | 25,49 | 100,00 % | 0,0000 | 12,17 | 100,00 % | 0,0000 | 1222,45 |
| RTN W4A16 | 0,1438 | 26,01 | 88,49 % | 0,1863 | 12,94 | 88,79 % | 1,3569 | 965,51 |
| V2 GPTQ W4A16 | 0,0451 | 24,86 | 93,61 % | 0,0555 | 12,15 | 94,07 % | 0,4136 | 1109,70 |
| V2 GPTQ AUTO (servido) | 0,0460 | 24,90 | 93,61 % | 0,0561 | 12,16 | 94,02 % | 0,4512 | 1134,73 |

Frente a RTN, el modo `V2_GPTQ_AUTO` reduce la deriva KL un 68,0 % (WT2), 69,9 % (Code) y 66,7 % (OOD Chat). La bateria determinista de 26 items (greedy, seed 4242) obtiene 20/26 frente a 17/26 de RTN.

Velocidad en una Arc Pro B70 (32 GB, 230 W, `--kv-cache-dtype auto`, 256 tokens de salida, medianas de n=3):

| Tokens de prompt | Decode tok/s | TTFT | Prefill tok/s |
|---:|---:|---:|---:|
| 71 | 86,04 | 0,069 s | 1030,6 |
| 7.271 | 58,24 | 11,91 s | 610,4 |
| 28.766 | 40,49 | 152,30 s | 188,9 |

Paridad servido vs offline: WT2 servido 24,7174 frente a offline 24,9014 (0,739 %); Code servido 12,2540 frente a 12,1614 (0,761 %); umbral `tol = 1,0 %` superado.

## Requisitos de hardware

- VRAM estimada: 15,8 GB de pesos; con KV cache `auto` y 8K de contexto el consumo en una B50 es de 13,91 GiB mas 1,00 GiB de reserva en modo `int8-shared`.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) para contexto completo de 32K-131K; Arc Pro B60/B65 (24-32 GB) con Suffix-4; Arc Pro B50 (16 GB) en modo KV compacto a 8K.
- No esta soportado en GPUs NVIDIA ni AMD segun la informacion disponible; los kernels son Xe2 DPAS nativos.
- Opciones de despliegue: `xe-serve` (C++20 nativo, sin Python, solo texto) y `vllm-hf-int4-g16-xpu` (vLLM XPU, multimodal y tool calling).
- Latencia: TTFT de 0,069 s con prompts cortos y 11,91 s con 7.271 tokens; prefill de 1.030 tok/s en el mejor caso.
- Throughput: 98,1 tok/s serial y 118,9 tok/s con Suffix-4 en tareas de matematicas; 86 tok/s en decodificacion con prompt corto.
- Carga en frio desde NVMe: 3,6 s.
- Requisitos de software: Linux con `intel-level-zero-gpu` / `libze-dev`, `cmake >= 3.20`, `g++` con C++20 y `huggingface_hub`; permisos de grupo `render` y `video`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este checkpoint (gemma-4-26B-A4B-it INT4 GPTQ) | 26B totales / 4B activos | 32K por defecto, hasta 131K | safetensors INT4 empaquetado | Gemma | Intel Arc Xe2 |
| `google/gemma-4-26B-A4B-it` (BF16) | 26B totales / 4B activos | no disponible | safetensors BF16 | Gemma | GPU genericas |
| RTN W4A16 del mismo modelo | 26B totales / 4B activos | 32K | safetensors INT4 | Gemma | Intel Arc Xe2 |

La comparativa con alternativas de otros fabricantes (por ejemplo, MoE de tamano similar en formato GGUF o AWQ) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `hf_int4_g16` es propietario del autor: no funciona con vLLM estandar, llama.cpp, Ollama ni TGI sin la extension `vllm-hf-int4-g16-xpu` o `xe-serve`.
- Dependencia de hardware Intel Arc Xe2; no hay soporte documentado para NVIDIA, AMD ni CPU.
- El badge de Hugging Face muestra un recuento de parametros fisicos erroneo (unos 7B) por el empaquetado 8x INT4; no debe interpretarse como el tamano real del modelo.
- En `vllm/vllm-openai-xpu:v0.31.0`, el KV cache `fp8` degrada la decodificacion de 58,2 a 24,2 tok/s a 8K; debe usarse `--kv-cache-dtype auto`.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google antes de desplegar en produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- La bateria de evaluacion es pequena (26 items) y de autoria del propio publicador; la puntuacion de tool calling es la mas baja (7/12), lo que sugiere fragilidad en ese dominio.
- El modelo se publico en diciembre de 2026 y acumula 61 descargas y 0 likes; el soporte de la comunidad es practicamente inexistente.
- Requiere Linux con runtime Intel Level Zero; no hay soporte Windows documentado.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/gemma-4-26B-A4B-it-HF-INT4-G16-GPTQ
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Runner nativo: https://github.com/SergiioB/xe-serve
- Extension vLLM XPU: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Cookbook de inferencia (receipts): https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook (ruta `results/gemma4-26b-a4b/hf-int4-g16-v2-20261201`; URL truncada en la informacion disponible)
