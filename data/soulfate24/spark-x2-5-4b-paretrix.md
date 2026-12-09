# Soulfate24/Spark-X2.5-4B-Paretrix

## Resumen

Spark-X2.5-4B-Paretrix es un conjunto de cuantizaciones GGUF del modelo XHToken/Spark-X2.6-4B, un transformer de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) publicado por el usuario Soulfate24 bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una reconstrucción cuantizada del modelo base mediante la suite Paretrix, un método empírico de cuantización consciente de las activaciones que planifica cada nivel de compresión a partir de mediciones reales de la respuesta del modelo a cada tipo de cuantización, en lugar de aplicar una familia de bits uniforme a toda la red.

El resultado es una escalera de variantes que van desde Q8_0 (4172 MiB) hasta Femto-21pc (1747 MiB), cada una planificada para ocupar un punto no dominado en el frente de Pareto entre tamaño, perplejidad y divergencia KL. El paquete incluye además dos borradores de decodificación especulativa (DSpark), uno oficial y otro reconstruido y podado a 32K tokens, que permiten acelerar la inferencia entre 1,7 y 2,3 veces según el tipo de caché KV.

La relevancia actual del modelo radica en su enfoque de cuantización: demuestra que es posible obtener variantes de 2,6 GB con una degradación de perplejidad de solo +0,28 respecto a Q8_0, superando en la práctica a cuantizaciones estándar como Q5_K_M-imx en calidad por tamaño. Está pensado para despliegue local en llama.cpp con soporte de decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de la arquitectura base no disponibles; el modelo base es XHToken/Spark-X2.6-4B) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los borradores Lite se entrenan sobre 32.768 tokens) |
| Tipos de cuantizacion | GGUF: Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Q5_K_M-imx, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, Pico-24pc, IQ3_M-imx, Femto-21pc |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo base) y GGUF (cuantizaciones Paretrix) |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.6-4B es un transformer de aproximadamente 4,1 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO. Los tags del repositorio incluyen "agent", "conversational" y "sparkx2_5", lo que sugiere un ajuste orientado a uso conversacional y de agentes, pero no se aportan datos cuantitativos sobre el proceso de alineamiento.

La innovación técnica principal de esta ficha no está en el entrenamiento sino en la cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y mueve cada clase de tensor de forma aislada a cada tipo de cuantización, midiendo la respuesta contra los logits en BF16. Con esas celdas de medición, un problema de mochila exacto planifica cada nivel, y un duelo en el régimen de veredicto (contexto 4096×8) decide si el plan sustituye al campeón. El paquete incluye además borradores DSpark para decodificación especulativa: el borrador oficial y una reconstrucción Lite con las capas oficiales podadas, dotadas de una readout propia sobre los 32.768 tokens más frecuentes (d2t) y reentrenadas, que mantiene la aceleración del oficial con la mitad de MiB (209 MiB frente a 415 MiB).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Orientación a uso como agente, según los tags del repositorio ("agent", "conversational").
- Decodificación especulativa mediante borradores DSpark, con aceleración medida de ×1,72 a ×2,31 según caché KV.
- Compatibilidad con llama.cpp y con la librería transformers.
- Soporte de cuantización híbrida por clases de tensor (imatrix, Pareto).
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local en GPU de consumo: la variante Compact-33pc (2648 MiB) cabe en una RTX 4060 de 8 GB junto con el borrador Lite (209 MiB) y la caché KV, permitiendo inferencia a más de 100 t/s con decodificación especulativa.
- Asistentes conversacionales en inglés o chino: el modelo está ajustado para diálogo multi-turno y puede servir en aplicaciones de chat donde el contexto no exceda la ventana del modelo base.
- Aceleración de pipelines de inferencia existentes: los borradores DSpark pueden acoplarse a un servidor llama.cpp mediante `--spec-type draft-dspark` para reducir la latencia por token en producción.
- Evaluación de técnicas de cuantización: la escalera de 13 niveles con métricas de PPL, KLD y RMS Δp publicadas sirve como referencia para investigadores que comparen métodos de compresión.
- Prototipado de agentes en entornos con recursos limitados: el tamaño reducido de las variantes Nano-27pc (2200 MiB) y Pico-24pc (1976 MiB) permite ejecutar el modelo en portátiles o equipos sin GPU dedicada mediante llama.cpp.
- Investigación sobre decodificación especulativa: el par objetivo-borrador con métricas de velocidad y módulo permite reproducir experimentos de draft pruning y readout sobre subconjuntos de vocabulario.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de cuantización (perplejidad, divergencia KL, RMS Δp y top-p) medidas contra los logits en BF16, no a benchmarks de tareas estándar como MMLU o HumanEval.

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4172 | 14,9008 | +0,1397 | 0,0037 | 1,43% | 97,7% |
| Fidelity-48pc | 3770 | 14,8181 | +0,0570 | 0,0067 | 1,97% | 96,7% |
| Precision-42pc | 3320 | 14,9739 | +0,2128 | 0,0113 | 2,63% | 95,9% |
| Q6_K-imx (stock) | 3223 | 14,8588 | +0,0977 | 0,0147 | 3,07% | 95,2% |
| Quality-36pc | 2871 | 15,2463 | +0,4852 | 0,0263 | 4,05% | 93,2% |
| Q5_K_M-imx (stock) | 2840 | 15,9322 | +1,1711 | 0,0526 | 5,48% | 90,5% |
| Compact-33pc | 2648 | 15,0401 | +0,2790 | 0,0435 | 5,07% | 91,0% |
| Mini-30pc | 2425 | 14,9293 | +0,1682 | 0,0742 | 6,54% | 87,9% |
| IQ4_XS-imx (stock) | 2266 | 14,9546 | +0,1935 | 0,1194 | 8,15% | 85,2% |
| Nano-27pc | 2200 | 15,2016 | +0,4405 | 0,0995 | 7,60% | 86,0% |
| Pico-24pc | 1976 | 14,9354 | +0,1743 | 0,2012 | 11,02% | 80,2% |
| IQ3_M-imx (stock) | 1949 | 19,8151 | +5,0540 | 0,4533 | 16,82% | 72,3% |
| Femto-21pc | 1747 | 15,4887 | +0,7276 | 0,3634 | 14,64% | 74,3% |

Rendimiento de decodificación especulativa medido sobre Compact-33pc con RTX 4060 de 8 GB, build 13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`:

| Objetivo | Borrador | Módulo | KV q8_0 | KV q5_1 |
|---|---|---:|---|---|
| Compact-33pc | oficial | 415 MiB | 97,6 t/s · ×1,74 | 100,2 t/s · ×2,31 |
| Compact-33pc | draft-lite32K | 209 MiB | 97,6 t/s · ×1,72 | 101,3 t/s · ×2,30 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1747 MiB (Femto-21pc) y 4172 MiB (Q8_0) solo para pesos, más la caché KV según contexto y tipo (q8_0 o q5_1).
- GPU recomendadas: RTX 4060 de 8 GB se usa como referencia en las mediciones del autor para Compact-33pc con borrador; variantes mayores como Q8_0 o Fidelity-48pc requieren al menos 6-8 GB libres. Para despliegues con contexto largo o lotes mayores se recomiendan GPUs de 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, todas las variantes hasta Q8_0 caben en GPUs de 8 GB o superiores; las variantes Compact-33pc y menores caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Spark2.5 y DSpark (PR #31372 hasta su integración upstream); el modelo base es compatible con transformers.
- Latencia y throughput: 97,6 t/s sin especulación y hasta 101,3 t/s con borrador Lite y KV q5_1 sobre RTX 4060 de 8 GB, con aceleraciones de ×1,72 a ×2,31.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Spark-X2.5-4B-Paretrix (Compact-33pc) | 4,1B | no disponible | Apache 2.0 | GGUF | PPL 15,04; 2648 MiB; soporte de draft DSpark |
| Spark-X2.6-4B (base) | 4,1B | no disponible | no disponible | safetensors/GGUF | Modelo original sin cuantización Paretrix |
| Cuantizaciones estándar del mismo modelo (Q5_K_M-imx) | 4,1B | no disponible | Apache 2.0 | GGUF | PPL 15,93; 2840 MiB; sin planificación Pareto |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- La información proporcionada no documenta sesgos conocidos del modelo base; al estar entrenado principalmente en inglés y chino, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de 4B parámetros; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto del modelo base no se especifica en la información disponible, lo que impide garantizar ventanas largas en producción.
- Las variantes de menor tamaño (Femto-21pc, Pico-24pc, Nano-27pc) presentan divergencias KL y RMS Δp elevadas (hasta 14,64% y 0,3634 en Femto-21pc), con degradación notable de la distribución de salida.
- El soporte de decodificación especulativa requiere una build de llama.cpp con el PR #31372 o posterior; las builds anteriores ignoran la clave `dflash.backbone = spark2_5` y pueden fallar al cargar el borrador.
- Los borradores anteriores al 2026-12-01 provocaban un fallo del servidor por `blk.0.attn_q_norm.weight` no encontrado; deben usarse los archivos re-subidos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base XHToken/Spark-X2.6-4B, no indicada en la información disponible.

## Enlaces

- [Hugging Face: Soulfate24/Spark-X2.5-4B-Paretrix](https://huggingface.co/Soulfate24/Spark-X2.5-4B-Paretrix)
- [Modelo base: XHToken/Spark-X2.6-4B](https://huggingface.co/XHToken/Spark-X2.6-4B)
- [Borrador DSpark: XHToken/Spark-X2.6-4B-DSpark-GGUF](https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF)
- [Paretrix Quantization Suite](https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [PR #31372 de llama.cpp (soporte Spark2.5 y DSpark)](https://github.com/ggml-org/llama.cpp/pull/31372)
