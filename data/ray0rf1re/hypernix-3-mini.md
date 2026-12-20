# ray0rf1re/HyperNix.3-mini

## Resumen

HyperNix.3-mini es un modelo de lenguaje decoder-only de 48,7 millones de parámetros, desarrollado por el usuario ray0rf1re y entrenado desde cero sobre 873,6 millones de tokens del dataset HuggingFaceFW/fineweb-edu. Su principal singularidad es el proceso de entrenamiento: se llevó a cabo íntegramente en una única GPU de consumo NVIDIA GTX 1080 (arquitectura Pascal) durante 12 días y 3 horas, con precisión fp32 y un tokenizador BPE de 32.000 tokens entrenado específicamente sobre el mismo corpus.

El modelo emplea la arquitectura propietaria `hyperNix0x-v2`, un transformer estándar con normalización RMSNorm, embeddings posicionales rotatorios (RoPE), atención con consultas agrupadas (GQA 8/2) y bloque feed-forward SwiGLU, con embeddings de entrada y salida compartidos. Su ventana de contexto es de 512 tokens y se distribuye bajo licencia Apache 2.0 en formato safetensors, con el formato de pesos nativo de la librería `hypernix`.

Se trata de un modelo base sin ajuste de instrucciones, RLHF ni alineación, por lo que su función es la finalización de texto y no el diálogo ni el seguimiento de instrucciones. Su relevancia radica en ser un artefacto reproducible y honesto de un entrenamiento completo en hardware de consumo, útil para experimentación educativa y como referencia de entrenamiento a pequeña escala, no como alternativa competitiva a modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hyperNix0x-v2 (transformer decoder-only, 8 capas, d_model 512, GQA 8/2, SwiGLU, RMSNorm, RoPE) |
| Parametros totales | 48.706.048 (48,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (entrenado en fp32; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB); el codigo de ejemplo tambien carga model.pt |
| Vocabulario | 32.000 tokens, BPE a nivel de byte entrenado desde cero sobre el corpus |
| Precision de entrenamiento | fp32 (Pascal no soporta bf16) |
| Hardware de entrenamiento | 1x NVIDIA GTX 1080 |
| Tiempo de entrenamiento | 12 dias y 3 horas |
| Computo de entrenamiento | ~2,55e17 FLOPs |

## Arquitectura y entrenamiento

`hyperNix0x-v2` es un transformer decoder-only convencional con pre-norm RMSNorm (eps 1e-05), RoPE con theta 100.000, atención GQA con 8 cabezas de consulta y 2 de clave-valor (ratio 4:1), dimensión de cabeza 64 y bloque feed-forward SwiGLU de dimensión 2203. Los embeddings de entrada están atados a la cabeza de salida y representan el 34 % de todos los parámetros del modelo. La longitud máxima de contexto es de 512 tokens.

El entrenamiento partió de inicialización aleatoria (sin destilación ni fine-tuning de checkpoints ajenos) sobre 873.660.416 tokens de fineweb-edu, lo que equivale a aproximadamente 17,9 tokens por parámetro. Se ejecutó en una sola GTX 1080 en fp32, ya que Pascal carece de bf16 y ejecuta las GEMM en fp16 a 1/64 de velocidad. No hubo RLHF, DPO ni ajuste de instrucciones: es un modelo base puro.

Un detalle técnico destacable y documentado por el autor: el modelo se entrenó con `use_sliding_window=false` y debe cargarse así. La versión de `hypernix.training.brewer` contra la que se entrenó combina las máscaras causal y de ventana deslizante con `torch.maximum`, lo que en máscaras aditivas conserva la menos enmascarada; activar SWA permitiría a cada consulta de las capas impares ver hasta `sliding_window_size - 1` tokens de su propio futuro. El script de entrenamiento del repositorio incluye una forward de atención corregida y desactiva SWA por defecto.

## Capacidades

- Generación de texto autoregresiva (finalización de texto), su única función prevista.
- No sigue instrucciones ni mantiene conversaciones: es un modelo base sin ajuste instructivo.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión o audio.
- Soporte multilingüe limitado al inglés, con tokenizador entrenado sobre corpus en inglés.
- Contexto máximo de 512 tokens, insuficiente para tareas de contexto largo.

## Casos de uso

- Experimentación educativa en entrenamiento de LLM: reproducible de principio a fin en una GPU de consumo, sirve para estudiar el pipeline completo (tokenizador, preentrenamiento, evaluación con lm-evaluation-harness) sin infraestructura de datacenter.
- Investigación sobre tokenizadores: permite analizar el impacto de un vocabulario BPE de 32.000 tokens entrenado desde cero sobre un corpus concreto.
- Referencia de línea base en ablaciones: útil como punto de partida para comparar cambios de arquitectura (GQA, SwiGLU, RoPE) a escala pequeña y bajo presupuesto.
- Pruebas de infraestructura de inferencia: su huella reducida (0,19 GB en fp32) permite validar pipelines de despliegue, scripts de carga y cuantización en entornos con recursos mínimos.
- Generación de texto de relleno o completado en demos y prototipos donde no se requiere calidad lingüística alta ni seguimiento de instrucciones.
- Estudio de fallos de atención: el caso documentado de la máscara SWA lo convierte en un ejemplo práctico para investigar errores de enmascaramiento en transformers.

## Benchmarks y rendimiento

Los datos publicados provienen de una pasada parcial con `--limit 500` por tarea mediante EleutherAI lm-evaluation-harness v0.4.13, ejecutada el 2026-09-25 en una GTX 1080. El autor indica que deben tratarse como indicativos y que las tareas de conocimiento y sentido común no son competitivas a esta escala.

| Tarea (0-shot) | hypernix.3-mini | Baseline aleatorio |
|---|---|---|
| hellaswag | — | 25 |
| arc_easy | — | 25 |
| arc_challenge | — | 25 |
| piqa | — | 50 |
| winogrande | — | 50 |
| openbookqa | — | 25 |
| lambada_openai | — | — |
| wikitext ppl (↓) | 13503,4 | — |

| Huella | hypernix.3-mini |
|---|---|
| Parametros | 48,7 M |
| Pesos (fp32) | 0,19 GB |
| VRAM pico, decodificacion 1 stream | — |
| Decodificacion tok/s | — |

Las celdas con guion indican valores no publicados en la información disponible. El autor señala que las puntuaciones cercanas al azar en las tareas de opción múltiple más difíciles son el resultado esperado con 48,7 M de parámetros y 0,87 B de tokens, no un defecto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,19 GB en fp32 según el tamaño de los pesos; el pico real con activaciones y KV cache para contexto 512 es bajo pero no está publicado.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; el propio autor lo entrenó y evaluó en una GTX 1080.
- Cabe holgadamente en GPU de consumo (GTX 1080, RTX 3060, RTX 4090, etc.) y probablemente en CPU.
- Opciones de despliegue: librería `hypernix` (carga con `preheat_brewed`) o PyTorch plano con `BrewerModel` y `AutoTokenizer` de transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El autor incluye baselines en la evaluación, pero sus valores no aparecen en los datos proporcionados. Como referencia de categoría, modelos base de tamaño comparable (decenas de millones de parámetros, entrenados sobre corpus web) no se detallan aquí por falta de datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hypernix.3-mini | 48,7 M | 512 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo, RLHF ni alineación: no sigue instrucciones ni responde preguntas de forma fiable.
- Riesgo alto de alucinación y de texto incoherente: con 48,7 M de parámetros y 0,87 B de tokens, el conocimiento factual es mínimo.
- Contexto limitado a 512 tokens, insuficiente para tareas de contexto largo o documentos extensos.
- Monolingüe en inglés; no hay soporte documentado de castellano ni de otros idiomas.
- La evaluación publicada es parcial (`--limit 500`) y con muchas celdas sin valor; no debe extrapolarse a rendimiento en producción.
- Caveat técnico de carga: debe usarse `use_sliding_window=false`; activar SWA con la versión de `hypernix.training.brewer` contra la que se entrenó provoca fuga de futuro en las capas impares.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para aplicaciones en producción que requieran calidad o fiabilidad.
- El autor marca una nueva versión (`Compactbot/hypernix-3.1-mini`), por lo que este checkpoint puede quedar obsoleto.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/HyperNix.3-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Nueva versión indicada por el autor: https://huggingface.co/Compactbot/hypernix-3.1-mini
