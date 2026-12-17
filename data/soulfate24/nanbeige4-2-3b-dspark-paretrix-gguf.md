# Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix-GGUF

## Resumen

Nanbeige4.2-3B-DSpark-Paretrix-GGUF es un conjunto de cuantizaciones GGUF del modelo base Nanbeige4.3-3B, publicadas por el usuario Soulfate24 bajo el marco metodológico Paretrix Quantization Suite. El modelo subyacente es un transformer de aproximadamente 4.170 millones de parámetros con arquitectura "looped" (sus 22 capas se ejecutan dos veces), orientado a generación de texto, agentes y razonamiento en inglés y chino. La licencia es Apache 2.0.

El valor diferencial de esta publicación no está en el modelo base, sino en el proceso de cuantización: Paretrix planifica cada nivel de compresión (rung) mediante mediciones empíricas tensor a tensor contra los logits en BF16, usando un knapsack exacto para asignar tipos de cuantización donde el retorno en calidad es mayor. Se publican 9 niveles etiquetados (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, entre otros) con métricas de PPL, KLD, RMS Δp y top-p, además de un módulo draft DFlash2 cuantizado para decodificación especulativa.

Es relevante ahora porque demuestra una alternativa reproducible a la cuantización uniforme (Q4_K_M, Q5_K_M, etc.) en el ecosistema llama.cpp, con un nivel recomendado (Quality-36pc) que ocupa 2552 MiB en GPU y acelera la inferencia hasta ×2,70 con el draft DFlash2 en una RTX 4060 de 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (22 capas ejecutadas dos veces); detalles internos no disponibles |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; los benchmarks se midieron a ctx 4096×8 y el ejemplo de decodificación especulativa usa `-c 16384` |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K, Q4_K, IQ4_XS, IQ3_M, IQ2_M y niveles Paretrix híbridos (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original está en safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 4.170 millones de parámetros con una arquitectura peculiar: sus 22 capas se recorren dos veces por token ("looped model"), lo que implica que la caché KV se gestiona por pasada. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación destacable de esta publicación es el pipeline de cuantización Paretrix: parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), mueve cada clase de tensor individualmente a cada tipo de cuantización y mide la divergencia contra los logits BF16; con esas mediciones, un knapsack exacto planifica cada nivel y un duelo al régimen de veredicto (ctx 4096×8 sobre `wiki.test.raw`, build b13145 de llama.cpp) decide si el plan sustituye al campeón. Además se incluye un módulo draft DFlash2 cuantizado en modo Paretrix-Balanced para decodificación especulativa con `--spec-type draft-dflash`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y uso como agente (etiquetas `agent` en el modelo).
- Decodificación especulativa nativa mediante el draft DFlash2 incluido, con `--spec-draft-n-max 5`.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de plantilla de chat (los benchmarks se midieron con la plantilla de chat activada en cada prueba).
- Cuantizaciones híbridas con presupuesto de calidad configurable (desde 48pc hasta 24pc).
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo: el nivel Quality-36pc ocupa 2552 MiB en GPU (3073 MiB de archivo) y cabe en una RTX 4060 de 8 GB, lo que permite servir el modelo en local con llama-server sin necesidad de hardware profesional.
- Aceleración de inferencia con decodificación especulativa: el par Quality-36pc + draft DFlash2 alcanza 86,2 t/s (×2,70) con KV q8_0 y 54,0 t/s (×3,17) con KV q5_1 en una RTX 4060, útil para aplicaciones interactivas de baja latencia.
- Asistentes conversacionales en inglés y chino: el modelo está entrenado y etiquetado para ambos idiomas, por lo que sirve para chatbots bilingües con la plantilla de chat activada.
- Pipelines de agentes en local: la etiqueta `agent` y el soporte de llama.cpp permiten integrarlo en flujos de razonamiento multi-paso ejecutados en estaciones de trabajo sin GPU de datacenter.
- Selección de compromiso calidad/tamaño en producción: la tabla de niveles Paretrix (con PPL, KLD, RMS Δp y top-p) permite elegir el rung adecuado según la VRAM disponible, por ejemplo Nano-27pc (1968 MiB GPU) para entornos muy restringidos.
- Evaluación comparativa de métodos de cuantización: investigadores pueden reproducir las métricas KLD y top-p contra BF16 para estudiar el impacto de la cuantización híbrida frente a la uniforme.
- Inferencia parcial en GPU con offload a RAM: el par target+draft mantiene ×2,26 de speedup incluso con solo 16 capas en GPU y el resto en RAM (7,55 frente a 3,33 t/s).

## Benchmarks y rendimiento

Resultados de cuantización medidos por el autor contra logits BF16 (KV q8_0, ctx 4096×8, `wiki.test.raw`, build b13145):

| Nivel | GPU MiB | File MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 3708 | 4229 | 53,8109 | +2,1497 | 0,0414 | 3,25% | 94,7% |
| Fidelity-48pc | 3301 | 3822 | 53,3886 | +1,7273 | 0,0442 | 3,38% | 93,9% |
| Precision-42pc | 2954 | 3475 | 53,1055 | +1,4442 | 0,0562 | 4,00% | 92,7% |
| Q6_K-imx (stock) | 2863 | 3266 | 53,5718 | +1,9105 | 0,0799 | 4,27% | 92,2% |
| Quality-36pc (recomendado) | 2552 | 3073 | 52,5141 | +0,8528 | 0,0806 | 4,75% | 91,2% |
| Q5_K_M-imx (stock) | 2510 | 2849 | 52,9126 | +1,2514 | 0,1092 | 5,67% | 90,2% |
| Compact-33pc | 2345 | 2866 | 52,0400 | +0,3788 | 0,1100 | 5,87% | 89,4% |
| Mini-30pc | 2179 | 2700 | 52,6273 | +0,9660 | 0,1410 | 6,58% | 87,7% |
| IQ4_XS-imx (stock) | 2005 | 2268 | 53,5575 | +1,8962 | 0,2447 | 9,24% | 83,5% |
| Nano-27pc | 1968 | 2489 | 54,2526 | +2,5914 | 0,1866 | 7,91% | 84,5% |
| IQ3_M-imx (stock) | 1772 | 1985 | 46,0128† | −5,6485 | 0,5251 | 14,57% | 72,7% |
| Pico-24pc | 1758 | 2279 | 53,6768 | +2,0155 | 0,3197 | 11,14% | 77,0% |
| IQ2_M-imx (stock) | 1374 | 1587 | 73,1021 | +21,4409 | 0,9379 | 18,96% | 62,2% |

Rendimiento con decodificación especulativa (target Quality-36pc, draft DFlash2 Paretrix-Balanced, prefijo de 16.000 tokens, RTX 4060 8 GB):

| Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| DFlash2 oficial | 576 MiB | 86,2 t/s · ×2,70 | 54,0 t/s · ×3,17 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (offload completo en GPU, con embedding de entrada en CPU): entre 1374 MiB (IQ2_M) y 3708 MiB (Q8_0); el nivel recomendado Quality-36pc requiere 2552 MiB.
- GPU recomendadas: RTX 4060 de 8 GB es la referencia medida por el autor; cabe holgadamente en RTX 3060, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, todos los niveles desde Pico-24pc (1758 MiB) hasta Q8_0 (3708 MiB) caben en GPUs de 8 GB o más.
- Despliegue: llama.cpp (`llama-server`), con soporte de decodificación especulativa mediante `--spec-type draft-dflash`; etiquetado como `endpoints_compatible`. No se documentan opciones de vLLM, Ollama o TGI.
- Latencia y throughput: 86,2 t/s (×2,70) con KV q8_0 y 54,0 t/s (×3,17) con KV q5_1 en RTX 4060 8 GB; con 16 capas en GPU y el resto en RAM, ×2,26 (7,55 frente a 3,33 t/s).
- Nota de configuración: se recomienda explícitamente la caché KV q8_0; la q5_1 duplica el KLD de un nivel (Precision-42pc: 0,0655 con q8_0 frente a 0,1263 con q5_1) y además es más lenta.
- Comando de ejemplo: `llama-server -m model-Paretrix-Quality-36pc.gguf -md dflash-Paretrix-Balanced.gguf --spec-type draft-dflash --spec-draft-n-max 5 -ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

El autor compara directamente sus niveles Paretrix con las cuantizaciones uniformes estándar del mismo modelo base (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx). En esa comparación interna, Quality-36pc (2552 MiB GPU) ofrece KLD 0,0806 y top-p 91,2%, frente a Q6_K-imx (2863 MiB, KLD 0,0799, top-p 92,2%) y Q5_K_M-imx (2510 MiB, KLD 0,1092, top-p 90,2%).

| Alternativa | GPU MiB | KLD | top-p | Licencia |
|---|---:|---:|---:|---|
| Quality-36pc (este repo) | 2552 | 0,0806 | 91,2% | Apache 2.0 |
| Q6_K-imx (stock) | 2863 | 0,0799 | 92,2% | Apache 2.0 |
| Q5_K_M-imx (stock) | 2510 | 0,1092 | 90,2% | Apache 2.0 |
| IQ4_XS-imx (stock) | 2005 | 0,2447 | 83,5% | Apache 2.0 |

No se dispone de comparativas con modelos de terceros de tamaño similar (por ejemplo, otros modelos de 3B) en la información proporcionada.

## Limitaciones y advertencias

- El modelo base solo soporta inglés y chino; no se documenta soporte multilingüe adicional.
- El Q8_0 del modelo base ya presenta un KLD de 0,0414 frente a una mediana de catálogo de 0,003 según el autor; esa divergencia adicional está en las colas de las distribuciones y la heredan todos los niveles.
- El nivel IQ3_M-imx (stock) muestra una PPL anómala (46,0128†, ΔPPL −5,6485) que el autor marca con daga; conviene evitar ese nivel sin verificar.
- La arquitectura "looped" ejecuta las 22 capas dos veces con una caché por pasada, lo que obliga a usar KV q8_0; con q5_1 el KLD se duplica y el rendimiento empeora.
- La cuantización IQ2_M (stock) degrada gravemente la calidad (PPL 73,10, KLD 0,94, top-p 62,2%).
- El repositorio ocupa 92,7 GB por incluir todos los niveles y el draft; la descarga completa no es necesaria para usar un único nivel.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas concretas no está verificada más allá de las métricas de divergencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de 3B, la fiabilidad en razonamiento complejo es limitada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el draft deben cumplir también sus propias condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Nanbeige4.2-3B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Draft DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
