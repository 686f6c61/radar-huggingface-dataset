# True2456/Qwen3.8-27B-ANE

## Resumen

Qwen3.8-27B-ANE es un paquete de ejecución INT4 del modelo Qwen3.8-27B adaptado para su inferencia íntegra en el Apple Neural Engine (ANE) de los chips Apple Silicon. Lo publica el usuario True2456 bajo licencia Apache-2.0 y está pensado para usarse con el runtime `qwen-ane`, también del mismo autor. No es un checkpoint cargable con Transformers ni una versión Flash-Next híbrida (ANE + GPU): todo el cómputo de las matmuls aprendidas, la recurrencia Gated DeltaNet, la atención y las colas MLP se ejecuta en el ANE a través de `AppleNeuralEngine.framework`, sin emplear la GPU Metal.

El modelo base es un transformer de 64 capas con un patrón 3:1 entre capas de atención lineal (Gated DeltaNet, 48 capas) y capas de atención completa (16 capas, una de cada cuatro). El paquete pesa unos 16 GB en total: 5,09 GB de tensores host en F16 (embeddings, RMSNorms y LM head), 9,98 GB de blobs INT4 pre-cuantizados en `quant_cache/` con escalas F16 por fila, y 0,85 GB opcionales de tensores de la capa borrador MTP en BF16. El widget de safetensors del Hub solo contabiliza los tensores host (~2.545 millones de parámetros F16), no los pesos INT4 de las 27B.

La relevancia de este paquete es que demuestra inferencia de un modelo de 27B con un consumo sostenido de solo 2,2–2,9 W en el ANE y una huella de memoria física plana de 21 GB desde 1k hasta 8k tokens de contexto. El precio a pagar es el rendimiento: la decodificación cae a 3,1–4,0 tok/s porque cada token recorre 64 capas como muchos programas ANE pequeños en lugar de un único GEMM grande en GPU. Está desarrollado y medido sobre un Apple M5 Max con macOS 27.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 64 capas con patrón 3:1: 48 capas Gated DeltaNet (atención lineal) y 16 capas de atención completa; MLP SwiGLU; compilado como grafos MIL en el Apple Neural Engine |
| Parámetros totales | 27B (modelo base); el safetensors host reporta 2.545.442.304 parámetros F16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8576 tokens configurados en el servidor ANE; probado hasta 8192 tokens de prompt |
| Tipos de cuantización | INT4 para los pesos de las capas (con escalas F16 por fila); F16 para embeddings, RMSNorms y LM head; BF16 para los tensores MTP opcionales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (host, F16) + blobs INT4 pre-cuantizados en `quant_cache/` con `manifest.json`; MTP en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas en la que tres de cada cuatro capas usan Gated DeltaNet, un mecanismo de atención lineal con recurrencia, y la cuarta capa es de atención completa. Las proyecciones, convoluciones y MLP SwiGLU se compilan como grafos MIL que se ejecutan en el Neural Engine; el host en NumPy se encarga del empaquetado de E/S, el muestreo de tokens y el mantenimiento del estado GDN y KV. El paquete no re-cuantiza desde BF16 en la primera carga: usa directamente la caché INT4 incluida.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable del paquete es la ejecución 100% en ANE con un consumo de GPU Metal prácticamente nulo (0,1–0,2 W), además de la decodificación especulativa opcional mediante la capa borrador MTP (`--mtp-draft 2`), que en una prueba con texto repetitivo alcanzó 5,58 tok/s frente a 4,34 tok/s en decodificación greedy, aunque en prosa única suele degradar hacia el rendimiento greedy. El servidor HTTP incorpora caché de prefijo: un turno de agente que reutiliza 300 tokens de prompt prefillá el sufijo de 56 tokens en unos 1,2 s.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento de varios pasos y uso como agente de codificación: la model card indica que clientes compatibles con OpenAI pueden apuntar al servidor `qwen-ane serve`, y se incluye un proveedor Pi en `extensions/pure27-pi.ts`.
- Decodificación especulativa opcional mediante la capa borrador MTP para acelerar la generación en ciertos patrones de texto.
- Caché de prefijo en el servidor HTTP para acelerar turnos sucesivos de agente.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio o modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Agentes de codificación locales en Mac: el servidor `qwen-ane serve` expone una API compatible con OpenAI a la que se pueden conectar clientes de agentes; la caché de prefijo reduce la latencia de los turnos sucesivos al reutilizar el contexto previo.
- Asistentes conversacionales en portátil sin GPU dedicada: el modelo corre íntegramente en el ANE con un consumo total por debajo de 10 W, lo que permite sesiones de chat prolongadas con batería y sin calentar la GPU.
- Procesamiento por lotes de documentos largos en local: la ventana de 8576 tokens y la huella de memoria plana de 21 GB permiten procesar prompts de hasta 8k tokens con un uso de memoria predecible.
- Privacidad de datos en el dispositivo: al ejecutarse en local sobre Apple Silicon, los prompts y las respuestas no salen del equipo, adecuado para entornos con requisitos de confidencialidad.
- Prototipado de pipelines de agentes multi-paso: la combinación de tool calling vía API compatible con OpenAI y la decodificación especulativa MTP permite iterar sobre flujos de agente con latencias medibles.
- Experimentación con inferencia en ANE: útil para investigadores que quieran medir rendimiento, consumo y huella de memoria de un 27B cuantizado a INT4 sobre el Neural Engine sin usar Metal.
- Servicio ligero de generación de texto en segundo plano: el consumo ANE de 2,2–2,9 W permite mantener un endpoint HTTP activo en una máquina de escritorio sin impacto térmico apreciable.

## Benchmarks y rendimiento

Medidas del autor sobre Apple M5 Max con macOS 27, inferencia 100% en ANE, contexto 8576, pesos INT4, prompts de 1000/1999/3997/7993 tokens y 128 tokens de completion:

| Prueba | TTFT (ms) | TPOT (ms) | ppTPS | tgTPS | E2E (s) | Memoria pico | ANE / GPU / CPU (W) |
|---|---:|---:|---:|---:|---:|---|---|
| pp 1024 / tg 128 | 31856,7 | 251,4 | 31,4 | 4,0 | 63,8 | 21,0 GB | 2,86 / 0,24 / 7,04 |
| pp 2048 / tg 128 | 69915,0 | 260,6 | 28,6 | 3,8 | 103,0 | 21,0 GB | 2,67 / 0,11 / 5,91 |
| pp 4096 / tg 128 | 165730,8 | 278,2 | 24,1 | 3,6 | 201,1 | 21,0 GB | 2,44 / 0,17 / 6,27 |
| pp 8192 / tg 128 | 439329,1 | 319,8 | 18,2 | 3,1 | 480,0 | 21,0 GB | 2,23 / 0,25 / 7,34 |

Otras medidas reportadas:

| Carga de trabajo | Resultado |
|---|---|
| Decodificación greedy, turnos cortos / de agente | ~3,4–4,3 tok/s |
| MTP-2, sonda de capitales repetitiva | 5,58 tok/s frente a 4,34 tok/s greedy |
| Prefill, prompt de agente de 300 tokens | 5,27 s TTFT (~57 tok/s) |
| Prefill, prompt frío de 4080 tokens | 26,71 tok/s |
| Consumo en decodificación | ~6 W, GPU inactiva |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Apple Silicon obligatorio (desarrollado y medido en M5 Max con macOS 27); requiere `AppleNeuralEngine.framework` y el runtime `qwen-ane`.
- Huella de memoria física de 21,0 GB, plana desde 1k hasta 8k tokens de contexto; el paquete en disco ocupa unos 16 GB.
- No utiliza la GPU Metal; el consumo sostenido del ANE es de 2,2–2,9 W y el total del paquete se mantiene por debajo de 10 W.
- Despliegue mediante `qwen-ane chat` o `qwen-ane serve` (API compatible con OpenAI en el puerto configurado, por ejemplo 2457).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato INT4 y los grafos MIL son específicos del runtime `qwen-ane`.
- Rendimiento: decodificación de 3,1–4,0 tok/s y prefill de 18,2–31,4 tok/s según longitud de prompt; el autor señala que es más lento que GPU INT4 con MLX porque cada token recorre 64 capas como muchos programas ANE pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.8-27B-ANE | 27B | 8576 tokens | INT4 + F16 host | Apache-2.0 | Apple Neural Engine |
| Qwen3.8-27B (base) | 27B | no disponible | BF16 nativo | Apache-2.0 | GPU/CPU estándar |
| Qwen3.8-27B Flash-Next (híbrido ANE + GPU MoE) | 27B | no disponible | no disponible | no disponible | ANE + GPU Metal |

La comparativa se limita a las variantes del mismo modelo base mencionadas en la información disponible; no se dispone de datos de rendimiento de las alternativas para comparar tok/s ni calidad.

## Limitaciones y advertencias

- No es un checkpoint cargable con Transformers: requiere el runtime `qwen-ane` y no funciona con las herramientas estándar de inferencia.
- Solo funciona en Apple Silicon con `AppleNeuralEngine.framework`; no hay soporte para GPU NVIDIA, AMD ni CPU genérica.
- Decodificación lenta (3,1–4,0 tok/s) y TTFT alto en prompts largos (439 s para 8192 tokens), lo que limita su uso interactivo con contextos extensos.
- El contexto del servidor ANE está configurado en 8576 tokens; prompts más largos no están soportados según la configuración documentada.
- La decodificación especulativa MTP solo acelera patrones repetitivos; en prosa única suele caer al rendimiento greedy.
- El widget de safetensors del Hub reporta solo ~2,5B parámetros host, lo que puede inducir a error sobre el tamaño real del modelo (27B en INT4).
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento multilingüe del modelo base en la documentación proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la estabilidad del runtime `qwen-ane`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/True2456/Qwen3.8-27B-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del runtime: https://github.com/True2456/qwen-ane
