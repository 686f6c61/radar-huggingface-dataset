# UchihaUdhaya/gemma-3-27b-it-FP8-W8A8-KVFP8

## Resumen

Gemma 3 27B-IT FP8 W8A8 KVFP8 es un checkpoint cuantizado del modelo multimodal `google/gemma-3-27b-it`, publicado por el usuario UchihaUdhaya. No se trata de un modelo entrenado desde cero, sino de una compresion end-to-end en FP8 que combina pesos de 8 bits (`float8_e4m3fn`), activaciones dinamicas por token y una cache KV tambien calibrada en FP8. El resultado reduce el peso de 51,10 GiB en BF16 a 27,26 GiB, lo que permite servir el modelo en una unica GPU L40S de 48 GB, algo imposible con el checkpoint original.

La relevancia practica esta en el ahorro de memoria y el aumento de concurrencia: segun la model card, en una H100 80 GB el numero de usuarios simultaneos a 32K de contexto pasa de 6 a 32 (5,33x) manteniendo un SLO de 50 ms, y el throughput pico de salida se duplica de 1.040 a 2.144 tokens/s. La fidelidad respecto al BF16 se mantiene alta, con una coincidencia top-1 del 93,5% y una divergencia KL mediana de 0,00424 nats sobre UltraChat 200K.

El modelo conserva las capacidades del Gemma 3 27B-IT original: entrada image-text-to-text, contexto largo (hasta 128K en la evaluacion), licencia Gemma y arquitectura transformer decoder-only. Esta pensado para despliegues en produccion con vLLM sobre GPUs con soporte nativo de Tensor Cores FP8 (Ada Lovelace, Hopper o Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (hereda la de Gemma 3 27B-IT) |
| Parametros totales | 27.432.406.764 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de servicio; evaluado hasta 128K en la model card |
| Tipos de cuantizacion | FP8 W8A8: pesos `float8_e4m3fn` simetricos por canal (fila) estaticos en las 434/434 capas Linear del decoder; activaciones `float8_e4m3fn` dinamicas por token (`FP8_DYNAMIC`); KV cache FP8 estatica calibrada (`k_scale`/`v_scale`) en las 62 capas del decoder |
| Idiomas soportados | en (segun metadatos; el modelo base Gemma 3 soporta mas idiomas, pero esta ficha solo declara ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors, 2 shards, libreria vllm, compatible con compressed-tensors |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-3-27b-it` y aplica cuantizacion post-entrenamiento con `llmcompressor`. Los pesos de todas las capas Linear del decoder (434/434) se cuantizan a FP8 E4M3 de forma simetrica por canal con escala estatica, mientras que las activaciones usan cuantizacion dinamica por token en tiempo de ejecucion. La cache KV se cuantiza a FP8 con escalas estaticas calibradas por capa (`k_scale` y `v_scale`) sobre el split `train_sft` de UltraChat 200K, disjunto de los conjuntos de evaluacion.

La innovacion tecnica destacable es la calibracion obligatoria de `v_scale`: en Gemma 3 27B las proyecciones `V` no pasan por RMSNorm, y el absmax de `V` alcanza 1.152,0, muy por encima del maximo representable de FP8 E4M3 (448,0). Sin calibracion por capa se produciria clipping severo. Las escalas de `K` (post `k_norm`) varian entre 0,0339 y 0,1641 (mediana 0,0547), y las de `V` entre 0,0242 y 2,5781. Se preservan en BF16 `lm_head`, embeddings, RMSNorms, `vision_tower` y `multi_modal_projector`, lo que mantiene intacta la torre de vision. No se ha realizado ningun entrenamiento adicional ni fine-tuning: es una transformacion puramente de inferencia.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct original.
- Razonamiento y matematicas: evaluado en GSM8K con 89,01% de exact match en esta version FP8.
- Generacion de codigo: evaluado en HumanEval+ (75,61% pass@1) y LiveCodeBench (53,38% pass@1).
- Procesamiento de contexto largo: evaluado en RULER 8K, 16K y 32K con 99,22% de acierto, y probado en servicio con concurrencia a 128K.
- Capacidades multimodales de entrada: pipeline `image-text-to-text`, con `vision_tower` y `multi_modal_projector` preservados en BF16.
- Servicio compatible con la API OpenAI de vLLM (endpoint `/v1/chat/completions`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base Gemma 3 lo soporta, pero esta ficha no lo documenta explicitamente).
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Capacidades multilingues: la model card solo declara `en`; no se detallan otros idiomas.

## Casos de uso

- Servicio de chat a gran escala con contexto largo: gracias a la reduccion del 50% en memoria de KV cache, un unico H100 80 GB puede mantener 32 usuarios simultaneos a 32K de contexto con SLO de 50 ms, frente a 6 del modelo BF16. Adecuado para asistentes conversacionales con historiales extensos.
- Despliegue en una sola GPU L40S de 48 GB: el modelo BF16 no cabe (51,1 GiB > 44,7 GiB utiles) y esta version FP8 si, con unos 10,5 GiB de KV a 128K. Util para entornos con presupuesto de hardware limitado que necesitan un 27B multimodal.
- Generacion de codigo en pipelines de CI/CD: con 75,61% en HumanEval+ y 53,38% en LiveCodeBench, puede integrarse como revisor o generador de parches en herramientas internas donde el coste por token importa.
- Analisis de documentos con imagenes: al conservar la torre de vision en BF16, mantiene la capacidad image-text-to-text del modelo base para extraer informacion de capturas, diagramas o formularios escaneados.
- Evaluacion de razonamiento matematico en produccion: 89,01% en GSM8K lo hace util para asistentes educativos o de calculo donde se prioriza el coste de inferencia sobre el ultimo punto de precision.
- Backend de agentes con ventanas de 128K: el modelo soporta 8 usuarios concurrentes a 128K en una H100 con SLO de 50 ms, suficiente para agentes que acumulan trazas largas de herramientas y observaciones.
- Sustitucion directa del checkpoint BF16 en despliegues vLLM existentes: al ser compatible con compressed-tensors y las kernels FP8 nativas de Hopper, se puede adoptar cambiando solo el identificador del modelo y `--kv-cache-dtype fp8`.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando BF16 + KV BF16 frente a FP8 W8A8 + KV FP8:

| Benchmark | Muestra | BF16 | FP8 (este modelo) | Delta | McNemar p |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (pass@1) | 164 | 77,44% | 75,61% | -1,83 pp | 0,3750 |
| LiveCodeBench (pass@1) | 133 | 53,38% | 53,38% | 0,00 pp | 1,0000 |
| RULER 8K/16K/32K | 128 | 99,22% | 99,22% | 0,00 pp | 1,0000 |
| GSM8K (exact match) | 1.319 | 89,23% | 89,01% | -0,22 pp | 0,7011 |
| UltraChat 200K perplexity | — | 14,91 | 13,59 | mejora | — |

Metricas de fidelidad frente al BF16: KL mediana de 0,00424 nats y media de 0,05622 nats; 86,4% de tokens con KL < 0,05 nats; coincidencia top-1 del 93,5% sobre 131.008 tokens. Acuerdo de respuestas por pares: 100% en RULER, 98% en GSM8K, 97% en HumanEval+ y 94% en LiveCodeBench.

Rendimiento en 1x H100 80 GB con vLLM 0.34.0:

| Metrica | BF16 | FP8 | Mejora |
|---|---:|---:|---:|
| Tamano de pesos | 51,10 GiB | 27,26 GiB | -46,6% |
| KV cache por usuario (32K / 128K) | 2,91 / 10,41 GiB | 1,45 / 5,20 GiB | -50,0% |
| Usuarios concurrentes a 32K (SLO 50 ms) | 6 | 32 | 5,33x |
| Usuarios concurrentes a 128K (SLO 50 ms) | 2 | 8 | 4,00x |
| TPOT a 8K, batch 64 | 139,67 ms/tok | 34,11 ms/tok | 4,10x mas rapido |
| Throughput pico de salida (batch 128) | 1.040 tok/s | 2.144 tok/s | +106% |

## Requisitos de hardware

- VRAM estimada: 27,26 GiB de pesos en FP8; la KV cache ocupa 1,45 GiB por usuario a 32K y 5,20 GiB a 128K. Con 90% de utilizacion de memoria, una L40S de 48 GB sirve el modelo con contexto de 128K.
- GPUs recomendadas: NVIDIA H100 80 GB (referencia de benchmarks), H200, B200, y L40S 48 GB. Se requiere `sm_89` (Ada Lovelace) o superior (`sm_90+`) para Tensor Cores FP8 nativos.
- GPU de consumo: una RTX 4090 (24 GB) no cabe con los 27,26 GiB de pesos; haria falta una GPU consumer con 32 GB o mas, o bien dividir en varias GPUs. La model card no documenta configuraciones consumer.
- Opciones de despliegue: vLLM (soporte nativo, requiere `--kv-cache-dtype fp8`), con servidor compatible OpenAI o inferencia offline en Python. No se mencionan llama.cpp, Ollama ni TGI; al ser un checkpoint compressed-tensors FP8, el ecosistema practico es vLLM.
- Latencia y throughput: en H100 80 GB, TPOT de 34,11 ms/token a 8K con batch 64 (4,10x mejor que BF16) y 2.144 tokens/s de salida pico con batch 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 3 27B-IT FP8 W8A8 KVFP8) | 27,4B | 32K configurado, evaluado a 128K | FP8 W8A8 + KV FP8, safetensors, vLLM | Gemma | Hugging Face, 0 descargas, 0 likes |
| google/gemma-3-27b-it (base) | 27,4B | hasta 128K | BF16 safetensors | Gemma | Hugging Face, oficial de Google |
| Gemma 3 27B-IT en otras cuantizaciones (GGUF, AWQ, GPTQ) | 27,4B | segun implementacion | GGUF, AWQ, GPTQ | Gemma | no disponible en la informacion proporcionada |

La comparativa con alternativas de otros fabricantes (por ejemplo, Qwen 2.5 32B o Mistral Large) no se ha incluido porque la informacion proporcionada no incluye datos de rendimiento de esos modelos en los mismos benchmarks.

## Limitaciones y advertencias

- Solo se declara idioma `en` en los metadatos; el rendimiento en castellano u otros idiomas no esta verificado en esta ficha, aunque el modelo base Gemma 3 es multilingue.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion no lo corrige y puede amplificarlo ligeramente en dominios fuera de distribucion.
- Requiere GPU con soporte nativo FP8 (`sm_89` o superior); no funciona en GPUs Ampere o anteriores con las kernels documentadas.
- La calibracion de `v_scale` es critica: usar el checkpoint sin `--kv-cache-dtype fp8` o con kernels no compatibles puede degradar la calidad por clipping en las proyecciones `V`.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que incluyen restricciones de uso aceptable y obligaciones de atribucion; revisar antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad sobre los resultados reportados.
- Los benchmarks publicados (RULER, GSM8K, HumanEval+, LiveCodeBench) son de tamano moderado (128 a 1.319 muestras) y no cubren tareas multimodales ni tool calling, pese a que el pipeline declarado es image-text-to-text.
- No se documentan resultados de sesgos, toxicidad ni evaluaciones de seguridad especificas de esta version cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UchihaUdhaya/gemma-3-27b-it-FP8-W8A8-KVFP8
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Repositorio llmcompressor: https://github.com/vllm-project/llm-compressor
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
