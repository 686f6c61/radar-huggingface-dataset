# xv0y5ncu/gemma-4-31B-it-GLQ-trellis-3inst-4bpw

## Resumen

`xv0y5ncu/gemma-4-31B-it-GLQ-trellis-3inst-4bpw` es una cuantizacion de 4,0 bits por peso (bpw) del modelo multimodal `google/gemma-4-31B-it`, publicada por el usuario xv0y5ncu y compatible con la libreria `glq`. El metodo combina cuantizacion con codebook codificado en trellis (QTIP TCQ, variante `3inst`), transformada de Hadamard aleatoria (RHT) y LDLQ, con decodificacion al vuelo mediante un kernel CUDA fusionado.

La ficha corresponde a un checkpoint derivado (relacion `quantized`) del modelo base de Google, cuya licencia declarada es Apache 2.0 con enlace a la licencia de Gemma 4. El objetivo es reducir el espacio en memoria de los pesos del decodificador de texto de aproximadamente 62,5 GB en bf16 a 18,04 GiB cargados en vLLM, lo que permite servir el modelo en GPUs de 24-32 GB de VRAM.

Es relevante porque demuestra que la cuantizacion a 4 bpw con codigo trellis mantiene un SQNR medio de pesos de 22,42 dB en 410 capas cuantizadas, con un rendimiento medido de 34,3 tok/s en decodificacion con batch 1 sobre una RTX PRO 6000 Blackwell. No obstante, los propios datos del autor advierten de que la ventaja de velocidad depende del GPU y de que no se ha medido perplexidad ni MMLU-Pro frente a la version bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de texto cuantizado y torres de vision/audio nativas |
| Parametros totales | 9.315.694.956 (metadatos del Hub para los pesos; el nombre indica base de 31B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de vLLM usa `max_model_len=4096`) |
| Tipos de cuantizacion | GLQ a 4,0 bpw uniforme (QTIP TCQ `3inst` + RHT + LDLQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors con cuantizacion GLQ; tamano del repositorio 18,6 GB |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-31B-it`, un modelo multimodal de Google con pipeline `image-text-to-text` y soporte de conversacion con plantilla de chat. En esta version, la cuantizacion GLQ se aplica unicamente al decodificador de texto; las torres de vision y audio se conservan en su formato nativo. El esquema de compresion emplea un codebook codificado en trellis (QTIP TCQ, variante `3inst`) a una tasa trellis nativa de 4,0 bpw, por lo que no apila residuos y requiere una sola pasada de decodificacion, combinado con una transformada de Hadamard aleatoria (RHT) y LDLQ. Los pesos permanecen comprimidos en memoria y se decodifican al vuelo con un kernel CUDA fusionado que consume la trellis en layout MMA-fragment.

Los datos de calibracion de la cuantizacion son 128 muestras de 2048 tokens de WikiText-2. No se dispone de informacion sobre datos de entrenamiento, proceso de alineacion (RLHF/DPO) ni numero de tokens del modelo base en los materiales proporcionados. El autor no ha medido perplexidad en WikiText-2 ni comparativa emparejada con bf16 bajo el mismo harness.

## Capacidades

- Generacion de texto y razonamiento conversacional con plantilla de chat (`apply_chat_template`).
- Procesamiento multimodal de imagen y texto segun el pipeline `image-text-to-text` (las torres de vision no estan cuantizadas), aunque en vLLM el autor recomienda `limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}` para servir solo texto.
- Modo conversacional con soporte de `add_generation_prompt`.
- Integracion con runtimesing vLLM y Transformers mediante el plugin `glq`.
- Compatible con endpoints OpenAI (`vllm serve`) para agentes de codigo como pi-code y opencode.
- Capacidad de decodificacion con pesos comprimidos al vuelo y kernel CUDA fusionado.
- Idiomas soportados no disponibles.

## Casos de uso

- Despliegue de un modelo multimodal de gran tamano en GPUs de 24-32 GB: el checkpoint cargado en vLLM ocupa 18,04 GiB, lo que permite ejecutar el decodificador de texto de Gemma 4 31B en tarjetas consumer o de gama profesional sin pasar a un servidor de 96 GB.
- Integracion en agentes de codigo locales: el endpoint OpenAI-compatible que expone `vllm serve` se conecta directamente a pi-code y opencode, de modo que se puede usar el modelo para tareas de edicion de codigo y razonamiento multi-paso sin depender de APIs externas.
- Investigacion en cuantizacion de pesos a baja precision: el checkpoint y su q SQNR de 22,42 dB en 410 capas sirven como punto de partida para reproducir experimentos con QTIP TCQ, RHT y LDLQ frente a bf16.
- Evaluacion y benchmarking de kernels 3INST: el modelo requiere `glq >= 0.8.2` por la ruta `per-shard` para proyecciones FFN de 21504 de ancho, por lo que es un caso representativo para validar rutas de kernels de salida con RHT.
- Servicio de chat texto solo en produccion: con `limit_mm_per_prompt` a cero, el modelo responde a prompts de chat en formato Transformers o vLLM con una ventana configurable de 4096 tokens.
- Prototipaje de inferencia en contextos largos combinado con KV cache E8: la propia model card indica que combinar GLQ con E8 KV cache reduce el KV cache aproximadamente 4 veces, lo que encaja con servir conversaciones multi-turno mas largas en la misma VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas completas (MMLU-Plu, AIME-2026 u otros) en la informacion disponible. El autor solo reporta metricas internas de la cuantizacion y de la ejecucion:

| Metrica | Valor | Contexto |
|---|---|---|
| Pesos cargados (vLLM) | 18,04 GiB | Frente a referencia bf16 ~62,5 GB |
| Decodificacion, batch 1 | 34,3 tok/s | RTX PRO 6000 Blackwell (sm_120), vLLM 0.25.1 |
| SQNR medio de pesos | 22,42 dB | 410 capas cuantizadas |
| AIME-2026 (avg@8, thinking) | no medido | — |
| WikiText-2 perplexity | no medido | — |
| MMLU-Pro | no medido | — |

El autor advierte que la tasa de decodificacion depende del GPU y que la ventaja de GLQ es mayor en tarjetas con limitacion de ancho de banda (24-32 GB) y aproximadamente equivalente en una Blackwell de 96 GB.

## Requisitos de hardware

- VRAM estimada: 18,04 GiB de pesos cargados en vLLM para el decodificador cuantizado; la referencia bf16 ocuparia ~62,5 GB. El autor recomienda `max_model_len=4096` en el ejemplo.
- GPU recomendadas: la medicon se realizo sobre una RTX PRO 6000 Blackwell (sm_120). Por el tamano de 18 GiB cabe en GPUs consumer de 24-32 GB; no se han publicado mediciones en RTX 4090, A100 ni H100.
- Compatibilidad consumer: el checkpoint esta pensado para GPUs de 24-32 GB, que es donde el autor afirma que la ventaja de velocidad de GLQ es mayor.
- Opciones de despliegue: vLLM (recomendado por el autor, con `quantization="glq"` y plugin automatico); Transformers con `glq.hf_integration` y `AutoModelForImageTextToText`; `vllm serve` para exponer endpoint OpenAI. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Requisitos de software: `pip install 'glq[vllm]'` con `glq >= 0.8.2` y `transformers>=5.13.1,<5.15`. La version 31B se rompe en glq < 0.8.2 por `shard-batched output RHT needs pow2 max_bs <= 8192` en proyecciones FFN de 21504. Tras actualizar conviene borrar `~/.cache/vllm/torch_compile_cache`.
- Latencia y throughput: 34,3 tok/s en decodificacion con batch 1 sobre una RTX PRO 6000 Blackwell bajo vLLM 0.25.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| xv0y5ncu/gemma-4-31B-it-GLQ-trellis-3inst-4bpw | 9.315.694.956 (metadatos; base 31B) | no disponible | safetensors GLQ 4,0 bpw, 18,6 GB | Apache 2.0 | 34,3 tok/s batch 1 en RTX PRO 6000; SQNR 22,42 dB |
| google/gemma-4-31B-it (bf16 base) | 31B referidos en el nombre | no disponible | safetensors bf16, ~62,5 GB | licencia Gemma 4 | no disponible en los materiales |
| Otras cuantizaciones de Gemma 4 31B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparativas con cuantizaciones alternativas (GPTQ, AWQ, GGUF) ni con resultados de MMLU-Pro o perplexidad que permitan un delta frente a bf16.

## Limitaciones y advertencias

- Las metricas de rendimiento del checkpoint se midieron en una sola GPU (RTX PRO 6000 Blackwell); no se han medido perplexidad en WikiText-2, MMLU-Pro ni una ejecucion bf16 emparejada bajo el mismo harness, por lo que la tabla no puede leerse como delta de cuantizacion.
- La cuantizacion solo se aplica al decodificador de texto; las torres de vision y audio se mantienen nativas y el autor recomienda servir texto solo en vLLM mediante `limit_mm_per_prompt`.
- La longitud de contexto no esta documentada; si se necesita mas de 4096 tokens habra que revalidar la ventana y la memoria del KV cache.
- La suma de parametros de los metadatos (9.315.694.956) no coincide con el sufijo 31B del modelo base; no hay explicacion del autor en la informacion disponible.
- Requiere `transformers>=5.13.1,<5.15`: en 5.15.0 el cambio de config por capa de gemma-4 provoca `config.head_dim` y vLLM muere antes de cargar pesos (no es especifico de GLQ).
- Requiere `glq >= 0.8.2`; en versiones anteriores el 31B falla en la inicializacion del motor vLLM por `shard-batched output RHT needs pow2 max_bs <= 8192`. Ademas, el plugin no esta indexado en la cache de compilacion de vLLM, por lo que hay que borrar `~/.cache/vllm/torch_compile_cache` tras actualizar.
- No se han publicado riesgos de sesgo, alucinacion o limitaciones de idioma en los materiales; el modelo hereda los del modelo base `google/gemma-4-31B-it`.
- La model card declara Apache 2.0 pero incluye un enlace a la licencia de Gemma 4; antes de uso comercial hay que verificar que terminos aplican efectivamente.
- No se han publicado mediciones de cuantizacion para tareas de razonamiento (AIME-2026, avg@8, thinking no medido).

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-31B-it-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio GLQ (GitHub): https://github.com/cnygaard/glq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper citado (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
- Paper citado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
- Pi-code (agente de codigo): https://github.com/usuario/pi-code (no verificado en la informacion disponible)
- Open /code: https://opencode.ai/ (no verificado en la informacion disponible)
