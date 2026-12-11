# zybian222/olmo2-sft-adamw-answer-bs64

## Resumen

`zybian222/olmo2-sft-adamw-answer-bs64` es una colección de checkpoints de ajuste fino (supervised fine-tuning, SFT) sobre los modelos OLMo controlados de 20M y 60M parámetros publicados con el trabajo "Sharpness-Aware Pretraining Mitigates Catastrophic Forgetting" (Watts et al.). El autor del repositorio, zybian222, reproduce de forma independiente el protocolo de ajuste fino con AdamW sobre cuatro datasets distintos (GSM8K, StackMathQA, MusicPile-sft y StarCoder), explorando hiperparámetros mediante descenso por coordenadas.

El objetivo no es ofrecer un modelo de propósito general, sino proporcionar líneas base reproducibles de SFT sobre modelos OLMo de escala muy reducida (20M y 60M), con la particularidad de que la función de pérdida cuenta solo los tokens de respuesta, dejando pregunta e instrucción como contexto. Esto lo convierte en material de investigación para estudiar dinámicas de ajuste fino, búsqueda de hiperparámetros y olvido catastrófico en modelos pequeños.

Los pesos se distribuyen en formato original de OLMo (`.pt`, state dict), no en safetensors ni GGUF, y no son cargables con `transformers`; requieren el código de `allenai/OLMo` en un commit concreto. La licencia es CC-BY-4.0 y no se declaran idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm estilo OLMo (original, no Hugging Face) |
| Parámetros totales | 20M y 60M (dos variantes) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en formato original OLMo) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | state dict `.pt` (formato original OLMo) + `config.yaml` |

## Arquitectura y entrenamiento

La arquitectura es la OLMo pre-norm original, la misma de los checkpoints base `WattsIshaan/OLMo-20m-64B-adamw-cosine` y `WattsIshaan/OLMo-60m-192B-adamw-cosine`, preentrenados con AdamW y schedule coseno según el trabajo de Watts et al. El ajuste fino se realiza durante una época o como máximo 10M tokens por dataset, con batch size fijo de 64 y búsqueda de hiperparámetros de AdamW por descenso por coordenadas (estilo Wen et al., arXiv 2509.02046), partiendo de la receta del paper original.

La innovación metodológica destacable es el enmascaramiento de la pérdida: solo cuentan los tokens de respuesta (respuesta de GSM8K, respuesta de StackMathQA, salida de MusicPile-sft y token de fin de documento), mientras que pregunta e instrucción son solo contexto. En StarCoder, al ser código fuente plano, cuentan todos los tokens. Se reportan resultados sobre 5 semillas de orden de datos con media y desviación estándar, y se documenta todo el barrido de learning rate, estimación de ruido e historial de descenso por coordenadas en `selection.json`, `trials.jsonl` y `completed.json`.

## Capacidades

- Generación de texto autoregresiva a escala muy reducida (20M y 60M parámetros).
- Razonamiento aritmético básico en el dominio de GSM8K (ajuste específico sobre ese dataset).
- Razonamiento matemático en el dominio de StackMathQA.
- Generación de código fuente en el dominio de StarCoder.
- Generación en el dominio musical de MusicPile-sft.
- No se declara soporte de tool calling, function calling, agentes ni multi-step reasoning.
- No se declara capacidad multilingüe; los idiomas no están especificados.
- No se declara modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre olvido catastrófico: los checkpoints permiten reproducir y comparar curvas de pérdida antes y después del SFT sobre los mismos modelos base controlados, aislando el efecto del preentrenamiento con sharpness-aware.
- Estudio de búsqueda de hiperparámetros de AdamW: el repositorio incluye `selection.json` y `trials.jsonl` con todo el barrido, útil para analizar sensibilidad a `warmup_fraction`, `beta1`, `beta2`, `eps` y `min_lr_ratio` en modelos pequeños.
- Reproducibilidad de líneas base de SFT: sirve como referencia numérica (media ± desviación sobre 5 semillas) para comparar nuevas recetas de ajuste fino en GSM8K, StackMathQA, MusicPile-sft y StarCoder.
- Experimentos de enmascaramiento de pérdida: al contar solo tokens de respuesta, es un caso de estudio para evaluar el impacto del enmascaramiento en tareas de instrucción frente a pérdida sobre todos los tokens.
- Docencia y prototipado rápido: al ser modelos de 20M/60M, caben en cualquier GPU consumer e incluso en CPU para pruebas de pipeline de entrenamiento e inferencia con el código de OLMo.
- Validación de infraestructura de entrenamiento: útil para probar pipelines de SFT, logging y evaluación con un coste computacional mínimo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados son pérdidas de validación (loss) sobre un conjunto de test reservado, media ± desviación estándar sobre 5 semillas de orden de datos. No se reportan MMLU, HumanEval, GSM8K accuracy ni otras métricas de benchmark estándar.

| Modelo | Dataset | Receta del paper | Ajustado | Hiperparámetros cambiados |
|---|---|---|---|---|
| 20m | gsm8k | 1.6049 ± 0.0051 | 1.4686 ± 0.0038 | warmup_fraction=0.3, beta1=0.8, min_lr_ratio=0.3 |
| 20m | stackmathqa | 1.6524 ± 0.0011 | 1.6319 ± 0.0021 | warmup_fraction=0.2, beta2=0.999, eps=1e-06, min_lr_ratio=0.1 |
| 20m | musicpile_sft | 1.8734 ± 0.0013 | 1.8325 ± 0.0011 | warmup_fraction=0.2, beta2=0.9999, eps=1e-06, min_lr_ratio=0.1 |
| 20m | starcoder | 2.9147 ± 0.0048 | 2.8348 ± 0.0029 | warmup_fraction=0.3, beta2=0.9999, min_lr_ratio=0.1 |
| 60m | gsm8k | 1.3721 ± 0.0049 | 1.2637 ± 0.0022 | warmup_fraction=0.3, beta1=0.8, min_lr_ratio=0.3 |
| 60m | stackmathqa | 1.5314 ± 0.0024 | 1.5205 ± 0.0012 | min_lr_ratio=0.1 |
| 60m | musicpile_sft | 1.6610 ± 0.0018 | 1.6336 ± 0.0025 | warmup_fraction=0.2, beta2=0.999, eps=1e-06, min_lr_ratio=0.1 |
| 60m | starcoder | 2.5988 ± 0.0025 | 2.5349 ± 0.0036 | beta2=0.9999, min_lr_ratio=0.3 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 20M y 60M parámetros en fp32 el peso ocupa aproximadamente 80 MB y 240 MB respectivamente, más overhead de activaciones y del runtime de OLMo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU para inferencia de prueba.
- Opciones de despliegue: no hay soporte en vLLM, llama.cpp, Ollama ni TGI por el formato de pesos; requiere el código de `allenai/OLMo` en el commit `090253dac6688f2532509daa7aa2eb5fae50e956` y cargar el state dict con `torch.load`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmo2-sft-adamw-answer-bs64 (20m/60m) | 20M / 60M | no disponible | Pérdidas de validación por dataset (ver tabla) | cc-by-4.0 | Pesos en HF, formato OLMo |
| WattsIshaan/OLMo-20m-64B-adamw-cosine (base) | 20M | no disponible | Pérdida base de referencia | no disponible | Pesos en HF |
| WattsIshaan/OLMo-60m-192B-adamw-cosine (base) | 60M | no disponible | Pérdida base de referencia | no disponible | Pesos en HF |
| zybian222/olmo2-sft-adamw-baseline (variante) | 20M / 60M | no disponible | Pérdida sobre todos los tokens, batch search | cc-by-4.0 | Pesos en HF |

No se dispone de comparación con modelos de propósito general de tamaño similar (p. ej. Pythia-70M o GPT-2 small) en la información proporcionada.

## Limitaciones y advertencias

- Modelos de 20M y 60M parámetros: capacidad lingüística y de razonamiento muy limitada; no aptos para uso en producción real.
- No cargables con `transformers`; requieren el código de `allenai/OLMo` en un commit específico, lo que complica la integración.
- Pesos en formato `.pt` (state dict) sin versiones GGUF, safetensors ni cuantizadas.
- No se declaran idiomas soportados; el tokenizador es `allenai/dolma2`.
- Riesgo alto de alucinación y de respuestas incoherentes fuera de los dominios de ajuste (GSM8K, StackMathQA, MusicPile-sft, StarCoder).
- Reproducciones independientes, no los modelos ajustados de los autores del paper; el formato de datos y los splits no coinciden exactamente.
- Los resultados son pérdidas de validación, no métricas de exactitud en benchmarks; no deben interpretarse como rendimiento en tareas downstream.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la ausencia de evaluación downstream desaconseja cualquier despliegue productivo.
- No se documentan sesgos conocidos ni evaluación de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zybian222/olmo2-sft-adamw-answer-bs64
- Variante con pérdida sobre todos los tokens: https://huggingface.co/zybian222/olmo2-sft-adamw-baseline
- Modelo base 20M: https://huggingface.co/WattsIshaan/OLMo-20m-64B-adamw-cosine
- Modelo base 60M: https://huggingface.co/WattsIshaan/OLMo-60m-192B-adamw-cosine
- Paper de referencia (Watts et al.): arXiv 2605.02105
- Paper de búsqueda de hiperparámetros (Wen et al.): arXiv 2509.02046
- Código OLMo: https://github.com/allenai/OLMo (commit `090253dac6688f2532509daa7aa2eb5fae50e956`)
