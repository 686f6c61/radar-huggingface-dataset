# zenlm/zen7-35b-a3b-mlx-3bit-r1

## Resumen

Zen 7 35B-A3B MLX 3-bit r1 es una build cuantizada para Apple Silicon de la familia Zen 7 (arquitectura Qwen4 MoE de tipo Mixture of Experts) publicada por zenlm y co-desarrollada por Hanzo AI y Zoo Labs Foundation. Su nomenclatura indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, aunque el recuento exacto no está verificado en la información disponible.

El modelo no introduce entrenamiento nuevo: es una reasignación de precisión mixta ("repaired 3-bit allocation") que recompone cada tensor sin cambios a partir de dos builds publicados (una de 3 bits y una de 2 bits). Los expertos enrutados y las tablas de n-gramas se mantienen a 3 bits, mientras que atención, embeddings, cabeza de salida y capas compartidas pasan a 4 bits, y las capas densas de alineamiento 24-39 a 8 bits. El resultado ocupa 23,12 GiB y añade solo 0,27 GiB respecto a la build de 3 bits.

Es relevante porque en dos paneles de 150 preguntas de ciencias (MMLU-Pro, thinking off) la build r1 obtiene 67,3% y 72,0%, frente a 42,7% y 60,7% de la build 3-bit original y 48,0% y 54,7% de la de 2 bits, con significación estadística (McNemar p = 1,2e-07 y 2,4e-05 respectivamente). Se distribuye bajo licencia Apache-2.0 en formato MLX safetensors para ejecución local en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), cuantización mixta MLX |
| Parametros totales | 35B según nombre del modelo (recuento no verificado) |
| Parametros activos | ~3B según nombre del modelo (recuento no verificado) |
| Longitud de contexto | no disponible (los paneles de evaluación usan límites de 192 y 256 tokens por pregunta) |
| Tipos de cuantizacion | Mixta: 3 bits (expertos enrutados capas 0-39 y tablas n-grama), 4 bits (atención, embedding, head, shared), 8 bits (capas densas de alineamiento 24-39) |
| Idiomas soportados | inglés, chino, multilingüe (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 24,8 GB de tamaño de repo, 23,12 GiB en disco |

## Arquitectura y entrenamiento

El modelo es una build cuantizada de precisión mixta sobre la arquitectura Qwen4 MoE, no un modelo entrenado desde cero para esta publicación. Según la model card, "no training and no new quantisation": cada tensor se toma sin cambios de dos revisiones publicadas: `zenlm/zen7-35b-a3b-mlx-3bit@5e0b1c6a` (para expertos enrutados de las capas 0-39 y tablas de n-gramas, a 3 bits) y `zenlm/zen7-35b-a3b-mlx-2bit@40e3a165` (para atención, embedding, head y capas compartidas a 4 bits, y capas densas de alineamiento 24-39 a 8 bits). La justificación técnica de la model card es que atención, embeddings y cabeza no sobreviven una cuantización uniforme a 3 bits, mientras que los expertos enrutados y las tablas n-grama sí.

La trazabilidad está documentada en `recipe.json` (qué tensor proviene de qué build y revisión) y `files.sha256` (digest de cada fichero). La model card indica que fue medida con `hanzo-engine` 1.7.118 y que otros runtimes MLX deberían cargarla como la build de 2 bits (mismo layout mixto), aunque esto no se probó. No se detallan en la información disponible los datos de entrenamiento originales del modelo base, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El sufijo "r1" hace referencia a esta revisión de asignación de bits, no a una fase de RL.

## Capacidades

- Generación de texto y conversación multi-turno con salida `text-generation` (pipeline declarado).
- Razonamiento por modo "thinking": la model card menciona explícitamente "thinking off" en las evaluaciones y advierte de que con "thinking on" las puntuaciones y la brecha pueden variar; no se detallan las etiquetas específicas.
- Conocimiento científico medido en física, química y biología (paneles MMLU-Pro de 150 preguntas).
- Multilingüe declarado: inglés y chino explícitamente, más la etiqueta `multilingual`.
- Ejecución optimizada en Apple Silicon mediante MLX y el motor `hanzo-engine` (comando `hanzo-engine serve -m zen7-3bit-r1`).
- Capacidades de código, matemáticas, tool calling y uso agéntico no están medidas en la información publicada (la model card lo indica en Limits).
- No contractualmente verificable: visión, audio y function calling no aparecen en la información disponible.

## Casos de uso

- Asistente científico local en un Mac con Apple Silicon: el modelo responde preguntas de física, química y biología en modo thinking off con puntuación medida del 67-72% en MMLU-Pro, por lo que puede usarse como asistente de estudio o de consulta técnica sin envío a la nube.
- Inferencia privada en estación de trabajo: al ser una build MLX que ocupa 23,12 GiB, cabe en un Mac Studio o MacBook Pro con memoria unificada ≥ 32 GB y permite procesar datos sensibles sin salir del equipo.
- Evaluación de builds cuantizadas: el repo expone `recipe.json` y `files.sha256`, por lo que se puede reproducir la asignación de bits por tensor y servir como referencia metodológica para comparar cuantizaciones mixtas frente a uniformes.
- Procesado bilingüe inglés-chino: al declarar ambos idiomas, sirve para tareas de traducción o generación de borradores en esos dos idiomas (aunque no hay métricas específicas de calidad bilingüe).
- Prototipado de pipelines de texto con motor propio: dado que la model card especifica `hanzo-engine` 1.7.118, se puede integrar como ejemplo de carga MLX y validar kernels Metal con reducción de expertos a 3 bits.
- Despliegue experimental con thinking off en entornos de clasificación o QA de respuesta corta: las métricas se midieron con setups de 192 y 256 tokens por pregunta, escenarios típicos de exámenes de opción múltiple.

## Benchmarks y rendimiento

MMLU-Pro, preguntas de ciencias (física, química, biología), prompt de opción múltiple de líder, letra leída de la respuesta escrita, thinking off, temperatura 0, un único binario de motor, mismas preguntas por build:

| Build | GiB | Panel A (150, cap 192) | Panel B (150 nuevas, cap 256) |
|---|---:|---:|---:|
| 2-bit | 21,76 | 48,0% | 54,7% |
| 3-bit | 22,83 | 42,7% | 60,7% |
| 3-bit r1 (esta build) | 23,12 | 67,3% | 72,0% |

Comparaciones estadísticas (McNemar exacto, 150 preguntas compartidas):

| Comparación | Ventaja | Derrotas | p-valor |
|---|---:|---:|---:|
| Panel A, r1 frente a 3-bit | 44 | 7 | 1,2e-07 |
| Panel A, r1 frente a 2-bit | 39 | 10 | 3,9e-05 |
| Panel B, r1 frente a 2-bit | 32 | 6 | 2,4e-05 |
| Panel B, r1 frente a 3-bit | 27 | 10 | 0,0076 |

El Panel B se muestreó del mismo seed que el Panel A, sin preguntas en común, y se evaluó una sola vez después de elegir la asignación en el Panel A. No hay resultados publicados para codificación, matemáticas ni tareas agénticas, ni para thinking on. El estado de la model card es "Pre-release staging / pending full independent 12/12 hanzo-gate certification receipts", por lo que las métricas no cuentan aún con certificación independiente completa.

## Requisitos de hardware

- VRAM/memoria unificada: 23,12 GiB ocupados en disco según la model card; no se indica el pico de memoria en ejecución.
- Plataforma objetivo: Apple Silicon con memoria unificada suficiente (≥ 32 GB recomendado, dado que la build ocupa 23,12 GiB y hay que contar KV cache y overhead del runtime). No se indica compatibilidad con GPUs NVIDIA o AMD.
- Opciones de despliegue: `hanzo-engine` 1.7.118 (`hanzo-engine serve -m zen7-3bit-r1`); otros runtimes MLX deberían cargarla como la build de 2 bits por compartir layout mixto, pero no se probó. No se mencionan conversiones GGUF, llama.cpp, vLLM, TGI ni Ollama.
- Requisito de kernel: las capas de expertos a 3 bits necesitan un motor cuyos kernels Metal incluyan la "3-bit expert reduce"; motores compilados sin Metal compiler deben añadir el fix a la lista de kernels.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ciencias (MMLU-Pro) | Licencia | Formato |
|---|---|---|---|---|---|
| zen7-35b-a3b-mlx-3bit-r1 (esta build) | 35B / ~3B activos según nombre, no verificado | no disponible | 67,3% (Panel A) / 72,0% (Panel B), thinking off | Apache-2.0 | MLX safetensors 23,12 GiB |
| zen7-35b-a3b-mlx-3bit (`5e0b1c6a`) | 35B / ~3B activos según nombre | no disponible | 42,7% / 60,7% | Apache-2.0 | MLX 22,83 GiB |
| zen7-35b-a3b-mlx-2bit (`40e3a165`) | 35B / ~3B activos según nombre | no disponible | 48,0% / 54,7% | Apache-2.0 | MLX 21,76 GiB |

No hay en la información disponible comparativas frente a modelos de la misma categoría (Qwen4 MoE completos, otros MoE de ~35B o builds MLX de otros autores).

## Limitaciones y advertencias

- Evaluación restringida: solo dos paneles de 150 preguntas en física, química y biología. Codificación, matemáticas y tareas agénticas no están medidas.
- Thinking off en todas las métricas; con thinking on las puntuaciones y la brecha frente a otras builds pueden variar.
- Estado pre-release: la model card indica "Pre-release staging / pending full independent 12/12 hanzo-gate certification receipts"; las métricas reportadas son directas pero no cuentan con certificación independiente completa.
- Dependencia de motor: servir expertos a 3 bits exige `hanzo-engine` 1.7.118 o un motor con el kernel Metal de reducción 3-bit de expertos; motores alternativos no fueron probados por el autor.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros, por lo que 35B/3B procede solo del nombre del modelo.
- Riesgo de alucinación no cuantificado: no hay evaluaciones de truthfulness, calibración ni tasas de alucinación.
- Licencia Apache-2.0 permite uso comercial, pero no se incluye información sobre licencias de datos de entrenamiento originales, sesgos ni idiomas no evaluados.
- No se ha medido la longitud de contexto real, el rendimiento en conversación multi-turno largo ni la estabilidad con contexto extenso.
- El tamaño del repo (24,8 GB) y el fichero de pesos (23,12 GiB) exigen una descarga considerable; sin conexión de alta velocidad puede ser un cuello de botella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit-r1
- Build 3-bit referenciada: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit (revisión `5e0b1c6a`)
- Build 2-bit referenciada: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit (revisión `40e3a165`)
- Sitio de Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
