# skhmn/EKA-1-W4A16-Marlin-24GB

## Resumen

EKA-1-W4A16-Marlin-24GB es una cuantizacion mixta W4A16 del modelo base soketlabs/EKA-1, desarrollado por Soket AI Labs en el marco del proyecto EKA y la mision IndiaAI. El autor de la cuantizacion es el usuario skhmn. El modelo base es un hibrido RASLNet que combina capas Mamba-2, atencion latente (MLA) y una mezcla de expertos (MoE) latente, con 26.300 millones de parametros totales y 3.600 millones activos. Esta version cuantizada reduce el peso cargado en VRAM de 48,23 GiB a 18,27 GiB, lo que permite ejecutar el contexto completo de 65.536 tokens en una unica GPU de 24 GB.

La propuesta central es mantener intactas en BF16/FP32 todas las capas sensibles (las 23 capas Mamba-2, las 6 capas MLA, los 23 expertos compartidos, las proyecciones latentes, los routers en FP32 y los embeddings y la cabeza de salida Indic de 256K) y cuantizar unicamente los 23 x 128 expertos enrutados del MoE, que representan el 87,18% de los parametros, a INT4 simetrico con group_size=64. Ademas, el autor aplica un padding de pesos a formas alineadas a 128 para desbloquear el kernel fusionado MarlinExperts de vLLM, con una mejora de throughput en lote de 3,20x respecto al backend TritonWNA16Experts.

El interes actual de esta ficha radica en que demuestra una via practica para servir un modelo MoE hibrido de 26B con contexto de 64K en hardware de consumo y GPUs de inference economicas (RTX 3090, RTX 4090, L4, A10G), con paridad de calidad casi exacta frente a BF16 en tareas de matematicas y codigo, y con soporte nativo para 22 idiomas indios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida RASLNet: Mamba-2 + MLA (atencion latente) + MoE latente |
| Parametros totales | 27.117.118.656 (26,3B segun model card) |
| Parametros activos | 3,6B |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | W4A16 INT4 simetrico (group_size=64) en expertos enrutados; resto en BF16/FP32 |
| Idiomas soportados | 22 idiomas indios (segun model card); ingles; no disponible lista completa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |
| Tamano del repo | 19,2 GB |
| VRAM cargada | 18,27 GiB (17,85 GB en disco) |
| Backend de kernel | MarlinExperts (CUDA fusionado) en vLLM 0.31.0 |
| Padding de expertos | (1408, 1920) alineado a 128, matematicamente sin perdida |

## Arquitectura y entrenamiento

El modelo base EKA-1 emplea una arquitectura hibrida denominada RASLNet que intercala 23 capas Mamba-2 (modelo de espacio de estados) con 6 capas de atencion latente (MLA, del tipo usado en DeepSeek). Sobre esa columna vertebral se dispone una mezcla de expertos latente con 23 expertos compartidos y 23 x 128 expertos enrutados, con dimension latente moe_latent_size=1344 y dimension intermedia moe_intermediate_size=1856. Los routers se mantienen en FP32 y los embeddings y la cabeza de salida cubren un vocabulario Indic de 256K tokens.

La cuantizacion de esta ficha no reentrena el modelo: aplica INT4 simetrico con group_size=64 solo a los expertos enrutados, usando clipping optimo por grupo basado en MSE sin datos de calibracion (data-free), lo que evita sesgo hacia el ingles en los 22 idiomas indios. El padding de los pesos de expertos a formas (1408, 1920) se realiza con relleno de ceros y recorte de activaciones despues de fc1_latent_norm y antes de fc2_latent_norm, lo que el autor describe como matematicamente sin perdida y permite invocar el kernel MarlinExperts de vLLM en lugar del fallback TritonWNA16Experts. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y en 22 idiomas indios.
- Razonamiento matematico con modo de pensamiento (etiquetas think), evaluado en GSM8K e Indic Math (hindi, bengali, tamil, telugu, kannada).
- Generacion de codigo, con perplejidad medida sobre Python.
- Soporte de contexto largo de hasta 65.536 tokens con cache hibrida Mamba-2 + MLA.
- Capacidad multilingue centrada en el subcontinente indio, incluyendo Hinglish.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de vision ni de audio.
- No se documenta capacidades de agente multi-paso en la informacion disponible.

## Casos de uso

- Asistencia conversacional en idiomas indios: el modelo cubre 22 lenguas del subcontinente con embeddings de 256K tokens, lo que permite atender consultas en hindi, bengali, tamil o telugu sin modelos auxiliares, en una sola GPU de 24 GB.
- Razonamiento matematico en produccion: con 83/100 en GSM8K y 5/5 en Indic Math, es adecuado para tutoria automatica o resolucion de problemas paso a paso en entornos educativos con presupuesto de hardware limitado.
- Generacion y revision de codigo Python: la perplejidad de 1,4936 en Python, identica a la version BF16, indica que la cuantizacion no degrada la modelizacion de codigo, por lo que puede integrarse en pipelines de revision o autocompletado.
- Procesamiento de documentos largos: el contexto de 65.536 tokens con TTFT en caliente de 98,6 ms a 4K y 289,5 ms a 61,4K permite resumir contratos, informes o expedientes completos en una sola pasada.
- Despliegue en edge o en estaciones de trabajo con RTX 4090: al caber en 24 GB con contexto completo, permite prototipar y servir el modelo en hardware de consumo sin recurrir a A100.
- Servicio de inference economico en cloud: sobre una A10G de 24 GB ofrece 223,64 tok/s en lote de 12 prompts y 67,84 tok/s en decodificacion mono-stream, suficiente para cargas conversacionales de baja y media concurrencia.
- Traduccion y localizacion entre lenguas indias e ingles: la preservacion de embeddings y cabeza de salida en BF16 evita la degradacion tipica de cuantizar el vocabulario, lo que resulta util para pipelines de traduccion.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las ejecuciones en 24 GB se midieron en una unica NVIDIA A10G con max_model_len=65536, gpu-memory-utilization 0,91, max-num-batched-tokens 1024 y max-num-seqs 16.

| Metrica | BF16 oficial (A100-80GB) | W4A16 Triton (1x A10G 24GB) | W4A16 Marlin (1x A10G 24GB, este repo) |
|---|---|---|---|
| VRAM de pesos cargados | 48,23 GiB | 17,23 GiB | 18,27 GiB |
| Contexto maximo en 1 GPU | 65.536 (requiere 80 GB) | 65.536 | 65.536 |
| PPL global (En/Hi/Hinglish/Code) | 7,9426 | 8,0256 (+1,04%) | 8,0855 (+1,80%) |
| PPL hindi (hi_prose) | 4,8386 | 4,8571 (+0,38%) | 4,9120 (+1,52%) |
| PPL Python | 1,4936 | 1,4816 (-0,012) | 1,4936 (+0,0000) |
| PPL Hinglish | 17,4036 | 17,9623 (+3,21%) | 17,8647 (+2,65%) |
| GSM8K (100 preguntas, t=4096, temp=0) | 82/100 (75/75 finalizadas) | 79/100 (68/70 finalizadas) | 83/100 (71/72 = 98,6% finalizadas) |
| Indic Math (hi/bn/ta/te/kn) | 5/5 | 5/5 | 5/5 |
| Throughput en lote de 12 prompts | 420,78 tok/s | 69,82 tok/s | 223,64 tok/s (3,20x vs Triton) |
| Decodificacion mono-stream (1K a 61,4K) | no disponible | 51,65 a 51,63 tok/s | 68,44 a 67,84 tok/s (+32,5%) |

Barrido de contexto largo en una A10G de 24 GB con Marlin W4A16:

| Contexto | TTFT en frio | TTFT en caliente (prefix cache) | ITL de decodificacion | Velocidad de decodificacion |
|---|---|---|---|---|
| 1.024 | 165,3 ms | 161,3 ms | 14,61 ms | 68,44 tok/s |
| 4.096 | 655,2 ms | 98,6 ms | 14,67 ms | 68,18 tok/s |
| 16.384 | 2.882,9 ms | 100,1 ms | 14,77 ms | 67,70 tok/s |
| 32.768 | 6.693,4 ms | 192,2 ms | 14,78 ms | 67,66 tok/s |
| 61.440 | 15.657,7 ms | 289,5 ms | 14,74 ms | 67,84 tok/s |

El autor advierte que en GSM8K se uso temperature=0,0 para comparacion determinista y que entre el 25% y el 28% de las muestras alcanzaron el limite de 4096 tokens por bucles de repeticion con etiquetas think; recomienda temperature entre 0,6 y 0,7 para muestreo.

## Requisitos de hardware

- VRAM estimada: 18,27 GiB de pesos cargados, mas 263,8 MB de cache hibrida a batch=1 (23,8 MB de estado Mamba-2 fijo y 240 MB de cache MLA).
- GPU objetivo: una unica GPU de 24 GB. Verificada en NVIDIA A10G; el autor indica RTX 3090, RTX 4090 y L4 como compatibles.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 de 24 GB. No cabe en GPUs de 16 GB ni de 12 GB.
- Alternativa de mayor capacidad: A100-80GB o H100 para la version BF16 sin cuantizar.
- Despliegue: vLLM 0.31.0 con el parche vllm_patch/eka_v1.py incluido en el repositorio; requiere el wheel vllm-0.31.0+cu129. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: ITL de 14,61 a 14,78 ms estable de 1K a 61,4K tokens; TTFT en caliente de 98,6 ms a 4K y 289,5 ms a 61,4K.
- Throughput: 223,64 tok/s en lote de 12 prompts y 67,84 tok/s en decodificacion mono-stream sobre A10G.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| EKA-1-W4A16-Marlin-24GB (esta ficha) | 26,3B | 3,6B | 65.536 | Apache-2.0 | Cuantizado INT4, cabe en 24 GB, 83/100 GSM8K |
| soketlabs/EKA-1 (BF16) | 26,3B | 3,6B | 65.536 | Apache-2.0 | Requiere 48,23 GiB, 82/100 GSM8K en A100-80GB |
| EKA-1 W4A16 Triton (sin padding) | 26,3B | 3,6B | 65.536 | Apache-2.0 | 17,23 GiB, 69,82 tok/s en lote, 79/100 GSM8K |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio EKA-1.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: +1,80% de perplejidad global y +2,65% en Hinglish respecto a BF16, aunque la perplejidad en Python se mantiene identica.
- En GSM8K con temperature=0,0 se observaron bucles de repeticion con etiquetas think que agotan el limite de 4096 tokens en aproximadamente el 25-28% de las muestras; se recomienda muestreo con temperature entre 0,6 y 0,7.
- El modelo base no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion, lo que dificulta evaluar sesgos.
- Los sesgos conocidos no estan documentados en la informacion proporcionada.
- El soporte de tool calling, function calling y agentes multi-paso no esta documentado.
- El despliegue depende de una version concreta de vLLM (0.31.0) y de un parche especifico (vllm_patch/eka_v1.py); versiones distintas pueden perder la ruta Marlin o el comportamiento bit-exacto en BF16.
- El padding de expertos a (1408, 1920) es una modificacion de pesos que requiere el parche de vLLM; sin el, el modelo puede cargar incorrectamente o caer al backend Triton.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos a los evaluados.
- El modelo esta orientado al subcontinente indio; su comportamiento en castellano u otras lenguas no esta evaluado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skhmn/EKA-1-W4A16-Marlin-24GB
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Codigo reproducible, cuantizador y JSON de benchmarks: https://github.com/sukhman31/eka1-24gb
- Wheel de vLLM 0.31.0: https://github.com/vllm-project/vllm/releases/download/v0.31.0/vllm-0.31.0%2Bcu129-cp38-abi3-manylinux_2_28_x86_64.whl
