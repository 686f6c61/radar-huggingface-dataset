# TOWIN-AI/Devstral-2-123B-Instruct-2512-BF16

## Resumen

Devstral-2-123B-Instruct-2512-BF16 es una conversión no oficial a BF16 del modelo Devstral 2 123B Instruct 2512, publicado originalmente por Mistral AI en formato FP8_E4M3. El repositorio lo mantiene TOWIN-AI (conversión realizada por Erik Crespo Pera) y su propósito es ofrecer una versión en precisión completa de 16 bits para facilitar la carga en frameworks que no soportan FP8 nativo o que requieren pesos en BF16 para fine-tuning y evaluación. El modelo base pertenece a la familia Ministral 3 de Mistral AI, con 125.025.988.608 parámetros (~123B) y orientación a tareas de instrucción, código y agentes.

La conversión aplica la fórmula `W_bf16 = W_fp8 × weight_scale_inv` sobre 27 shards, procesados uno a uno para controlar el uso de memoria. El autor reporta 616 tensores convertidos, 179 tensores copiados sin cambios, 1232 escalas descartadas, 0 valores NaN y 0 Inf, y un error relativo máximo del 0,358 % frente a una referencia en fp32. El tamaño total del repositorio es de 250,1 GB.

Es relevante porque permite ejecutar y ajustar un modelo de 123B en BF16 sin depender de kernels FP8, a costa de duplicar aproximadamente el espacio en disco y la VRAM respecto al original. La licencia heredada es Modified MIT, con la advertencia explícita de que el modelo no ha sido desplegado en la infraestructura del autor y debe validarse antes de usarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Ministral 3, tag `ministral3`); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 125.025.988.608 (~123B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos en bfloat16); el modelo base se publica en FP8_E4M3 |
| Idiomas soportados | Español e inglés declarados en los tags (`spanish`, `multilingual`); lista completa no disponible |
| Licencia | Modified MIT (heredada del modelo base de Mistral AI; el metadato del Hub indica `mit`) |
| Formato de pesos | safetensors (27 shards, ~250 GB), con `model.safetensors.index.json` |

Otros datos técnicos: `torch_dtype` recomendado `bfloat16`, `transformers >= 5.0.0rc0`, `PyTorch >= 2.15.0`, tokenizador Tekken (`tekken.json`, `tokenizer.json`), plantilla de chat en `chat_template.jinja`, y configuración de generación recomendada (`temperature=0.15`, `top_p=0.9`, `repetition_penalty=1.1`, `max_new_tokens=256`).

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Ministral 3 de Mistral AI, con 125.025.988.608 parámetros en total. La información proporcionada no detalla el número de capas, cabezas de atención, dimensión oculta ni si emplea mecanismos de atención lineal, decodificación especulativa u otras innovaciones. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

Lo que sí está documentado es el proceso de conversión de precisión: el modelo original en FP8_E4M3 (revisión `9e1ea36ef022e0eeee598f0edbd27a54b8e09334`) se decuantizó a BF16 aplicando `W_bf16 = W_fp8 × weight_scale_inv`, con escalas por tensor. Se procesaron 27 shards de forma independiente, se convirtieron 616 tensores de pesos, se copiaron 179 tensores sin cambios y se descartaron 1232 escalas. La verificación incluyó comprobación estructural del índice, comparación numérica frente a referencia fp32 (error relativo máximo 0,358 %), escaneo de NaN/Inf sobre los 616 tensores (0 y 0) y una prueba de generación cualitativa.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`chat_template.jinja`).
- Orientación a instrucciones (`instruct`) y a tareas de código y agentes, por la línea Devstral del modelo base.
- Capacidad multilingüe declarada en los tags, con español e inglés mencionados explícitamente.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling, modo de razonamiento con etiquetas think, ni razonamiento multi-paso verificable.

## Casos de uso

- Evaluación y benchmarking en BF16: cargar el modelo con `transformers` en `torch_dtype=torch.bfloat16` para reproducir métricas del modelo original sin depender de kernels FP8, útil en entornos de investigación que comparan precisión FP8 frente a BF16.
- Fine-tuning supervisado (SFT) o LoRA: al estar en BF16, los pesos son directamente compatibles con pipelines estándar de entrenamiento (PEFT, TRL) que no aceptan FP8 como formato de carga, siempre que se disponga de infraestructura multi-GPU con al menos ~250 GB de VRAM agregada.
- Servicio de generación de texto en producción: desplegar con vLLM o TGI en nodos multi-GPU (por ejemplo, 4×H100 80 GB o 8×A100 80 GB) para atender consultas conversacionales con la configuración de muestreo recomendada (`temperature=0.15`, `top_p=0.9`).
- Asistencia a la programación en entornos con requisitos de licencia permisiva: la licencia Modified MIT permite integrar el modelo en herramientas internas de autocompletado o revisión de código, sujeto a las condiciones de la licencia base de Mistral AI.
- Generación de documentación técnica multilingüe: aprovechar los tags `spanish` y `multilingual` para redactar y traducir documentación entre español e inglés en pipelines por lotes.
- Investigación sobre cuantización y decuantización: usar este repositorio como referencia verificada (0 NaN, 0 Inf, error relativo 0,358 %) para estudiar el impacto de la conversión FP8→BF16 en la calidad de generación.
- Base para destilación o adaptación a dominios específicos: partir de pesos BF16 estables para entrenar adaptadores en dominios verticales (legal, sanitario, financiero) sin partir del formato FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del proceso de conversión (error relativo máximo 0,358 %, 0 NaN, 0 Inf, 616 tensores convertidos) y una prueba cualitativa de generación ("La capital de Francia es" → " París").

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~250 GB de pesos, más overhead de activaciones y KV cache; en la práctica requiere al menos 4×H100 80 GB o 8×A100 80 GB para inferencia con `device_map="auto"`.
- Espacio en disco: al menos 250 GB para almacenar los 27 shards.
- GPU recomendadas: NVIDIA A100, H100 (mencionadas explícitamente en la model card) y RTX 4090 (mencionada como compatible con BF16, aunque no cabe un modelo de 123B en una sola 4090 de 24 GB).
- No cabe en GPU de consumo individual; requiere sharding multi-GPU o, en su defecto, cuantización adicional a 8 o 4 bits (no incluida en este repositorio).
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card); vLLM, TGI, llama.cpp u Ollama no están documentados en la información disponible para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devstral-2-123B-Instruct-2512-BF16 (este) | 125.025.988.608 | no disponible | BF16 safetensors | Modified MIT | Hugging Face, TOWIN-AI |
| mistralai/Devstral-2-123B-Instruct-2512 | ~123B (mismo base) | no disponible | FP8_E4M3 | Modified MIT | Hugging Face, Mistral AI |
| Alternativas de ~120B en BF16 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base en FP8_E4M3 de Mistral AI, del que este repositorio es una decuantización verificada. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo oficial de Mistral AI: es una conversión comunitaria de TOWIN-AI; los resultados pueden diferir ligeramente del original FP8 (error relativo máximo reportado del 0,358 %).
- El autor advierte explícitamente de que el modelo no ha sido desplegado en su infraestructura y que su uso en producción debe ser validado por el usuario final en un entorno controlado.
- Licencia Modified MIT heredada del modelo base: conviene revisar las condiciones exactas de la licencia de Mistral AI antes de uso comercial, ya que el metadato del Hub indica `mit` pero la model card indica Modified MIT.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinación.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas ni en tareas de recuperación de contexto extenso.
- Idiomas soportados no listados en detalle: solo se declaran español e inglés en los tags; el rendimiento en otros idiomas es desconocido.
- Requisitos de hardware muy elevados (~250 GB en disco y VRAM agregada equivalente): no apto para entornos de GPU única de consumo.
- Dependencias de versiones muy recientes (`transformers >= 5.0.0rc0`, `PyTorch >= 2.15.0`): puede haber incompatibilidades con stacks estables actuales.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumir su disponibilidad sin validación empírica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TOWIN-AI/Devstral-2-123B-Instruct-2512-BF16
- Modelo base (Mistral AI, FP8_E4M3): https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512
- Revisión del modelo base: `9e1ea36ef022e0eeee598f0edbd27a54b8e09334`
