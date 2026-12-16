# sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (LoRA) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de "preference tuning nativo" (configuración `s01a_language_medium`, semilla 11). El modelo está orientado a razonamiento aritmético en minang (idioma de Indonesia con recursos limitados) sobre el conjunto de datos GSM8K traducido, y se entrenó con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre LoRA.

El checkpoint es explícitamente un "dev checkpoint (pilot/smoke run)" según su propia model card: no es un modelo de producción sino un artefacto de investigación para validar la metodología de ajuste de preferencias en idiomas de bajos recursos. Su relevancia radica en documentar de forma reproducible (revisión de dataset fijada por commit, hiperparámetros completos, intervalos de confianza Wilson) el efecto del ajuste LoRA sobre un modelo base de 2B parámetros en tareas matemáticas multilingües.

El modelo reporta una precisión de 0,3616 en el split de evaluación en minang y de 0,7635 en inglés (n = 1319 en ambos casos), con una ventana de contexto y un número de parámetros que no se especifican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text` según tags del repo) |
| Parametros totales | no disponible (el recuento del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | min (minang) como idioma de entrenamiento declarado; evaluación también en inglés (en) |
| Licencia | MIT (según frontmatter de la model card; el campo de licencia del repo aparece como no disponible) |
| Formato de pesos | safetensors |
| Tamano del repo | 3,9 GB |
| Libreria | transformers |
| Metodo de ajuste | LoRA + RFT-SFT |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | sanggusti/gsm8k-min-rft (427 filas, revisión 96d00c7c) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-2B` (transformer de la familia Qwen3.5, etiquetado como `qwen3_5_text` en los tags del repositorio). El ajuste se realizó mediante LoRA con rango 16 (`lora_r: 16`), `lora_alpha: 32`, dropout 0,05 y módulos lineales completos (`all-linear`), incluyendo proyecciones específicas de la arquitectura Qwen3.5 como `in_proj_z`, `in_proj_qkv`, `in_proj_b`, `in_proj_a`, `out_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El entrenamiento se ejecutó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con `scheduler_num_cycles: 0.5`, `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0` y `train_on_inputs: True`. El dataset `sanggusti/gsm8k-min-rft` contiene 427 filas (cobertura 0,427) fijadas a la revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`. El método declarado es RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning), una variante de ajuste con preferencias que filtra respuestas por calidad antes del SFT. No se documentan en la información disponible datos sobre RLHF, DPO, número total de tokens de entrenamiento ni composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas matemáticos de varios pasos) en minang y en inglés.
- Evaluación con scorer `numeric_match_locale`, lo que indica que el modelo produce respuestas numéricas verificables automáticamente.
- Capacidad multilingüe limitada: entrenado específicamente en minang, con evaluación de transferencia en inglés.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte de contexto largo ni decodificación especulativa.

## Casos de uso

- Investigación reproducible en ajuste de preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación (semilla 11, configuración `s01a_language_medium`) frente a otros checkpoints de la misma serie para medir el efecto de RFT-SFT frente a SFT puro en minang.
- Evaluación de transferencia cross-lingüe: comparar la precisión en minang (0,3616) frente a inglés (0,7635) permite cuantificar cuánto conocimiento matemático del base Qwen3.5-2B se preserva tras el ajuste LoRA en un idioma de bajos recursos.
- Validación de pipelines de evaluación numérica: el scorer `numeric_match_locale` y los intervalos Wilson al 95 % permiten integrar el checkpoint en harnesses de evaluación automática de razonamiento matemático.
- Estudio de hiperparámetros LoRA: dado que la model card documenta todos los hiperparámetros (rango, alpha, dropout, módulos objetivo, scheduler), el checkpoint es útil como referencia para reproducir o ablar estudios sobre ajuste eficiente de modelos de 2B.
- Prototipado de asistentes matemáticos en minang: aunque es un checkpoint piloto, puede emplearse en demos internas para evaluar la viabilidad de un asistente que resuelva problemas aritméticos en ese idioma antes de escalar a un modelo en producción.
- Benchmark de referencia para modelos Qwen3.5 ajustados: al fijar la revisión del dataset y la semilla, permite comparar futuras variantes del mismo estudio sin ambigüedad de datos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,3616 [0,336, 0,388] | 1319 | ? | ? | sanggusti/gsm8k-min@d468efb6 |
| en | dev eval (fuera de la matriz) | 0,7635 [0,740, 0,786] | 1319 | ? | ? | sanggusti/gsm8k-en@7b1298ef |

Los intervalos son Wilson al 95 %. La decodificación se realizó con temperatura 0,0 y máximo de 2048 tokens. El valor de referencia del modelo base y el delta no se reportan en la información disponible (aparecen como "?" en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El tamaño del repo es de 3,9 GB en safetensors, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. Al tratarse de un modelo de la familia Qwen3.5-2B, cabría esperar despliegue en GPUs consumer de gama media-alta, pero no se confirma en la información proporcionada.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: compatible con `transformers` (librería declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1 | no disponible | no disponible | min 0,3616; en 0,7635 (GSM8K dev) | MIT (model card) | Hugging Face, 68 descargas |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no reportado en la informacion | no disponible | Hugging Face |
| Otros checkpoints de la serie s01a_language_medium | no disponible | no disponible | no disponible | no disponible | presumiblemente en el mismo perfil de autor |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos de razonamiento matemático ajustados para idiomas de bajos recursos) más allá del propio modelo base.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la propia model card advierte de que los hiperparámetros más allá del nombre de la ejecución no están registrados en el repo, y no está pensado para producción.
- Riesgo de alucinación: como todo modelo de 2B ajustado con SFT sobre 427 filas, la generalización fuera de la distribución de GSM8K en minang es limitada; la precisión en minang (0,3616) es baja en términos absolutos.
- Brecha lingüística: la diferencia entre minang (0,3616) e inglés (0,7635) sugiere que el ajuste en minang degrada o no transfiere el rendimiento matemático del base en ese idioma.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia del repositorio aparece como no disponible; conviene verificar antes de uso comercial.
- Contexto e idiomas: no se documenta la longitud de contexto soportada ni el conjunto completo de idiomas; el único idioma de entrenamiento declarado es minang.
- Caveat de producción: el dataset de entrenamiento tiene solo 427 filas, lo que limita la cobertura y la robustez del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación (minang): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
