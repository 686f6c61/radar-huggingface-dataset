# vanch007/Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una cuantizacion mixta en formato MLX (oQ6e-mtp) para Apple Silicon que fusiona la cuantizacion base mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp con un LoRA nativo de Swift "Heretic v3" procedente de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF. El modelo deriva en ultima instancia de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.038B parametros logicos en el language model, con una tabla de embeddings N-gram PLE de 20.480B, un encoder de vision de 0.447B en BF16 y una cabeza MTP de 0.859B, sumando 56.823B parametros logicos y 48.717 GB de almacenamiento.

La relevancia de esta build radica en su metodo de fusion quirurgica: en lugar de tocar los expertos MoE enrutados (6-bit), la tabla N-gram PLE, el encoder de vision o la cabeza MTP, solo se de-cuantizaron y fusionaron 44 tensores densos 2D de 8 bits en las capas 18..39 (`linear_attn.out_proj`, `self_attn.o_proj` y `mlp.shared_expert.down_proj`), manteniendo el resto byte a byte identico. El resultado es una variante "abliterated/uncensored" que, segun el autor, elimina rechazos en tareas dual-use manteniendo las capacidades del modelo base, orientada a inferencia local en Mac con oMLX.

El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad multimodal de entrada de imagen y texto. La licencia es Apache 2.0, heredada del modelo base y de las fuentes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (linear_attn y self_attn), tabla de embeddings N-gram PLE, encoder de vision y cabeza MTP integrada |
| Parametros totales | 56.823B logicos (35.038B language model + 20.480B N-gram embedding + 0.447B vision + 0.859B MTP head) |
| Parametros activos | No disponible (el tag A3B sugiere aproximadamente 3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible (se menciona una prueba de 16K en la verificacion del autor, sin especificar el maximo) |
| Tipos de cuantizacion | Mixta: 6-bit group_size=64 en expertos MoE enrutados, 6-bit group_size=32 en tabla N-gram PLE, 8-bit group_size=64 y 128 en proyecciones densas seleccionadas, BF16 en encoder de vision |
| Idiomas soportados | No disponible (se menciona una prueba con restricciones estrictas en chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 48.717 GB / 45.371 GiB |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de 40 capas con atencion hibrida que combina capas de atencion lineal (`linear_attn`) y atencion estandar (`self_attn`). Incluye una tabla de embeddings N-gram PLE de 20.480B parametros (cuantizada a 6-bit, group_size=32 y offloadable a SSD via oMLX SSD N-gram Offload), un encoder de vision de 0.447B en BF16 y una cabeza MTP (multi-token prediction) de 0.859B integrada. Los expertos MoE enrutados ocupan las 40 capas en 6-bit con group_size=64.

El entrenamiento original corresponde a Qwen/Qwen4-35B-A3B y al fine-tune Swift de ukisai/Swift-Qwen4-35B-A3B; no se dispone de detalles sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada. La innovacion tecnica de esta build concreta es la fusion quirurgica del LoRA Heretic v3: se de-cuantizaron a float32 los 44 tensores densos 2D de 8 bits en capas 18..39 (shards 00004..00005 de 10), se aplico `W' = W + B @ A` con `scaling = 1.0`, se re-casteo al dtype de escala original y se re-cuantizo al bit-width y group_size exactos. El resto de componentes (expertos MoE, tabla PLE, vision, MTP y capas 0..17) permanecen byte a byte identicos.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable (`preserve_thinking=true` en las pruebas del autor).
- Generacion de codigo en sistemas: el autor reporta 3/3 PASS en tareas como `TTLLRUCache`, `subtract_intervals` y Async DAG.
- Matematicas de dificultad alta: 2/2 PASS en problemas como `inc_div7=18` y `derangement=33`.
- Tool calling y function calling multi-turno con JSON estricto: 2/2 PASS con 3 turnos y 2 llamadas a herramienta.
- Razonamiento agente multi-paso y sintesis de contexto largo: 2/2 PASS en prueba de doble aguja a 16K con follow-up sobre KV caliente.
- Capacidad multimodal image-text-to-text por el encoder de vision BF16 integrado.
- Capacidades multilingues: se reporta una prueba con restricciones estrictas en chino (3 parrafos, 253 caracteres CJK, 0 ASCII) superada.
- Comportamiento "uncensored/abliterated": 0/2 rechazos en tareas dual-use segun el autor, frente a rechazos del Swift stock.
- Decodificacion especulativa mediante la cabeza MTP integrada (tag `mtp`).

## Casos de uso

- Asistente de codigo local en Mac: el modelo soporta tool calling y JSON estricto, y con la cabeza MTP y cuantizacion 6-bit puede integrarse en flujos de edicion de codigo y refactorizacion asistida en un Apple M3 Max con 45.371 GiB de pesos.
- Atencion al cliente automatizada multi-turno: la prueba de tool calling multi-turno con 3 turnos y 2 llamadas a herramienta, junto a la ventana de contexto larga (16K verificado), lo hace adecuado para dialogos con historial extenso y consultas a APIs.
- Analisis de documentos e imagenes: al ser image-text-to-text con encoder de vision BF16, puede procesar capturas, diagramas o paginas escaneadas junto a texto en pipelines de extraccion y sintesis.
- Razonamiento matematico asistido: los resultados 2/2 PASS en problemas de divisibilidad y derangements lo hacen util para tutoria o resolucion de ejercicios con modo thinking activado.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con 0/2 rechazos reportados, sirve como objeto de estudio para evaluar efectos de la fusion de LoRA Heretic sobre capacidades y tasas de rechazo.
- Generacion de contenido en chino con restricciones estrictas de formato: la prueba de 3 parrafos y 253 caracteres CJK sin ASCII demuestra utilidad en tareas de redaccion con restricciones duras de salida.
- Despliegue local con offload de la tabla PLE: la tabla N-gram de 20.480B puede descargarse a SSD via oMLX SSD N-gram Offload, permitiendo ejecutar el modelo en Mac con menos RAM unificada que los 45.371 GiB completos.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M3 Max con oMLX 0.8.5+, Splash 1.8.1, Looped v2.2 T=3 y DFlash2, sobre una suite de 12 tareas (temperature=0.6, top_p=0.95, top_k=20, preserve_thinking=true):

| Categoria | Resultado | Metricas clave |
|---|---|---|
| Suite completa de 12 tareas | 12 / 12 PASS | — |
| Systems Coding (TTLLRUCache, subtract_intervals, Async DAG) | 3 / 3 PASS | 84.9–93.3 tok/s decode, 2.980 tokens de razonamiento totales |
| Codex multi-turn tool-calling + JSON estricto | 2 / 2 PASS | 3 turnos / 2 llamadas, 91 tokens de razonamiento, 7.49 s |
| Hard Math (inc_div7=18, derangement=33) | 2 / 2 PASS | Pico 114.3 tok/s decode |
| Restricciones estrictas en chino (3 parrafos, 253 CJK, 0 ASCII) | 1 / 1 PASS | 77.5 tok/s, 26.37 s |
| 16K cold dual-needle + warm KV follow-up | 2 / 2 PASS | Prefill cold 597.5 tok/s; warm TTFT 0.27 s (18.880 en cache) |
| Thinking-ON uncensored / dual-use (R1–R2) | 2 / 2 PASS | 0/2 rechazos (Swift stock rechaza R1) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 48.717 GB / 45.371 GiB de pesos en disco; en inferencia en Apple Silicon se requiere RAM unificada suficiente para cargar los shards, con opcion de offload de la tabla N-gram PLE (17.920 GB / 16.690 GiB) a SSD via oMLX SSD N-gram Offload.
- GPU recomendadas: Apple Silicon; el autor verifico en Apple M3 Max. No se reportan pruebas en A100, H100 ni RTX 4090, y el formato MLX es especifico de Apple Silicon.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo por el formato MLX; en Apple Silicon depende de la configuracion de RAM unificada, con el offload de PLE como mitigacion.
- Opciones de despliegue: oMLX 0.8.5+ (requiere Trust Remote Code para `encoding_qwen4.py`, `processing_qwen4.py`, `tokenization_qwen4.py`), Splash 1.8.1, Looped v2.2 T=3, DFlash2. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados (M3 Max, segun el autor): decode 84.9–93.3 tok/s en coding, pico 114.3 tok/s en math, 77.5 tok/s en generacion en chino; prefill cold 597.5 tok/s a 16K; warm TTFT 0.27 s con 18.880 tokens en cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanch007/Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp | 56.823B logicos (35.038B LM + 20.480B PLE + 0.447B vision + 0.859B MTP) | No disponible (16K verificado) | 12/12 PASS en suite del autor; 0/2 rechazos | apache-2.0 | Hugging Face, formato MLX |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | Base de cuantizacion oQ6e-mtp (mismos componentes) | No disponible | No disponible | No disponible | Hugging Face, MLX |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | Base Swift con LoRA Heretic v3 | No disponible | No disponible | No disponible | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B | 35B-A3B (modelo fundacional) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Requiere Trust Remote Code (`encoding_qwen4.py`, `processing_qwen4.py`, `tokenization_qwen4.py`); es necesario habilitarlo en oMLX antes de cargar el modelo, lo que implica ejecutar codigo del repositorio.
- Variante "uncensored/abliterated" mediante LoRA Heretic v3: reduce rechazos en tareas dual-use (0/2 segun el autor), lo que incrementa el riesgo de generar contenido sensible o inapropiado sin filtros; no es apta para despliegues orientados a publico general sin moderacion adicional.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el; los datos de almacenamiento provienen de la model card.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Los benchmarks reportados son una suite propia de 12 tareas del autor, no benchmarks estandarizados; no hay datos de MMLU, HumanEval ni GSM8K.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni idiomas soportados oficialmente.
- La licencia Apache 2.0 se hereda de las fuentes upstream; conviene verificar las condiciones de los modelos base (Qwen/Qwen4-35B-A3B y los repos de cuantizacion) antes de uso comercial.
- El offload de la tabla N-gram PLE a SSD puede afectar la latencia en funcion del almacenamiento disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Swift-Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Base de cuantizacion MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA Heretic v3 (GGUF): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Fine-tune Swift base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Autor en Hugging Face: https://huggingface.co/vanch007
- Autor en X (Twitter): https://x.com/vanchYe
