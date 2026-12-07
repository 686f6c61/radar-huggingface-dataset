# Walkowicz/kairos-phronesis-2.0-maxi

## Resumen

Kairos Phronesis 2.0 Maxi es un modelo de decisión bilingüe (inglés y portugués de Brasil) construido por Walkowicz sobre el backbone IFM/K2-Horizon-7B, que según la model card cuenta con 9.000 millones de parámetros y una ventana de contexto de 512K tokens. El modelo se presenta como un "motor de decisión multimodal calibrado": no se limita a generar texto, sino que está afinado para emitir decisiones con probabilidades calibradas (baja Expected Calibration Error, ECE) y para abstenerse cuando la evidencia es insuficiente.

La relevancia técnica del modelo reside en su pipeline de alineamiento: una etapa de GRPO con RLVR (Reinforcement Learning with Verifiable Rewards) denominada Stage 2C, orientada a mejorar la calibración y la calidad de las decisiones, más proyectores multimodales que conectan un codificador de audio Whisper-large-v3-turbo (licencia MIT) y un codificador visual SigLIP2-SO400M (Apache-2.0) con el backbone de lenguaje. El resultado se distribuye en cuantizaciones GGUF generadas con imatrix en GPU, además de una referencia BF16 y artefactos auxiliares como temperaturas por bucket para calibración.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato GGUF y proyectores multimodales en safetensors, y está pensado para despliegues conversacionales y de toma de decisiones en entornos donde la calibración y la abstención controlada son más importantes que la generación creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone IFM/K2-Horizon-7B) con proyectores multimodales MLP para audio (Whisper-large-v3-turbo) y visión (SigLIP2-SO400M) |
| Parametros totales | 8.999.178.240 (9,00B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K tokens (según model card) |
| Tipos de cuantizacion | BF16, Q5_K_M, UD-Q3_K_XL (mezcla Q6_K/Q5_K/IQ4_XS/Q4_K/Q3_K); también MLX bf16, 8bit y 5bit según la model card |
| Idiomas soportados | inglés (en) y portugués de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal), safetensors (proyectores multimodales) |

## Arquitectura y entrenamiento

El modelo parte del backbone IFM/K2-Horizon-7B, un transformer decoder-only de 9.000 millones de parámetros con 512K de contexto según la model card. Sobre ese backbone se añaden proyectores multimodales de tipo MLP con escalado LayerNorm (factor 0,037) que conectan un codificador de audio Whisper-large-v3-turbo y un codificador visual SigLIP2-SO400M con rejilla de 13x13 (169 tokens por modalidad). Los proyectores se distribuyen en safetensors de 0,15 GB.

El alineamiento se realizó mediante GRPO con RLVR en una etapa denominada Stage 2C, orientada a la política de decisión y a la calibración. La model card menciona un conjunto de evaluación propio (DecisionBench, Gauntlet 2.0, Decision Index Probe) con verificación de fugas de datos (136.671 comprobaciones, 0 fugas). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases previas de SFT o DPO. Las cuantizaciones GGUF se generaron con imatrix en GPU, e incluyen una variante dinámica UD-Q3_K_XL que mezcla tipos de cuantización según la sensibilidad de cada tensor.

## Capacidades

- Generación de texto y razonamiento orientado a decisiones con calibración de probabilidades (temperaturas por bucket incluidas en `calibration.json`).
- Toma de decisiones con abstención explícita: la model card reporta un 100% de abstención correcta en casos de audio corrupto.
- Procesamiento multimodal de audio mediante el proyector Whisper-large-v3-turbo.
- Procesamiento multimodal de visión mediante el proyector SigLIP2-SO400M con rejilla 13x13.
- Capacidades bilingües inglés y portugués de Brasil, con evaluación específica en ambos idiomas.
- Alineamiento de política mediante GRPO + RLVR (etapa Stage 2C).
- Soporte de despliegue conversacional y compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Sistemas de decisión con abstención controlada: el modelo está afinado para emitir una decisión calibrada o abstenerse cuando la evidencia es insuficiente, lo que encaja en triaje de incidencias, clasificación de solicitudes o enrutamiento donde un falso positivo es costoso.
- Análisis de audio en portugués e inglés: gracias al proyector Whisper-large-v3-turbo, puede transcribir y decidir sobre contenido hablado, por ejemplo en atención telefónica o revisión de llamadas de soporte.
- Verificación visual en flujos bilingües: con el proyector SigLIP2 puede clasificar o decidir sobre imágenes (documentos escaneados, capturas, fotos de producto) en aplicaciones de back-office.
- Moderación y clasificación de contenido bilingüe: la calibración por bucket permite fijar umbrales de confianza y derivar casos dudosos a revisión humana.
- Asistentes conversacionales en portugués de Brasil: el modelo está evaluado específicamente en pt-BR, lo que lo hace adecuado para chatbots de atención al cliente en ese mercado.
- Evaluación de riesgo y scoring con confianza explícita: la ECE reportada (0,0202 en holdout) permite usar las probabilidades del modelo como señal cuantitativa en pipelines de decisión, no solo como texto generado.
- Despliegue en hardware modesto: la variante UD-Q3_K_XL (4,99 GB) permite ejecutar el modelo en GPUs de consumo o en Apple Silicon vía MLX, habilitando prototipos locales de sistemas de decisión.

## Benchmarks y rendimiento

Datos extraídos de la model card (no verificados de forma independiente):

| Benchmark | K2-Horizon-7B congelado | Maxi Stage 2C (PyTorch) | Maxi Q5_K_M (llama-server) | Maxi UD-Q3_K_XL (llama-server) |
|---|---:|---:|---:|---:|
| Locked Holdout (1.200 EN+PT-BR) | 58,92% (ECE 0,1106) | 83,17% (ECE 0,0202) | — | — |
| Gauntlet 2.0 (80 casos Mode-B) | — | 72/80 (90,00%) | 66/80 (82,50%) | 61/80 (76,25%) |
| Decision Index Probe (14 tareas) | 44,46 (2.800 ítems) | 63,57 (ECE 0,0496) | 66,44 (n=50) | 62,06 (n=50) |
| DecisionBench Macro (1.290 filas) | 66,05% (ECE 0,0807) | 70,47% (NLL 1,2292) | 68,76% | 67,44% |
| DecisionBench Full (23.900 filas) | — | — | 70,65% (ECE 0,0710) | — |
| Audio Decisions (80 ítems) | — | 52,50% (ECE 0,0510) | — | — |

Referencias citadas en la model card: `karpo-decision-31B` obtiene 75,05 en Decision Index Probe y `Bosun v3.1 1.7B` obtiene 84,90% en DecisionBench Full. La model card también reporta 77,91% de accuracy y ECE 0,0248 en 2.282 ítems retenidos con las temperaturas de calibración.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para UD-Q3_K_XL, 6,5 GB para Q5_K_M y 18 GB para BF16, según los tamaños de fichero publicados.
- GPU recomendadas: para BF16, A100 o H100 (o GPUs de 24 GB o más); para Q5_K_M, RTX 4090, RTX 3090 o A6000; para UD-Q3_K_XL, GPUs de 8 GB o más.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q5_K_M y UD-Q3_K_XL en tarjetas de 8-12 GB; BF16 requiere al menos 24 GB.
- Opciones de despliegue: llama.cpp / llama-server (evaluado en la model card), Ollama (se incluyen Modelfiles listos para usar), MLX en Apple Silicon (bf16, 8bit, 5bit) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Maxi | 9,00B | 512K | DecisionBench Full 70,65% (Q5_K_M); Holdout 83,17% (ECE 0,0202) | Apache-2.0 | GGUF, safetensors (proyectores), MLX |
| IFM/K2-Horizon-7B (base) | 9,00B | 512K | Holdout 58,92% (ECE 0,1106); DecisionBench Macro 66,05% | no disponible | no disponible |
| karpo-decision-31B | 31B (según nombre) | no disponible | Decision Index Probe 75,05 | no disponible | no disponible |
| Bosun v3.1 1.7B | 1,7B | no disponible | DecisionBench Full 84,90% | no disponible | no disponible |

La comparación con karpo-decision-31B y Bosun v3.1 1.7B procede únicamente de las referencias citadas en la model card; no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- Idiomas limitados a inglés y portugués de Brasil; no hay evidencia de rendimiento en castellano ni en otras lenguas.
- La model card reconoce limitaciones conocidas en el recuento de cajas de visión ("vision box") y en prompts de DecisionBench superiores a 12K tokens.
- El rendimiento en audio es moderado (52,50% en Audio Decisions), por lo que no debe usarse como sistema de transcripción o comprensión de audio de alta fiabilidad.
- Riesgo de alucinación inherente a los modelos generativos; la calibración reportada no elimina este riesgo, solo lo hace más medible.
- Los benchmarks son internos del autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- No se documentan sesgos demográficos, culturales o lingüísticos específicos; se recomienda auditoría propia antes de uso en producción.
- Aunque la licencia es Apache-2.0, los componentes multimodales tienen sus propias licencias (Whisper MIT, SigLIP2 Apache-2.0) que conviene revisar en despliegues comerciales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.
- No hay información sobre tool calling, razonamiento multi-paso ni modo thinking, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- BENCHMARK.md (referenciado en la model card, dentro del repo): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi/blob/main/BENCHMARK.md
- DATASET_CARD.md (referenciado en la model card, dentro del repo): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi/blob/main/DATASET_CARD.md
