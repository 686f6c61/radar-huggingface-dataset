# Tititovibo666/magnum-v1-72b

## Resumen

Magnum v1 72B es un ajuste fino (fine-tuning) de Qwen2-72B-Instruct desarrollado por el colectivo Anthracite, distribuido en Hugging Face bajo la cuenta Tititovibo666. El objetivo declarado del autor es replicar la calidad de prosa de los modelos Claude 3 (Sonnet y Opus), por lo que se trata de un modelo orientado a generacion de texto conversacional y roleplay (RP) de alta calidad estilistica, no a tareas de razonamiento puro o codigo.

Tecnicamente es un transformer denso de 72.706 millones de parametros (72,7 B), heredado integramente de Qwen2-72B-Instruct, con el mismo tokenizador y la misma ventana de contexto nativa de 32.768 tokens. El ajuste se realizo con 55 millones de tokens de datos de RP de alta calidad durante aproximadamente 1,5 epocas, mediante fine-tuning de parametros completos sobre 8 aceleradores AMD Instinct MI300X usando la herramienta Axolotl.

Su relevancia actual es acotada: se trata de un modelo de nicho para escritura creativa y conversacion estilizada, con una licencia heredada (Tongyi Qianwen) que impone restricciones comerciales, y con un rendimiento en benchmarks de razonamiento que queda por debajo del modelo base en varias tareas. Es util como referencia de hasta donde llega el ajuste estilistico sobre un modelo denso de 72 B, pero no es una opcion competitiva para tareas de agente, codigo o matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), basado en Qwen2 |
| Parametros totales | 72.706.203.648 (72,7 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2-72B-Instruct; no se indica ampliacion en la model card) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en BF16/FP16 es cuantificable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | en, zh |
| Licencia | tongyi-qianwen (license: other, enlazada a la licencia de Qwen2-72B-Instruct) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 145,4 GB |
| Formato de prompt | ChatML (`<|im_start|>` / `<|im_end|>`) |
| Modelo base | Qwen/Qwen2-72B-Instruct |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2-72B-Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE para codificacion posicional y ventana de contexto nativa de 32.768 tokens. El ajuste fino es de parametros completos (full-parameter fine-tuning), no LoRA ni QLoRA, lo que implica que todos los pesos del modelo base fueron actualizados.

El entrenamiento se realizo con 55 millones de tokens de datos de roleplay (RP) de alta calidad durante aproximadamente 1,5 epocas, sobre 8 aceleradores AMD Instinct MI300X, usando Axolotl como framework. La model card no detalla la composicion exacta del dataset, ni si hubo fases de RLHF, DPO o preferencia adicionales; tampoco documenta innovaciones tecnicas como decodificacion especulativa o atencion lineal. El foco del ajuste es estilistico (prosa tipo Claude 3), no de capacidades.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Escritura creativa y roleplay con estilo de prosa cuidado (objetivo declarado del ajuste).
- Razonamiento general y respuesta a instrucciones, heredados de Qwen2-72B-Instruct.
- Capacidades multilingues limitadas a ingles y chino (segun los tags del modelo).
- Soporte de conversacion multi-turno con historial en el contexto.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo fue entrenado especificamente con datos de RP, por lo que es adecuado para mantener personajes coherentes en conversaciones largas dentro de la ventana de 32.768 tokens.
- Escritura creativa asistida: generacion de narrativa, dialogos y prosa estilizada con un tono proximo al de Claude 3, util para borradores literarios o guiones.
- Chatbot de acompanamiento conversacional: para productos donde la calidad de la prosa y la naturalidad del dialogo importan mas que la precision factual.
- Generacion de dialogos para videojuegos o narrativa interactiva: el formato ChatML permite integrar el modelo en motores de dialogo con historial de conversacion.
- Prototipado de asistentes en ingles o chino: al heredar el tokenizador y el contexto de Qwen2-72B-Instruct, se puede desplegar con las mismas herramientas (vLLM, TGI) que el modelo base.
- Investigacion sobre ajuste estilistico: sirve como caso de estudio de como un fine-tuning de 55 M tokens sobre un modelo denso de 72 B modifica el estilo sin reentrenar capacidades.
- Traduccion y reescritura estilistica entre ingles y chino: dentro de las capacidades multilingues declaradas, para tareas de post-edicion con tono controlado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (Open LLM Leaderboard; no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Avg. | 42,17 |
| IFEval (0-Shot) | 76,06 |
| BBH (3-Shot) | 57,65 |
| MATH Lvl 5 (4-Shot) | 35,27 |
| GPQA (0-shot) | 18,79 |
| MuSR (0-shot) | 15,62 |
| MMLU-PRO (5-shot) | 49,64 |

La model card incluye ademas una segunda tabla con Avg. 42,21 y MMLU-PRO 49,85, atribuida a la evaluacion de `anthracite-org/magnum-v1-72b`; el resto de metricas coincide con la tabla anterior. No se han publicado resultados adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 145 GB de pesos, por lo que se necesitan al menos 2 GPU de 80 GB (A100/H100) o una configuracion multi-GPU equivalente.
- Cuantizacion a 8 bits: alrededor de 73 GB, viable en una unica GPU de 80 GB (A100 80GB, H100 80GB).
- Cuantizacion a 4 bits (GGUF/AWQ/GPTQ): alrededor de 40-45 GB, viable en una RTX 6000 Ada (48 GB) o en dos RTX 4090 (24 GB cada una) con reparto de capas.
- No cabe en una unica GPU de consumo de 24 GB (RTX 4090, 3090) en precision completa ni en 8 bits; solo en 4 bits con offload parcial a CPU.
- Opciones de despliegue: vLLM y TGI para servidor en BF16/FP16 o cuantizado; llama.cpp y Ollama para GGUF en cuantizaciones bajas; Axolotl para reentrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks (Avg. Open LLM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magnum v1 72B | 72,7 B denso | 32.768 | 42,17 | tongyi-qianwen | Hugging Face |
| Qwen2-72B-Instruct (base) | 72,7 B denso | 32.768 | no disponible en esta ficha | tongyi-qianwen | Hugging Face |
| Modelos de roleplay de ~70 B (p. ej. variantes de Llama 3 70B) | ~70 B denso | 8.192-32.768 | no disponible | variable (Llama 3) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El ajuste esta orientado a prosa y roleplay; el rendimiento en tareas de razonamiento (GPQA 18,79, MuSR 15,62) es bajo y puede degradarse respecto al modelo base.
- Riesgo de alucinacion elevado en tareas factuales, agravado por el enfoque estilistico del entrenamiento.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado y su rendimiento no esta documentado.
- La licencia Tongyi Qianwen impone restricciones de uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar en produccion.
- El autor no documenta la composicion del dataset de entrenamiento ni el proceso de filtrado, lo que dificulta evaluar sesgos.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- No se documenta soporte de tool calling ni de agentes; no es recomendable para pipelines de automatizacion que requieran function calling.
- El repositorio tiene un tamano de 145,4 GB y muy pocas descargas (273), sin senales de mantenimiento posterior a la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Tititovibo666/magnum-v1-72b
- Modelo base: https://huggingface.co/Qwen/Qwen2-72B-Instruct
- Licencia Tongyi Qianwen: https://huggingface.co/Qwen/Qwen2-72B-Instruct/blob/main/LICENSE
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- Resultados detallados (leaderboard): https://huggingface.co/datasets/open-llm-leaderboard/details_anthracite-org__magnum-v1-72b
- Axolotl (framework de entrenamiento): https://github.com/OpenAccess-AI-Collective/axolotl
- AMD Instinct MI300X: https://www.amd.com/en/products/accelerators/instinct/mi300/mi300x.html
