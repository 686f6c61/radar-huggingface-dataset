# Soulfate24/Spark-X2.6-1.7B-DSpark-Paretrix-GGUF

## Resumen

Spark-X2.6-1.7B-DSpark-Paretrix-GGUF es un conjunto de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-1.7B, un transformer de 1.707.657.216 parámetros (aproximadamente 1,7 mil millones) orientado a generación de texto y uso como agente. Lo publica el usuario Soulfate24 bajo licencia Apache 2.0, y su rasgo distintivo no es el modelo en sí, sino la metodología de cuantización: la suite Paretrix, que planifica cada nivel de compresión («rung») para que no exista un mejor compromiso entre tamaño, perplejidad y divergencia KL entre las opciones medidas.

El repositorio incluye múltiples variantes que van desde Fidelity-48pc (1569 MiB) hasta Femto-21pc (728 MiB), además de tres borradores especulativos DSpark que aceleran la decodificación entre un 40 % y un 83 % según configuración. Está pensado para ejecutarse en llama.cpp, con soporte de decodificación especulativa mediante un build que incluye el PR #31372, y resulta relevante para quienes necesitan desplegar un modelo pequeño en hardware de consumo (se reportan mediciones en una RTX 4060 de 8 GB) maximizando la fidelidad por byte.

El modelo soporta inglés y chino, y su tamaño de repositorio completo es de 25,5 GB, aunque cada variante individual ocupa entre 0,7 y 1,7 GB. La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia «sparkx2_5».

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia sparkx2_5; detalles internos no disponibles) |
| Parámetros totales | 1.707.657.216 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (máximo de la cabeza del modelo base, citado en la model card) |
| Tipos de cuantización | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamaño del repositorio | 25,5 GB (conjunto completo de variantes y borradores) |
| Rango de tamaños de variante | 728 MiB (Femto-21pc) a 1736 MiB (Q8_0) |
| Borradores especulativos | 143 MiB (lite), 232 MiB (oficial), 259 MiB (32K) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 1,7 mil millones de parámetros. La información proporcionada no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones arquitectónicas del modelo base más allá de su etiqueta de familia (sparkx2_5) y su orientación a uso como agente.

La contribución técnica destacable de este repositorio es la cuantización Paretrix: un esquema empírico y «activation-aware» que planifica cada nivel de compresión en torno a cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) buscando dominancias estrictas de Pareto. La model card reporta 25 dominancias estrictas y métricas de perplejidad (PPL), divergencia KL, RMS Δp y top-p para cada variante. Además, se incluyen tres borradores de decodificación especulativa DSpark: el oficial (5 capas, bloque 7), una variante de 32K con una tabla de salida propia sobre 32.768 tokens (que cubren el 99,45 % de lo que escribe el modelo) y una variante lite podada a 4 capas con FFN 1536 y entrenada sobre bloques no causales de 3 a 5 tokens.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Uso como agente, según la etiqueta `agent` de la model card.
- Decodificación especulativa mediante borradores DSpark, con aceleraciones medidas de ×1,40 a ×1,83 según borrador y tipo de caché KV.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución en llama.cpp con soporte de plantilla de chat.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en hardware de consumo: la variante Femto-21pc (728 MiB) o Pico-24pc (821 MiB) permite ejecutar el modelo en GPUs con poca VRAM; las mediciones de la model card se hicieron en una RTX 4060 de 8 GB, lo que lo hace adecuado para estaciones de trabajo modestas.
- Aceleración de inferencia en producción: el uso conjunto de una variante Paretrix con el borrador `draft-32K` ofrece hasta ×1,83 de velocidad a KV q5_1, útil para servicios con requisitos de latencia ajustados sobre un modelo pequeño.
- Evaluación de metodologías de cuantización: el repositorio sirve como caso de estudio reproducible de la suite Paretrix, con métricas de PPL, KLD y top-p por variante, para investigadores que comparen esquemas de compresión.
- Asistentes conversacionales ligeros en inglés o chino: el modelo puede gestionar diálogos multi-turno con una ventana de contexto de hasta 131.072 tokens, aunque el rendimiento real a contextos largos no está documentado.
- Prototipado de pipelines de agentes: la etiqueta `agent` sugiere su uso en flujos automatizados donde el coste por token y la huella de memoria son críticos, antes de escalar a modelos mayores.
- Inferencia en entornos con restricciones de memoria: la posibilidad de mantener la caché KV del objetivo en f16 o degradarla a q8_0 permite ajustar el consumo según el contexto disponible.
- Pruebas de decodificación especulativa: los tres borradores incluidos permiten experimentar con configuraciones de `--spec-draft-n-max` y tipos de caché KV para medir el compromiso velocidad/calidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de calidad de cuantización y de velocidad de decodificación especulativa.

| Variante | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1736 | 36,5458 | +0,3304 | 0,0063 | 1,87 % | 95,8 % |
| Fidelity-48pc | 1569 | 36,9229 | +0,7075 | 0,0112 | 2,31 % | 94,4 % |
| Precision-42pc | 1378 | 36,6112 | +0,3958 | 0,0240 | 3,43 % | 91,9 % |
| Q6_K-imx (stock) | 1341 | 36,0955 | −0,1199 | 0,0412 | 4,58 % | 89,7 % |
| Q5_K_M-imx (stock) | 1194 | 36,9116 | +0,6962 | 0,0783 | 5,87 % | 86,1 % |
| Quality-36pc | 1193 | 35,5382 | −0,6772 | 0,0475 | 4,91 % | 88,3 % |
| Compact-33pc | 1100 | 35,0852 | −1,1301 | 0,0802 | 6,14 % | 85,3 % |
| Mini-30pc | 1008 | 35,8471 | −0,3683 | 0,1080 | 7,19 % | 82,8 % |
| IQ4_XS-imx (stock) | 971 | 37,6804 | +1,4651 | 0,2738 | 11,20 % | 74,8 % |
| Nano-27pc | 913 | 35,9161 | −0,2993 | 0,1804 | 9,08 % | 78,7 % |
| IQ3_M-imx (stock) | 848 | 53,2317 | +17,0163 | 0,5221 | 16,45 % | 65,7 % |
| Pico-24pc | 821 | 35,9624 | −0,2530 | 0,3312 | 12,26 % | 71,9 % |
| Femto-21pc | 728 | 42,4421 | +6,2267 | 0,5523 | 15,88 % | 65,3 % |

Rendimiento de los borradores especulativos (medido contra Fidelity-48pc, KV del borrador q8_0, build 12868, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB):

| Borrador | Módulo | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| dspark-Paretrix-Balanced (oficial) | 232 MiB | 136,1 t/s · ×1,40 | 132,3 t/s · ×1,65 |
| dspark-32K-Paretrix-Balanced | 259 MiB | 150,3 t/s · ×1,55 | 149,8 t/s · ×1,83 |
| dspark-lite-Paretrix-Balanced | 143 MiB | 146,0 t/s · ×1,49 | 147,8 t/s · ×1,79 |

## Requisitos de hardware

- VRAM estimada: entre 728 MiB y 1736 MiB para los pesos según variante; a ello se suma la caché KV del objetivo (recomendada en f16 mientras quepa) y el borrador (unos 143-259 MiB, con ventana de 512 tokens y caché KV en f16 de pocos MiB).
- GPU recomendadas: RTX 4060 de 8 GB es la plataforma de referencia de las mediciones; cualquier GPU consumer con 4-8 GB de VRAM puede alojar las variantes pequeñas. Para contextos largos con caché f16 se recomienda más VRAM.
- Cabe en GPU consumer: sí, en todas las variantes; las más ligeras (Femto-21pc, Pico-24pc, Nano-27pc) dejan margen amplio en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (llama-server) con un build que incluya soporte Spark2.5 y DSpark (PR #31372 hasta su integración upstream); la model card cita el build 12868. No se mencionan vLLM, TGI ni Ollama.
- Throughput medido: 132-150 t/s con decodificación especulativa según borrador y tipo de caché KV, sobre RTX 4060 8 GB y prefijo de 16.000 tokens.
- Nota de configuración: mantener la caché KV del objetivo en f16 mientras quepa; en caché cuantizada, cada bloque verificado reconvierte toda la caché, con coste creciente según el contexto. Más allá, `-ctk q8_0 -ctv q8_0` sigue siendo rentable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B-DSpark-Paretrix (este) | 1,7 B | 131.072 tokens | Apache 2.0 | GGUF | Cuantizaciones Paretrix con borradores DSpark; métricas de PPL/KLD publicadas |
| XHToken/Spark-X2.6-1.7B (base) | 1,7 B | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| XHToken/Spark-X2.6-1.7B-DSpark-GGUF | 1,7 B | no disponible | no disponible | GGUF | Cuantizaciones estándar del mismo base con borrador DSpark |

No se dispone de datos de benchmarks estándar ni de modelos comparables de otros desarrolladores en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado y probablemente sea limitado.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar la calidad del modelo base; las métricas publicadas miden fidelidad de cuantización, no capacidad.
- Riesgo de alucinación inherente a un modelo de 1,7 B parámetros; no se documentan medidas de mitigación.
- Las variantes de menor tamaño degradan la calidad de forma notable: Femto-21pc sube la PPL a 42,44 (ΔPPL +6,23) y Pico-24pc presenta KLD de 0,3312, muy superior a las variantes mayores.
- La decodificación especulativa requiere un build específico de llama.cpp (PR #31372) que puede no estar integrado en versiones estables; los archivos anteriores al 2026-12-01 provocaban un fallo del servidor por falta de `blk.0.attn_q_norm.weight`.
- La caché KV cuantizada penaliza el rendimiento en contextos largos por la reconversión completa en cada bloque verificado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base XHToken/Spark-X2.6-1.7B, no indicada en la información disponible.
- El repositorio tiene 0 likes y un autor individual; no hay evidencia de validación independiente de las métricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/Spark-X2.6-1.7B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Cuantizaciones GGUF del base con DSpark: https://huggingface.co/XHToken/Spark-X2.6-1.7B-DSpark-GGUF
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte Spark2.5 y DSpark: PR #31372 de llama.cpp
