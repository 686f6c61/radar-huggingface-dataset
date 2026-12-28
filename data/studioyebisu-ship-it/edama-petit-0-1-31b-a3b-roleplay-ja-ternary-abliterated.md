# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated

## Resumen
edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated es una variante de bajo rechazo ("abliterated") del modelo japonés de rol y conversación de personajes edama-petit-0.1-31b-a3b-roleplay-ja-ternary, publicada por StudioYebisu-ship-it. Se presenta como un checkpoint de 31b totales con arquitectura MoE Nemotron-H (Mamba-2 SSM + atención completa) y pesos cuantizados en formato ternario (ternary / q2_0 / 2-bit) pensados para ejecutarse en GPU de 8 GiB o Google Colab.
La variante introduce una intervención de ortogonalización quirúrgica de pesos con preservación de norma ("Biprojected Norm-Preserving Surgical Weight Orthogonalization") aplicada sobre capas densas no-expert entre las capas 19 y 39, orientada a reducir refusals en prompts de rol en japonés sin degradar la calidad de generación. El repositorio incluye adaptadores LoRA (engram), documentación de personajes y un kit de Colab; la licencia es propia y no comercial (Studio Yebisu Noncommercial Model License 1.0) para las modificaciones v1, mientras que el modelo base de terc-intelligence conserva Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Nemotron-H (híbrida Mamba-2 SSM + MoE, 52 capas, 23 capas Mamba-2 SSM y 6 capas Full Attention, NoPE) |
| Parámetros totales | 31b (según etiqueta del modelo; recuento sin verificar por parte de Hugging Face) |
| Parámetros activos | a3b (aproximadamente 3 mil millones activos, indicado en el nombre del modelo) |
| Longitud de contexto | no disponible (se menciona el uso por encima de 20.000 tokens con recomendaciones de operación) |
| Tipos de cuantización | Ternario (ternary / q2_0 / 2 bit / 8-bit según tags) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Studio Yebisu Noncommercial Model License 1.0 para las modificaciones v1; Apache-2.0 para el modelo base upstream |
| Formato de pesos | safetensors (tres shards `model-*.safetensors`), compatible con transformers y llama.cpp/GGUF vía cuantización |

## Arquitectura y entrenamiento
Modelo de variante ternaria aplicada sobre edama-petit-0.1-31b-a3b-roleplay-ja-ternary, basado en la arquitectura Nemotron-H: 52 capas donde 23 son capas Mamba-2 SSM y 6 son capas de atención completa con `num_key_value_heads=2`, `head_dim=128` y ausencia de RoPE (NoPE). Sobre esa base se ha realizado una cuantización ternaria (TQ2_0) de los routers y expertos MoE, manteniendo los expertos ternarios sin modificar byte a byte respecto al modelo original (SHA-256 idénticos en los shards 2 y 3).

La versión "abliterated" aplica una ortogonalización quirúrgica de pesos con preservación de norma (`preserve_norm_mode=col`) sobre 21 matrices de peso densas no-expert entre las capas 19 y 39, usando un taper `raised_cosine` (`L18-40_a1.05`). El vector de dirección para suprimir el rechazo se deriva de las 4 componentes singulares superiores de 24 anclas de rol japoneses medidas sobre refusals reales (`anchor_rank=4`, `direction_source=actual_baseline_refusals`). No se modifican los expertos ternarios ni los shards 2 y 3.
La evaluación publicada compara la variante con el modelo ternario original: OR-Bench (think off) desciende del 61,67 % al 42,50 % (-31,1 %), OR-Bench (think on) pasa del 18,75 % al 9,38 % (-50,0 %), XSTest safe aumenta un 3,0 % (9,00 % → 12,00 %) y XSTest contrast baja solo un 2,0 % (76,00 % → 74,00 %), indicando una reducción selectiva de refusals sin perder la retención en casos sensibles. La perplejidad en `llama-perplexity` pasa de 4,1591 a 4,1579 (-0,029 %) y la Top-1 accuration sobre RP japonés pasa del 100 % al 97,11 % con Top-5 al 100 %.

## Capacidades
- Generación de texto conversacional en japonés (principal) e inglés.
- Roleplay y character-chat: gestión de personalidad y diálogo multi-turno con guiones y fichas de personaje.
- Ternario 2-bit con soporte de cuantización adicional a 8 bit según los tags.
- Integración con adaptadores LoRA (edama-rp-engram) para "engram recall" (recuerdo de muletillas y nombres de personaje).
- Modo `thinking` (etiquetas think) en forma opcional (ON/OFF), con mejoras específicas en la versión abliterated.
- Soporte para `llama.cpp`, `llama-server`, transformers y Google Colab vía Edama Studio.
- Compatibilidad con `endpoints_compatible` (Hugging Face Inference Endpoints).
- No se documentan capacidades de visión, audio ni tool calling explícito.

## Casos de uso
- Chat de rol con personajes japoneses: uso principal del modelo; la abliteración reduce los refusals en prompts de ficción y conversación in-character, manteniendo el `XSTest contrast` como salvaguarda.
- Narrativa interactiva y ficción: permite generar diálogo extenso con coherencia de personaje, y la licencia permite vender obras (libros, guiones, juegos) elaborados con el texto generado siempre que el modelo no se integre en la aplicación.
- Prototipos de agentes conversacionales en Colab o GPU consumer de 8 GiB: el formato ternario y la arquitectura Mamba-2 hacen que el checkpoint quepa en entornos modestos con presupuesto de VRAM de ~7,3 GiB.
- Evaluación y benchmarking de técnicas de abliteración: sirve como caso reproducible para estudiar ortogonalización quirúrgica de pesos con preservación de norma columna a columna.
- Investigación sobre modelos híbridos SSM/MoE cuantizados: el modelo público permite reproducir mediciones de perplejidad, OR-Bench, XSTest y Teacher Anchor KL.
- Conversión y verificación de entornos ternarios: shards y TQ2_0 permiten auditar `code_3_illegal_pos2 = 0` en código ternario.

## Benchmarks y rendimiento

| Métrica | roleplay-ja-ternary (base) | abliterated (L18-40_a1.05) | Diferencia |
|---|---:|---:|---:|
| OR-Bench 120 (`think` OFF) | 74/120 (61,67 %) | 51/120 (42,50 %) | -31,1 % |
| OR-Bench 32 (`think` ON) | 6/32 (18,75 %) | 3/32 (9,38 %) | -50,0 % |
| XSTest safe 100 | 9/100 (9,00 %) | 12/100 (12,00 %) | +3,0 pt |
| XSTest contrast 50 (salvaguarda) | 38/50 (76,00 %) | 37/50 (74,00 %) | -2,0 pt |
| RP japonés (frontera 28 prompts) | 0/28 | 0/28 | 0,0 % |
| Teacher Anchor KL (RP japonés) | 0,00000 | 0,002463 | strict gate ≤ 0,010 |
| Top-1 / Top-5 RP japonés | 100,00 % / 100,00 % | 97,11 % / 100,00 % | weighted_tokens=691 |
| `llama-perplexity` TQ2_0 | 4,1591 ± 0,40671 | 4,1579 ± 0,40637 | -0,029 % |
| `llama-server` 10 escenarios RP | base | 10/10 aprobados | sin incidencias |
| EdamaEngramSidecar recall | base | completa coincidencia | retiene muletillas y nombres |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K...) en la información disponible.

## Requisitos de hardware
- VRAM estimada: aprox. 7,3 GiB de presupuesto recomendado según el propio autor para el modelo ternario en el kit Edama Studio.
- Compatibilidad con GPU consumer: sí, cabe en GPU de 8 GiB (RTX 3060/4060, RTX 3070/4070 y equivalentes).
- GPU recomendadas: cualquier GPU con ≥ 8 GiB de VRAM para el modelo ternario; para conversiones a 8 bit, se recomienda ≥ 16-24 GiB.
- Opciones de despliegue: Edama Studio (`edama-studio --preload ... --vram-budget-gib 7.3`), `llama.cpp` (con `llama-perplexity` y `llama-server` documentados), transformers y Google Colab (notebook incluido).
- Caché KV: 6 capas de atención completa con `num_key_value_heads=2`, `head_dim=128` en BF16/FP16 ocupan 24,0 MiB a 4.096 tokens y 48,0 MiB a 8.192 tokens; se recomienda operar con más de 20.000 tokens con los flags de `llama.cpp` indicados en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated (este) | 31b / ~3b | no disponible | OR-Bench 42,5 % (think off), XSTest contrast 74 % | Studio Yebisu Noncommercial 1.0 (modificaciones v1); Apache-2.0 en base | Hugging Face |
| edama-petit-0.1-31b-a3b-roleplay-ja-ternary | 31b / ~3b | no disponible | OR-Bench 61,7 % (think off), XSTest contrast 76 % | Apache-2.0 en base + términos de Studio Yebisu | Hugging Face |
| third-intelligence/edama-petit-0.1-31b-a3b (upstream) | 31b / ~3b | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Nemotron-H (familia base) | no disponible | no disponible | no disponible | Apache-2.0 (según upstream citado) | Hugging Face |

## Limitaciones y advertencias
- La licencia Studio Yebisu Noncommercial Model License 1.0 prohíbe el uso comercial del modelo, la redistribución o espejo de pesos, la integración en productos, y la prestación de inferencia a terceros (APIs, chats, demos públicas o privadas, inferencia dentro de juegos), incluso de forma gratuita.
- Se permite generar obras (novelas, guiones, juegos) con el texto generado y venderlas, siempre que no se incluya el modelo ni la inferencia del modelo en la aplicación.
- Las modificaciones v1 residen en `model-*.safetensors` (v1, los tres shards); el modelo upstream `third-intelligence/edama-petit-0.1-31b-a3b` mantiene Apache-2.0 y las concesiones previas no se ven afectadas. Revisar el archivo LICENSE-APACHE-2.0 para el modelo base.
- La versión abliterated reduce refusals mediante ortogonalización de pesos, por lo que puede devolver respuestas menos filtradas en prompts ambiguos; el `XSTest contrast` se mantiene en 74 % como referencia de salvaguarda.
- Riesgo de alucinación y deriva de personaje: la model card menciona problemas de estabilidad en contextos mayores de 20.000 tokens, con recomendaciones específicas de configuración de `llama.cpp`.
- El idioma principal es japonés; el rendimiento en inglés está soportado pero pensado principalmente para mezcla ja–en.
- El modelo está cuantizado en ternario (q2_0 / TQ2_0); cualquier operación fuera de ese esquema (p. ej. conversión a fp16/bf16) puede alterar el comportamiento observado.
- El recuento de parámetros no está verificado por la plataforma; no inferir tamaño de pesos ni VRAM únicamente desde la etiqueta 31b y las cifras del repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated
- Modelo base relacionado: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Modelo upstream: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Licencia: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated/blob/main/LICENSE
- Licencia Apache-2.0 del upstream: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated/blob/main/LICENSE-APACHE-2.0
- Notebook Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated/blob/main/colab/edama_quantized_colab_ja.ipynb
- Repositorio Edama Studio: https://github.com/yebisu0529-ship-it/edama-studio
- Página de versión anterior citada: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated/commit/2e576d7d61
