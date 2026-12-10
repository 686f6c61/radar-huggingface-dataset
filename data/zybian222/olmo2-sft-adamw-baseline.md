# zybian222/olmo2-sft-adamw-baseline

## Resumen

`zybian222/olmo2-sft-adamw-baseline` es un conjunto de checkpoints de ajuste fino (SFT) sobre los modelos OLMo controlados de 20M y 60M de parámetros publicados por Watts et al. en el artículo "Sharpness-Aware Pretraining Mitigates Catastrophic Forgetting" (arXiv 2605.02105). El autor, `zybian222`, reproduce de forma independiente el proceso de ajuste fino supervisado sobre cinco datasets distintos (gsm8k, stackmathqa, tulu3, musicpile_sft y starcoder) y publica tanto los pesos finales como el historial completo de búsqueda de hiperparámetros.

El objetivo no es ofrecer un modelo listo para producción, sino proporcionar líneas base reproducibles para estudiar cómo afecta el ajuste fino a checkpoints preentrenados con AdamW y con recetas de sharpness-aware minimization. Se trata de modelos extremadamente pequeños (20M y 60M de parámetros) pensados para investigación en dinámica de entrenamiento, no para tareas generativas reales.

La relevancia actual reside en que permite a investigadores reproducir y comparar recetas de SFT sobre arquitecturas OLMo originales con un coste computacional mínimo, y en que documenta exhaustivamente la selección de hiperparámetros mediante descenso por coordenadas al estilo de Wen et al. (arXiv 2509.02046).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm (OLMo original) |
| Parametros totales | 20M y 60M (dos variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch state dict (`model.pt`) + `config.yaml` en formato OLMo |

## Arquitectura y entrenamiento

Los checkpoints base son los OLMo de 20M y 60M de parámetros preentrenados con AdamW y receta coseno por WattsIshaan (`WattsIshaan/OLMo-20m-64B-adamw-cosine` y `WattsIshaan/OLMo-60m-192B-adamw-cosine`). La arquitectura es la OLMo original pre-norm, que no es cargable con `transformers`; requiere el código de `allenai/OLMo` en el commit `090253dac6688f2532509daa7aa2eb5fae50e956`.

Cada modelo se ajustó durante una época o como máximo 10M de tokens sobre un único dataset: gsm8k, stackmathqa, tulu3, musicpile_sft o starcoder. Los hiperparámetros de AdamW se ajustaron mediante descenso por coordenadas partiendo de la receta del artículo, explorando learning rate, batch size, warmup fraction, beta1, beta2, eps, max_grad_norm y min_lr_ratio. El tokenizador empleado es `allenai_dolma2`. Los autores advierten que son reproducciones independientes y que el formato y los splits de datos no coinciden exactamente con los del artículo original.

## Capacidades

- Generación de texto autoregresiva básica, condicionada por el dataset de ajuste.
- Razonamiento aritmético elemental (variante ajustada en gsm8k).
- Resolución de problemas matemáticos (variante ajustada en stackmathqa).
- Seguimiento de instrucciones y conversación (variante ajustada en tulu3).
- Generación de código (variante ajustada en starcoder).
- Modelado de secuencias musicales simbólicas (variante ajustada en musicpile_sft).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso complejo.
- Capacidades multilingües: no documentadas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de SFT: sirve como línea base para comparar recetas de ajuste fino sobre OLMo con AdamW frente a otras variantes, gracias a que se publican todos los trials de la búsqueda de hiperparámetros.
- Estudio de dinámica de entrenamiento: los checkpoints de 20M y 60M permiten entrenar y evaluar decenas de configuraciones en una sola GPU consumer, midiendo pérdida de validación con 5 semillas.
- Investigación sobre olvido catastrófico: al partir de checkpoints preentrenados con sharpness-aware minimization, se puede medir cómo el SFT afecta a la retención de capacidades previas.
- Docencia y formación: modelos lo bastante pequeños para ejecutarse en CPU y explicar paso a paso el pipeline de tokenización, ajuste y evaluación.
- Validación de pipelines de datos: las variantes sobre tulu3 y starcoder permiten probar formateadores de instrucciones y de código a pequeña escala antes de escalar a modelos grandes.
- Experimentos de tokenización: al usar el tokenizador dolma2 de forma consistente, se pueden comparar efectos de tokenización entre datasets sin confusión por cambios de vocabulario.

## Benchmarks y rendimiento

Los únicos datos publicados son pérdidas de validación sobre un conjunto de test retenido, media ± desviación estándar sobre 5 semillas de orden de datos. No se reportan métricas de tareas (MMLU, HumanEval, GSM8K accuracy, etc.).

| Modelo | Dataset | Receta del paper | Ajustado |
|---|---|---|---|
| 20m | gsm8k | 2.0350 ± 0.0009 | 1.7488 ± 0.0014 |
| 20m | stackmathqa | 1.7219 ± 0.0019 | 1.6560 ± 0.0012 |
| 20m | tulu3 | 2.5999 ± 0.0020 | 2.5467 ± 0.0016 |
| 20m | musicpile_sft | 2.0661 ± 0.0016 | 2.0008 ± 0.0032 |
| 20m | starcoder | 2.9123 ± 0.0038 | 2.7754 ± 0.0040 |
| 60m | gsm8k | 1.7983 ± 0.0007 | 1.5536 ± 0.0005 |
| 60m | stackmathqa | 1.5973 ± 0.0009 | 1.5558 ± 0.0009 |
| 60m | tulu3 | 2.2723 ± 0.0010 | 2.2426 ± 0.0011 |
| 60m | musicpile_sft | 1.8422 ± 0.0034 | 1.7933 ± 0.0024 |
| 60m | starcoder | 2.5982 ± 0.0038 | 2.5016 ± 0.0043 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el modelo de 60M en fp32 (unos 240 MB de pesos) y para el de 20M (unos 80 MB); el repositorio completo ocupa 3,9 GB por incluir todos los datasets y variantes.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI porque los pesos están en formato OLMo `.pt` y la arquitectura no está integrada en `transformers`. Requiere cargar el modelo con el código de `allenai/OLMo` en el commit indicado.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la inferencia es prácticamente instantánea en cualquier hardware moderno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Carga con transformers |
|---|---|---|---|---|---|
| zybian222/olmo2-sft-adamw-baseline (60m) | 60M | no disponible | PyTorch `.pt` (OLMo) | CC-BY-4.0 | No |
| WattsIshaan/OLMo-60m-192B-adamw-cosine | 60M | no disponible | OLMo | no disponible | No |
| allenai/OLMo-1B | 1B | 2048 | OLMo / safetensors | Apache 2.0 | Sí (vía `allenai/OLMo`) |
| TinyLlama-1.1B | 1,1B | 2048 | safetensors / GGUF | Apache 2.0 | Sí |

La comparación directa con modelos de tamaño similar es limitada porque los OLMo de 20M y 60M son checkpoints de investigación sin evaluación estándar publicada. Frente a TinyLlama o OLMo-1B, este modelo es dos órdenes de magnitud menor y no está pensado para tareas generativas reales.

## Limitaciones y advertencias

- Modelos de 20M y 60M de parámetros: la calidad generativa es muy baja y no son aptos para uso en producción.
- No cargables con `transformers`; requieren el código de `allenai/OLMo` en un commit concreto, lo que complica su integración.
- Solo se publican pérdidas de validación; no hay métricas de tareas ni evaluaciones de sesgo o alucinación.
- Los propios autores advierten que son reproducciones independientes y que el formato y los splits de datos no coinciden con el artículo original, por lo que los resultados no son directamente comparables con los del paper.
- Idiomas soportados no documentados; el tokenizador dolma2 está orientado principalmente a inglés.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo base y el código de OLMo pueden tener condiciones adicionales que conviene revisar.
- El repositorio incluye pesos de múltiples variantes y datasets, lo que puede confundir al seleccionar el checkpoint adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/zybian222/olmo2-sft-adamw-baseline
- Modelo base 20M: https://huggingface.co/WattsIshaan/OLMo-20m-64B-adamw-cosine
- Modelo base 60M: https://huggingface.co/WattsIshaan/OLMo-60m-192B-adamw-cosine
- Paper de referencia (Watts et al.): arXiv 2605.02105
- Paper de referencia (Wen et al.): arXiv 2509.02046
- Código OLMo: https://github.com/allenai/OLMo (commit `090253dac6688f2532509daa7aa2eb5fae50e956`)
