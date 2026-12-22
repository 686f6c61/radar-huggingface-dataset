# sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2

## Resumen

`medpool-en-s01m_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (SFT mediante LoRA) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste de preferencias nativo denominado `s01m_language_medium`, en el que se entrena con el conjunto de datos `sanggusti/medpool-en-rft` y semilla 22. El modelo está orientado a investigación en generación de texto conversacional en inglés, con etiquetas que lo asocian a escenarios de bajos recursos y lenguas indonesias.

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors bajo licencia MIT, con la librería transformers y pipeline de text-generation. Se trata de un adaptador LoRA entrenado sobre Qwen3.5-2B, por lo que hereda la arquitectura y el contexto del modelo base (arquitectura `qwen3_5_text` según los tags).

Es relevante ahora porque documenta un protocolo reproducible de ajuste fino con hiperparámetros explícitos y trazabilidad de linaje, aunque el propio autor advierte de que el checkpoint no ha sido evaluado. Su utilidad principal es como artefacto de investigación para estudiar el efecto del RFT-SFT con LoRA en modelos de 2B, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, segun tags del repo) |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre los módulos lineales del modelo base Qwen/Qwen3.5-2B, con `lora_trainable_modules: all-linear` y módulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_*` (qkv, a, b, z), lo que sugiere componentes de atención lineal o híbrida en el modelo base. El ajuste se realizó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con warmup del 3 %, `max_grad_norm` 1,0 y `weight_decay` 0,0.

Los datos de entrenamiento provienen del dataset `sanggusti/medpool-en-rft` (revisión sin fijar; número de filas y cobertura no disponibles en la model card). No se documenta el uso de RLHF, DPO ni decodificación especulativa en la información disponible. El estudio se enmarca en un protocolo de "native preference tuning" con configuración de serie `s01m_language_medium` y registro de linaje en `docs/experiments.md`.

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Ajuste de preferencias mediante RFT-SFT, orientado a mejorar respuestas según preferencias del dataset de entrenamiento.
- Capacidad multilingüe: limitada al inglés según el campo `language: [en]`; las etiquetas mencionan lenguas indonesias y bajos recursos como contexto del estudio, no como idiomas verificados del checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación en ajuste de preferencias: el checkpoint sirve como punto de comparación reproducible (semilla 22, hiperparámetros fijados) para medir el efecto de RFT-SFT con LoRA frente al modelo base Qwen/Qwen3.5-2B en tareas conversacionales en inglés.
- Experimentos de ablación de hiperparámetros: al estar integrado en una serie (`s01m_language_medium`) con configuración YAML y ledger de experimentos, permite comparar variantes de rango LoRA, learning rate o épocas bajo el mismo protocolo.
- Generación de respuestas conversacionales en inglés en entornos de laboratorio: útil para prototipar chatbots de bajo coste computacional sobre un modelo de 2B, siempre que se validen previamente las salidas.
- Evaluación de transferencia a lenguas de bajos recursos: las etiquetas del repositorio apuntan a este interés, por lo que puede emplearse como base para estudiar si el ajuste en inglés degrada o preserva capacidades en otros idiomas.
- Base para ajuste adicional (continued fine-tuning): al ser un adaptador LoRA sobre un modelo de 2B, puede combinarse o continuarse con nuevos datasets sin necesidad de reentrenar el modelo completo.
- Docencia y reproducción de pipelines de SFT: los hiperparámetros y el linaje documentados lo convierten en un ejemplo práctico de configuración de entrenamiento con LoRA en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint está sin evaluar ("No evals of this checkpoint found in `logs/` (unevaluated)").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio (3,9 GB) incluye pesos del adaptador y posiblemente artefactos del modelo base; no debe usarse para inferir el tamaño real de los pesos, según la advertencia del propio repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medpool-en-s01m_language_medium-qwen35-2b-sft-r2 | no disponible (adaptador LoRA sobre Qwen3.5-2B) | no disponible | Sin evaluar | MIT | Hugging Face (421 descargas) |
| Qwen/Qwen3.5-2B (modelo base) | 2B (segun nomenclatura del base) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de 2B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint sin evaluar: el autor indica que las celdas de la matriz de evaluación estaban planificadas pero nunca se ejecutaron, por lo que no hay evidencia de rendimiento.
- Riesgo de alucinación: inherente a los modelos de 2B y agravado por la ausencia de evaluación; no se han medido tasas de alucinación.
- Sesgos conocidos: no documentados en la información disponible; los sesgos del dataset `sanggusti/medpool-en-rft` no se describen.
- Limitación de idioma: el campo `language` declara únicamente inglés, pese a las etiquetas sobre lenguas indonesias; no hay verificación de capacidades multilingües.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue.
- Datos de entrenamiento sin fijar: la revisión del dataset aparece como `unpinned` y el número de filas y cobertura son desconocidos, lo que dificulta la reproducibilidad exacta.
- Trazabilidad incompleta: el linaje apunta a ficheros internos del estudio (`configs/series/...`, `docs/experiments.md`) que no están incluidos en la información proporcionada.
- Uso en producción: no recomendado sin una evaluación previa propia, dado el estado sin evaluar y la falta de datos de contexto, cuantización y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/medpool-en-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
