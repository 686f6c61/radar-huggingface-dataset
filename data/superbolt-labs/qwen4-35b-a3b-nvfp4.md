# superbolt-labs/Qwen4-35B-A3B-NVFP4

## Resumen

`superbolt-labs/Qwen4-35B-A3B-NVFP4` es un repositorio de cuantizaciones de precisión reducida (MXFP8 y NVFP4) publicadas por SuperBolt Labs. A pesar del nombre del repositorio, la model card indica de forma explícita que el modelo base es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un transformer denso de 42 capas, y que la relación con ese checkpoint es de cuantización. El identificador del repo y el contenido de la ficha no son coherentes entre sí, por lo que conviene tratar la denominación "Qwen4-35B-A3B" como no verificada.

El objetivo del trabajo es ofrecer checkpoints en formato ModelOpt / Compressed-Tensors (FP8 MXFP8 y NVFP4) listos para Hyperflare, vLLM y SGLang sobre hardware Blackwell, con asignación de precisión por tensor en lugar de compresión uniforme. Para ello se aplica un perfilado estático y por forward hooks denominado Model X-Ray (643 tensores 2D escaneados, 32 outliers de alta curtosis) combinado con una matriz de importancia autocalibrada on-policy de 120 chunks en GPU.

La relevancia práctica es la reducción de huella de memoria con pérdida de calidad medida: la variante por defecto `SB-Q5_K_XL` ocupa 6,21 GiB con un KLD medio de 0,01896 y un 96,00 % de acuerdo Top-1 frente a los logits BF16 de referencia, lo que permite ejecutar el modelo en GPU de consumo de 16-24 GB con contexto largo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 42 capas (segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible de forma explicita; la tabla de hardware reporta ventanas maximas de KV de hasta 475K tokens en 32 GB con KV Q4_0 |
| Tipos de cuantizacion | MXFP8 y NVFP4 (ModelOpt / Compressed-Tensors); variantes adicionales tipo GGUF: SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL, SB-IQ2_XXS, SB-IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, compressed-tensors); variantes GGUF listadas en la matriz de cuantizacion |

## Arquitectura y entrenamiento

El checkpoint base es un transformer denso de 42 capas según la model card; no se documenta el número de parámetros totales ni la composición del dataset de entrenamiento original, ni si hubo fases de RLHF o DPO. El trabajo de SuperBolt Labs no reentrena el modelo: produce checkpoints cuantizados en MXFP8 y NVFP4 mediante ModelOpt y Compressed-Tensors.

La innovación técnica está en la asignación no uniforme de precisión. El perfilado Model X-Ray escanea 643 tensores de peso 2D, identifica 32 tensores outlier y promueve un nivel de precisión los bloques sensibles `[0, 1, 8, 9, 22, 23]`. Los anclajes de precisión mantienen `token_embd` / tablas Engram en BF16 y elevan dinámicamente proyecciones sensibles de atención y estado. La calibración combina rollouts auténticos del modelo con un corpus multidominio disjunto verificado por SHA-256 para construir una matriz de importancia de 120 chunks en GPU, evitando deriva de calibración. La verificación se realiza con divergencia KL forward en FP64 sobre vocabulario completo y acuerdo Top-1 frente a los logits BF16 nativos, en cinco dominios disjuntos (`coding`, `chat`, `long_context`, `math`, `tool_use`) con 8 chunks por dominio. Los bloques MTP / NextN especulativos quedan bloqueados en un nivel mínimo `Q4_K` (en esta build la lista de bloques bloqueados aparece como `None`).

## Capacidades

- Generación de texto en modo decoder-only con pipeline `text-generation`.
- Razonamiento, código, matemáticas y uso de herramientas: los dominios de verificación KLD cubren explícitamente `coding`, `math` y `tool_use`, lo que indica que el modelo base está orientado a esas tareas.
- Contexto largo: la tabla de ajuste de hardware contempla escenarios de "128K Agents" y ventanas KV de hasta 475K tokens con KV en Q4_0 sobre 32 GB.
- Despliegue compatible con vLLM, SGLang y Hyperflare, con soporte declarado para hardware Blackwell (NVFP4 / MXFP8).
- Capacidades multilingües: no disponible (el campo de idiomas del repo está vacío).
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con KV en Q8_0 o Q4_0 el modelo admite ventanas de 74K a 475K tokens según VRAM, suficiente para conversaciones multi-turno con historial extenso y recuperación de documentos.
- Generación de código en producción: el dominio `coding` se verifica con KLD de 0,0135 en `SB-Q5_K_XL` y 0,0021 en `SB-Q8_0`, y el soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión, parcheo y generación de tests.
- Agentes multi-paso con 128K de contexto: la tabla de hardware indica que en 32 GB con KV Q4_0 caben hasta 3 agentes concurrentes con `SB-Q8_0`, lo que hace viable orquestación de agentes en una sola GPU.
- Asistente matemático y de razonamiento: el dominio `math` mantiene KLD de 0,0099 en `SB-Q5_K_XL`, adecuado para resolución de problemas con verificación de pasos.
- Despliegue en estación de trabajo con RTX 4090 o RTX 3090 (24 GB): `SB-Q8_0` (8,04 GiB) deja margen para KV BF16 de 86K tokens o KV Q8_0 de 162K, útil para chat interactivo con contexto de 32K y RAG.
- Servidor de inferencia con vLLM o SGLang sobre Blackwell: los checkpoints NVFP4/MXFP8 aprovechan las unidades de precisión reducida de esa generación, reduciendo el coste por token en cargas de alto throughput.
- Evaluación de robustez de cuantización: la matriz de KLD por dominio permite a un equipo de investigación elegir el nivel de compresión (PLATINUM, GOLD, SILVER, EXTREME) según el presupuesto de calidad y memoria.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval ni GSM8K; publica métricas de fidelidad de cuantización (KLD forward en FP64 y acuerdo Top-1) frente a los logits BF16 del modelo base.

| Variante | Tamano | Coding KLD | Chat KLD | Long Ctx KLD | Math KLD | Tool KLD | Mean KLD | Top-1 | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `SB-Q8_0` | 8,04 GiB | 0,0021 | 0,0072 | 0,0086 | 0,0031 | 0,0020 | 0,00459 | 98,34 % | PLATINUM |
| `SB-Q6_K_XL` | 6,75 GiB | 0,0039 | 0,0108 | 0,0154 | 0,0044 | 0,0046 | 0,00782 | 97,53 % | PLATINUM |
| `SB-Q5_K_XL` (por defecto) | 6,21 GiB | 0,0135 | 0,0292 | 0,0315 | 0,0099 | 0,0107 | 0,01896 | 96,00 % | PLATINUM |
| `SB-Q4_K_XL` | 5,86 GiB | 0,0302 | 0,0613 | 0,0707 | 0,0285 | 0,0356 | 0,04525 | 93,76 % | GOLD |
| `SB-IQ4_XS` | 5,62 GiB | 0,0456 | 0,0804 | 0,1120 | 0,0409 | 0,0515 | 0,06606 | 92,25 % | SILVER |
| `SB-Q3_K_XL` | 5,40 GiB | 0,3459 | 0,6103 | 0,7776 | 0,3141 | 0,3353 | 0,47662 | 79,34 % | EXTREME |
| `SB-IQ3_XXS` | 4,80 GiB | 0,2193 | 0,3293 | 0,4049 | 0,1579 | 0,2064 | 0,26355 | 84,38 % | EXTREME |
| `SB-Q2_K_XL` | 4,97 GiB | 0,3589 | 0,6500 | 0,7692 | 0,3025 | 0,4566 | 0,50745 | 78,42 % | EXTREME |
| `SB-IQ2_XXS` | 4,30 GiB | 1,0104 | 1,7011 | 2,3488 | 0,8373 | 1,1403 | 1,40759 | 64,11 % | EXTREME |
| `SB-IQ1_M` | 4,19 GiB | 1,5206 | 2,4456 | 3,2888 | 1,2439 | 1,5698 | 2,01376 | 55,36 % | EXTREME |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: de 4,19 GiB (`SB-IQ1_M`, calidad degradada) a 8,04 GiB (`SB-Q8_0`) solo en pesos; hay que sumar la caché KV.
- GPU de consumo: cabe en RTX 4080 / 5080 de 16 GB con `SB-Q8_0` y KV Q8_0 (74K tokens) o KV Q4_0 (140K tokens); en RTX 3090 / 4090 de 24 GB, KV BF16 de 86K o Q8_0 de 162K; en RTX 5090 de 32 GB, KV BF16 de 133K, Q8_0 de 251K o Q4_0 de 475K.
- Mac de memoria unificada: 16 GB y 32 GB aparecen en la tabla de ajuste con los mismos perfiles de ventana que las GPU equivalentes.
- GPU de centro de datos: no se detallan modelos concretos (A100, H100) en la información disponible; el repositorio declara compatibilidad con hardware Blackwell para los formatos NVFP4 / MXFP8.
- Opciones de despliegue: vLLM, SGLang, Hyperflare y la librería `transformers` con `compressed-tensors`; las variantes GGUF de la matriz no declaran runtime explícito en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `superbolt-labs/Qwen4-35B-A3B-NVFP4` (build sobre Nemotron-3.5-Bolt-E4B) | no disponible (base denso de 42 capas) | no disponible; ventanas KV de hasta 475K en 32 GB con KV Q4_0 | KLD medio 0,01896 y Top-1 96,00 % en `SB-Q5_K_XL` frente a BF16 | apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` | no disponible | no disponible | referencia BF16 de la comparación KLD | no disponible en la información proporcionada | Hugging Face (modelo base citado) |
| Otras builds cuantizadas de SuperBolt para el mismo base (`SB-Q8_0`, `SB-Q4_K_XL`, etc.) | mismas que el base | mismas | 98,34 % Top-1 en `SB-Q8_0`; 93,76 % en `SB-Q4_K_XL` | apache-2.0 | incluidas en la matriz de cuantización de este repo |

No se dispone de datos de modelos alternativos de terceros en la información proporcionada, por lo que la comparativa se limita a las variantes del propio repositorio y a su modelo base.

## Limitaciones y advertencias

- Incoherencia de nomenclatura: el ID del repositorio menciona "Qwen4-35B-A3B" (que sugiere un MoE de 35B con 3B activos), pero la model card describe un modelo denso de 42 capas derivado de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. Verificar el checkpoint antes de usarlo en producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo de 0,0 GB, lo que sugiere pesos no subidos o repo incompleto. Los enlaces a imágenes y plots apuntan a rutas `assets/` que pueden no estar presentes.
- Las variantes por debajo de `SB-Q4_K_XL` degradan la fidelidad de forma acusada: `SB-Q3_K_XL`, `SB-Q2_K_XL`, `SB-IQ2_XXS` y `SB-IQ1_M` caen por debajo del 80 % de Top-1 y no son aptas para tareas sensibles a exactitud.
- La verificación KLD se realiza sobre 8 chunks por dominio (40 chunks en total); es una muestra limitada y no sustituye a una evaluación de tareas completa.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación para este checkpoint.
- Idiomas soportados no declarados; no asumir cobertura multilingüe sin evaluarla.
- Restricciones de licencia: apache-2.0 en este repo, pero la licencia y condiciones del modelo base deben comprobarse por separado antes de un uso comercial.
- Los formatos NVFP4 y MXFP8 requieren hardware Blackwell para aprovechar su ventaja; en GPU anteriores se ejecutarán mediante emulación o no estarán soportados por el runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Banner (ruta declarada en la model card): https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4/resolve/main/assets/banner.png
- Gráfico de benchmarks (ruta declarada): https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4/resolve/main/assets/plots/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-benchmarks_bars.png
- Gráfico Model X-Ray (ruta declarada): https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4/resolve/main/assets/plots/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-xray_fingerprint.png
