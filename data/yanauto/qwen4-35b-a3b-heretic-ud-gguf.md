# yanauto/Qwen4-35B-A3B-Heretic-UD-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-UD-GGUF es un espacio de trabajo de investigación abierta publicado por el usuario yanauto en Hugging Face, centrado en la generación de cuantizaciones GGUF de precisión mixta dinámica y en experimentos de compresión de tensores PLE (`per_layer_token_embd`) sobre el modelo base yanauto/Qwen4-35B-A3B-Heretic. No es un modelo entrenado desde cero, sino una derivación cuantizada del checkpoint Heretic, que a su vez parte de la familia Qwen4 en su variante MoE de 35B parámetros totales con 3B activos (designación A3B). El repositorio se declara explícitamente como trabajo en curso ("Active Open Research").

La relevancia actual del repositorio reside en su enfoque sobre la compresión extrema de tensores de embedding por capa: el autor publica donantes PLE cuantizados de forma independiente (`ple_q1_0.gguf` de 2,88 GB y `ple_q2_0.gguf` de 5,76 GB) para ser intercambiados mediante el script `gguf_swap_ple.py`, con el objetivo de reducir el peso de los GGUF completos sin degradar en exceso la perplejidad. Los datos de safetensors indican 20.480.458.752 parámetros reales, lo que difiere de la designación nominal "35B" del nombre del modelo.

La licencia es Apache 2.0 y los idiomas declarados son inglés y chino. El pipeline es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla la arquitectura de visión. El repositorio ocupa 31,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (etiqueta `qwen4_moe`); detalles de capas y atención no disponibles |
| Parámetros totales | 20.480.458.752 (según safetensors); designación nominal 35B-A3B en el nombre |
| Parámetros activos | 3B (según designación A3B del nombre; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: `IQ2_XS` a `Q8_0` (estándar, en el repo base), `UD-IQ2_XXS`, `UD-IQ3_XXS` (mixta dinámica, en curso), PLE donantes `Q1_0`, `Q2_0`, `Q4_0` |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es una variante MoE de la familia Qwen4, con etiquetas que indican `qwen4_moe` y una designación nominal de 35B parámetros totales con 3B activos. El checkpoint Heretic incorpora las etiquetas `uncensored`, `heretic` y `abliterated`, lo que indica que ha sido sometido a un proceso de abliteración (eliminación de direcciones de rechazo en el espacio de activaciones) para reducir las negativas del modelo ante ciertas peticiones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica documentada en este repositorio es el tratamiento de los tensores PLE (`per_layer_token_embd`) como artefactos independientes y cuantizables por separado. El autor publica donantes PLE en `Q1_0`, `Q2_0` y `Q4_0` que pueden intercambiarse en los GGUF completos mediante `gguf_swap_ple.py`, con el objetivo de reducir el tamaño total del archivo. Los benchmarks de control con `llama.cpp b13002` e `IQ4_XS` muestran que el donante `Q1_0` (2,88 GB) obtiene `WT2 PPL 8.2239`, frente a `8.2920` de `Q2_0` (5,76 GB) y `8.0087` de `Q4_0` (11,52 GB). Es decir, el PLE de menor tamaño no solo no degrada la perplejidad frente al de mayor tamaño, sino que la mejora ligeramente en esta medición concreta, lo que constituye el hallazgo central del experimento.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, heredados del modelo base Qwen4.
- Procesamiento image-text-to-text (pipeline declarado), aunque la arquitectura de visión no se detalla en la model card.
- Modo "uncensored" / abliterated: el modelo ha sido modificado para reducir rechazos ante peticiones que el modelo original declinaría.
- Soporte de cuantización GGUF para ejecución en llama.cpp, con variantes de precisión mixta dinámica (`UD-*`) y estándar (`IQ2_XS`–`Q8_0`).
- Intercambio de tensores PLE mediante script para ajustar el equilibrio tamaño/perplejidad.
- Capacidades de tool calling, agentes o modos de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización extrema: el repositorio sirve como banco de pruebas para medir el impacto de cuantizar tensores PLE por separado en modelos MoE, comparando perplejidad `WT2` entre donantes `Q1_0`, `Q2_0` y `Q4_0`.
- Despliegue en hardware con VRAM limitada: los GGUF de precisión mixta dinámica permiten ejecutar un MoE de ~20,5B parámetros reales en configuraciones donde un `Q8_0` no cabría, a costa de una degradación controlada y medida.
- Experimentación con modelos abliterated: útil para investigadores que estudian el efecto de la abliteración en la calidad del modelo y en la tasa de rechazos, comparando el checkpoint Heretic con el Qwen4 original.
- Procesamiento multimodal en local: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripción de imágenes o extracción de información visual en entornos sin conexión, siempre que se valide la calidad del componente de visión tras la cuantización.
- Aplicaciones bilingües inglés-chino: traducción, resumen o generación de contenido en ambos idiomas, aprovechando el soporte declarado.
- Reproducción de benchmarks de llama.cpp: el repositorio publica JSONs crudos y scripts en GitHub, lo que permite replicar las mediciones de perplejidad y verificar los resultados del autor.
- Base para futuras cuantizaciones: el script `gguf_swap_ple.py` y los donantes PLE pueden reutilizarse para experimentar con otras combinaciones de precisión en modelos MoE similares.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las mediciones de perplejidad `WT2` con `llama.cpp b13002` sobre cuantización `IQ4_XS`, comparando donantes PLE:

| Donante PLE | Tamaño | WT2 PPL |
|---|---|---|
| `Q1_0` | 2,88 GB | 8,2239 |
| `Q2_0` | 5,76 GB | 8,2920 |
| `Q4_0` | 11,52 GB | 8,0087 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 31,0 GB en total, pero los GGUF individuales variarán según la cuantización. Como referencia, un `Q4_0` de PLE ocupa 11,52 GB solo en esos tensores.
- GPU recomendadas: no disponibles en la información proporcionada. Para un MoE de ~20,5B parámetros reales, se requerirían GPUs de gama alta (A100, H100) o configuraciones multi-GPU para cuantizaciones altas; las cuantizaciones `Q1_0`/`IQ2` podrían caber en GPUs de consumo con suficiente VRAM, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño final del GGUF y del offloading a CPU/RAM.
- Opciones de despliegue: llama.cpp (versión b13002 documentada), con soporte para GGUF. vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-UD-GGUF (este) | ~20,5B reales (nominal 35B-A3B) | no disponible | Apache 2.0 | GGUF | Abliterated, PLE comprimido, en curso |
| Qwen4-35B-A3B-Heretic (base) | ~20,5B reales | no disponible | Apache 2.0 | safetensors / GGUF estándar | Sin compresión PLE experimental |
| Qwen4-35B-A3B (original) | 35B-A3B nominal | no disponible | no disponible | no disponible | Sin abliteración |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado "Active Open Research (In Progress)": los GGUF de precisión mixta dinámica (`UD-IQ2_XXS`, `UD-IQ3_XXS`, etc.) aún se están evaluando y subiendo; no deben considerarse estables para producción.
- La designación "35B-A3B" del nombre no coincide con los 20.480.458.752 parámetros reales de safetensors; conviene verificar el conteo real antes de planificar el despliegue.
- Modelo abliterated: la eliminación de direcciones de rechazo puede aumentar la probabilidad de generar contenido dañino, sesgado o inexacto; requiere filtros y moderación externos en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad en la información disponible.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- La cuantización extrema (`Q1_0`, `IQ2`) degrada la calidad de forma no lineal; los datos de perplejidad publicados solo cubren una configuración concreta (`IQ4_XS`) y no deben extrapolarse sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterated del modelo puede implicar riesgos legales o reputacionales según el contexto de uso.
- El repositorio no registra descargas ni validación comunitaria en el momento de la consulta; la fiabilidad de los artefactos no está contrastada por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-UD-GGUF
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio GitHub con scripts y benchmarks: https://github.com/yanauto/qwen4-heretic
