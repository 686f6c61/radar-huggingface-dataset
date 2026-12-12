# Thox-ai/ThoxMOPD-Proof0-SmolLM3-3B

## Resumen

ThoxMOPD-Proof0-SmolLM3-3B es un artefacto de verificación de ingeniería publicado por Thox-ai, no un modelo destinado a producción. Se trata de un estudiante SmolLM3 de 3.075.098.624 parámetros (3B) sometido a un ciclo de destilación on-policy multi-profesor (MOPD, Multi-Teacher On-Policy Distillation) de exactamente 60 pasos de optimizador, ejecutado con el `AsyncDistillationTrainer` de TRL sobre infraestructura propia del autor. El objetivo declarado es demostrar de extremo a extremo el pipeline: servir estudiante y profesores con vLLM, enrutar por dominio, registrar métricas por profesor, hacer checkpointing y evaluar con un único arnés.

El modelo parte del checkpoint `BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT` y utiliza tres profesores públicos del proyecto Open-MOPD (matemáticas, código e instrucciones), todos derivados del mismo checkpoint MixSFT y con el mismo tokenizador que el estudiante. La receta, los datos y los profesores son públicos; Thox-ai aporta la ejecución, el tooling fijado y vendorizado, una corrección de checkpointing y la medición de coste por paso.

Es relevante ahora porque reproduce, dentro del ruido, el resultado de 60 pasos publicado en el blog de Hugging Face sobre MOPD con TRL, y porque documenta explícitamente las desviaciones respecto al ejemplo upstream (checkpoints activados, eliminación de Trackio, logging por paso). No obstante, el propio autor lo etiqueta como "internal-only" y "pipeline-proof", sin ruta de promoción ni afirmaciones de capacidad. Su interés es metodológico y de ingeniería, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3), destilación on-policy multi-profesor sobre checkpoint MixSFT |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 19.456 tokens en el estudiante (los profesores se sirven con `--max-model-len` 64 tokens por encima) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El estudiante es un SmolLM3 de 3B parámetros en formato safetensors. El entrenamiento consiste en destilación on-policy con pérdida de KL inversa (`beta = 1.0`), `teacher_top_k = 1`, `max_completion_length = 16384`, batch por dispositivo 4 con acumulación de gradiente 16, learning rate constante de 1.5e-6 y `max_staleness = 8`. Se ejecutan exactamente 60 pasos de optimizador con el `AsyncDistillationTrainer` de TRL (`trl.experimental.async_distillation`).

Los datos provienen de `BytedTsinghua-SIA/Open-MOPD-Data`, fichero `rl_prompt_mix/train.parquet`, con columnas `prompt` y `domain` (renombrada a `teacher_id`). La mezcla intercala prompts de matemáticas, código e instrucciones en proporción 40/40/20 con semilla 42, reproduciendo deliberadamente el desequilibrio de cuota de tokens del ejemplo del blog en lugar de corregirlo. El despliegue se realizó en 4×H200 dentro de un contenedor de HF Jobs: GPU 0 para el servidor vLLM del estudiante con transferencia de pesos NCCL, GPU 1 para los profesores de matemáticas e instrucciones (arranque secuencial, 0,42 de memoria GPU cada uno), GPU 2 para el profesor de código (0,85) y GPU 3 para el entrenamiento. Los profesores se sirven con `--logprobs-mode processed_logprobs --max-logprobs -1`.

Las desviaciones respecto al ejemplo upstream son cuatro: checkpoints activados (`save_strategy = "steps"`, `save_steps = 10`, `save_only_model = true`), eliminación de Trackio (`report_to = []`, `log_completions = false`) para evitar exposición de prompts, `logging_steps = 1` para series de métricas completas y tooling fijado y vendorizado en lugar de descargado desde `main`.

## Capacidades

- Generación de texto y razonamiento matemático, con mejora medida en AIME24 y AIME25 tras la destilación.
- Generación de código como dominio de profesor presente en la mezcla, aunque el autor indica que el código no se evaluó como puerta de calidad.
- Seguimiento de instrucciones, con mejora medida en IFEval estricto a nivel de prompt.
- Soporte multilingüe limitado al inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del modo de pensamiento heredado del modelo base.
- No se documentan capacidades de visión ni audio.
- Modo de pensamiento heredado del ecosistema SmolLM3/Open-MOPD: las respuestas de IF llevan un preámbulo con etiquetas think que el arnés de evaluación elimina antes de puntuar.

## Casos de uso

- Verificación de pipelines de destilación: reproducir el flujo completo de TRL `AsyncDistillationTrainer` con estudiante y tres profesores servidos por vLLM, enrutado por dominio y logging por profesor, para validar que la infraestructura funciona antes de invertir en pilotos propios.
- Medición de coste por paso de entrenamiento: el autor usa esta ejecución para obtener el coste real por paso en 4×H200 y dimensionar futuros pilotos MOPD nativos con datos medidos en lugar de estimaciones.
- Reproducibilidad de resultados publicados: comparar el resultado de 60 pasos con el publicado en el blog de Hugging Face y con el modelo final del paper de Open-MOPD dentro del ruido estadístico.
- Estudio del desequilibrio de cuota de tokens entre profesores: la mezcla 40/40/20 sin corregir permite medir el efecto de la distribución de tokens por profesor mediante las series `teacher_token_frac/<id>` y `teacher_jsd/<id>`.
- Base para experimentos de destilación sobre SmolLM3: al ser un checkpoint intermedio de 3B con licencia Apache 2.0, sirve como punto de partida para pruebas académicas de recetas de destilación.
- Validación de arneses de evaluación: el protocolo con AIME24, AIME25 e IFEval estricto, incluyendo el stripping del preámbulo con etiquetas think, es reutilizable para evaluar otros checkpoints de la misma familia.

## Benchmarks y rendimiento

Resultados publicados por el autor, con un único arnés y los conjuntos y scorers liberados por Open-MOPD. AIME24 y AIME25 con 4 muestras por problema (precisión media); IFEval como precisión estricta a nivel de prompt con el scorer oficial de google-research.

| Modelo | AIME24 | AIME25 | IFEval (estricto) |
|---|---|---|---|
| MixSFT (punto de partida, en ejecución) | 15,00 | 20,83 | 66,54 |
| Este artefacto: MOPD con TRL, 60 pasos | 19,17 | 23,33 | 73,20 |
| Blog de Hugging Face: MixSFT / 60 pasos (contexto) | 17,5 / 24,2 | 19,2 / 22,5 | 67,5 / 73,0 |
| Modelo final de Open-MOPD, paper (contexto) | 19,2 | 25,0 | 75,8 |

Deltas frente a la línea base en ejecución: AIME24 +4,17; AIME25 +2,50; IFEval +6,66. Veredictos frente a las barras preregistradas: P0-1 PASS (60/60 pasos con checkpoint y log completo), P0-2 FAIL en la pata absoluta (el delta de +4,17 supera +2,5, pero el absoluto de 19,17 queda 0,83 puntos por debajo del suelo de 20,0, equivalente a una solución muestreada con 4 muestras por problema), P0-3 PASS, P0-4 PASS (barra diagnóstica; IF mejora pese a la escasez de tokens), P0-5 PASS (media de los primeros 10 pasos de `teacher_jsd/math` de 0,00666 frente al valor final, según el registro de ejecución). El código no se evalúa como puerta.

## Requisitos de hardware

- Inferencia del estudiante: al tratarse de un modelo de 3B parámetros, en FP16 requiere aproximadamente 6,2 GB de VRAM para los pesos, más overhead de KV cache según contexto.
- Entrenamiento documentado: 4×H200 en un único contenedor de HF Jobs, con reparto de GPU 0 (estudiante vLLM), GPU 1 (profesores de matemáticas e instrucciones), GPU 2 (profesor de código) y GPU 3 (entrenamiento).
- VRAM de profesores: 0,42 de memoria GPU cada uno para matemáticas e instrucciones; 0,85 para código.
- GPU de consumo: no se documenta despliegue en GPU de consumo; por tamaño, un modelo de 3B en cuantización de 4 bits cabría en tarjetas de 8 GB, pero no hay datos publicados al respecto en esta ficha.
- Opciones de despliegue: vLLM es el servidor usado en el pipeline (con `VLLM_SERVER_DEV_MODE=1` y transferencia de pesos NCCL); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AIME24 | AIME25 | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ThoxMOPD-Proof0-SmolLM3-3B (este) | 3,075B | 19.456 | 19,17 | 23,33 | 73,20 | Apache 2.0 | Hugging Face, artefacto interno |
| Open-MOPD-SmolLM3-3B-MixSFT (base) | 3B | no disponible | 15,00 (en ejecución) | 20,83 (en ejecución) | 66,54 (en ejecución) | Apache 2.0 (según proyecto Open-MOPD) | Hugging Face |
| Open-MOPD final, paper | 3B | no disponible | 19,2 | 25,0 | 75,8 | Apache 2.0 (según proyecto Open-MOPD) | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto "internal-only" de prueba de pipeline, no un modelo de Thox, sin ruta de promoción y no destinado a despliegue, distribución ni uso en producto.
- Solo soporta inglés; no hay datos de otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo no ha pasado por un proceso de alineación orientado a producción.
- La barra P0-2 falla en su pata absoluta: el resultado en AIME24 (19,17) queda por debajo del suelo preregistrado de 20,0.
- El desequilibrio de cuota de tokens entre profesores (mezcla 40/40/20) se reproduce deliberadamente sin corregir, lo que puede sesgar el aprendizaje hacia los dominios con más tokens.
- El código no se evalúa como puerta de calidad, por lo que no hay garantías medidas sobre generación de código.
- El preámbulo con etiquetas think del prompt de sistema de IF debe eliminarse antes de puntuar; sin eliminarlo, las mismas respuestas puntúan 52,7, un artefacto de formato.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja cualquier uso más allá de la verificación de ingeniería.
- El repositorio ocupa 73,8 GB, lo que refleja checkpoints intermedios y no solo los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMOPD-Proof0-SmolLM3-3B
- Modelo base: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-MixSFT
- Profesor de matemáticas: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-Math
- Profesor de código: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-Code
- Profesor de instrucciones: https://huggingface.co/BytedTsinghua-SIA/Open-MOPD-SmolLM3-3B-RL-IF
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/Open-MOPD-Data
- Paper, blog y repositorio de Open-MOPD: no disponibles en la información proporcionada.
