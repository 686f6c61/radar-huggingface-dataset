# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino (SFT con LoRA) sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "preference tuning nativo" orientado a lenguas con pocos recursos. El modelo se entrena específicamente sobre `sanggusti/gsm8k-su-rft`, un conjunto de 390 filas derivado de GSM8K en la lengua `su` (código ISO 639-1 del sundanés), con el objetivo de mejorar el razonamiento aritmético en esa lengua.

Arquitectura y tamaño heredados del modelo base: transformer decoder-only de 3B parámetros de Meta, con ventana de contexto de 128K tokens en la familia Llama 3.2. El checkpoint se distribuye en formato `safetensors` con un tamaño de repositorio de 6,5 GB (pesos en precisión de entrenamiento, no cuantizados). La relevancia es metodológica: sirve como artefacto de investigación reproducible (semilla 33, configuración `s01c_language_medium`) para evaluar si el ajuste fino con LoRA sobre datos nativos en sundanés mejora el razonamiento matemático frente al modelo base.

El autor lo etiqueta explícitamente como "research artifact" y no publica resultados de comparación frente al base (los campos `Base` y `Delta` aparecen como `?` en la tabla de evaluación de la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con LoRA en todas las capas lineales |
| Parametros totales | 3B (heredados del base `meta-llama/Llama-3.2-3B-Instruct`); el recuento del repo no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (contexto nativo de Llama 3.2 3B; no se indica modificación en el ajuste) |
| Tipos de cuantizacion | No disponible en la ficha; al ser safetensors de Llama 3.2 3B es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | `su` (sundanés) como lengua de entrenamiento; el base soporta multilingüe (8 idiomas oficiales de Llama 3.2) |
| Licencia | MIT (según frontmatter de la model card); el modelo base Llama 3.2 tiene licencia propia de Meta |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención agrupada (GQA), RoPE y ventana de contexto de 128K tokens. Sobre él se aplica un ajuste fino supervisado (SFT) con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) en todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa `train_on_inputs=True`, lo que implica que la pérdida se calcula también sobre los tokens de entrada.

Hiperparámetros del ajuste: 3 épocas, `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03` y `scheduler_num_cycles=0.5`, `weight_decay=0.0`, `max_grad_norm=1.0`, semilla 33. Los datos son `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0,390. El método se describe como "RFT-SFT (LoRA)" dentro de un estudio de preference tuning nativo; no se detalla si hubo etapas previas de rechazo o filtrado de muestras.

## Capacidades

- Generación de texto y razonamiento en sundanés (`su`) y, por herencia del base, en los idiomas oficiales de Llama 3.2 (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés).
- Razonamiento aritmético y resolución de problemas de matemáticas de primaria (GSM8K) en sundanés, objeto del ajuste.
- Generación de código y matemáticas generales (capacidades heredadas del base Llama 3.2 3B Instruct).
- Soporte de tool calling / function calling y modo instruct (heredado del base, no verificado tras el ajuste).
- Capacidades de agente y razonamiento multi-paso limitadas por el tamaño de 3B.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Evaluación de métodos de ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, configuración `s01c_language_medium`) frente al base y a otras variantes del estudio para medir el efecto del SFT con LoRA sobre GSM8K en sundanés.
- Investigación en preference tuning nativo: permite reproducir el pipeline RFT-SFT descrito en la model card y contrastar resultados con la métrica `numeric_match_locale`.
- Tutoría matemática en sundanés: el modelo puede resolver problemas de aritmética elemental y explicar el paso a paso en `su`, útil para prototipos educativos en comunidades de habla sundanesa.
- Generación de datasets sintéticos en sundanés: puede usarse para producir pares pregunta-respuesta matemáticos que alimenten posteriores ciclos de entrenamiento o evaluación.
- Benchmarking de robustez multilingüe: al ser un ajuste sobre 390 filas en una sola lengua, sirve para estudiar olvido catastrófico y transferencia entre idiomas en modelos pequeños.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B, puede ejecutarse en una GPU consumer (p. ej. RTX 4090) para demos de razonamiento en sundanés, aunque con calidad limitada por el tamaño.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3268 [0,302; 0,353] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %. El autor no publica la precisión del modelo base ni el delta, por lo que no es posible cuantificar la mejora atribuible al ajuste con la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6-7 GB en fp16/bf16 (3B parámetros × 2 bytes + overhead de KV cache); ~2-3 GB en cuantización 4-bit (GGUF Q4_K_M o AWQ/GPTQ).
- GPU recomendadas: A100/H100 para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16; GPUs consumer de 8-12 GB (RTX 3060 12GB, RTX 4070) suficientes en 4-bit.
- Cabe en GPU consumer: sí, en cuantización 4-bit incluso en GPUs de 8 GB; en fp16 requiere ~8 GB o más.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), además de servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Llama 3.2 3B SFT-LoRA, su) | 3B | 128K | MIT (card) / Llama 3.2 (base) | Hugging Face | Ajuste específico en sundanés sobre GSM8K |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128K | Llama 3.2 Community License | Hugging Face | Base sin ajuste; referencia del estudio |
| Qwen2.5-3B-Instruct | 3B | 32K | Apache 2.0 | Hugging Face | Alternativa multilingüe con buen rendimiento en matemáticas |
| Gemma-2-2B-it | 2B | 8K | Gemma Terms of Use | Hugging Face | Alternativa más pequeña, contexto reducido |

No se dispone de comparativas publicadas por el autor frente a estos modelos.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente y remite a los informes del estudio para el alcance.
- No se publican métricas del modelo base ni el delta de mejora, por lo que no es posible verificar el beneficio del ajuste.
- Riesgo de alucinación y errores aritméticos: el modelo base de 3B tiene capacidad limitada de razonamiento; el ajuste con 390 filas no elimina ese riesgo.
- Sesgos: heredados del corpus de Llama 3.2 y del dataset GSM8K traducido a sundanés; no se documenta análisis de sesgos.
- Cobertura lingüística: entrenado solo en `su`; el rendimiento en otros idiomas puede degradarse respecto al base (olvido catastrófico no evaluado).
- Licencia: la model card declara MIT, pero el modelo base Llama 3.2 está sujeto a la Llama 3.2 Community License, que impone restricciones de uso comercial y de atribución; conviene revisar la compatibilidad antes de uso en producción.
- `train_on_inputs=True` puede sesgar el comportamiento hacia copiar la entrada; no se documenta evaluación de instrucciones fuera del dominio matemático.
- No se especifica el tipo de cuantización soportado ni se han publicado mediciones de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
