# sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1` es un checkpoint de investigación publicado por el usuario sanggusti, derivado del modelo base Qwen/Qwen3.5-2B mediante ajuste fino con preferencias (preference tuning) usando el método DiscOpop, que combina DPO con una pérdida de SFT sobre la respuesta elegida. Se trata de un adaptador LoRA fusionado o guardado en formato transformers, orientado al idioma minangkabau (`min`, una lengua regional de Indonesia) y al conjunto de datos GSM8K, dentro de un estudio sobre preference tuning en lenguas de bajos recursos.

El modelo es un "dev run" no registrado, de tipo smoke o piloto: el propio autor lo etiqueta como checkpoint de desarrollo sin evaluación asociada. Su relevancia es metodológica más que de producción: documenta la aplicación de DPO + SFT sobre un modelo de 2B de la familia Qwen3.5 para una lengua con pocos recursos, con hiperparámetros LoRA explícitos (r=16, alpha=32, dropout=0.05) y una lista detallada de módulos objetivo.

Al estar construido sobre Qwen/Qwen3.5-2B, hereda la arquitectura transformer del modelo base, aunque la model card no aporta detalles adicionales sobre contexto, cuantizaciones o datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); adaptación LoRA con módulos objetivo `in_proj_z`, `gate_proj`, `down_proj`, `k_proj`, `in_proj_b`, `in_proj_qkv`, `v_proj`, `o_proj`, `out_proj`, `up_proj`, `q_proj`, `in_proj_a` |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no se infiere) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau), según el campo `language` de la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

Hiperparámetros LoRA documentados: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`.

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con adaptadores LoRA sobre un conjunto amplio de módulos de atención y MLP (incluidos `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`). El método de entrenamiento es DiscOpop, descrito por el autor como DPO combinado con una pérdida de SFT sobre la respuesta elegida (chosen), una variante de preference tuning que refuerza la respuesta preferida además de optimizar el objetivo de preferencias.

No se registran en el repositorio los datos de entrenamiento utilizados en esta ejecución ("Training data not recorded in the repo for this run"), ni el número de tokens, ni la composición del dataset, ni si hubo fases adicionales de RLHF o DPO más allá del método DiscOpop. Tampoco se documentan innovaciones técnicas específicas del checkpoint (decodificación especulativa, atención lineal, etc.). El nombre del repositorio sugiere que el entrenamiento se realizó sobre GSM8K en minangkabau, pero esto no está confirmado en la model card.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen/Qwen3.5-2B.
- Ajuste orientado a preferencias sobre respuestas matemáticas o de razonamiento (por el nombre `gsm8k` del checkpoint), aunque no hay evaluación que lo confirme.
- Soporte del idioma minangkabau (`min`) como lengua objetivo del ajuste.
- Capacidades de tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada para este checkpoint concreto.
- Capacidades multilingües generales: no documentadas específicamente; dependen del modelo base.

## Casos de uso

- Investigación sobre preference tuning en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible de una ejecución DiscOpop (DPO + SFT sobre chosen) con hiperparámetros LoRA documentados, útil para comparar metodologías en minangkabau.
- Experimentos de ablación sobre módulos LoRA: la lista explícita de `target_modules` permite replicar o variar qué capas se adaptan y medir el efecto en tareas de razonamiento matemático.
- Punto de partida para ajustes posteriores: al ser un adaptador de bajo rango sobre Qwen3.5-2B, puede servir como inicialización para fine-tuning adicional en minangkabau o en tareas GSM8K.
- Evaluación de pipelines DPO: el checkpoint permite validar infraestructura de entrenamiento con preferencias (formato de pares chosen/rejected, integración con transformers) antes de lanzar ejecuciones a mayor escala.
- Estudio de transferencia desde modelos base multilingües a lenguas regionales: permite analizar cuánto conocimiento matemático de Qwen3.5-2B se preserva tras el ajuste en `min`.
- Docencia y formación en NLP de bajos recursos: ejemplo práctico de cómo se documenta un run de preference tuning con LoRA, aunque sin datos de entrenamiento ni evaluación.

No se recomienda su uso en producción: es un checkpoint de desarrollo sin evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evals of this checkpoint found in `logs/` (unevaluated)".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponibles para este checkpoint concreto. Como referencia cualitativa, el modelo base declarado es Qwen/Qwen3.5-2B, de la clase 2B, pero no se aportan requisitos específicos.
- Cabe en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: el repo declara `library_name: transformers` y `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de este checkpoint. Como referencia estructural, el único punto de comparación explícito es su modelo base, Qwen/Qwen3.5-2B, del que este checkpoint es un ajuste LoRA con preference tuning en minangkabau.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dev-gsm8k-min-dpo-discopop-smoke-pref-r1 | No disponible | No disponible | Sin evaluar | MIT | Hugging Face (76 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el autor lo describe como "unregistered dev run" fuera del registro de la serie; no debe tratarse como un modelo validado.
- Sin evaluación: no existen exportaciones de evaluación que referencien este checkpoint, por lo que no hay evidencia de su rendimiento en GSM8K ni en otras tareas.
- Datos de entrenamiento no registrados: no se documenta el dataset, su tamaño, composición ni procedencia, lo que impide auditar sesgos o contaminación.
- Hiperparámetros incompletos: solo se registran los del adaptador LoRA; no hay información sobre learning rate, épocas, batch size, optimizador ni esquema de preferencias.
- Sesgos conocidos: no documentados; al depender de Qwen/Qwen3.5-2B, hereda los sesgos del modelo base, que no se detallan aquí.
- Riesgo de alucinación: no cuantificado; sin evaluación no es posible estimarlo.
- Cobertura lingüística limitada: el ajuste se declara para `min` (minangkabau); el comportamiento en otros idiomas no está verificado.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero la ausencia de evaluación y de datos de entrenamiento desaconseja su uso en producción.
- Caveat de producción: el tamaño del repo (3,9 GB) y la falta de verificación del recuento de parámetros impiden planificar despliegues fiables sin inspeccionar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-smoke-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
