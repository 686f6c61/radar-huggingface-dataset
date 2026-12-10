# RheinIndustries/Qwen4-35B-A3B-AsymDropIn-rsLoRA

## Resumen

Qwen4-35B-A3B-AsymDropIn-rsLoRA es un adaptador LoRA (PEFT) publicado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador en sí es extremadamente compacto: 14,15 millones de parámetros entrenables (27 MB en safetensors), y su propósito es especializar el modelo base en dos tareas concretas: corrección gramatical multilingüe (GEC) y traducción entre lenguas europeas.

La relevancia del artefacto no reside en su tamaño, sino en su enfoque de ingeniería: emplea un esquema de rangos asimétricos (rank pattern con r=8/16/32) con rsLoRA, sin `modules_to_save`, lo que permite cargarlo dinámicamente en vLLM y SGLang mediante `--lora-modules` sin fusionar pesos. Además, el autor incluye conversiones verificadas matemáticamente a GGUF (F16, 31,7 MB) para llama.cpp y a MLX BF16 para Apple Silicon, lo que facilita su despliegue en entornos de producción heterogéneos.

El adaptador cubre 12 idiomas europeos (checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano) y se distribuye bajo licencia Apache 2.0. Su interés práctico es servir como capa de post-procesado lingüístico sobre un modelo base grande, con un coste de almacenamiento y de inferencia marginal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre base Qwen4-35B-A3B (MoE, transformer híbrido con DeltaNet) |
| Parámetros totales | 14.148.096 (adaptador); base: 35B totales |
| Parámetros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Adaptador: safetensors BF16/FP32, GGUF F16, MLX BF16. Base: GGUF (UD-Q4_K_XL y otras), MLX 4/6/8-bit |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp), safetensors MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo base de tipo mixture-of-experts con atención híbrida que combina capas transformer clásicas con capas DeltaNet (atención lineal con estado recurrente) y un módulo `indexer` para selección de claves. El LoRA emplea un patrón de rangos asimétrico ("Asymmetric Peak-Band QSA + Late-Shared + gentle Mid/Late DeltaNet") con `r=8` como rango base y `rank_pattern` que eleva ciertas capas a 16 o 32, junto con `use_rslora=True` (escalado alpha/sqrt(r)). No se usan `modules_to_save`, lo que garantiza compatibilidad pura con `peft >= 0.15.0` y con la carga dinámica de LoRAs en vLLM y SGLang.

El entrenamiento se realizó durante 400 pasos sobre 12.800 filas públicas, con una tasa de aprendizaje de 4e-5, empleando los datasets RheinIndustries/EuroGEC-Real-12L (corrección gramatical real en 12 idiomas) y RheinIndustries/EuroMT-Clean-12L (traducción limpia en 66 pares de idiomas). El autor reporta que este adaptador de 14,15M de parámetros supera a un LoRA uniforme de 50,87M en +0,99 puntos de F0.5, lo que sugiere que la colocación selectiva de rangos en capas concretas (banda QSA, DeltaNet tardío) es más eficiente que aumentar el rango de forma homogénea. El adaptador también es compatible con la actualización MTP (decodificación especulativa) del 7 de diciembre de 2026 del modelo base, sin necesidad de reentrenamiento.

## Capacidades

- Corrección gramatical multilingüe (GEC) en 12 idiomas europeos, con salida en texto plano o en JSON explicado (ediciones justificadas).
- Traducción directa entre 66 pares de idiomas europeos (132 direcciones), incluyendo pares sin inglés como pivote.
- Modo de corrección conservadora: mantiene la tasa de sobreedición baja (8,9%) en textos ya correctos.
- Generación de JSON estructurado con correcciones explicadas (F0.5 de 0,6948 con 94,2% de JSON válido).
- Compatibilidad con tool calling y agentes heredada del modelo base Qwen4-35B-A3B (no específicamente entrenada en este adaptador).
- Capacidades multilingües nativas en los 12 idiomas del adaptador, más las del modelo base.
- Despliegue en vLLM/SGLang con carga dinámica de LoRA, en llama.cpp con GGUF LoRA nativo y en mlx-lm en Apple Silicon.

## Casos de uso

- Post-procesado de traducciones automáticas: aplicar el adaptador sobre un modelo base para refinar la salida de un motor MT y corregir errores gramaticales residuales antes de publicar, aprovechando el chrF++ de 61,79 en el benchmark de 66 pares.
- Corrección de textos de usuarios en plataformas multilingües: integrar en un pipeline de moderación o de edición colaborativa para sugerir correcciones en checo, polaco, griego o ucraniano, idiomas con menos cobertura en herramientas comerciales.
- Generación de contenido editorial en lenguas europeas: usar el modo JSON explicado para producir sugerencias de corrección auditables (cada edición con justificación), útil en flujos de revisión humana.
- Atención al cliente en 12 idiomas: desplegar el adaptador sobre el modelo base en vLLM con `--lora-modules` para servir respuestas pulidas gramaticalmente en el idioma del cliente, sin multiplicar el coste de almacenamiento (27 MB por adaptador).
- Localización de software y documentación: traducir cadenas y revisar gramática en lotes, con la ventaja de que el adaptador es compatible con cuantizaciones GGUF Q4_K_XL y MLX 4-bit, lo que permite ejecutarlo en estaciones de trabajo con GPU de consumo.
- Enseñanza de idiomas y asistentes de escritura: ofrecer correcciones explicadas (JSON con justificación) en aplicaciones educativas para aprendices de lenguas eslavas, germánicas y románicas.
- Investigación en eficiencia de LoRA: servir como referencia reproducible para estudiar la colocación asimétrica de rangos en arquitecturas MoE híbridas, dado que el autor publica código, logs y espacio interactivo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| EuroGEC-Real-12L (test) | Edit F0.5 | 0,7120 |
| EuroGEC-Real-12L (test) | Precisión / Recall | 74,7% / 60,1% |
| EuroGEC-Real-12L (test) | Clean Over-Edit Rate | 8,89% |
| EuroGEC-Real-12L (test) | Explained JSON Corrected F0.5 | 0,6948 |
| EuroGEC-Real-12L (test) | JSON válido | 94,2% |
| EuroMT-Clean-12L (test) | 66-Pair chrF++ | 61,79 |
| EuroMT-Clean-12L (test) | Direct Non-English X↔Y chrF++ | 60,53 |
| Retención general (40-Q) | Precisión | 97,5% |

Comparación interna reportada por el autor: el adaptador (14,15M parámetros, 400 pasos) alcanza F0.5 de 0,7120 frente a 0,7021 de un LoRA uniforme de 50,87M parámetros, es decir, +0,99 puntos con 3,6 veces menos parámetros entrenables.

## Requisitos de hardware

- VRAM para el adaptador: insignificante (27 MB en safetensors, 31,7 MB en GGUF F16, 62,2 MB en MLX BF16).
- VRAM para el modelo base: depende de la cuantización. En GGUF Q4_K_XL, aproximadamente 20-22 GB; en MLX 4-bit, en torno a 19-21 GB; en BF16 completo, más de 70 GB.
- GPU recomendadas: A100 80GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones Q4/4-bit; Apple Silicon con 32 GB o más de memoria unificada para MLX 4-bit.
- Cabe en GPU de consumo: sí, con cuantización 4-bit (RTX 4090, RTX 3090, Mac Studio/MacBook Pro con 32-64 GB).
- Opciones de despliegue: vLLM y SGLang con `--lora-modules` (carga dinámica), llama.cpp/llama-server con `--lora`, mlx-lm con `--adapter-path`, y PEFT nativo con `transformers >= 5.26.0` y `peft >= 0.15.0`.
- Latencia y throughput: no disponibles. El autor no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AsymDropIn-rsLoRA | 14,15M adaptador (base 35B/3B activos) | no disponible | LoRA asimétrico GEC + MT europea | Apache 2.0 | HF, GGUF, MLX |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Modelo generalista MoE | Apache 2.0 | HF |
| LoRA uniforme 50,87M (referencia del autor) | 50,87M adaptador | no disponible | LoRA uniforme GEC + MT | no disponible | no disponible |
| Modelos GEC especializados (p. ej. T5/GECToR) | 0,2-11B | 512-4K típicamente | Corrección monolingüe o bilingüe | variable | variable |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de otros adaptadores GEC/MT europeos comparables con métricas equivalentes.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El adaptador está especializado en corrección gramatical y traducción; puede degradar el rendimiento del modelo base en otras tareas (el autor reporta 97,5% de retención general en un test de 40 preguntas, una muestra pequeña).
- La tasa de sobreedición del 8,9% implica que en textos ya correctos se introducen cambios innecesarios en aproximadamente una de cada once ediciones, lo que puede ser problemático en flujos de publicación automática.
- La cobertura lingüística se limita a 12 idiomas europeos; no hay soporte declarado para otras lenguas.
- No se especifica la longitud de contexto efectiva del adaptador ni si el entrenamiento respetó la ventana completa del modelo base.
- El adaptador requiere versiones mínimas concretas (`transformers >= 5.26.0`, `peft >= 0.15.0`); versiones anteriores pueden fallar al cargar el `rank_pattern`.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre sesgos ni sobre el comportamiento en dominios no representados en EuroGEC-Real-12L y EuroMT-Clean-12L.
- El adaptador MLX requiere padding de rango a 32 y escala 1.0; mezclarlo con otros adaptadores MLX sin ajustar la escala puede producir resultados incorrectos.
- Riesgo de alucinación inherente al modelo base, especialmente en el modo JSON explicado si el texto de entrada contiene instrucciones ambiguas.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-AsymDropIn-rsLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Espacio interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Dataset GEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset MT: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Converter GGUF: https://github.com/Rhein-Industries/qwen4-ngram-placement-study/blob/main/scripts/v3/convert_qwen4_lora_to_gguf.py
- Converter MLX: https://github.com/Rhein-Industries/qwen4-ngram-placement-study/blob/main/scripts/v3/convert_qwen4_lora_to_mlx.py
- GGUF del base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX del base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
