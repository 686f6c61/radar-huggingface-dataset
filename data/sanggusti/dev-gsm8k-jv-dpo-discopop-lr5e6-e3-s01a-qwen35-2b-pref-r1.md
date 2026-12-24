# sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación de ajuste fino por preferencias publicado por el usuario `sanggusti`. Se obtiene a partir del modelo base `Qwen/Qwen3.5-2B` mediante el método DiscOpop, que combina DPO con una pérdida SFT sobre la respuesta elegida (*chosen*), aplicado sobre un adaptador LoRA en un estudio de *native preference tuning* centrado en el idioma javanés (`jv`).

El modelo forma parte de la serie `s01a_language_medium` y está orientado a un escenario de baja disponibilidad de recursos (*low-resource*), con el objetivo de evaluar cómo se comporta el ajuste por preferencias en un idioma de bajos recursos frente a inglés. Sobre el conjunto de evaluación GSM8K en javanés (`sanggusti/gsm8k-jv`) obtiene una precisión de 0,2244 (intervalo de Wilson del 95 %: 0,203-0,248, n = 1319), mientras que en inglés (`sanggusti/gsm8k-en`) alcanza 0,7817 (0,759-0,803, n = 1319).

Es relevante como ejemplo reproducible de ajuste fino culturalmente específico sobre un modelo de 2B: el repositorio documenta hiperparámetros del LoRA, la configuración de la serie y las exportaciones de evaluación, aunque el checkpoint se etiqueta explícitamente como *dev* (pilot/smoke run), por lo que no debe considerarse un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformers (familia `qwen3_5_text`), base `Qwen/Qwen3.5-2B` con adaptador LoRA |
| Parámetros totales | no disponible (recuento sin verificar; no se infiere del tamaño del repo) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | javanés (`jv`) según la model card; etiqueta de idiomas no disponible en metadatos |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 3,9 GB |
| Tipo de tarea | text-generation / preference-tuning |
| Configuración LoRA | r = 16, alpha = 32, dropout = 0,05 |
| Módulos objetivo LoRA | down_proj, in_proj_b, v_proj, q_proj, k_proj, gate_proj, out_proj, in_proj_qkv, o_proj, in_proj_z, in_proj_a, up_proj |
| Modelo base | Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

El modelo es un ajuste por preferencias sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 con tamaño nominal de 2B parámetros. Según la model card, la arquitectura es de tipo transformer (*text-generation*), sin indicios de arquitectura híbrida o SSM. El ajuste se realiza mediante LoRA (r = 16, alpha = 32, dropout = 0,05) aplicando el método DiscOpop, que combina la pérdida de DPO con una pérdida de SFT sobre las respuestas elegidas. El idioma de entrenamiento designado es javanés (`jv`).

No se registran en el repositorio los datos exactos de entrenamiento ("Training data not recorded in the repo for this run"), ni el número de tokens, ni la composición del dataset, ni si hubo etapas posteriores de RLHF más allá del proceso de preferencias descrito. La model card remite a la configuración de la serie (`configs/series/s01a_language_medium.yaml`), las revisiones de dataset (`data/dataset_revisions.json`) y el registro de experimentos (`docs/experiments.md`, sección 3) para trazar el linaje experimental. El checkpoint está etiquetado como *dev* (pilot/smoke run) y los hiperparámetros más allá de los del adaptador no están registrados.

## Capacidades

- Generación de texto conversacional y de razonamiento aritmético básico, orientado a problemas tipo GSM8K en javanés.
- Razonamiento numérico y matemático elemental, evaluado con el scorer `numeric_match_locale` sobre GSM8K en javanés (`gsm8k-jv`) e inglés (`gsm8k-en`).
- Ajuste por preferencias sobre respuestas para alinear salidas según el criterio de la anotación de DPO.
- Uso de la etiqueta de idioma `jv` (javanés) en los metadatos, aunque no se documenta explícitamente el soporte multilingüe.
- No se documenta soporte de *tool calling*, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint permite reproducir experimentos de DPO + SFT sobre un base de 2B y comparar el efecto entre javanés e inglés.
- Evaluación de calidad de datos: sirve para medir cómo cambia la precisión en `gsm8k-jv` (0,2244) frente a `gsm8k-en` (0,7817) y estimar la brecha de rendimiento entre idiomas de recursos altos y bajos.
- Punto de partida para experimentos de reparación de capacidades: al partir de un base con muy buen comportamiento en inglés (0,7817), se puede analizar qué pérdidas genera el ajuste en `jv` sobre la capacidad numérica general.
- Banco de pruebas para técnicas de adaptación (LoRA, DiscOpop) en modelos pequeños: permite validar pipelines con `transformers` y conjuntos de evaluación fijados (`@2b92d78b`, `@7b1298ef`) sin necesidad de recursos de alta VRAM.
- Docencia y talleres: por su tamaño nominal de 2B y adaptador LoRA (+3,9 GB de repo), es adecuado para demostraciones reproducibles de ajuste fino por preferencias en un entorno académico.
- Generación de respuestas conversacionales en javanés en entornos exploratorios, siempre con revisión humana, dado el carácter *dev* del checkpoint y la ausencia de datos de entrenamiento documentados.

## Benchmarks y rendimiento

Evaluación del autor con el scorer `numeric_match_locale` (primario); intervalos de Wilson al 95 %; no hay referencia al modelo base disponible ("No base reference available (dev evals outside the matrix)").

| Idioma | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| jv | dev eval (fuera de la matriz) | 0,2244 [0,203-0,248] | 1319 | no disponible | no disponible |
| en | dev eval (fuera de la matriz) | 0,7817 [0,759-0,803] | 1319 | no disponible | no disponible |

Conjuntos de evaluación: `sanggusti/gsm8k-jv@2b92d78b` (jv) y `sanggusti/gsm8k-en@7b1298ef` (en). No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- El recuento de parámetros del adaptador está sin verificar y la model card advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- El modelo base es `Qwen/Qwen3.5-2B`; con esa base de 2B en precisión FP16, la inferencia requiere aproximadamente entre 5 y 6 GB de VRAM si se carga el modelo completo, y menos en cuantización de 4 u 8 bits. No hay cifras oficiales publicadas en el repositorio.
- En GPU de consumo: un modelo de 2B ajustado con LoRA es apto en tarjetas con 8-12 GB (por ejemplo, RTX 3060/4060 Ti/4070), según cuantización y longitud de contexto.
- Opciones de despliegue: `transformers` (librería declarada), formato safetensors; compatibilidad declarada con *endpoints* (`endpoints_compatible`). No se documenta soporte de GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Este checkpoint (`sanggusti/dev-...qwen35-2b-pref-r1`) | 2B nominal (base Qwen3.5-2B, LoRA) | no disponible | MIT | HF (77 descargas) | jv 0,2244; en 0,7817 (GSM8K, n=1319) |
| `Qwen/Qwen3.5-2B` | 2B nominal | no disponible | no disponible en la información | HF | no disponible en la información |
| Otros checkpoints `s01a_language_medium` del mismo autor (Colección) | 2B nominal | no disponible | MIT | HF | no disponible en la información |

No se dispone de datos de benchmarks de los modelos de comparación en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint *dev* (pilot/smoke run): la propia model card lo indica; no es apto para producción sin más validación.
- Los datos de entrenamiento no están registrados en el repositorio; no es posible auditar la composición del dataset ni su procedencia.
- Los hiperparámetros más allá de la configuración del adaptador LoRA no están registrados.
- Brecha de idiomas muy pronunciada: 0,2244 en javanés frente a 0,7817 en inglés en GSM8K, lo que sugiere degradación de la capacidad matemática cuando la consulta se presenta en `jv`.
- El base no está referenciado en la evaluación (`Base: ?`), por lo que no se puede cuantificar la contribución real del ajuste por preferencias.
- Licencia MIT: permisiva para uso comercial, sin restricciones adicionales declaradas; no obstante, la falta de documentación de datos puede afectar el análisis de riesgo.
- Riesgo de alucinación no cuantificado; no se han publicado pruebas de seguridad, sesgos ni robustez.
- La evaluación se limita a GSM8K con un único scorer; no hay datos de MMLU, HumanEval ni otros dominios.
- Aunque el repositorio declara `language: [jv]`, la etiqueta de idiomas no está disponible en los metadatos generales, y no se documenta el grado real de dominio del javanés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Datasets de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`), https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `7b1298ef`)
- Referencias internas del estudio citadas en la model card (no enlazadas): `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (sección 3)
