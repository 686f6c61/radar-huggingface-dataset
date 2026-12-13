# philipjohnbasile/hy3-demolition-mlx-reap25-v1

## Resumen

hy3-demolition-mlx-reap25-v1 es un artefacto de investigación publicado por Wisp Science Lab (cuenta de Hugging Face `philipjohnbasile`) que parte del modelo Hy3 de Tencent, un transformer de mezcla de expertos (MoE) de 295B parámetros totales y 21B activos, con 192 expertos y top-8 por capa. La contribución del autor consiste en aplicar una poda REAP del 25 % (de 192 a 144 expertos por capa), un ajuste fino con LoRA sobre datos de agentes filtrados por verificador y un empaquetado fusionado en formato MLX para Apple Silicon.

El resultado es un modelo de 223.446.392.832 parámetros (~223B) que reduce el pico de memoria de inferencia de 112 GB a 86,7 GB en un Mac con 128 GB de memoria unificada (M5 Max), manteniendo prácticamente intactas las capacidades del modelo base en la suite de evaluación del proyecto (45/46 frente a 46/46 del hermano sin podar). Está pensado como "daily driver" ligero para tareas de agente, código y JSON estructurado en hardware Apple.

Su relevancia actual es doble: por un lado, demuestra empíricamente dónde está el "punto de rodilla" de la poda REAP en esta familia (el 40 % provoca fallos reales en casos de código); por otro, documenta con transparencia una regresión en el separador de tool calls y la dependencia de un fork fijado de `mlx-lm`, ya que el tipo de modelo `hy_v3` no está aún en la rama principal. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hy_v3), 80 capas, 192 expertos originales reducidos a 144, top-8 |
| Parametros totales | 223.446.392.832 (~223B) |
| Parametros activos | ~21B (heredado del base Hy3; no se especifica el recálculo tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Checkpoint MLX de cuantización mixta `ox-ox`; etiqueta `2-bit` en los tags; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 85,79 GB en ficheros raíz |

## Arquitectura y entrenamiento

El modelo base es Hy3 de Tencent: un transformer de mezcla de expertos con 80 capas, 295B parámetros totales, 21B activos y enrutamiento top-8 sobre 192 expertos por capa. Sobre el checkpoint MLX de cuantización mixta `ox-ox` del base, Wisp Science Lab aplicó una poda REAP (arXiv:2510.13999) que ordena los expertos por la media, sobre los tokens enrutados, de `gate_value × ‖expert_output‖₂`. Este criterio desacopla frecuencia e impacto, de modo que protege expertos raros pero de alta contribución. La poda elimina el 25 % de los expertos (192 a 144 por capa).

Tras la poda, el autor realizó un "healing" con LoRA sobre datos de agentes filtrados por verificador y fusionó los adaptadores en los pesos finales, empaquetando todo como directorio MLX autónomo. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO en el base. El modelo conserva el modo de razonamiento del base, que emite etiquetas think (`<think:opensource>…</think:opensource>`) y admite un parámetro `reasoning_effort` con valores `no_think` y `high`.

## Capacidades

- Generación de texto conversacional y razonamiento paso a paso en modo "thinking" (etiquetas think), configurable mediante `reasoning_effort`.
- Generación de código: la model card reporta 8/8 en los casos "hard" y "brutal" de código, herramientas y JSON de la suite del proyecto.
- Tool calling y function calling, con una regresión documentada en el separador nativo de tool calls que afecta a parsers estrictos.
- Flujos de agente multi-paso y verificación, dado el entrenamiento de healing sobre datos de agentes filtrados por verificador.
- Salida estructurada en JSON para pipelines que requieran formato estricto.
- Capacidades multilingües limitadas al inglés según la model card.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: con 223B parámetros y un pico de 86,7 GB, cabe en un Mac de 128 GB de memoria unificada y permite autocompletado, refactorización y generación de tests sin enviar código a la nube.
- Agentes autónomos con verificación: el ajuste LoRA sobre datos de agentes filtrados por verificador y el modo de razonamiento `high` lo hacen adecuado para bucles de planificación, ejecución y comprobación de resultados en tareas de varias etapas.
- Generación de JSON y salidas estructuradas: los 8/8 en casos JSON de la suite permiten usarlo en extracción de datos, rellenado de formularios o generación de payloads para APIs.
- Tool calling en pipelines internos: puede invocar funciones y APIs, aunque los parsers estrictos deben tolerar la regresión del separador documentada.
- Prototipado e investigación en poda de MoE: al ser un artefacto con "receipts" (mediciones y scripts de restauración), sirve para reproducir experimentos de REAP y comparar tiers (lite, reap25, reap40).
- Evaluación comparativa de cuantización y memoria en MLX: útil para estudiar el equilibrio entre pérdida de validación (0,979 frente a 0,722 del lite) y ahorro de memoria (86,7 GB frente a 112 GB).
- Servicio local compatible con OpenAI: `mlx_lm.server` expone un endpoint `/v1` que permite integrarlo en herramientas existentes que hablen el protocolo de OpenAI.

## Benchmarks y rendimiento

| Modelo | Eval suite del proyecto | Pico de memoria | Pérdida de validación tras healing |
|---|---|---|---|
| lite-v1 (sin poda) | 46/46 | 112 GB | 0,722 |
| reap25 (este) | 45/46 | 86,7 GB | 0,979 |
| reap40 (40 % podado) | 45/46 | 71 GB | 1,078 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único fallo de reap25 en la suite fue una truncación de una respuesta por lo demás correcta, no una respuesta errónea.

## Requisitos de hardware

- VRAM/memoria unificada: pico medido de 86,7 GB en inferencia, dejando unos 41 GB libres en una máquina de 128 GB.
- Hardware validado: Apple Silicon, concretamente un M5 Max con 128 GB de memoria unificada.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones de 64 GB; requiere al menos ~96-128 GB de memoria unificada.
- Despliegue: exclusivamente MLX mediante un fork fijado de `mlx-lm` (`eauchs/mlx-lm@a7cc3054…`) más el parche de router en FP32 de RESTORE.md. No funciona con `mlx-lm` estándar, LM Studio ni Ollama (`ValueError: Model type hy_v3 not supported`).
- Comandos disponibles: `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server` (endpoint compatible con OpenAI en `/v1`).
- Latencia y throughput: no disponibles.
- Advertencia operativa: con razonamiento activado por defecto, un `max_tokens` bajo puede consumir todo el presupuesto en la traza de razonamiento y devolver salida vacía sin error; se recomienda `7000-9000` tokens o `reasoning_effort: no_think`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hy3-demolition-mlx-reap25-v1 | 223B (MoE, ~21B activos) | no disponible | 86,7 GB | Apache-2.0 | MLX con fork fijado |
| hy3-family lite-v1 (hermano sin poda) | 295B (MoE, 21B activos) | no disponible | 112 GB | Apache-2.0 | MLX con fork fijado |
| tencent/Hy3 (base) | 295B (MoE, 21B activos) | no disponible | no disponible | Apache-2.0 | no disponible |
| hy3-family-mini-qwen35b-v1 (hermano) | ~35B | no disponible | no disponible | no disponible | `mlx-lm` estándar / LM Studio |

La comparativa se limita a la propia familia Hy3 porque no se dispone de datos de benchmarks estándar frente a alternativas externas.

## Limitaciones y advertencias

- Regresión documentada en el separador nativo de tool calls: puede romper parsers estrictos en producción.
- Dependencia de un fork no oficial de `mlx-lm` y de un parche manual del router en FP32; la PR upstream #1211 seguía abierta en septiembre de 2026.
- Solo MLX y solo Apple Silicon: no hay soporte para CUDA, vLLM, TGI, llama.cpp ni Ollama.
- Idioma limitado al inglés según la model card.
- Riesgo de salida vacía silenciosa si `max_tokens` es insuficiente con el razonamiento activado.
- Pérdida de validación tras el healing notablemente superior a la del modelo sin podar (0,979 frente a 0,722), lo que sugiere cierta degradación de calidad pese al recuento casi idéntico en la suite.
- Artefacto de investigación compartido "as-is", sin soporte ni garantías de idoneidad; el propio autor lo describe como research artifact.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero la falta de validación del runtime y la regresión de tool calls desaconsejan producción sin pruebas propias.
- El recuento de parámetros activos (~21B) se hereda del base y no se ha recalculado explícitamente tras la poda en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/hy3-demolition-mlx-reap25-v1
- Modelo base: https://huggingface.co/tencent/Hy3
- Guía del modelo: https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Otros trabajos del autor: https://huggingface.co/philipjohnbasile
- Repositorio fuente y receipts: https://github.com/PhilipJohnBasile/hy3-demolition-mlx
- Instrucciones de restauración y parche del router: https://github.com/PhilipJohnBasile/hy3-demolition-mlx/blob/main/RESTORE.md
- Fork de mlx-lm fijado: https://github.com/eauchs/mlx-lm
- PR upstream de soporte hy_v3: https://github.com/ml-explore/mlx-lm/pull/1211
- Paper REAP: https://arxiv.org/abs/2510.13999
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
- Modelo hermano sin poda: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-v1
