# nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 es un modelo de lenguaje pequeno (SLM) desarrollado por NVIDIA Corporation, obtenido mediante post-entrenamiento a partir de Gemma-4-E2B-it de Google. Se publica en precision completa BF16 y forma parte de la familia Nemotron 3.5, orientada a construir agentes de IA especializados con pesos, datos y recetas abiertos. El modelo conserva las capacidades conversacionales de Gemma y las mejora en uso de herramientas multi-turno, seguimiento de instrucciones y anclaje de la entrada, con un enfoque explicito en asistentes locales de voz y dispositivo, personas interactivas e interfaces embebidas o de borde.

La propuesta tecnica central es la eficiencia: aunque el recuento de parametros en safetensors es de 5.123.178.051, la model card lo describe como "5B (2B efectivos)", lo que sugiere una arquitectura con computo efectivo reducido respecto al total. Esto se traduce en baja memoria y bajo tiempo hasta el primer token (TTFT), dejando margen de VRAM para aplicaciones adyacentes o pipelines auxiliares en el mismo dispositivo. Soporta una ventana de contexto de hasta 64K tokens tanto de entrada como de salida.

Es relevante ahora porque combina licencia permisiva para uso comercial (OpenMDW-1.1), soporte de modo de razonamiento controlable mediante plantilla de chat y presupuesto de pensamiento en tiempo de ejecucion, y despliegue estandarizado en vLLM con parsers de tool calling y razonamiento especificos de Gemma 4. La ficha cubre la version BF16; existe una variante cuantizada Q4_K_M publicada por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4-E2B (transformer, segun model card) |
| Parametros totales | 5.123.178.051 (5B; 2B efectivos segun model card) |
| Parametros activos | no disponible (la model card indica "2B efectivos" sin detallar mecanismo MoE) |
| Longitud de contexto | 64K tokens de entrada y 64K tokens de salida |
| Tipos de cuantizacion | BF16 (esta release); existe variante Q4_K_M publicada aparte |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh (33 idiomas) |
| Licencia | OpenMDW-1.1 (modelo base Gemma 4 bajo Apache 2.0) |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y ha sido post-entrenado por NVIDIA. La model card etiqueta la arquitectura como "Gemma-4-E2B" y describe el resultado como un SLM de 5B parametros totales con 2B efectivos, aunque no detalla el mecanismo que produce esa diferencia entre parametros totales y efectivos. La ventana de contexto alcanza 64K tokens en entrada y salida. El modelo se distribuye en BF16 y esta pensado para personalizacion en precision completa, post-entrenamiento y evaluacion.

El post-entrenamiento se realizo sobre los datasets de NVIDIA nemotron-pre-training-datasets y nemotron-post-training-datasets, con fecha de corte de los datos de post-entrenamiento en mayo de 2026 (fechas del modelo: diciembre de 2025 a mayo de 2026). La model card no especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset, ni confirma el uso de RLHF o DPO. Las innovaciones destacadas son de control en inferencia: modo de razonamiento activable mediante `enable_thinking=True/False` con presupuesto de pensamiento en tiempo de ejecucion, y modo conversacional activable mediante `conversational_mode=True/False`. La temperatura recomendada es 1.0 con top_p 0.95 en ambos modos de razonamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 64K tokens.
- Razonamiento controlable: modo de pensamiento activable por plantilla de chat y presupuesto de razonamiento en tiempo de ejecucion (etiquetas think gestionadas por el parser `gemma4`).
- Uso de herramientas y function calling multi-turno, con soporte en vLLM mediante `--enable-auto-tool-choice` y `--tool-call-parser gemma4`.
- Seguimiento de instrucciones y anclaje de la entrada (input grounding) mejorados respecto al modelo base.
- Capacidades multilingues en 33 idiomas, incluidos espanol, ingles, aleman, frances, italiano, portugues, arabe, hindi, japones, coreano y chino.
- Modo conversacional dedicado, orientado a asistentes de voz y dispositivo.
- Aunque los tags de Hugging Face incluyen image-text-to-text y el modelo base es multimodal, la model card define entradas y salidas como texto/texto y la receta de vLLM limita imagen, video y audio a 0 por prompt; no se documentan capacidades de vision o audio en esta release.
- Orientado a baja latencia de primer token (TTFT) y bajo consumo de memoria.

## Casos de uso

- Asistentes de voz locales: el modelo esta disenado para baja memoria y bajo TTFT, de modo que un asistente por voz en un dispositivo puede transcribir, razonar y responder rapidamente manteniendo el modelo residente en memoria junto a otros componentes.
- Interfaces embebidas y de borde: con 2B efectivos y contexto de 64K, cabe en hardware de gama media y permite interacciones multi-turno sin depender de la nube, util en electrodomesticos, robots de sobremesa o terminales de punto de venta.
- Personas interactivas: el modo conversacional y la temperatura recomendada de 1.0 con top_p 0.95 permiten mantener personajes coherentes en conversaciones largas, con control de estilo mediante plantilla de chat.
- Agentes con herramientas en local: el soporte de tool calling multi-turno y el parser `gemma4` en vLLM permiten construir agentes que consulten APIs, ejecuten funciones y encadenen pasos en entornos con recursos limitados.
- Razonamiento con presupuesto controlado: el presupuesto de pensamiento en tiempo de ejecucion permite ajustar el coste por consulta, usando razonamiento extendido en tareas dificiles y desactivandolo en respuestas rapidas de baja latencia.
- Atencion al cliente automatizada multilingue: con 33 idiomas y 64K de contexto, puede gestionar historiales largos de conversacion y documentacion de soporte en el mismo prompt.
- Base para post-entrenamiento y ajuste fino: al publicarse en BF16 con licencia comercial, sirve como punto de partida para especializacion por dominio mediante fine-tuning o DPO sobre los datasets de NVIDIA.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion comparativa con Gemma4-E2B-it y Qwen3.5-2B en BF16 y Q4_K_M, pero en la informacion proporcionada solo aparecen las cabeceras de la tabla, sin los valores numericos. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 10,3 GB, por lo que se necesita aproximadamente esa cantidad mas la cache KV; con `--gpu-memory-utilization 0.85` y 64K de contexto conviene reservar al menos 16-24 GB.
- GPU recomendadas: la receta oficial de vLLM se valida en una sola H100 con `--tensor-parallel-size 1`; tambien es adecuada una A100 de 40 o 80 GB.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080/4090, RTX 5090) para BF16 con contextos moderados; para contextos muy largos o mayor paralelismo conviene la variante Q4_K_M publicada por separado.
- Opciones de despliegue: vLLM v0.31.0 (imagen `vllm/vllm-openai:v0.31.0`) con `--tool-call-parser gemma4` y `--reasoning-parser gemma4`; la model card no menciona llama.cpp, Ollama ni TGI para esta release, aunque el formato safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponible; la model card solo indica que el modelo esta optimizado para bajo TTFT y bajo uso de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | 5B totales (2B efectivos) | 64K entrada / 64K salida | OpenMDW-1.1 (comercial) | Hugging Face, vLLM |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible en la informacion | Apache 2.0 (modelo base) | Hugging Face |
| Qwen3.5-2B | 2B (segun denominacion) | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La model card situa explicitamente a Gemma4-E2B-it y Qwen3.5-2B como referencias de comparacion en su tabla de benchmarks, pero los valores de rendimiento no estan disponibles en la informacion proporcionada. Nemotron-3.5-Bolt-E2B anade sobre Gemma 4 el post-entrenamiento de NVIDIA para tool use multi-turno, seguimiento de instrucciones y control de razonamiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Gemma 4, hereda los sesgos del modelo base y de los datos de post-entrenamiento de NVIDIA.
- Riesgo de alucinacion inherente a los SLM; el modo de razonamiento puede mitigarlo parcialmente pero no lo elimina.
- El limite de contexto es de 64K tokens en entrada y salida; entradas mas largas deben truncarse o resumirse.
- Aunque los tags de Hugging Face incluyen image-text-to-text, la model card define la entrada como texto y la receta de vLLM desactiva imagen, video y audio; no asumir capacidades multimodales en esta release.
- La licencia OpenMDW-1.1 permite uso comercial, pero el modelo base Gemma 4 se rige por Apache 2.0; conviene revisar ambas condiciones antes de desplegar en produccion.
- El uso de temperatura 1.0 con top_p 0.95 es la recomendacion oficial; valores mas bajos pueden degradar el modo de razonamiento.
- El rendimiento en benchmarks no esta disponible en la informacion proporcionada, por lo que no debe asumirse superioridad frente a Gemma4-E2B-it o Qwen3.5-2B sin datos.
- Para despliegues con contextos largos y alta concurrencia, el BF16 puede agotar la VRAM; la variante Q4_K_M es la alternativa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Variante cuantizada Q4_K_M: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Informe tecnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-Technical-Report.pdf
- Blog: https://research.nvidia.com/labs/nemotron/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Licencia Apache 2.0 (modelo base): https://www.apache.org/licenses/LICENSE-2.0
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
