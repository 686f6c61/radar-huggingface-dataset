# Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF

## Resumen

MiniCPM5-2B-DSpark-Paretrix-GGUF es una distribución de cuantizaciones GGUF del modelo MiniCPM5-2B de OpenBMB, publicada por el usuario Soulfate24 bajo el paraguas de su suite Paretrix. El modelo base es un transformer denso de 2.516.756.480 parámetros (2,5B) orientado a generación de texto, contexto largo, tool calling y despliegue en dispositivo (edge-ai), con licencia Apache 2.0. Esta ficha cubre específicamente la variante cuantizada, no el modelo original en BF16.

La aportación de este repositorio no es un nuevo modelo, sino un conjunto de cuantizaciones planificadas de forma empírica: en lugar de aplicar un único bitwidth uniforme a toda la red, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización contra los logits en BF16 y resuelve un problema de mochila (knapsack) para asignar el presupuesto de bits donde mayor retorno tiene. El resultado son niveles ("rungs") con nombres como Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc y Femto-21pc, cada uno con su tamaño en MiB, perplejidad (PPL), divergencia KL (KLD) y tasa de acierto top-p documentados.

El repositorio incluye además el módulo draft oficial DSpark cuantizado (217 MiB), pensado para decodificación especulativa con llama.cpp: según la model card, sobre el nivel Mini-30pc se miden 149,9 t/s con factor ×2,05 usando KV q8_0 y 139,9 t/s con ×2,52 usando KV q5_1, en una RTX 4060 de 8 GB con un prefijo de 16.000 tokens. Es relevante ahora porque permite ejecutar un modelo de 2,5B con contexto largo y tool calling en GPUs de consumo, con un compromiso calidad/tamaño medido y no estimado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia MiniCPM5, tag "llama" en el repo); detalles internos no disponibles |
| Parametros totales | 2.516.756.480 (2,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks del draft se midieron con `-c 16384` y prefijo de 16.000 tokens, y el repo se etiqueta como "long-context" |
| Tipos de cuantizacion | GGUF híbridos Paretrix (Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc) más referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx; draft en Paretrix-Balanced |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de 2,5B parámetros. La model card del repositorio cuantizado no detalla la arquitectura interna (número de capas, dimensiones, tipo de atención ni si incorpora atención lineal o híbrida), por lo que esos datos deben consultarse en la ficha del modelo original de OpenBMB. Los tags del repositorio incluyen "llama" y "minicpm5", lo que sugiere compatibilidad con el ecosistema llama.cpp.

Los datos de entrenamiento declarados en los metadatos son los conjuntos de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de SFT y RL sugiere etapas de ajuste supervisado y aprendizaje por refuerzo, y los conjuntos específicos de agente y código apuntan a un entrenamiento orientado a tool calling y generación de código. No se especifica el número de tokens de entrenamiento ni la composición porcentual del dataset.

La innovación técnica de este repositorio es la metodología Paretrix: se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), se mueve cada clase de tensor de forma aislada a cada tipo de cuantización y se mide contra los logits BF16; con esas celdas se planifica cada nivel mediante knapsack exacto y un duelo en el régimen de veredicto (contexto 4096) decide si el plan sustituye al campeón. La suite declara 27 dominaciones estrictas de Pareto y usa llama.cpp build 12420 para los benchmarks de la suite, mientras que las pruebas del draft usan build 13024.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Contexto largo: el repositorio se etiqueta como "long-context" y las pruebas del draft emplean prefijos de 16.000 tokens.
- Tool calling y function calling, respaldado por los datasets UltraData-SFT-Agent-2609 y UltraData-RL-2609.
- Razonamiento de varios pasos y uso como modelo objetivo en pipelines de agentes.
- Generación de código y matemáticas, con datasets específicos UltraData-Code y UltraData-Math.
- Decodificación especulativa mediante el módulo draft DSpark, con parámetros `--spec-type draft-dspark` y `--spec-draft-n-max 5`.
- Multilingüe limitado a inglés y chino.
- Despliegue en dispositivo y edge-ai, con niveles de cuantización desde 1.071 MiB hasta 2.309 MiB.
- Compatibilidad con endpoints (tag "endpoints_compatible") y con llama.cpp.

## Casos de uso

- Asistente local en portátil o mini-PC: usar el nivel Mini-30pc (1.484 MiB) o Nano-27pc (1.348 MiB) con llama.cpp u Ollama para un chatbot privado sin conexión, manteniendo una PPL de 12,31 y 12,44 respectivamente frente a 11,97 del Q8_0.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y tool calling para consultar sistemas de tickets o bases de conocimiento, con el nivel Quality-36pc (1.758 MiB) como compromiso entre huella y fidelidad (KLD 0,0106).
- Agentes de automatización de tareas: integrado en un orquestador que expone funciones mediante function calling, aprovechando los datos de entrenamiento orientados a agente; el nivel Precision-42pc (2.032 MiB) reduce la degradación en tareas de formato estructurado.
- Generación de código en pipelines de CI/CD: el modelo puede redactar parches o tests unitarios en un runner con GPU modesta, usando Compact-33pc (1.621 MiB) para minimizar el coste de memoria por instancia.
- Servicio de inferencia de baja latencia en GPU de consumo: con el draft DSpark y el nivel Mini-30pc se alcanzan 149,9 t/s (×2,05) con KV q8_0 en una RTX 4060 de 8 GB, adecuado para prototipos y demos interactivas.
- Extracción de información y resumen de documentos largos: el contexto extendido y el nivel Fidelity-48pc (2.309 MiB, KLD 0,0025) permiten procesar actas, informes o hilos de correo manteniendo una fidelidad cercana al Q8_0.
- Evaluación comparativa de cuantizaciones: investigadores pueden reproducir la tabla PPL/KLD/top-p del repositorio para estudiar el compromiso calidad-tamaño en modelos pequeños, usando los niveles como puntos de referencia calibrados.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (PPL, ΔPPL, KLD, RMS Δp y top-p) medidas contra los logits BF16, no benchmarks de tareas estándar como MMLU o HumanEval.

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 2556 | 11,9747 | +0,0145 | 0,0015 | 1,02% | 97,8% |
| Fidelity-48pc | 2309 | 11,9815 | +0,0213 | 0,0025 | 1,29% | 97,3% |
| Precision-42pc | 2032 | 11,9826 | +0,0224 | 0,0043 | 1,70% | 96,5% |
| Q6_K-imx (stock) | 1974 | 12,0129 | +0,0526 | 0,0059 | 1,92% | 95,8% |
| Quality-36pc | 1758 | 12,0520 | +0,0918 | 0,0106 | 2,61% | 94,5% |
| Q5_K_M-imx (stock) | 1724 | 12,1174 | +0,1571 | 0,0171 | 3,41% | 93,3% |
| Compact-33pc | 1621 | 12,1503 | +0,1901 | 0,0169 | 3,38% | 93,2% |
| Mini-30pc | 1484 | 12,3077 | +0,3474 | 0,0342 | 4,77% | 90,9% |
| IQ4_XS-imx (stock) | 1358 | 12,4567 | +0,4965 | 0,0712 | 6,72% | 87,0% |
| Nano-27pc | 1348 | 12,4412 | +0,4810 | 0,0521 | 5,88% | 88,9% |
| Pico-24pc | 1210 | 12,7422 | +0,7820 | 0,0957 | 7,82% | 84,7% |
| IQ3_M-imx (stock) | 1169 | 13,9382 | +1,9779 | 0,2027 | 11,87% | 78,5% |
| Femto-21pc | 1071 | 14,1412 | +2,1810 | 0,2043 | 11,80% | 77,0% |

Rendimiento del draft DSpark contra el objetivo Mini-30pc:

| Objetivo | Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---|---|---:|---:|
| MiniCPM5-2B Mini-30pc | draft oficial | 217 MiB | 149,9 t/s · ×2,05 | 139,9 t/s · ×2,52 |

Medido en RTX 4060 de 8 GB, build 13024, prefijo de 16.000 tokens, plantilla de chat en cada prueba, `--spec-draft-n-max 5`, media de dos barridos.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~1,1 GB (Femto-21pc, 1.071 MiB) hasta ~2,3 GB (Fidelity-48pc, 2.309 MiB) para los pesos; hay que sumar la caché KV, que crece con el contexto (las pruebas usan `-c 16384`).
- Cabe en cualquier GPU de consumo con 4 GB o más; con 8 GB (RTX 4060, RTX 3070, RTX 4060 Ti) se puede usar el nivel Mini-30pc con draft y contexto de 16.000 tokens.
- GPU recomendadas: RTX 4060 8 GB (medición oficial del draft), RTX 3060 12 GB, RTX 4090 para mayor throughput; A100/H100 no son necesarias para este tamaño.
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (convirtiendo el GGUF), y cualquier runtime compatible con GGUF; el repo declara compatibilidad con endpoints.
- Latencia y throughput: 149,9 t/s con draft y KV q8_0, 139,9 t/s con KV q5_1 sobre Mini-30pc en RTX 4060; no se documenta el throughput sin draft ni en otras GPU.
- Comando de referencia: `llama-server -m model-Paretrix-Mini-30pc.gguf -md dspark-Paretrix-Balanced.gguf --spec-type draft-dspark --spec-draft-n-max 5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-DSpark-Paretrix-GGUF | 2,5B | no disponible (etiquetado long-context) | Apache 2.0 | GGUF | Cuantizaciones híbridas medidas con PPL/KLD; draft especulativo incluido |
| openbmb/MiniCPM5-2B (base) | 2,5B | no disponible | Apache 2.0 | safetensors | Modelo original en BF16, referencia de calidad |
| openbmb/MiniCPM5-2B-DSpark | 2,5B + draft | no disponible | Apache 2.0 | safetensors | Draft oficial sin cuantizar |
| Cuantizaciones GGUF uniformes (Q4_K_M, Q5_K_M, IQ4_XS) | 2,5B | igual al base | Apache 2.0 | GGUF | Referencia estándar; la tabla del repo las usa como línea base |

No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B/3B) en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Las cuantizaciones agresivas (Pico-24pc, Femto-21pc) degradan notablemente la fidelidad: KLD de 0,0957 y 0,2043 frente a 0,0015 del Q8_0, y top-p de 84,7% y 77,0%.
- El nivel Femto-21pc tiene una PPL de 14,14 frente a 11,97 del Q8_0 (+2,18), lo que puede traducirse en errores factuales y de formato en producción.
- Riesgo de alucinación inherente a un modelo de 2,5B; no se documentan evaluaciones de factualidad ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una cuantización de terceros: conviene verificar la licencia y los términos del modelo base y del draft en sus fichas originales.
- El soporte de tool calling depende de la plantilla de chat y del runtime; no se documentan tasas de éxito en function calling.
- Los benchmarks de la model card son de fidelidad de cuantización (PPL/KLD), no de tareas; no deben interpretarse como rendimiento en MMLU o HumanEval.
- El rendimiento del draft está medido en una única configuración (RTX 4060 8 GB, build 13024, 16.000 tokens); en otros contextos o hardware los factores de aceleración pueden variar.
- El repositorio tiene un tamaño de 44,6 GB por acumular todos los niveles; descargar solo el GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Draft oficial: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper, blog o demo adicionales: no disponible
