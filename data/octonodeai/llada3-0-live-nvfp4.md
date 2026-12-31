# OctoNodeAI/LLaDA3.0-Live-NVFP4

## Resumen

LLaDA3.0-Live-NVFP4 es un checkpoint cuantizado en NVFP4 (formato FP4 E2M1 con escalas locales FP8 E4M3 cada 16 elementos y escala global reciproca en FP32) del modelo inclusionAI/LLaDA3.0-Live, generado por OctoNodeAI. Se trata de un modelo multimodal de audio full-duplex orientado a tareas de speech-to-speech (pipeline audio-to-audio), con soporte para chino y ingles, distribuido bajo licencia Apache 2.0 y pensado para desplegarse en GPUs NVIDIA Blackwell (SM121, GB10 / DGX Spark) y, con el runtime acompanante, en GPUs CUDA x86_64 estandar.

El problema que resuelve es el coste de memoria y disco del modelo base: la cuantizacion reduce el peso en disco un 57,0 % (hasta 8,85 GiB) y la asignacion en GPU un 62,4 % (9,91 GiB en regimen estable, 14,47 GiB de pico), manteniendo fidelidad de ASR identica en la transcripcion de ida y vuelta (100 % de coincidencia en caracteres y puntuacion frente al BF16 original) y cero errores de protocolo duplex. Se acompana de kernels Triton `W4A16` con de-cuantizacion en registros fusionada.

Su relevancia ahora radica en que permite ejecutar un modelo full-duplex de voz en hardware de escritorio Blackwell (DGX Spark) con latencias de 31,7 ms P50 en el componente Talker (RTF 0,396, 1,63x mas rapido) y 64,2 ms P50 en el Thinker (1,24x mas rapido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE en el Thinker (23 capas, 128 expertos enrutados) + Talker denso de 28 capas con MTP acustico + `BiKDA` (componente con conv1d derecha) + vocoder `Code2Wav` |
| Parametros totales | No disponible |
| Parametros activos | 8 expertos activos en el kernel MoE directo de un solo token (modo `ar`); total de expertos activos en otra configuracion no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16): FP4 E2M1 empaquetado en nibbles (`uint8`) + escalas locales FP8 E4M3 cada 16 elementos (`float8_e4m3fn`) + escala global reciproca FP32; 9.142 tensores cuantizados, 1.601 tensores preservados a bit identico en BF16/FP32 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato NVFP4 cuantizado, con `hf_quant_config.json`) |

## Arquitectura y entrenamiento

El modelo sigue una topologia de dos modulos acoplados: un Thinker de 23 capas con 128 expertos MoE enrutados (8.832 tensores cuantizados en NVFP4) y un Talker denso de 28 capas con decodificacion especulativa multi-token (MTP) acustica (196 tensores de backbone y 114 del MTP en NVFP4), mas un vocoder `Code2Wav` que se mantiene en FP32 para preservar la calidad del audio. Determinados tensores criticos para la estabilidad y la fidelidad no se cuantizan y se conservan a bit identico: `config conv1d` derecha de `BiKDA`, `A_log`, `dt_bias`, routers MoE, `audio_encoder` (AuT), `shared_experts`, embeddings, `lm_head` y heads. La cuantizacion declara `"global_scale_kind": "reciprocal"` con escalas globales recirprocas en FP32 y cero bloques con underflow sobre los 9.142 tensores cuantizados.

La innovacion tecnica principal de este checkpoint son los kernels Triton `W4A16` con de-cuantizacion en registros fusionada, que en un micro-benchmark de `6144 x 2048` con `M=1` en GB10 ejecutan en 37,5 us frente a 218,4 us de cuBLAS FP32 (5,8x mas rapido) y 152,2 us de cuBLAS BF16 (4,1x mas rapido). El modelo debe ejecutarse en modo `ar` (autoregresivo, `tokens=1`) porque en GPUs limitadas por ancho de banda de memoria con `batch=1` este modo entra en el kernel MoE directo de un solo token (8 expertos activos) y resulta notablemente mas rapido que `self_spec` (`tokens=8`). No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Speech-to-speech full-duplex: conversacion bidireccional con audio de entrada y salida (pipeline `audio-to-audio`), con cero errores de protocolo duplex en los tests publicados.
- Sintesis de voz de 24 kHz con equivalencia funcional al modelo BF16 original: en la prueba de 18,48 s (231 frames), la transcripcion ASR de ida y vuelta es 100 % identica en caracteres y puntuacion.
- Razonamiento y generacion dentro del Thinker con capa MoE de 128 expertos enrutados (8 activos en el kernel directo `ar`).
- Reconocimiento de voz (ASR) implicito a traves del encoder de audio AuT y del round-trip ASR medido.
- Multilingue limitado a chino e ingles.
- Despliegue via demo web full-duplex oficial (`scripts/serve_web_nvfp4.py`) y smoke test offline (`scripts/smoke_test.py`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni modo thinking explicito.

## Casos de uso

- Demos interactivas de voz full-duplex: la demo web oficial (`serve_web_nvfp4.py --mode ar`) permite conversaciones en tiempo real con audio entrante y saliente, y el checkpoint cabe en 9,91 GiB de GPU, por lo que es adecuado para prototipos en DGX Spark o GPUs Blackwell de gama unica.
- Asistentes de voz bilingues zh/en en produccion: el modelo esta entrenado y validado en chino e ingles, con round-trip ASR del 100 % de coincidencia, lo que permite usarlo en atencion al cliente o asistencia personal en esos dos idiomas sin degradar la transcripcion.
- Despliegue en DGX Spark / GB10: el release esta pensado para `aarch64` con CUDA 13.x y kernels Triton optimizados, de modo que sirve para entornos de inferencia en el borde con presupuesto de memoria reducido (9,91 GiB estables).
- Investigacion en cuantizacion de modelos de audio: los 9.142 tensores NVFP4 y los 1.601 preservados a bit identico, junto con los scripts de cuantizacion publicados en GitHub, permiten reproducir y estudiar la sensibilidad a la cuantizacion de cada bloque (Thinker, Talker, vocoder).
- Integracion en pipelines CUDA x86_64: el runtime de OctoNodeAI declara compatibilidad con GPUs CUDA estandar ademas de GB10, por lo que puede usarse en servidores con A100/H100/L40S para inferencia de audio full-duplex offline o batch.
- Evaluacion comparativa de decodificacion especulativa: la documentacion compara `ar` frente a `self_spec`, lo que lo hace util como banco de pruebas para medir el impacto de MTP acustico y kernels MoE en latencia P50.
- Aplicaciones de transcripcion y respuesta hablada en un solo paso: al integrar ASR y TTS en un unico pipeline audio-to-audio, simplifica arquitecturas que antes requerian tres modelos separados.

## Benchmarks y rendimiento

| Metrica | Resultado NVFP4 | Referencia | Mejora |
|---|---:|---:|---:|
| Tamano en disco | 8,85 GiB | 20,58 GiB (base) | -57,0 % |
| Asignacion GPU estable | 9,91 GiB | 26,36 GiB (base) | -62,4 % |
| Pico GPU | 14,47 GiB | no disponible | no disponible |
| Talker P50 | 31,7 ms | no disponible | 1,63x mas rapido |
| Thinker P50 | 64,2 ms | no disponible | 1,24x mas rapido |
| RTF (Talker) | 0,396 | no disponible | no disponible |
| Errores de protocolo duplex | 0 | 0 | igual |
| Round-trip ASR (18,48 s / 231 frames) | 100 % identico en caracteres y puntuacion | 100 % (BF16) | igual |
| Micro-benchmark kernel `6144 x 2048`, M=1, GB10 | 37,5 us | 218,4 us (cuBLAS FP32) / 152,2 us (cuBLAS BF16) | 5,8x / 4,1x |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,91 GiB en regimen estable y 14,47 GiB de pico con el checkpoint NVFP4 (frente a los 26,36 GiB del BF16 base).
- GPU recomendadas: NVIDIA GB10 (SM121, DGX Spark) como plataforma de referencia; GPUs CUDA `x86_64` mediante el runtime de OctoNodeAI, aunque no se detallan modelos concretos.
- Cabe en GPU consumer: no disponible de forma explicita, pero el pico de 14,47 GiB es compatible con GPUs de 16 GiB o superiores en teoria; no se confirma en la informacion disponible.
- Opciones de despliegue: runtime propio `OctoNodeAI/llada3-live-nvfp4` con kernels Triton `W4A16`, demo web (`serve_web_nvfp4.py`) y smoke test (`smoke_test.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Python 3.12, PyTorch y Triton con indice CUDA 13.0 (`https://download.pytorch.org/whl/cu130`), `TRITON_CACHE_DIR` persistente para reinicios rapidos.
- Latencia y throughput: Talker P50 de 31,7 ms (RTF 0,396) y Thinker P50 de 64,2 ms en GB10 con `batch=1` y modo `ar`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| LLaDA3.0-Live-NVFP4 (OctoNodeAI) | no disponible (9.142 tensores NVFP4, 1.601 preservados) | no disponible | safetensors NVFP4 W4A16 | Apache 2.0 | Hugging Face + runtime GitHub |
| LLaDA3.0-Live (inclusionAI, modelo base BF16) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face `inclusionAI/LLaDA3.0-Live` |
| Otros modelos audio-to-audio full-duplex | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base BF16 de inclusionAI, con las cifras de disco (8,85 vs 20,58 GiB) y GPU (9,91 vs 26,36 GiB) ya indicadas. No se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- La cuantizacion protege 1.601 tensores a bit identico, pero el resto del modelo (incluido el Talker denso y los expertos MoE) opera en 4 bits, por lo que cualquier degradacion fuera de los tests publicados no esta cuantificada.
- El modo de decodificacion recomendado es `ar`; usar `self_spec` en GPUs con `batch=1` limitadas por ancho de banda puede ser mas lento, segun la propia documentacion.
- La cuantizacion NVFP4 esta disenada para Blackwell (SM121, FP4 E2M1 nativo); en GPUs CUDA anteriores la ejecucion depende de los kernels Triton y no esta validada en la informacion disponible.
- No se han publicado benchmarks academicos ni evaluaciones de sesgo; el riesgo de alucinacion en audio sintetizado no esta medido en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y los scripts derivados deben respetar tambien sus condiciones. El repositorio no menciona restricciones adicionales.
- No se documenta tool calling, agentes, vision ni modo thinking; no asumir esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/OctoNodeAI/LLaDA3.0-Live-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Runtime y scripts de cuantizacion: https://github.com/OctoNodeAI/llada3-live-nvfp4
- Codigo upstream LLaDA3.0-Live: https://github.com/inclusionAI/LLaDA3.0-Live
- Licencia Apache 2.0: https://huggingface.co/OctoNodeAI/LLaDA3.0-Live-NVFP4/blob/main/LICENSE-APACHE-2.0
