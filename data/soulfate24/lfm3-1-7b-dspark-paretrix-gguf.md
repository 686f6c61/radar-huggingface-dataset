# Soulfate24/LFM3-1.7B-DSpark-Paretrix-GGUF

## Resumen

LFM3-1.7B-DSpark-Paretrix-GGUF es un conjunto de cuantizaciones GGUF del modelo LiquidAI/LFM3-1.7B, publicado por el usuario Soulfate24 bajo la metodología Paretrix Quantization Suite. El modelo base es un transformer híbrido de Liquid AI con aproximadamente 1.728 millones de parámetros, orientado a despliegue en dispositivos edge y conversación multilingüe. El repositorio incluye varias cuantizaciones escalonadas (desde Q8_0 hasta Femto-21pc) más un módulo de borrador (draft) DSpark Lite para decodificación especulativa.

El valor diferencial de esta publicación no es el modelo base, sino el método de cuantización: Paretrix planifica cada nivel mediante un problema de mochila (knapsack) sobre mediciones de perplejidad, KLD y divergencia de distribución (RMS Δp) frente a los logits en BF16, en lugar de aplicar una familia uniforme de bits. Esto produce variantes como Quality-36pc (1209 MiB, KLD 0.0261) o Nano-27pc (927 MiB, KLD 0.1075) que ofrecen compromisos medidos entre tamaño y fidelidad.

El repositorio también incorpora un draft DSpark Lite de 142 MiB que acelera la decodificación especulativa hasta ×1.70 sobre Quality-36pc con KV q8_0 en una RTX 4060 de 8 GB, lo que reduce el coste computacional de inferencia en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (liquid, LFM3) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el benchmark se ejecutó con prefijo de 16.000 tokens y `-c 16384`) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, IQ4_XS-imx, IQ3_M-imx (stock) y rungs Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc, más draft Paretrix-Balanced |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (otra, con nombre lfm1.0) |
| Formato de pesos | GGUF (llama.cpp / gguf-py) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, un transformer híbrido de la familia LFM3 de Liquid AI, etiquetado como `liquid`, `lfm3` y `edge`. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable está en el proceso de cuantización Paretrix: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve individualmente a cada tipo y se mide frente a los logits BF16; después, un knapsack exacto planifica cada rung y un duelo en el régimen de veredicto (ctx 4096×8) decide si el plan sustituye al campeón. El repo incluye además un draft DSpark Lite entrenado por `16_dspark-generator.py` sobre las propias respuestas del modelo a prompts de texto, con una readout sobre los 32.768 tokens más escritos (`d2t`).

## Capacidades

- Generación de texto conversacional multilingüe en 16 idiomas.
- Razonamiento y respuesta a prompts de texto (el draft DSpark se midió sobre prompts de texto).
- Decodificación especulativa mediante draft DSpark (`--spec-type draft-dspark`).
- Compatible con llama.cpp y con el pipeline de transformers (`custom_code`).
- Soporte de cuantización híbrida con imatrix y planificación Pareto.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Despliegue en dispositivos edge: el rung Quality-36pc (1209 MiB) o Mini-30pc (1020 MiB) caben en GPUs consumer de 8 GB y permiten inferencia local de un modelo conversacional multilingüe sin depender de la nube.
- Aceleración de inferencia con decodificación especulativa: combinar Quality-36pc con `dspark-lite32K-Paretrix-Balanced.gguf` y `--spec-draft-n-max 5` en llama.cpp eleva el throughput de 136.0 t/s a 231.7 t/s (×1.70) en una RTX 4060 de 8 GB con KV q8_0.
- Servicio conversacional multilingüe: el modelo cubre 16 idiomas (incluido español, árabe, chino, hindi y tailandés), adecuado para asistentes de chat en mercados con requisitos idiomáticos amplios.
- Evaluación de cuantizaciones: investigadores pueden comparar los rungs Paretrix (KLD, RMS Δp, top-p) frente a las cuantizaciones stock (Q8_0, Q6_K-imx, IQ4_XS-imx, IQ3_M-imx) para elegir el compromiso tamaño-fidelidad óptimo.
- Prototipado en hardware limitado: el rung Femto-21pc (738 MiB) o Pico-24pc (832 MiB) permiten ejecutar el modelo en equipos con poca VRAM o CPU, a costa de mayor KLD (0.3199 y 0.2013 respectivamente).
- Integración en pipelines llama.cpp: el formato GGUF y la compatibilidad con `llama-server` facilitan el despliegue en servidores locales con cuantización imatrix y KV cache configurable (q8_0 o q5_1).

## Benchmarks y rendimiento

Datos de cuantización (perplejidad, KLD y divergencia frente a BF16) publicados en la model card:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 21.4793 | +0.0329 | 0.0037 | 1.19% | 97.3% |
| Fidelity-48pc | 1591 | 21.5766 | +0.1302 | 0.0061 | 1.65% | 96.4% |
| Precision-42pc | 1395 | 21.3425† | −0.1038 | 0.0102 | 2.15% | 95.0% |
| Q6_K-imx (stock) | 1362 | 21.1512† | −0.2952 | 0.0124 | 2.41% | 94.9% |
| Quality-36pc ⭐ | 1209 | 21.1617† | −0.2847 | 0.0261 | 3.48% | 92.4% |
| Q5_K_M-imx (stock) | 1200 | 20.6560† | −0.7904 | 0.0395 | 4.24% | 90.8% |
| Compact-33pc | 1115 | 21.2737† | −0.1727 | 0.0465 | 4.54% | 89.9% |
| Mini-30pc | 1020 | 21.9163 | +0.4699 | 0.0781 | 5.75% | 86.8% |
| IQ4_XS-imx (stock) | 957 | 22.6938 | +1.2475 | 0.1512 | 8.37% | 81.5% |
| Nano-27pc | 927 | 21.1201† | −0.3262 | 0.1075 | 6.97% | 84.1% |
| Pico-24pc | 832 | 24.0923 | +2.6459 | 0.2013 | 9.79% | 78.7% |
| IQ3_M-imx (stock) | 829 | 21.1740† | −0.2723 | 0.2820 | 11.40% | 75.6% |
| Femto-21pc | 738 | 24.5435 | +3.0972 | 0.3199 | 12.28% | 73.0% |

Rendimiento del draft DSpark Lite (RTX 4060 8 GB, prefijo de 16.000 tokens, `-c 16384`, `--spec-draft-n-max 5`):

| Target | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-1.7B Quality-36pc | rasyosef/LFM3-1.7B-DSpark | 216 MiB | 206.4 t/s · ×1.64 | 187.3 t/s · ×1.81 |
| LFM3-1.7B Quality-36pc | dspark-lite32K | 142 MiB | 231.7 t/s · ×1.70 | 175.7 t/s · ×1.58 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre ~738 MiB (Femto-21pc) y ~1761 MiB (Q8_0) solo para los pesos; añadir KV cache según contexto y tipo (q8_0 o q5_1).
- GPU recomendadas: RTX 4060 8 GB es la referencia medida en la model card; cualquier GPU consumer con ≥4 GB puede ejecutar los rungs pequeños.
- Cabe en GPU consumer: sí, todos los rungs caben en GPUs de 8 GB o menos.
- Opciones de despliegue: llama.cpp (`llama-server`, build 13145 con PR #31372 y PR #31802 para el draft), gguf-py, transformers con `custom_code`.
- Throughput estimado: 231.7 t/s (×1.70) con Quality-36pc + dspark-lite32K y KV q8_0 en RTX 4060 8 GB; 136.0 t/s para el target solo en el mismo escenario.
- Latencia: no disponible de forma explícita; el throughput reportado permite estimarla.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-DSpark-Paretrix-GGUF (este) | 1.728 M | no disponible | lfm1.0 | GGUF | Cuantizaciones Paretrix + draft DSpark Lite |
| LiquidAI/LFM3-1.7B (base) | 1.728 M | no disponible | lfm1.0 | safetensors | Modelo original sin cuantizar |
| rasyosef/LFM3-1.7B-DSpark | no disponible | no disponible | Apache-2.0 | no disponible | Draft original del que parte el DSpark Lite |

No se dispone de datos de benchmarks estándar para comparar rendimiento frente a modelos de la misma categoría; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia lfm1.0 es "other" con nombre lfm1.0; es necesario revisar el archivo LICENSE antes de uso comercial.
- Los rungs agresivos (Pico-24pc, Femto-21pc) presentan KLD elevado (0.2013 y 0.3199) y degradación de perplejidad (+2.65 y +3.10), con riesgo de alucinación y pérdida de calidad.
- El draft DSpark Lite se midió solo sobre prompts de texto; su comportamiento en otros dominios no está documentado.
- No se documentan capacidades de tool calling, agentes ni visión; no asumirlas en producción.
- El repositorio ocupa 34.5 GB, lo que puede ser problemático en entornos con cuota de almacenamiento.
- El modelo base es de 1.7B parámetros; su capacidad de razonamiento complejo es limitada frente a modelos mayores.
- No hay datos de sesgos conocidos ni de evaluación de seguridad en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Soulfate24/LFM3-1.7B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Regla del ladder Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-the-mod-3-ladder
- Benchmarks Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
