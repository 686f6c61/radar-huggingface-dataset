# SeifElden2342532/optimus-200m

## Resumen

Optimus-200M es un modelo de lenguaje causal de tipo decoder-only con arquitectura Llama, desarrollado por SeifElden2342532 y entrenado desde cero (pesos inicializados aleatoriamente) sobre 4.000 millones de tokens del corpus HuggingFaceFW/fineweb-edu (configuración sample-10BT). Con 200.910.848 parámetros, 12 capas, dimensión oculta de 1.024 y una longitud de contexto de 2.048 tokens, se posiciona como un modelo de escala reducida orientado a investigación y experimentación.

El entrenamiento se completó en una única GPU NVIDIA H100 de 80 GB en 4,20 horas, con un rendimiento sostenido de 279.380 tokens por segundo (42,57 % de MFU) y un pico de memoria de 48,98 GiB. El modelo emplea el tokenizador GPT-2 BPE con vocabulario de 50.257 tokens y embeddings atados entre entrada y salida.

Su relevancia radica en ser un ejemplo reproducible y documentado de preentrenamiento completo desde cero, con código de entrenamiento, evaluación y despliegue disponible en GitHub. No está ajustado por instrucciones ni alineado con preferencias (sin RLHF ni DPO), por lo que su uso principal es como base para fine-tuning, destilación o decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (decoder-only, transformer causal) |
| Parametros totales | 200.910.848 (~200,9 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

Especificaciones adicionales de arquitectura: 12 capas (`num_hidden_layers`), `hidden_size` de 1.024, 16 cabezas de atención con 16 cabezas KV (MHA, `head_dim` = 64), `intermediate_size` de 2.688 con SwiGLU (`silu`), `rope_theta` de 10.000,0, `rms_norm_eps` de 1e-5, embeddings atados (`tie_word_embeddings = true`) y tokenizador GPT-2 BPE con 50.257 tokens (`bos_token_id` y `eos_token_id` = 50.256).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar `LlamaForCausalLM` de Hugging Face: transformer decoder-only con RMSNorm, RoPE de mitad partida (split-half), SwiGLU en la FFN, atención causal y embeddings atados. No incorpora innovaciones como atención lineal, decodificación especulativa nativa ni mecanismos híbridos SSM.

El preentrenamiento utilizó 4.000.000.000 de tokens de entrenamiento más 50.000.000 de tokens de validación de `HuggingFaceFW/fineweb-edu` (sample-10BT), con partición a nivel de documento mediante hash `blake2b` para evitar fuga entre entrenamiento y validación. Se empleó un batch global de 524.288 tokens (micro-batch de 32, 8 pasos de acumulación, `seq_len` = 2.048), optimizador AdamW fusionado (`betas` = (0,9; 0,95), `weight_decay` = 0,1 solo en tensores 2D o superiores, `grad_clip` = 1,0), LR máximo de 6e-4 con warmup lineal del 5 % (382 pasos) y decaimiento coseno hasta 6e-5. Se realizaron 7.630 pasos de optimizador (4.000.317.440 tokens procesados, ~19,9 tokens por parámetro) en una H100 80GB con precisión mixta BF16, backend SDPA con FLASH_ATTENTION y `torch.compile` activo. El resultado final fue una pérdida de entrenamiento de 3,0060 en el paso 7.630.

## Capacidades

- Generación de texto por predicción del siguiente token (modelo base, sin ajuste por instrucciones).
- Capacidad de completar texto en inglés; el vocabulario y el corpus son exclusivamente en inglés.
- No dispone de modo de razonamiento explícito, visión, audio ni capacidades multimodales.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- El modelo puede utilizarse como base para fine-tuning supervisado (SFT) con el fin de habilitar chat, QA o asistentes específicos.

## Casos de uso

- Investigación sobre preentrenamiento reproducible: el modelo sirve como referencia para estudiar el efecto de la escala (200M parámetros, 4B tokens, ~19,9 tokens/parámetro) y comparar curvas de pérdida con otras configuraciones, dado que el código de entrenamiento y evaluación está publicado.
- Fine-tuning supervisado para dominios acotados: al ser un modelo base pequeño y con licencia Apache 2.0, es adecuado para SFT en tareas específicas (clasificación de texto, resumen de documentos cortos, generación de respuestas sobre un corpus propio) con coste de cómputo reducido.
- Destilación de conocimiento: puede actuar como estudiante en pipelines de destilación desde modelos mayores, aprovechando su tamaño reducido y su compatibilidad con `transformers`.
- Decodificación especulativa: por su tamaño, puede emplearse como modelo borrador (draft model) junto a un modelo mayor para acelerar la inferencia, siempre que se valide la compatibilidad de tokenizador y vocabulario.
- Estudio educativo de arquitecturas transformer: la configuración completa (12 capas, 16 cabezas, SwiGLU, RoPE, RMSNorm) permite analizar mecanismos de atención y representaciones internas en un modelo entrenado íntegramente desde cero.
- Evaluación de técnicas de cuantización y despliegue: al ser un modelo de 200M parámetros, es un banco de pruebas económico para medir latencia, throughput y calidad tras cuantización en entornos consumer.
- Generación de texto de completado en inglés para prototipos: con prompts simples y parámetros de muestreo conservadores (temperatura 0,2, top-k 50, top-p 0,95, penalización de repetición 1,18), puede generar continuaciones coherentes en tareas de completado de texto.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) son los siguientes:

| Metrica | Valor | Dataset |
|---|---|---|
| Validation Loss | 3,0255 | fineweb-edu sample-10BT, split validation |
| Perplexity | 20,61 | fineweb-edu sample-10BT, split validation |

Datos adicionales de entrenamiento medidos por el autor: pérdida final de entrenamiento de 3,0060 en el paso 7.630; pérdida de validación completa sobre 49.971.200 tokens retenidos de 3,0255; perplejidad de validación de 20,61 (20,6053); throughput sostenido de 279.380 tokens/s (42,57 % MFU, convención PaLM FLOPs frente a 989,4 TFLOPS de pico denso en BF16); pico de memoria GPU de 48,98 GiB; duración total de entrenamiento de 4,20 horas (15.136,6 s). La verificación de exportación a Hugging Face reportó `logit_mean_abs_diff` = 0,0077 y `logit_max_abs_diff` = 0,0847 comparando el export en bfloat16 frente a la referencia FP32 en PyTorch.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 0,4 GB (200,9 M parámetros × 2 bytes); con overhead de activaciones y caché KV para contexto de 2.048 tokens, el consumo real es de alrededor de 1 GB o menos en FP16/BF16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA H100 80GB HBM3 (SXM5), pero la inferencia no requiere hardware de datacenter.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con cuantización.
- Opciones de despliegue: `transformers` (verificado por el autor), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp, Ollama o vLLM si se generan los formatos correspondientes (no documentado por el autor).
- Latencia y throughput estimados: no disponibles para inferencia; el autor solo reporta throughput de entrenamiento (279.380 tokens/s en H100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Optimus-200M | 200,9 M | 2.048 | Apache 2.0 | Hugging Face, GitHub | Perplejidad 20,61 en fineweb-edu sample-10BT |
| GPT-2 (124M) | 124 M | 1.024 | MIT | Hugging Face | No comparable directamente (distinto corpus y tokenizador) |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face | No disponible en la información proporcionada |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face | No disponible en la información proporcionada |

La comparación se limita a parámetros, contexto, licencia y disponibilidad, ya que no se dispone de resultados de benchmarks homogéneos para establecer comparaciones de rendimiento fiables. Optimus-200M es un modelo base sin ajuste por instrucciones, mientras que alternativas como SmolLM o Qwen2.5 incluyen variantes instruidas; la comparación directa de calidad requiere evaluar cada modelo en el mismo conjunto de tareas.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineación (sin RLHF ni DPO): no responde a instrucciones de forma fiable y requiere SFT para uso conversacional o de asistente.
- Escala reducida (200M parámetros, 4B tokens, ~19,9 tokens/parámetro): adecuado para investigación, fine-tuning y destilación, pero no para razonamiento factual complejo ni cargas de producción como asistente general.
- Sesgos y alucinaciones: entrenado sobre texto web filtrado (FineWeb-Edu); las salidas pueden contener imprecisiones factuales, repeticiones y sesgos propios del corpus web.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Contexto limitado a 2.048 tokens, insuficiente para tareas que requieran ventanas largas.
- Riesgo de repetición en generación: el ejemplo de uso del autor incluye `repetition_penalty` = 1,18 y `no_repeat_ngram_size` = 4, lo que sugiere que el modelo tiende a repetir sin esos ajustes.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineación, el despliegue en producción exige validación y posible fine-tuning previo.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluación independiente publicada.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SeifElden2342532/optimus-200m
- GitHub (código de preentrenamiento, evaluación y despliegue): https://github.com/SeifEldenOsama/Optimus-200M
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
