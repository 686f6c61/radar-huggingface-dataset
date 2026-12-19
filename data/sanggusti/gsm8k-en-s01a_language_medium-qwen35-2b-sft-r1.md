# sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (serie `s01a_language_medium`, semilla 11). El ajuste se realizó con la técnica RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-en-rft`, orientado a problemas matemáticos de tipo GSM8K en inglés.

El modelo se distribuye en formato `safetensors` para la librería `transformers`, con pipeline `text-generation` y licencia MIT. Su relevancia es acotada: se trata de un artefacto de investigación experimental (314 descargas, 0 likes, sin evaluación publicada) que documenta una configuración concreta de hiperparámetros dentro de un barrido mayor, más que un modelo listo para producción.

La model card declara explícitamente que el checkpoint está "unevaluated": las celdas de la matriz de evaluación estaban planificadas pero nunca se ejecutaron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en `Qwen/Qwen3.5-2B` (familia Qwen 3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) según la model card; el tag `indonesian-languages` aparece en los metadatos del repositorio |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste LoRA del modelo base `Qwen/Qwen3.5-2B`. La model card no describe la arquitectura interna del modelo base (tipo de atención, normalización, etc.), por lo que no hay datos verificables al respecto. Los módulos objetivo del LoRA incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y varios módulos `in_proj_*` (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), lo que sugiere que el modelo base incorpora capas con proyecciones de estado o atención lineal, aunque esto no se confirma en la documentación.

El entrenamiento usó el dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0,914. Hiperparámetros: `batch_size` 4, `learning_rate` 2e-4, `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05, 3 épocas, scheduler coseno con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0, `train_on_inputs` True y módulos LoRA en todas las capas lineales (`all-linear`). No se documenta el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Resolución de problemas matemáticos de aritmética elemental, dado el dataset GSM8K utilizado en el ajuste.
- Ajuste orientado a preferencias mediante RFT-SFT, según la nomenclatura del estudio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explícito, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; la model card solo declara inglés, aunque los tags del repositorio incluyen `indonesian-languages` y `low-resource`.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de RFT-SFT sobre un modelo de 2B en tareas matemáticas, gracias a que se publican todos los hiperparámetros y la revisión exacta del dataset.
- Reproducción de experimentos de la serie `s01a_language_medium`: permite comparar la semilla 11 frente a otras semillas o condiciones del mismo barrido definido en `configs/series/s01a_language_medium.yaml`.
- Evaluación de técnicas de preferencia en modelos pequeños: útil para medir cómo se comporta un modelo de 2B tras RFT-SFT en GSM8K antes de escalar a modelos mayores.
- Generación de respuestas a problemas aritméticos en inglés dentro de un entorno de pruebas controlado, siempre que se valide primero el rendimiento real (el checkpoint no está evaluado).
- Estudio de degradación o transferencia de capacidades: al estar ajustado solo sobre 914 filas de GSM8K, permite analizar el olvido catastrófico en otras tareas del modelo base.
- Base para experimentos de destilación o merging de adaptadores LoRA en pipelines de investigación con `transformers` y `peft`.
- No se recomienda su uso en producción sin una evaluación previa, dado que la propia model card indica que está sin evaluar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evals of this checkpoint found in `logs/` (unevaluated)".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificable. El tamaño del repositorio es de 7,7 GB, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponible. Al tratarse de un ajuste sobre un modelo base de la familia Qwen3.5-2B, cabría esperar que quepa en GPUs de consumo, pero esto no está confirmado en la información proporcionada.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: `transformers` (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1` | No disponible | No disponible | Sin evaluar | MIT | Hugging Face (314 descargas) |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otras semillas/condiciones de la serie `s01a_language_medium` | No disponible | No disponible | Sin evaluar | MIT (según la serie) | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del propio modelo base.

## Limitaciones y advertencias

- Checkpoint sin evaluar: la model card declara que las celdas de evaluación se planificaron pero nunca se ejecutaron, por lo que no hay evidencia de su rendimiento real en GSM8K ni en otras tareas.
- Entrenado solo con 914 filas de GSM8K en inglés: alta probabilidad de sobreajuste al dominio matemático y de degradación en otras capacidades del modelo base.
- Sesgos conocidos: no documentados, pero al derivar de un modelo base y un dataset reducido, hereda los sesgos del primero y los del dataset.
- Riesgo de alucinación: no medido; en tareas matemáticas un ajuste pequeño puede aumentar la confianza en respuestas incorrectas.
- Idioma: la model card solo declara inglés; el tag `indonesian-languages` del repositorio no está respaldado por la documentación de la model card.
- Licencia MIT: permite uso comercial, pero la ausencia de evaluación hace desaconsejable su uso en producción sin validación previa.
- El tamaño del repositorio (7,7 GB) y el recuento de parámetros no verificado impiden derivar requisitos de hardware fiables.
- La model card no documenta el número de tokens de entrenamiento ni la composición completa del dataset más allá del número de filas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
