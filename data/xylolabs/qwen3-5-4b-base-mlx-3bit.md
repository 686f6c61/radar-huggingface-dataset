# Xylolabs/Qwen3.5-4B-Base-MLX-3bit

## Resumen

Qwen3.5-4B-Base-MLX-3bit es una version cuantizada a 3 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs en formato MLX (safetensors) para su ejecucion en Apple Silicon mediante la libreria `mlx` / `mlx-lm`. La conversion aplica cuantizacion OBS/GPTQ con un mapa de precision heterogeneo que combina pesos en 3, 4 y 8 bits segun el grupo de capas, y anade un drafter MTP (multi-token prediction) en 8 bits para decodificacion especulativa.

El modelo hereda la arquitectura hibrida de Qwen3.5, que combina Gated DeltaNet (atencion lineal) con atencion completa y un backbone multimodal de fusion temprana (image-text-to-text) entrenado sobre 201 idiomas y dialectos. Con el cuantizado, el repositorio ocupa 2,0 GB y los pesos pesan 1,973 GB, lo que permite ejecutar un 4B multimodal en memoria unificada de Macs con recursos limitados.

Es relevante porque documenta de forma explicita la degradacion de calidad por cuantizacion frente a la referencia BF16: la version de 3 bits mantiene un 82,93 % de coincidencia top-1 en WikiText-2 y un 6/7 en comprobaciones de respuesta generativa, lo que la hace apta para uso con restricciones de memoria pero claramente inferior a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) + atencion completa, multimodal de fusion temprana (image-text-to-text) |
| Parametros totales | Sufijo "4B" segun el nombre del modelo base; cifra exacta no disponible (el recuento del hub no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (pesos principales), 4 bits (embed_tokens y lm_head), 8 bits (proyecciones lineales de atencion lineal y drafter MTP); cuantizacion affine con group_size 64 y 128 |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; lista detallada no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) + `model-mtp.safetensors` (140 MB, drafter MTP en 8 bits) |

Mapa de precision declarado por el autor:

| Grupo de capas | Precision |
|---|---|
| `language_model.model.embed_tokens` (tied lm_head) | 4-bit affine, group_size=128 |
| `layers.*.linear_attn.{in_proj_a,in_proj_b}` | 8-bit affine, group_size=64 |
| `layers.*.self_attn.*` & `linear_attn.{in_proj_qkv,in_proj_z,out_proj}` | 3-bit affine, group_size=64 |
| `layers.*.mlp.{gate,up,down}_proj` | 3-bit affine, group_size=128 |
| Pesos de normalizacion & `GatedDeltaNet A_log/dt_bias/conv1d` | BF16 / FP32 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida que combina capas Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) y capas de atencion completa, junto con un backbone multimodal entrenado con fusion temprana sobre tokens de imagen y texto. Segun la model card del base, esta aproximacion logra paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual, y supera a Qwen3-VL en los mismos benchmarks. El entrenamiento de Qwen3.5 incluye RL a escala en entornos multi-agente y una cobertura linguistica ampliada a 201 idiomas y dialectos.

La version de Xylolabs no reentrena el modelo: parte de los pesos de `Qwen/Qwen3.5-4B-Base` (commit `1001bb4d826a`) y aplica cuantizacion OBS/GPTQ con precisiones distintas por grupo de capas, dejando en BF16/FP32 los pesos de normalizacion y los parametros del estado recursivo de GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`). El 2026-12-20 se anadio un drafter MTP en 8 bits (29 tensores `language_model.mtp.*`, 140 MB) para decodificacion especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin ajuste instruccional); la model card del base indica que el uso previsto es fine-tuning, in-context learning e investigacion, no interaccion directa.
- Procesamiento de entradas de imagen y texto (`image-text-to-text`) gracias al backbone multimodal de fusion temprana.
- Razonamiento, generacion de codigo, matematicas y comprension visual heredados del modelo base, aunque degradados por la cuantizacion a 3 bits.
- Capacidad de conversacion si se aplica la plantilla de chat y se hace PEFT/LoRA; los tokens de control (`<|im_start|>`, `<|im_end|>`) fueron entrenados para permitir LoRA eficiente sin reentrenar embeddings.
- Multilinguismo amplio (201 idiomas y dialectos segun el base).
- Decodificacion especulativa mediante drafter MTP en oMLX >= 0.8.6rc1 (opcion `mtp_enabled = true`).
- Soporte de tool calling / function calling y uso en agentes: no confirmado para la variant cuantizada; el base declara rendimiento en agentes, pero la model card no detalla APIs de tool calling.

## Casos de uso

- Prototipado rapido en Mac: ejecutar un modelo multimodal de ~4B en un MacBook con `mlx_lm.generate --model Xylolabs/Qwen3.5-4B-Base-MLX-3bit --prompt "Hello"`, sin GPU dedicada y con un peso de 1,973 GB.
- Fine-tuning LoRA en Apple Silicon: el modelo base esta disenado para PEFT y los tokens de control de chat permiten ajustar LoRA sin reentrenar la tabla de embeddings, lo que reduce el coste de adaptacion a dominios concretos.
- Experimentos de investigacion con presupuesto de memoria: la variante de 3 bits es adecuada cuando el limite es de memoria y la fidelidad exacta no es critica (top-1 de 82,93 % frente a 97,96 % en 8 bits).
- Clasificacion y etiquetado image-text en pipelines locales: usar la capacidad multimodal para extraer descripciones o etiquetas de imagenes en un flujo offline sobre macOS.
- Generacion asistida en herramientas de desarrollo con oMLX: aprovechar el drafter MTP para reducir latencia en generacion de codigo y completado de texto con decodificacion especulativa.
- Inferencia de bajo coste en demostraciones y pruebas de concepto: comparar rapidamente el comportamiento de Qwen3.5 frente a alternativas sin necesidad de infraestructura CUDA.

## Benchmarks y rendimiento

El autor publica evaluacion de la cuantizacion contra la referencia PyTorch BF16 (8-bit evaluado en `fp16`) en WikiText-2 (`80x512`) y prosa apartada (`40x512`), con comprobaciones de completado en decodificacion greedy en `mlx-lm` (referencia BF16: 7/7).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Comprobacion de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este modelo) | 1,973 | 0,110838 | 82,93 % | 0,118319 | 82,63 % | 6/7 |
| Xylolabs MLX 4-bit | 2,508 | 0,033138 | 89,56 % | 0,035189 | 89,90 % | 7/7 |
| Xylolabs MLX 6-bit | 3,559 | 0,002718 | 96,88 % | 0,002808 | 96,92 % | 7/7 |
| Xylolabs MLX 8-bit | 4,610 | 0,000744 | 97,96 % | 0,000733 | 98,17 % | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las cifras anteriores miden fidelidad frente a BF16, no capacidad de tarea.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 2,0 GB y los pesos declarados 1,973 GB; con overhead de runtime de MLX se recomienda disponer de al menos 3-4 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4) con memoria unificada suficiente; el formato MLX esta orientado a Metal y no a CUDA.
- Cabida en GPU de consumo: si, en cualquier Mac Apple Silicon con 8 GB o mas de memoria unificada, dado que el peso es inferior a 2 GB.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` para decodificacion especulativa MTP (`omlx serve --model-dir`), y descarga via `hf download`. No compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX (el base si es compatible con Transformers, vLLM y SGLang, pero no esta cuantizada version).
- Latencia y throughput: no disponibles; el autor no publica cifras, solo la afirmacion de que el drafter MTP reduce latencia en oMLX.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Top-1 WikiText-2 | Held-out top-1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Xylolabs Qwen3.5-4B-Base MLX 3-bit | 1,973 GB | 3-bit (mix 4/8) | 82,93 % | 82,63 % | Apache-2.0 | Hub, MLX |
| Xylolabs Qwen3.5-4B-Base MLX 4-bit | 2,508 GB | 4-bit | 89,56 % | 89,90 % | Apache-2.0 | Hub, MLX |
| Xylolabs Qwen3.5-4B-Base MLX 6-bit | 3,559 GB | 6-bit | 96,88 % | 96,92 % | Apache-2.0 | Hub, MLX |
| Xylolabs Qwen3.5-4B-Base MLX 8-bit | 4,610 GB | 8-bit | 97,96 % | 98,17 % | Apache-2.0 | Hub, MLX |
| Qwen/Qwen3.5-4B-Base (BF16) | no disponible | BF16 | referencia | referencia | Apache-2.0 | Hub, Transformers/vLLM/SGLang |

Otros cuantizados en formatos alternativos (GGUF, AWQ, GPTQ para CUDA) de este mismo modelo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para instrucciones: la model card del base indica explicitamente que no esta pensado para interaccion directa, sino para fine-tuning, in-context learning e investigacion.
- Degradacion notable de calidad por la cuantizacion a 3 bits: frente a la referencia BF16 el top-1 baja a 82,93 % y una de las comprobaciones de respuesta (6/7) falla; la KL media es 0,1108 frente a 0,000744 en 8 bits.
- La comprobacion de respuesta no es una evaluacion generativa integral; el autor no publica MMLU, HumanEval ni GSM8K, por lo que no hay evidencia de rendimiento en tareas de razonamiento, codigo o matematicas tras la cuantizacion.
- Riesgo de alucinacion propio de un modelo base sin alineacion instruccional; no consta RLHF/DPO especifico para esta variant.
- Contexto maximo e idiomas concretos no estan documentados en la ficha del cuantizado; la lista de 201 idiomas proviene del base y no ha sido verificada tras la cuantizacion.
- Restriccion de plataforma: los pesos estan en formato MLX y solo funcionan de forma nativa en Apple Silicon con Metal; no son directamente cargables en vLLM, TGI o llama.cpp.
- Licencia Apache-2.0 permite uso comercial, pero al ser derivado de Qwen3.5-4B-Base conviene revisar tambien las notas de licencia del modelo base.
- El drafter MTP requiere oMLX >= 0.8.6rc1 y no es compatible con el flujo estandar de `mlx-lm` sin configuracion adicional.
- Resultados de cuantizacion medidos solo sobre WikiText-2 y prosa apartada con ventanas de 512 tokens; no hay cobertura de entradas visuales ni de contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Guia del model zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai (enlace truncado en la model card)
