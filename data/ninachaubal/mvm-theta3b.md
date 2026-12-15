# ninachaubal/mvm-theta3b

## Resumen

`ninachaubal/mvm-theta3b` es el checkpoint unificado `LapeFlowTransformer` del proyecto Model Vending Machine (`mvm`), un generador de pesos neuronales condicionado a prompts y especificaciones que no requiere datos de entrenamiento (régimen `K=0`). Lo desarrolla el usuario `ninachaubal` y se apoya en dos modelos base: `weightspacelabs/theta-3B` como modelo fundacional de espacio de pesos y `google/embeddinggemma-2` como codificador de especificaciones de contexto largo (hasta 8.192 tokens en una pasada nativa).

El modelo no es un LLM conversacional al uso: es un hipernetwork que, dada una línea de prompt o un documento Markdown de hasta 8.192 tokens, sintetiza checkpoints estándar de Hugging Face `transformers` o adaptadores `peft` listos para cargar sin instalar `mvm`. Puede generar modelos causales de clase 1B (Llama-3.2-1B, Gemma-3-1B, Qwen3-0.6B, OLMo-2-1B), clasificadores ViT-Base, ModernBERT-Base y Whisper-Small, topologías morfadas en profundidad y anchura, y adaptadores LoRA universales sobre cualquier `AutoModelForCausalLM`.

Su relevancia radica en plantear una alternativa a los pipelines clásicos de ajuste fino: en lugar de entrenar con datos, decodifica pesos sintéticos mediante rectified flow sobre la variedad tangente de Theta-3B, con tiempos de decodificación latente de unos 30 segundos y 2-3 minutos con destilación `spec_closed`. El repositorio ocupa 2,2 GB y se publica bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `LapeFlowTransformer` (hipernetwork con rectified flow / flow matching sobre espacio de pesos de Theta-3B) |
| Parámetros totales | No disponible (el checkpoint es un generador de pesos; los modelos sintetizados van de 25,7M a 2,19B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens para la especificación de entrada (vía `google/embeddinggemma-2`); los modelos sintetizados soportan 100K-262K de vocabulario BPE y ModernBERT-Base 8.192 de contexto |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`model-vending-machine`); los modelos sintetizados se exportan en safetensors estándar de `transformers` / `peft` |

## Arquitectura y entrenamiento

`mvm-theta3b` (versión `v0.6.0`, con releases históricas `@v0.3`, `@v0.4` y `@v0.5`) implementa un `LapeFlowTransformer` que actúa como hipernetwork generativo en el espacio de pesos de `weightspacelabs/theta-3B`. La condición de entrada procede de `google/embeddinggemma-2`, que procesa especificaciones de hasta 8.192 tokens en una única pasada nativa. La generación de pesos emplea rectified flow / flow matching sobre variedades tangentes RMS-normalizadas de Theta-3B, con un mecanismo de destilación `spec_closed` en régimen `K=0` (sin datos de entrenamiento supervisados).

El sistema incorpora varias innovaciones técnicas: `SlidingBlockFlowNet` para deslizar bloques repetidores a través de profundidades arbitrarias (`--layers`), morfado bidireccional de topología mediante reemplazo CKA tipo Network of Theseus para escalar anchura oculta (`1.24B → 1.85B`, `1.48B → 2.19B`) o comprimir a variantes compactas (`0.30×`, 25,7M), y un `AutoLoRA` universal que descubre proyecciones lineales en cualquier `AutoModelForCausalLM` de Hugging Face y destila adaptadores PEFT de rango `r` con equilibrado de gauge exacto $(cB, cA, \alpha/c^2)$ sobre la variedad de pesos de Theta-3B (escala 0,030). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de modelos causales de clase 1B (`AutoModelForCausalLM`): Llama-3.2-1B (1,24B, 16 capas, vocab 128K), Gemma-3-1B (1,00B, 26 capas, vocab 262K), Qwen3-0.6B (0,60B, 28 capas, vocab 152K) y OLMo-2-1B (1,48B, 16 capas, vocab 100K), con tokenizadores BPE oficiales.
- Síntesis de clasificadores de visión, texto y audio: ViT-Base 224×224 (85,8M), ModernBERT-Base de 8.192 de contexto (149,6M) y Whisper-Small 16 kHz (88,4M), con listas de clases arbitrarias (`--labels`).
- Generación de código y JSON de herramientas en los modelos sintetizados (NLL de código Python entre 1,17 y 1,63; NLL de JSON-tool entre 2,98 y 3,91 según familia).
- Morfado continuo de profundidad y anchura (`--layers`, `--params`, `--hidden-size`) con preservación isométrica ($P^\top P = I$, CKA ≥ 0,999, acuerdo top-1 del 95,8%-100,0% en paso 0).
- Adaptadores LoRA universales (`--lora --base-model <repo>`) destilados desde prompt o especificación de 8K sobre cualquier `AutoModelForCausalLM`.
- Salida en formato estándar `transformers` / `peft` con `trust_remote_code=False`, cargable sin la librería `mvm`.
- Capacidades multilingües y de tool calling: no disponibles de forma explícita en la información proporcionada (se menciona JSON-tool NLL como métrica de evaluación).

## Casos de uso

- Generación de asistentes especializados sin datos: a partir de un `spec.md` de hasta 8.192 tokens se sintetiza un Llama-3.2-1B o Gemma-3-1B con comportamiento orientado (edición técnica, lógica deductiva) en 30 segundos a 2-3 minutos, útil cuando no hay corpus de ajuste fino disponible.
- Clasificadores de visión a medida: con `--arch vit --labels "airplane,ship,truck"` se obtiene un ViT-Base de 85,8M entrenado implícitamente para clases arbitrarias, adecuado para prototipado rápido de tareas de clasificación de imágenes aéreas o marítimas.
- Clasificación de texto de contexto largo: ModernBERT-Base de 8.192 tokens sintetizado permite tareas de clasificación documental extensa (informes, contratos) sin ajuste fino supervisado.
- Transcripción y clasificación de audio: Whisper-Small de 88,4M generado permite pipelines de clasificación sobre audio a 16 kHz para etiquetado de segmentos.
- Adaptadores LoRA sobre modelos existentes: `mvm --lora --base-model unsloth/Llama-3.2-1B-Instruct --lora-rank 4 --prompt-file spec.md` produce un adaptador PEFT aplicable a un modelo ya desplegado, evitando reentrenar con datos.
- Compresión y expansión de topologías: el morfado `--hidden-size` permite derivar variantes compactas (25,7M, factor 0,30×) para entornos con restricciones de memoria o expandir modelos 1B a 1,85B-2,19B manteniendo alineación CKA ≥ 0,999.
- Investigación en espacio de pesos: el checkpoint sirve como banco de pruebas para estudiar rectified flow, hipernetworks y Network of Theseus en modelos de lenguaje pequeños.

## Benchmarks y rendimiento

Evaluación zero-shot retenida ($K=0$) reportada en la model card:

| Familia / Modo | Cargador | Parámetros | Rendimiento zero-shot ($K=0$) | $R^2$ de variedad |
|---|---|---:|---|---:|
| Llama-3.2-1B (16L, vocab 128K) | `AutoModelForCausalLM` | 1,24B | 1,32 NLL código Python / 3,38 NLL JSON-tool; JSON de herramientas fluido; separación L2 = 1,93 entre especificaciones de 8K | 0,953 |
| Gemma-3-1B (26L, vocab 262K) | `AutoModelForCausalLM` | 1,00B | 1,63 NLL código Python / 3,91 NLL JSON-tool; reescrituras editoriales de una frase | 0,930 |
| Qwen3-0.6B (28L, vocab 152K) | `AutoModelForCausalLM` | 0,60B | 1,17 NLL código Python / 2,98 NLL JSON-tool; planificación algorítmica paso a paso | 0,972 |
| OLMo-2-1B (16L, vocab 100K) | `AutoModelForCausalLM` | 1,48B | 1,38 NLL código Python / 3,31 NLL prosa científica; respuestas de diseño experimental numeradas | 0,942 |
| Topologías deslizadas y morfadas | `AutoModel*` (`--layers`, `--hidden-size`) | 25,7M – 2,19B | Llama 1,48B deslizado a 20L con 4,05 NLL ciencia en 0 pasos; up-cycling isométrico Theseus con 95,8%-100,0% de acuerdo top-1 en paso 0 y CKA ≥ 0,999; ViT morfado 0,30× (25,7M) con CKA de stem 0,728 → 0,788 y KL de salida 0,0194 → 0 (valor final truncado en la información disponible) | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del generador: no disponible de forma explícita; el repositorio pesa 2,2 GB, por lo que la inferencia del hipernetwork requiere al menos ~4-6 GB en precisión reducida (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no disponibles en la información proporcionada; el README indica instalar PyTorch ≥ 2.2 para CUDA, ROCm o CPU.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con ≥8 GB para el generador, aunque no está confirmado en la documentación.
- Opciones de despliegue: los modelos sintetizados se cargan con `transformers` (`AutoModelForCausalLM`, `AutoModelFor*Classification`) y `peft` con `trust_remote_code=False`; el generador se ejecuta vía CLI `mvm` (repositorio `github.com/ninachaubal/mvm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~30 segundos de decodificación latente por modelo sintetizado; ~2-3 minutos con destilación `spec_closed` en régimen `K=0`. No se reporta throughput de inferencia de los modelos generados.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (hipernetworks generadores de pesos condicionados a especificaciones). Como referencia de las familias sintetizadas, se comparan a continuación los propios modelos generados:

| Modelo sintetizado | Parámetros | Capas | Vocabulario | NLL código Python | NLL JSON-tool | $R^2$ de variedad |
|---|---:|---:|---:|---:|---:|---:|
| Llama-3.2-1B | 1,24B | 16 | 128K | 1,32 | 3,38 | 0,953 |
| Gemma-3-1B | 1,00B | 26 | 262K | 1,63 | 3,91 | 0,930 |
| Qwen3-0.6B | 0,60B | 28 | 152K | 1,17 | 2,98 | 0,972 |
| OLMo-2-1B | 1,48B | 16 | 100K | 1,38 | 3,31 | 0,942 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser pesos sintéticos sin datos de entrenamiento supervisados, los sesgos heredados de Theta-3B y embeddinggemma-2 no están caracterizados.
- Riesgo de alucinación: los modelos sintetizados en régimen `K=0` no han sido ajustados con RLHF ni DPO según la información disponible, por lo que cabe esperar alucinaciones en tareas abiertas; las métricas reportadas son NLL, no tasas de acierto.
- Limitaciones de contexto e idioma: la especificación de entrada está limitada a 8.192 tokens; los idiomas soportados no están documentados.
- Restricciones de licencia: MIT para el checkpoint `mvm-theta3b`, pero los modelos base (`weightspacelabs/theta-3B`, `google/embeddinggemma-2`) y los modelos sintetizados (Llama, Gemma, Qwen, OLMo) tienen sus propias licencias que deben verificarse antes de uso comercial.
- Caveats para producción: el proyecto está en versión `v0.6.0` con 77 descargas y 0 likes; la evaluación se limita a métricas NLL y de variedad, sin benchmarks estándar publicados; el valor final de KL de salida del ViT morfado aparece truncado en la model card; la librería `model-vending-machine` es específica del proyecto y no estándar en el ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b
- Repositorio de código y CLI: https://github.com/ninachaubal/mvm
- Recetas: https://github.com/ninachaubal/mvm/blob/main/RECIPES.md
- Changelog: https://github.com/ninachaubal/mvm/blob/main/CHANGELOG.md
- Modelo base de espacio de pesos: https://huggingface.co/weightspacelabs/theta-3B
- Codificador de especificaciones: https://huggingface.co/google/embeddinggemma-2
