# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como artefacto de investigación dentro de un estudio de preference tuning nativo (serie `s01c_language_medium`). El entrenamiento sigue el método RFT-SFT (rejection sampling fine-tuning con aprendizaje supervisado) sobre el conjunto `sanggusti/gsm8k-en-rft` (914 filas) y la semilla 44.

El modelo resuelve tareas de razonamiento aritmético de tipo GSM8K en inglés y forma parte de una matriz experimental que evalúa la transferencia de capacidades matemáticas hacia idiomas de bajos recursos (indonesio, javanés, minangkabau y sondanés). Su relevancia actual radica en que documenta de forma reproducible la degradación de rendimiento bajo "anclaje en inglés" en idiomas distintos del inglés, lo que resulta útil para investigadores que estudian multilingüismo o ajuste con datos limitados.

Se trata de un adaptador LoRA (r=16) fusionado o empaquetado en el repositorio (6,5 GB en total) y no de un modelo entrenado desde cero. La arquitectura subyacente corresponde a la familia Llama 3.2 de 3B parámetros con ventana de contexto 128K (según especificaciones oficiales de Llama 3.2 3B Instruct, no confirmadas en la información proporcionada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, base `meta-llama/Llama-3.2-3B-Instruct`) con ajuste LoRA (r=16, alpha=32) |
| Parametros totales | 3B (modelo base); el checkpoint LoRA no añade parámetros permanentes relevantes (r=16 sobre 7 módulos lineales por bloque) |
| Parametros activos | no disponible (no aplica: no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (base Llama 3.2 3B Instruct: 128K según especificaciones oficiales, no declarado aquí) |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | en (entrenamiento y evaluación nativa); evaluación con anclaje en inglés sobre id, jv, min y su |
| Licencia | MIT (etiquetada `license: mit` en el repo; el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia Llama 3.2 Community License) |
| Formato de pesos | safetensors (via `transformers`); tamaño del repo 6,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención a escala (GQA), MLP con SwiGLU y tokenización BPE. El ajuste se aplica mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo `[gate_proj, o_proj, v_proj, k_proj, down_proj, up_proj, q_proj]` (`all-linear`). Los hiperparámetros declarados son: batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, grad norm 1,0, `weight_decay` 0,0, 3 épocas y `train_on_inputs=True`.

El entrenamiento usa el método RFT-SFT: se filtraa muestras de `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac`, 914 filas, cobertura 0,914) y se ajusta supervisadamente sobre soluciones verificadas. No se reporta RLHF, DPO ni otro mecanismo de optimización de preferencias en este checkpoint concreto (a pesar del tag `preference-tuning`, que describe el marco del estudio). No se especifica número de tokens de entrenamiento, composición detallada del dataset ni innovaciones técnicas adicionales más allá del propio protocolo RFT-SFT. El estudio también entrena/evalúa checkpoints ancla en inglés aplicados a otros idiomas, lo que sugiere una configuración multilingüe controlada no detallada aquí.

## Capacidades

- Generación de texto en inglés con estilo conversacional (heredado de Llama 3.2 3B Instruct).
- Razonamiento aritmético y resolución de problemas verbales tipo GSM8K en inglés (0,7506 de accuracy con `numeric_match_locale`, temperatura 0,0).
- Evaluación de transferencia: el mismo checkpoint produce respuestas para preguntas traducidas al indonesio (0,6020), javanés (0,2373), minangkabau (0,2654) y sondanés (0,2441) bajo condición "anclaje en inglés".
- Instrucciones conversacionales y formato de chat (tag `conversational`, `text-generation-inference`).
- Compatibilidad con endpoints compatibles (`endpoints_compatible`), facilitando despliegues tipo API.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido ("thinking mode") en la información proporcionada.
- Capacidades multilingües reales limitadas: los scores indican que en idiomas no ingleses se degrada sustancialmente.

## Casos de uso

- Investigación en transferencia multilingüe de razonamiento: usar este checkpoint como línea base controlada (anclaje en inglés) para comparar estudios de preference tuning y fine-tuning en idiomas de bajos recursos, aprovechando los intervalos Wilson publicados para realizar análisis estadístico riguroso.
- Evaluación de métodos RFT-SFT y LoRA: servir de referencia reproducible para medir el efecto de rango, hiperparámetros y datos filtrados sobre el rendimiento matemático en un modelo 3B, dado que el repositorio incluye hiperparámetros y revisión de dataset.
- Generación de soluciones aritméticas en inglés para pipelines educativos: con 0,75 de exactitud numérica en GSM8K en su idioma nativo y decodificación determinista (temperatura 0,0), es adecuado como generador de trazas verificables en contextos donde la calidad se filtra a posteriori.
- Prototipos de asistentes matemáticos en inglés sobre hardware modesto: al partir de un base 3B, puede desplegarse en GPUs de consumo (por ejemplo, RTX 3090/4090 en fp16/bf16 o cuantizado a 8/4 bits vía `llama.cpp`), permitiendo iterar rápido sin costes elevados.
- Benchmark interno de robustez lingüística: medir la caída de rendimiento al traducir el mismo benchmark a otros idiomas usando el protocolo de evaluación documentado (`numeric_match_locale`, `max_tokens=2048`) y comparar con modelos más grandes o multilingües.
- Experimentos de ablación de datos: usar el dataset de 914 filas de `sanggusti/gsm8k-en-rft` y la semilla 44 como punto de partida para replicar el entrenamiento o estudiar sensibilidad a la composición de datos en problemas de GSM8K.
- Filtrado y anotación de razonamientos matemáticos: emplear el modelo como generador de trazas candidatas en un pipeline de rejection sampling para construir un nuevo dataset RFT en inglés u otros idiomas, evaluando después con métricas definidas en el propio estudio.

## Benchmarks y rendimiento

Evaluación declarada en la model card con scorer `numeric_match_locale`, `temperature=0.0`, `max_tokens=2048`, intervalos Wilson 95%:

| Eval | Condición | Accuracy | n | Base | Delta | Dataset de eval |
|---|---|---|---|---|---|---|
| en | native, contrast base | 0.7506 [0.727, 0.773] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@675872dd` |
| id | English anchor, contrast base | 0.6020 [0.575, 0.628] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |
| jv | English anchor, contrast base | 0.2373 [0.215, 0.261] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |
| min | English anchor, contrast base | 0.2654 [0.242, 0.290] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| su | English anchor, contrast base | 0.2441 [0.222, 0.268] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, etc.) ni la referencia del modelo base en la información disponible. La nota del autor indica "No base reference available (dev evals outside the matrix)", por lo que el delta frente al base no puede calcularse con los datos dados.

## Requisitos de hardware

- VRAM estimada para inferencia: no proporcionada por el autor. Como referencia orientativa derivada del modelo base de 3B parámetros (no verificada en el repo), el uso en bf16 rondaría ~6-8 GB, y con cuantización de 8/4 bits (no publicada) podría bajar a ~3-5 GB.
- GPU recomendadas: no disponible en la información. Por tamaño del modelo base, GPUs tipo A100/H100/L40S son sobredimensionadas para 3B; GPUs de consumo como RTX 3090/4090 o incluso RTX 3060/4060 Ti (12-16 GB) serían suficientes en formatos fp16/bf16 o cuantizados.
- Cabida en GPU de consumo: previsiblemente sí en base a los 3B del modelo base, aunque el repo pesa 6,5 GB (posiblemente por incluir también el base o artefactos adicionales; dato no confirmado). No hay una confirmación explícita por parte del autor.
- Opciones de despliegue: `transformers` (etiqueta declarada), `text-generation-inference` (tag), `endpoints_compatible`. Otros formatos como GGUF/`llama.cpp`/Ollama no se mencionan en el repositorio, aunque serían convertibles si los pesos fuesen estándar.
- Latencia y throughput: no disponibles. El protocolo de evaluación usa `max_tokens=2048` y temperatura 0,0, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4` | 3B (base) + LoRA r=16 | no disponible en repo | GSM8K-en 0,7506; id 0,6020; jv 0,2373; min 0,2654; su 0,2441 | MIT (repo); Llama 3.2 Community License (base) | Hugging Face, 123 descargas, 0 likes |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128K (especificación oficial, no verificada aquí) | no disponible en esta información | Llama 3.2 Community License | Hugging Face (gated) |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) + LoRA | no disponible | no disponible en la información | MIT (presumible) | Presumiblemente en la cuenta `sanggusti` |

No se identifican alternativas directamente comparables en la información proporcionada (misma tarea, mismo tamaño y mismo protocolo de evaluación). Cualquier comparación con modelos más grandes o multilingües requeriría datos adicionales no disponibles.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card advierte "Research artifact; see the study reports for scope". No está pensado para uso en producción sin evaluación adicional.
- Sin referencia del base: el autor indica explícitamente que no hay baseline del modelo original en la matriz de eval, por lo que no se puede afirmar que este checkpoint mejore al base; los deltas aparecen como "?" en la documentación.
- Rendimiento muy desigual por idioma: la exactitud cae de 0,7506 en inglés a 0,6020 en indonesio y ~0,24-0,27 en javanés, minangkabau y sondanés, lo que limita su uso fiable fuera del inglés.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez frente a entradas adversarias; el modelo hereda los sesgos y riesgos de alucinación del base Llama 3.2 3B Instruct.
- Licencia: el repo declara MIT, pero el modelo base tiene su propia licencia (Llama 3.2 Community License) con restricciones específicas de uso, incluida notificación y cumplimiento de la política de uso aceptable. Cualquier uso comercial debe revisarse frente a la licencia del base, no solo la del adaptador.
- No se publican datos de cuantización ni configuraciones de despliegue optimizadas; las estimaciones de VRAM son orientativas y no verificadas.
- Idiomas: la model card declara `language: [en]`, por lo que no hay garantía de calidad ni cobertura en otros idiomas más allá de los experimentos de transferencia.
- El repositorio pesa 6,5 GB con 3B parámetros y LoRA r=16, lo que sugiere que puede incluir artefactos adicionales (posible copia del base o pesos en varios formatos) no detallados; conviene inspeccionar los archivos antes del despliegue para evitar cargas innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación (referenciados en la model card): `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (en https://huggingface.co/datasets/sanggusti/)
- Referencias internas del estudio (rutas citadas en la model card, no enlazadas): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` sección 3. No se han encontrado URLs públicas para el paper, blog, repositorio de código ni demos en la información disponible.
