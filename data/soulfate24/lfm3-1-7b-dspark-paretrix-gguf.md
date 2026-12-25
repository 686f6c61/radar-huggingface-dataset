# Soulfate24/LFM3-1.7B-DSpark-Paretrix-GGUF

## Resumen

LFM3-1.7B-DSpark-Paretrix-GGUF es un conjunto de cuantizaciones GGUF de alta fidelidad del modelo LiquidAI/LFM3-1.7B, creado por el usuario Soulfate24. El modelo base es un transformer híbrido de Liquid AI con 1.728 millones de parámetros, orientado a despliegue en dispositivos de borde (edge), y este repositorio ofrece 13 escalones de cuantización híbrida (denominados "rungs") que van desde Q8_0 de 1.761 MiB hasta Femto-21pc de 738 MiB, además de dos borradores de decodificación especulativa (drafts DSpark).

La propuesta técnica es un método empírico y orientado a activaciones denominado Paretrix, que aplica una cuantización heterogénea por clases de tensores en lugar de una única familia de bitwidth uniforme. Cada escalón se planifica mediante una mochila exacta (knapsack) sobre mediciones individuales de cada clase de tensor contra los logits de referencia BF16, lo que permite colocar el presupuesto de cuantización donde las mediciones muestran mayor retorno.

Es relevante ahora porque permite ejecutar un modelo de 1,7B con contexto de decodificación especulativa y una ventana nativa de 32.768 tokens en GPU de consumo como una RTX 4060 de 8 GB, con aceleraciones medidas de ×1,62 a ×1,87 según el tipo de caché KV. Además, el repositorio acaba de actualizarse (24 de diciembre de 2026) y acumula más de 11.000 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (tag `liquid`, `lfm3`), con código personalizado (`custom_code`) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | No disponible (no se indica MoE) |
| Longitud de contexto | 32.768 tokens (según el draft `dspark-lite32K` y la medición con `-c 16384`) |
| Tipos de cuantización | GGUF híbrida de 13 escalones: Q8_0 stock, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (licencia personalizada "other") sobre el modelo base; drafts: lfm1.0 (oficial) y Apache-2.0 (rasyosef) |
| Formato de pesos | GGUF (llama.cpp), con BF16 como fuente para el draft Lite |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-1.7B, una arquitectura híbrida de la familia Liquid Foundation Model. La model card del repositorio cuantizado no detalla la composición exacta de capas (atención completa, atención lineal, SSM, etc.), ni el número de tokens de entrenamiento, ni si hubo RLHF o DPO; esa información pertenece a la model card del modelo original y no está incluida en la información proporcionada.

La innovación destacable de este repositorio es el método Paretrix: una cuantización empírica y consciente de activaciones para GGUF. En lugar de aplicar un bitwidth uniforme a toda la red, se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), se mueve cada clase de tensor de forma individual a cada tipo y se mide frente a los logits BF16; después, un knapsack exacto planifica cada escalón y un duelo en el régimen de veredicto (ctx 4096×7) decide si el plan sustituye al campeón. El resultado se mide con perplejidad (PPL), divergencia KL (KLD), RMS Δp y top-p.

Además, el repositorio incluye decodificación especulativa con borradores DSpark. El draft Lite (`dspark-lite32K-Paretrix-Balanced.gguf`, 142 MiB) se entrena con `16_dspark-generator.py` a partir del draft de rasyosef (Apache-2.0) sobre las propias respuestas del modelo a prompts de texto, con una lectura sobre los 32.768 tokens más escritos (`d2t`); su fuente es el BF16. El draft oficial de LiquidAI (223 MiB) se cuantiza también con Paretrix-Balanced. Ambos se usan con `--spec-type draft-dspark --spec-draft-n-max 5`.

## Capacidades

- Generación de texto conversacional en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Decodificación especulativa con borradores DSpark, compatible con llama.cpp build 13415 (que incorpora PR #31802 y PR #34380).
- Cuantizaciones híbridas de alta fidelidad orientadas a dispositivo de borde (edge).
- Despliegue mediante llama.cpp (`llama-server`) con plantilla de chat.
- Cuantización de la caché KV en q8_0 o q5_1 para reducir huella de memoria y acelerar la decodificación especulativa.
- Capacidades de visión, audio, tool calling y agentes: no se indica su soporte en la información disponible.

## Casos de uso

- Asistente conversacional en edge: con 1.020 MiB en Mini-30pc o 927 MiB en Nano-27pc, el modelo cabe en dispositivos con poca memoria y mantiene 16 idiomas para atención multilingüe en local, con una ventana nativa de 32.768 tokens.
- Decodificación especulativa en GPU de consumo: en una RTX 4060 de 8 GB, con el draft Lite de 142 MiB y KV q5_1, se miden 196,8 t/s con un ×1,87 de aceleración sobre el objetivo Precision-42pc, útil para prototipado de latencia interactiva.
- Generación de texto en portátiles sin GPU dedicada: los escalones Nano-27pc (927 MiB) y Pico-24pc (832 MiB) permiten ejecutar en CPU y diseccionar el equilibrio calidad/memoria mediante la tabla de PPL, KLD y top-p.
- Servicio de chat con plantilla de chat y llama-server: la línea de comandos documentada (`llama-server -m ... --spec-type draft-dspark --spec-draft-n-max 5`) permite desplegar un endpoint compatible con OpenAI en local con KV cuantizada.
- Investigación en cuantización: los 13 escalones con métricas (PPL, KLD, RMS Δp, top-p) y las dominaciones Pareto permiten estudiar el efecto de la cuantización heterogénea por clase de tensor con datos reproducibles.
- Evaluación de métodos de cuantización de borradores: el repositorio compara el draft oficial de 223 MiB con el Lite de 142 MiB, sirviendo de caso de estudio sobre el coste real de entrenar y cuantizar un borrador para decodificación especulativa.
- Integración en pipelines que requieran un modelo pequeño en formato GGUF: 11.075 descargas y compatibilidad con endpoints (`endpoints_compatible`, región US) facilitan su incorporación como artefacto descargable desde el Hub.

## Benchmarks y rendimiento

Tabla de cuantizaciones GGUF (valores de la model card; † indica PPL por debajo de Q8_0, es decir, mejor perplejidad):

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | Top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 21,4793 | +0,0329 | 0,0037 | 1,19 % | 97,3 % |
| Fidelity-48pc | 1591 | 21,5766 | +0,1302 | 0,0061 | 1,65 % | 96,4 % |
| Precision-42pc | 1395 | 21,3425† | −0,1038 | 0,0102 | 2,15 % | 95,0 % |
| Q6_K-imx (stock) | 1362 | 21,1512† | −0,2952 | 0,0124 | 2,41 % | 94,9 % |
| Quality-36pc ⭐ | 1209 | 21,1617† | −0,2847 | 0,0261 | 3,48 % | 92,4 % |
| Q5_K_M-imx (stock) | 1200 | 20,6560† | −0,7904 | 0,0395 | 4,24 % | 90,8 % |
| Compact-33pc | 1115 | 21,2737† | −0,1727 | 0,0465 | 4,54 % | 89,9 % |
| Mini-30pc | 1020 | 21,9163 | +0,4699 | 0,0781 | 5,75 % | 86,8 % |
| IQ4_XS-imx (stock) | 957 | 22,6938 | +1,2475 | 0,1512 | 8,37 % | 81,5 % |
| Nano-27pc | 927 | 21,1201† | −0,3262 | 0,1075 | 6,97 % | 84,1 % |
| Pico-24pc | 832 | 24,0923 | +2,6459 | 0,2013 | 9,79 % | 78,7 % |
| IQ3_M-imx (stock) | 829 | 21,1740† | −0,2723 | 0,2820 | 11,40 % | 75,6 % |
| Femto-21pc | 738 | 24,5435 | +3,0972 | 0,3199 | 12,28 % | 73,0 % |

El bar por defecto (⭐) es el escalón cuyo top-p queda más cerca de 91,5 % entre los que tienen KLD inferior a 0,045, regla de Paretrix 3.4.0; en la tabla aparece Quality-36pc y en las mediciones de borradores se cita Precision-42pc como ⭐ de 3.3.

Rendimiento de la decodificación especulativa (objetivo Precision-42pc, draft cuantizado Balanced, KV del borrador en q8_0, build 13415, prefijo de 16.000 tokens con `-c 16384`, `--spec-draft-n-max 5`, RTX 4060 de 8 GB):

| Objetivo | Borrador | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-1.7B Precision-42pc | draft oficial | 223 MiB | 204,7 t/s · ×1,62 | 182,4 t/s · ×1,74 |
| LFM3-1.7B Precision-42pc | `dspark-lite32K` | 142 MiB | 206,8 t/s · ×1,64 | 196,8 t/s · ×1,87 |

En KV q8_0 ambos borradores empatan dentro de la dispersión de las dos barridas del Lite (×1,59 y ×1,69); el Lite lidera en q5_1 con 81 MiB menos. Medido sobre prompts de texto, una barrida por celda y dos para el Lite.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1.761 MiB (Q8_0) de pesos, más la caché KV y el borrador (142 MiB Lite o 223 MiB oficial).
- GPU recomendadas: RTX 4060 de 8 GB (medición de referencia del autor); el modelo por tamaño cabe en cualquier GPU de 4 GB o más, e incluso en GPU integrada para los escalones más pequeños.
- Cabe en GPU de consumo: sí, desde tarjetas de 4 GB hasta 8 GB y superiores; los escalones compactos (Mini-30pc, Nano-27pc, Pico-24pc) también son aptos para CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) con build 13415 o posterior; el repositorio usa `transformers` como librería declarada, con código personalizado (`custom_code`).
- Latencia y throughput estimados: 204,7–206,8 t/s en KV q8_0 y 182,4–196,8 t/s en KV q5_1 con borrador y RTX 4060, frente a los valores del objetivo sin especulación; el factor de aceleración es ×1,62–×1,87.
- La cuantización de la caché KV (q8_0 o q5_1) reduce el consumo de memoria y mejora la aceleración del borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DSpark-Paretrix-GGUF (este) | 1,728B | 32.768 tokens | GGUF (13 escalones) + drafts DSpark | lfm1.0 | Hub HF, 11.075 descargas |
| LiquidAI/LFM3-1.7B | 1,728B (base) | No disponible | No disponible (modelo base) | lfm1.0 | Hub HF |
| LiquidAI/LFM3-1.7B-DSpark | Draft DSpark (223 MiB cuantizado) | No disponible | No disponible | lfm1.0 | Hub HF |
| rasyosef/LFM3-1.7B-DSpark | Draft Lite (142 MiB cuantizado) | No disponible | No disponible | Apache-2.0 | Hub HF |

No se dispone en la información proporcionada de otros modelos de 1,7B comparables con sus métricas PPL/KLD, por lo que la comparativa se limita a los artefactos de la misma familia.

## Limitaciones y advertencias

- Licencia lfm1.0 (no estándar, "other"): antes de uso comercial hay que revisar los términos de la licencia del modelo base; el borrador Lite derivado de rasyosef mantiene Apache-2.0, pero el modelo objetivo sigue bajo lfm1.0.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible; el tamaño de 1,7B y las cuantizaciones agresivas (KLD de hasta 0,32 en Femto-21pc) aumentan el riesgo.
- Pérdida de calidad en los escalones más pequeños: Femto-21pc (738 MiB) sube la PPL a 24,54 (+3,10) y el RMS Δp a 12,28 %; Pico-24pc alcanza 24,09 (+2,65) y KLD 0,20. El escalón recomendado es Quality-36pc (1.209 MiB, KLD 0,0261) o Precision-42pc (1.395 MiB, KLD 0,0102).
- Contexto de las mediciones: el régimen de veredicto es ctx 4096×7 y los benchmarks de decodificación especulativa se miden con prefijo de 16.000 tokens y `-c 16384`; el rendimiento a 32.768 tokens no está medido en la información disponible.
- Compatibilidad de versión: la decodificación DSpark requiere build 13415 o posterior con los PR #31802 y #34380; en versiones anteriores puede no funcionar.
- Cobertura lingüística: 16 idiomas declarados, sin datos de calidad por idioma; no se especifican capacidades de visión, audio, tool calling ni agentes.
- Sin información sobre sesgos conocidos ni sobre datos de entrenamiento en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-1.7B-DSpark-Paretrix-GGUF
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Draft oficial: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Draft de rasyosef (Apache-2.0): https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
