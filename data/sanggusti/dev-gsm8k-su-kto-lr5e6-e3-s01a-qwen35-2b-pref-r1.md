# sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

El modelo `dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de fine-tuning experimental desarrollado por el usuario sanggusti sobre la base `Qwen/Qwen3.5-2B`. Consiste en un ajuste mediante KTO (Kahneman-Tversky Optimization), una técnica de optimización por preferencias, aplicado con LoRA sobre el modelo base para mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en el idioma sundanés (`su`), un idioma de bajos recursos.

El modelo se enmarca en un estudio de "native-preference-tuning" orientado a idiomas de bajos recursos, con especial foco en lenguas indonesias. Se trata de un checkpoint de desarrollo (pilot/smoke run) con fines de investigación, no de un modelo listo para producción. Su relevancia radica en explorar técnicas de alineación por preferencias con conjuntos de datos muy reducidos (345 filas) en un idioma de bajos recursos.

El checkpoint está etiquetado como `qwen3_5_text` y usa la librería `transformers`. El repositorio ocupa 3.9 GB y el recuento de parámetros no está verificado, por lo que no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B, tipo `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés), según la model card; inglés evaluado en dev |
| Licencia | MIT (según la model card); no disponible en los metadatos de Hugging Face |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5, y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`all-linear`), incluyendo proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`, `in_proj_q`). El método de alineación es KTO sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (345 filas, revisión `3dd765e0105497c49c4352713cac1dffc24f576e`).

Hiperparámetros: `batch_size=4`, `learning_rate=0.0002`, `n_epochs=3`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `scheduler_num_cycles=0.5`, `train_on_inputs=True`. Semilla 11. La model card indica que es un checkpoint de desarrollo (pilot/smoke run) y que los hiperparámetros más allá del nombre del run no están registrados en el repositorio.

## Capacidades

- Generación de texto en el idioma `su` (sundanés).
- Razonamiento matemático orientado a problemas tipo GSM8K (aritmética y problemas verbales).
- Evaluación también en inglés (dev eval), aunque el foco del fine-tuning es el sundanés.
- Ajuste por preferencias mediante KTO, lo que sugiere capacidad de alineación con preferencias humanas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en alineación de idiomas de bajos recursos: el checkpoint sirve como referencia experimental para comparar KTO frente a otros métodos (DPO, RFT) en un idioma con pocos datos, usando el dataset de 345 filas como base reproducible.
- Evaluación comparativa de checkpoints: al estar asociado a una serie de experimentos (`s01a_language_medium`), permite reproducir y comparar resultados entre semillas y configuraciones en el banco GSM8K en sundanés.
- Generación de respuestas matemáticas en sundanés: puede emplearse para probar la calidad de respuestas aritméticas en un idioma de bajos recursos, con la advertencia de que es un checkpoint de desarrollo.
- Estudio de transferencia multilingüe: la evaluación en inglés (dev eval) permite analizar cuánto se degrada o transfiere el rendimiento en inglés tras el fine-tuning en sundanés.
- Base para experimentos de destilación o continuación de entrenamiento: al ser un LoRA sobre Qwen3.5-2B, puede servir como punto de partida para experimentos adicionales de ajuste.
- Docencia y formación en técnicas de preferencia: útil como ejemplo práctico de aplicación de KTO con LoRA sobre un modelo pequeño en un idioma minoritario.

## Benchmarks y rendimiento

La model card reporta evaluaciones con el scorer `numeric_match_locale` (temperatura de decodificación 0.0, máximo 2048 tokens, intervalos de Wilson al 95%):

| Eval | Condicion | Precision | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| su | dev eval (fuera de la matriz) | 0.3222 [0.298, 0.348] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |
| en | dev eval (fuera de la matriz) | 0.7998 [0.777, 0.821] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados comparativos frente a modelos similares ni valores de delta respecto a la base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (3.9 GB).
- GPU recomendadas: no disponible. Al tratarse de un modelo basado en Qwen3.5-2B, es razonable esperar que quepa en GPU de consumo, pero no hay datos verificados en la información proporcionada.
- Opciones de despliegue: la model card indica `transformers` como librería. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): no está pensado para producción.
- Los hiperparámetros más allá del nombre del run no están registrados en el repositorio, lo que limita la reproducibilidad completa.
- Datos de entrenamiento muy reducidos (345 filas), lo que aumenta el riesgo de sobreajuste y de baja generalización.
- Riesgo de alucinación no cuantificado; no se han publicado métricas de calibración ni de robustez.
- Cobertura limitada a un idioma de bajos recursos (`su`); el rendimiento en otros idiomas no está documentado.
- La licencia aparece como MIT en la model card pero como no disponible en los metadatos de Hugging Face; conviene verificar antes de uso comercial.
- El recuento de parámetros no está verificado; no se deben inferir requisitos de VRAM a partir del tamaño del repositorio.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-kto-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
