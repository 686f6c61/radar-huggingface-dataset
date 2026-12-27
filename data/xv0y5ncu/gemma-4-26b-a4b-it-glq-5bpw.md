# xv0y5ncu/gemma-4-26B-A4B-it-GLQ-5bpw

## Resumen

`xv0y5ncu/gemma-4-26B-A4B-it-GLQ-5bpw` es una cuantizacion GLQ a 5.0 bits por peso del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por el usuario xv0y5ncu. GLQ (E8-lattice codebook, transformada de Hadamard aleatorizada y LDLQ) comprime los pesos del decodificador de texto mientras los mantiene en memoria de forma comprimida, dequantizando al vuelo mediante kernels CUDA fusionados. Las torres de vision y audio se conservan en su formato nativo.

El modelo base es una arquitectura Gemma 4 de tipo Mixture of Experts con 26B de parametros totales y 4B activos (de ahi "A4B"), orientada a tareas de imagen-texto-a-texto. El repo ocupa 21,1 GB y sus metadatos declaran 10.545.504.206 parametros en pesos. El autor senala que a 5,0 bpw el ahorro de peso es modesto, y que la ganancia principal en esta precision llega al combinarlo con la KV cache E8, que reduce el cache aproximadamente 4x frente a fp16.

Es relevante para desarrolladores que quieran servir un Gemma 4 multimodal de gran tamano en VRAM limitada con vLLM, manteniendo fidelidad cercana a bf16 en modo thinking. La cuantizacion reporta un SQNR medio de 23,24 dB sobre 7885 capas cuantizadas, calibrada con 128 muestras de 2048 tokens de WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 multimodal (Mixture of Experts, decodificador de texto + torres de vision y audio); cuantizacion GLQ con codebook E8, RHT y LDLQ |
| Parametros totales | 26B (repo: 10.545.504.206 parametros en metadatos del Hub; 5,0 bits/peso) |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de vLLM usa `max_model_len=4096` y los benchmarks usan presupuestos de thinking de 16k y 32k tokens |
| Tipos de cuantizacion | GLQ 5,0 bpw uniforme; KV cache E8 opcional (`GLQ_KV_QUANT=e8_relaxed:2`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4: ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (libreria transformers); servible con vLLM mediante plugin `glq` |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un Gemma 4 multimodal de tipo Mixture of Experts con 26B de parametros totales y 4B activos, disenado por Google para tareas image-text-to-text. Esta variante no reentrena el modelo: aplica una cuantizacion post-entrenamiento GLQ de 5,0 bits por peso sobre el decodificador de texto, dejando las torres de vision y audio en su formato nativo.

La cuantizacion GLQ combina un codebook de caparazon E8, una transformada de Hadamard aleatorizada (RHT) y LDLQ, calibrada con 128 muestras de 2048 tokens de WikiText-2. El autor reporta un SQNR medio de pesos de 23,24 dB sobre 7885 capas cuantizadas. Ademas, ofrece una KV cache cuantizada E8 que reduce el cache aproximadamente 4x respecto a fp16, descrita como casi identica en bits a 4 bits, lo que permite contextos mas largos o mayor concurrencia en la misma VRAM.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), que el autor identifica como el modo de uso previsto del modelo.
- Capacidades multimodales de imagen-texto-a-texto heredadas del modelo base (pipeline `image-text-to-text`); en los ejemplos de vLLM se desactiva el procesamiento multimodal con `limit_mm_per_prompt`.
- Razonamiento matematico y resolucion de problemas, evidenciado por los resultados en AIME-2024.
- Integracion como backend de agentes de codigo mediante endpoint compatible con OpenAI (`vllm serve`), con ejemplos de configuracion para pi-code y opencode.
- Compatibilidad con `transformers` (`AutoModelForImageTextToText`) y con vLLM mediante el plugin `glq`.
- Modo de servicio solo texto recomendado en los ejemplos del autor (`limit_mm_per_prompt={"image": 0, "video": 0, "audio": 0}`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de razonamiento con thinking en produccion: desplegar el modelo en vLLM con `enable_thinking=True` para tareas de razonamiento multi-paso y matematicas, aprovechando la fidelidad cercana a bf16 a 5 bpw (MMLU-Pro 88,3% y AIME-2024 90,0% en subconjuntos emparejados).
- Agentes de codigo locales: exponer un endpoint compatible con OpenAI (`vllm serve --port 8000`) y conectarlo a pi-code u opencode, como documenta el autor, para asistencia de programacion en local sin depender de APIs externas.
- Servicio multimodal en VRAM reducida: aunque la cuantizacion GLQ solo comprime el decodificador de texto, el modelo conserva las torres de vision y audio del base para tareas image-text-to-text cuando no se desactivan en el runtime.
- Contextos largos con poca memoria: activar la KV cache E8 (`GLQ_KV_QUANT=e8_relaxed:2`) reduce en ~4x el cache KP, permitiendo ventanas mas amplias o mas peticiones concurrentes en la misma GPU.
- Evaluacion en modo thinking: usar el modelo para experimentos de evaluacion con presupuestos de thinking de 16k-32k tokens, donde el autor documenta resultados con MMLU-Pro y AIME-2024; advierte que evaluar con el template por defecto de lm-eval (sin chat template y thinking desactivado) produce puntuaciones artefactuales (~31%).
- Despliegue en entornos con `transformers` como runtime alternativo: usar `AutoModelForImageTextToText` con `glq.hf_integration` cuando no se dispone de vLLM, aceptando la recomendacion del autor de usar vLLM como runtime preferido.

## Benchmarks y rendimiento

El autor presenta una comparativa emparejada (mismas preguntas, semilla fija, `temperature=1.0, top_p=0.95, top_k=64`, single-sample pass@1 en vLLM) entre el modelo base bf16 y GLQ 5bpw en modo thinking:

| Benchmark | bf16 base | GLQ 5bpw |
|---|---|---|
| MMLU-Pro (n=60, emparejado, presupuesto 16k) | 91,7% (55/60) | 88,3% (53/60) |
| AIME-2024 (n=30, emparejado, presupuesto 32k) | 93,3% (28/30) | 90,0% (27/30) |

El autor precisa que las diferencias (2 preguntas en MMLU-Pro y 1 en AIME-2024) estan dentro del ruido de muestras pequenas (IC 95% ≈ ±8% MMLU-Pro, ±15% AIME), por lo que son estadisticamente indistinguibles de bf16 en estos subconjuntos. Senala tambien que el run con presupuesto de 64k y el conjunto AIME 2025+2026 no se completaron a 5bpw, y que el template por defecto de lm-eval (sin chat template y thinking desactivado) puntua ~31% en ambas precisiones por un artefacto de extraccion de respuestas.

## Requisitos de hardware

- Tamanos del repo: 21,1 GB, lo que fija el orden de magnitud de VRAM necesaria para pesos; a 5,0 bpw el ahorro frente a bf16 es modesto segun el autor.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada mas alla del tamano del repo; la opcion de KV cache E8 reduce el cache aproximadamente 4x respecto a fp16.
- GPUs recomendadas: no disponibles; la cuantizacion usa kernels CUDA fusionados, por lo que requiere GPU NVIDIA con CUDA. El ejemplo de vLLM esta verificado con vLLM 0.27.1.
- Cabeza en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (recomendado por el autor, con plugin `glq` registrado automaticamente) y `transformers` (`glq.hf_integration`, `AutoModelForImageTextToText`). Se recomienda `transformers>=5.13.1,<5.15` porque 5.15.0 cambio gemma-4 a una configuracion por capas y `config.head_dim` lanza un error que hace fallar vLLM antes de cargar los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (modo thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it (bf16 base) | 26B totales / 4B activos | No disponible | MMLU-Pro 91,7% (n=60); AIME-2024 93,3% (n=30) | Apache 2.0 / licencia Gemma 4 | Hugging Face: google/gemma-4-26B-A4B-it |
| xv0y5ncu/gemma-4-26B-A4B-it-GLQ-5bpw | 26B / 4B activos (pesos cuantizados 5,0 bpw) | No disponible (ejemplo vLLM a 4096) | MMLU-Pro 88,3% (n=60); AIME-2024 90,0% (n=30) | Apache 2.0 | Hugging Face: xv0y5ncu/gemma-4-26B-A4B-it-GLQ-5bpw (34 descargas, 0 likes) |

No se dispone de informacion sobre otras alternativas cuantizadas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion solo afecta al decodificador de texto; las torres de vision y audio no estan cuantizadas con GLQ y permanecen en formato nativo.
- A 5,0 bpw el ahorro de pesos es modesto segun el autor; las pruebas arrojaron 2 preguntas menos en MMLU-Pro y 1 menos en AIME-2024 frente a bf16, dentro del ruido de muestras pequenas.
- Requiere pin de `transformers` por debajo de 5.15 (probado en 5.14.1); la 5.15.0 rompe la carga en vLLM por el cambio de configuracion por capas de gemma-4.
- En scripts de vLLM es obligatorio el guard `if __name__ == "__main__":`, porque vLLM cambia al metodo `spawn` tras inicializar CUDA y reimporta el script, provocando un fallo de bootstrap recursivo.
- Advertencia del autor sobre evaluacion: el template por defecto de lm-eval (sin chat template y thinking desactivado) puntua ~31% por un artefacto de extraccion; es necesario evaluar en modo thinking.
- No se han completado el run de AIME con presupuesto de 64k ni el conjunto AIME 2025+2026 a 5bpw.
- No hay datos sobre sesgos, idiomas soportados, riesgo de alucinacion especifico ni latencia/throughput en la informacion proporcionada.
- Uso comercial: la tarjeta declara `license: apache-2.0` pero enlaza a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`), por lo que conviene revisar las condiciones de la licencia de Google antes de produccion.
- El repo tiene poca adopcion (34 descargas, 0 likes) y no hay resultados de terceros independientes.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/gemma-4-26B-A4B-it-GLQ-5bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de GLQ en GitHub: https://github.com/cnygaard/glq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
