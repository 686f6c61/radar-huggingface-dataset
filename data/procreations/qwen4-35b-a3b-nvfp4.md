# ProCreations/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations. Se trata de un checkpoint en formato NVFP4 (W4A4, block_size=16) generado con NVIDIA ModelOpt 0.48.0, pensado para servir el modelo en SGLang y vLLM sobre hardware Blackwell con el maximo rendimiento del perfil MoE NVFP4. El autor declara que iguala el tamano en disco de otra cuantizacion NVFP4 de referencia (46,9 GB) pero mejora la divergencia KL frente a BF16 en todos los dominios evaluados.

El modelo base es un transformer MoE con 39.858.509.680 parametros totales (segun los safetensors) y una arquitectura hibrida que combina capas Gated DeltaNet (estado lineal) con capas de Qwen Sparse Attention (QSA), ademas de un tower de vision y pesos de decodificacion especulativa MTP (NextN). La cuantizacion preserva en BF16 sin perdida la "espina dorsal" del modelo (capas DeltaNet, atencion dispersa, indexadores QSA, hiperconexiones de 4 flujos, expertos compartidos, routers, embeddings, lm_head, vision tower y los 31 pesos MTP), y solo cuantifica a FP4 las 40 capas MoE enrutadas (30.720 proyecciones de experto) y la tabla de embeddings PLE.

La relevancia de esta ficha es practica: permite desplegar un modelo de ~40B parametros con contexto largo y vision en un footprint de 46,9 GB, con una degradacion medida frente a BF16 muy contenida (KLD medio de 4 dominios de 0,03935 frente a 0,02188 del FP8 oficial). Esta pensado para entornos de produccion con GPUs Blackwell (B200) y stacks SGLang o vLLM, no para consumo en GPUs de gama de consumo sin cuantizacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention (QSA), hiperconexiones de 4 flujos, vision tower y cabezas MTP (NextN) |
| Parametros totales | 39.858.509.680 |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (se evalua long context a 8K; el maximo no se especifica) |
| Tipos de cuantizacion | NVFP4 W4A4 (block_size=16) en capas MoE; espina dorsal en BF16; tabla PLE en FP8-E4M3 con 128 shards |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint MIXED_PRECISION de ModelOpt, compatible con SGLang y vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida: 30 capas Gated DeltaNet (mecanismo de estado lineal, tipo SSM/linear attention) combinadas con 10 capas de Qwen Sparse Attention (QSA) con indexadores dedicados, hiperconexiones de 4 flujos, un tower de vision y 31 pesos de decodificacion especulativa MTP (NextN). El bloque MoE consta de 40 capas enrutadas con 30.720 proyecciones de experto en total, mas expertos compartidos y routers. Esta mezcla busca eficiencia en contexto largo (las capas lineales reducen el coste de atencion) manteniendo calidad de atencion densa en capas seleccionadas.

El proceso de cuantizacion de esta ficha, documentado por el autor, usa ModelOpt 0.48.0 con optimizacion de escalas por bloque ponderada por Hessiano (`local_hessian` con `fp8_scale_sweep=True`) sobre las 40 capas MoE, calibrada con 192 secuencias de 2048 tokens (~393K tokens) de dominios multiples (codificacion agentica, ingenieria de software, razonamiento matematico, seguimiento de instrucciones) mas datos auto-destilados del propio Qwen4 en BF16. Se aplica ademas un calibrador de headroom de activaciones (`NVFP4ActHeadroomCalibrator`, anchor_percentile=1.0, upper_percentile=99.99, rho=16384.0) para evitar el recorte de outliers y la inflacion de tokens en modo thinking. La tabla PLE de 20.5B se cuantiza en CPU con su amax global real y se almacena en 128 shards FP8 para evitar un bug de ModelOpt con `nn.Embedding` en grafo.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo thinking (el autor menciona control de inflacion de tokens en modo thinking).
- Codificacion agentica y de ingenieria de software: el calibrado cubre dominios de agentic coding y software engineering.
- Razonamiento matematico: dominio de calibracion y de evaluacion (math_reasoning).
- Vision: el tower de vision se preserva en BF16 sin perdida.
- Decodificacion especulativa: incluye los 31 pesos MTP (NextN) en BF16, lo que habilita speculative decoding en SGLang/vLLM.
- Contexto largo: evaluado en long_context a 8K; soporte de atencion lineal (DeltaNet) para eficiencia.
- Tool calling / function calling: no confirmado explicitamente en la informacion; el dominio agentic sugiere soporte, pero no se documenta la interfaz.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de inferencia en produccion sobre Blackwell: desplegar el checkpoint con SGLang (`qwen4` branch) o vLLM aprovechando el perfil NVFP4 W4A4 para maximizar throughput de las 40 capas MoE. Adecuado porque el checkpoint esta disenado y verificado con kernels reales de Blackwell.
- Codificacion agentica en pipelines de CI/CD: usar el modelo como agente que genera parches y ejecuta herramientas, apoyandose en el calibrado especifico para agentic coding y en el modo thinking controlado para no inflar tokens.
- Asistente de razonamiento matematico: tareas de resolucion de problemas con cadena de pensamiento, donde el autor reporta KLD bajo en math_reasoning (0,02324) frente a BF16.
- Procesamiento de documentos con vision: extraccion y comprension de imagenes y documentos escaneados, gracias al vision tower preservado en BF16.
- Analisis de contexto largo (8K): resumen y QA sobre documentos extensos, aprovechando las capas DeltaNet para reducir el coste de atencion en secuencias largas.
- Despliegue con decodificacion especulativa: activar los pesos MTP (NextN) en SGLang/vLLM para reducir latencia por token en cargas interactivas.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint como referencia NVFP4 de alta fidelidad frente a FP8 oficial o EXL3 en estudios de degradacion (KLD) y paridad de longitud de tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre B200 con SGLang (`qwen4` branch), KLD forward frente a BF16 en dominios held-out y suite de generacion verificable de 48 prompts.

| Checkpoint | Formato | Tamano | KLD agentic ↓ | KLD coding ↓ | KLD math ↓ | KLD general ↓ | KLD 8K ↓ | Media 4 dominios ↓ | Acierto 48 prompts ↑ | Longitud tokens vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | BF16 (ref) | 113,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 | FP8 oficial | 60,2 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | NVFP4 W4A4 | 46,9 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| ProCreations NVFP4 | NVFP4 W4A4 | 46,9 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) | 0,997x |
| ProCreations NVFP4-BF16Top4 | NVFP4 + 4 capas BF16 | 51,5 GB | 0,02677 | 0,02710 | 0,02387 | 0,07598 | 0,01896 | 0,03843 | 56,25% (27/48) | 1,063x |
| ProCreations NVFP4-W4A8 | W4A8 NVFP4/FP8 | 46,9 GB | 0,01865 | 0,01902 | 0,01552 | 0,06633 | 0,01284 | 0,02988 | no disponible | no disponible |
| ProCreations EXL3 3,05bpw | EXL3 | 33,0 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| ProCreations EXL3 4,5bpw | EXL3 | 39,0 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| ProCreations EXL3 5,05bpw | EXL3 | 46,3 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| ProCreations EXL3 6,05bpw | EXL3 | 50,3 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 46,9 GB en disco; en GPU requiere al menos ~48 GB de VRAM para pesos, mas cache KV (dtype configurable, p. ej. fp8_e4m3) y buffers de activacion.
- GPU recomendadas: NVIDIA Blackwell B200 (verificado por el autor), y en general GPUs Blackwell con soporte NVFP4. Para otras generaciones no se documenta compatibilidad de kernels NVFP4.
- Cabe en consumer GPU: no en las gamas actuales de consumo (24 GB o menos) sin cuantizacion adicional; el checkpoint NVFP4 de 46,9 GB excede la VRAM de RTX 4090/5090. No se documenta una variante GGUF.
- Opciones de despliegue: SGLang (`qwen4` branch) y vLLM, con `--trust-remote-code`, `--qsa-indexer-dtype fp8_e4m3`, `--kv-cache-dtype fp8_e4m3`, backends flashinfer para prefill/decode de atencion lineal y `--mamba-ssm-dtype bfloat16`. El autor tambien publica una variante W4A8 para TRT-LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | KLD medio 4 dominios | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| ProCreations/Qwen4-35B-A3B-NVFP4 | 39,86B | no disponible | NVFP4, 46,9 GB | 0,03935 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 39,86B (base) | no disponible | NVFP4, 46,9 GB | 0,04120 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 39,86B (base) | no disponible | FP8, 60,2 GB | 0,02188 | no disponible | Hugging Face |
| ProCreations/Qwen4-35B-A3B-NVFP4-W4A8 | 39,86B (base) | no disponible | W4A8, 46,9 GB | 0,02988 | Apache 2.0 (segun repo) | Hugging Face |

## Limitaciones y advertencias

- Cuantizacion NVFP4 especifica de Blackwell: no hay garantia de kernels NVFP4 en GPUs Ampere, Ada o Hopper; el rendimiento y la correccion dependen de SGLang `qwen4` o vLLM con soporte ModelOpt.
- Degradacion frente a BF16 medible: aunque menor que la alternativa RadixArk, el KLD medio (0,03935) es aproximadamente 1,8x el del FP8 oficial (0,02188); en tareas de alta sensibilidad conviene validar con evaluacion propia.
- Acierto en la suite de 48 prompts: 58,33% (28/48), identico a RadixArk y por debajo del BF16 (60,42%); no hay mejora en esa metrica pese a la mejora en KLD.
- Inflacion de tokens en modo thinking: el autor la controla (0,997x vs BF16), pero variantes como BF16Top4 suben a 1,063x; conviene monitorizar longitud de salida en produccion.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue sin evaluacion adicional.
- Longitud maxima de contexto no documentada: solo se evalua a 8K; no se confirma el limite real del modelo base.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 declarada, pero el modelo base y las dependencias (ModelOpt, SGLang `qwen4` branch) pueden tener condiciones adicionales; revisar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria independiente de los resultados declarados por el autor.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4-BF16Top4: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Variante NVFP4-W4A8: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Variante EXL3 3,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4,5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Cuantizacion NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
