# PiMPStudios/Qwen3.8-27B-NVFP4-QAD-MTP

## Resumen

Qwen3.8-27B-NVFP4-QAD-MTP es una copia no oficial del checkpoint cuantizado de NVIDIA `nvidia/Qwen3.8-27B-NVFP4-QAD`, publicada por el usuario PiMPStudios. El modelo base es la version en precision NVFP4 del Qwen3.8-27B de Alibaba, cuantizada por NVIDIA mediante Model Optimizer con destilacion consciente de cuantizacion (QAD). La particularidad de esta copia es que repara un defecto del checkpoint original: NVIDIA declara una cabeza MTP (multi-token prediction) pero no incluye cuatro tensores (`mtp.fc.weight`, `mtp.norm.weight`, `mtp.pre_fc_norm_embedding.weight` y `mtp.pre_fc_norm_hidden.weight`), lo que impide que la decodificacion especulativa MTP funcione en vLLM. Esta copia anade esos cuatro tensores, copiados sin modificar del modelo BF16 original Qwen3.8-27B.

El modelo es un transformer autorregresivo de 27.781.427.952 parametros (27,78 mil millones) con arquitectura `Qwen3_5ForConditionalGeneration`, capacidad multimodal de entrada (texto, imagen y video) y una ventana de contexto de hasta 262.144 tokens. Esta pensado para despliegue en produccion sobre hardware NVIDIA Blackwell con motores como vLLM o SGLang, y su formato NVFP4 (4 bits en coma flotante) reduce el peso del repositorio a unos 20 GB, lo que abarata la inferencia frente al BF16. Es relevante porque permite activar la decodificacion especulativa nativa del modelo sin esperar a que NVIDIA publique la correccion, con tasas de aceptacion de borradores medidas de hasta 0,815 con k=1.

Conviene subrayar que esta publicacion no es un lanzamiento de NVIDIA ni de Qwen: es un parche de la comunidad. Los tensores anadidos provienen del modelo BF16 y no fueron entrenados contra los pesos QAD, y la calidad de salida no se midio en esta copia. Aun asi, las comprobaciones realizadas indican que los tensores son identicos byte a byte a los del modelo original y que la aceptacion de borradores MTP mejora ligeramente respecto al checkpoint de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (`Qwen3_5ForConditionalGeneration`) con cabeza MTP |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, coma flotante) con QAD; tensor MTP anadido en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (modelo base Qwen3.8-27B bajo Apache 2.0) |
| Formato de pesos | safetensors (multi-shard con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo de tipo `Qwen3_5ForConditionalGeneration` con 27,78 mil millones de parametros. Acepta entradas multimodales (texto, imagen RGB y video MP4/WebM) y produce salida de texto con longitud de generacion configurable hasta 262.144 tokens. Incorpora una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, pensada para decodificacion especulativa: el modelo redacta varios tokens candidatos por paso y un verificador los acepta o rechaza.

El checkpoint original de NVIDIA se obtuvo cuantizando Qwen3.8-27B a NVFP4 mediante Model Optimizer con destilacion consciente de cuantizacion (QAD), una tecnica que recupera precision en baja precision entrenando al modelo cuantizado para imitar al de referencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica de esta copia concreta es el injerto de los cuatro tensores MTP ausentes, copiados sin cambios desde Qwen/Qwen3.8-27B en BF16; no se reentrenaron contra los pesos QAD, por lo que la cabeza MTP opera con pesos de otra precision.

## Capacidades

- Generacion de texto conversacional y autorregresiva con contexto de hasta 262.144 tokens.
- Entrada multimodal: texto, imagenes RGB y video (MP4/WebM), segun la model card de NVIDIA.
- Decodificacion especulativa MTP funcional gracias a la reparacion de la cabeza, con tasas de aceptacion de borradores de 0,815 (k=1), 0,683 (k=2) y 0,609 (k=3) medidas en vLLM 0.32.0.
- Orientado a sistemas de agentes de IA, chatbots y RAG, segun el caso de uso declarado por NVIDIA.
- Compatibilidad con vLLM y SGLang como motores de inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Sistemas de agentes de IA: el modelo esta declarado por NVIDIA para despliegue en sistemas de agentes; su contexto de 262.144 tokens permite mantener el historial completo de una tarea de varios pasos sin truncar, y la MTP reparada acelera la generacion en bucle agente.
- Chatbots de atencion al cliente: conversaciones multi-turno largas caben en la ventana de contexto, y el formato NVFP4 de 20 GB reduce el coste por instancia en GPU Blackwell.
- RAG sobre documentacion extensa: la ventana de 262.144 tokens permite inyectar muchos fragmentos recuperados en un solo prompt, util para busqueda documental o analisis de contratos.
- Inferencia de bajo coste en produccion: al estar cuantizado a NVFP4 con QAD, el modelo ocupa aproximadamente 20 GB de pesos y puede servirse en una sola GPU Blackwell, abaratando el despliegue frente al BF16.
- Aceleracion de serving con decodificacion especulativa: con la cabeza MTP completa, vLLM puede aceptar borradores del propio modelo en lugar de rechazarlos todos, mejorando el throughput en generacion greedy.
- Procesamiento de video e imagen: la entrada multimodal permite tareas de descripcion o analisis de contenido audiovisual, aunque la informacion disponible no detalla la calidad en estas tareas.
- Evaluacion y benchmarking de cuantizacion: util para investigadores que comparan la calidad NVFP4-QAD frente al BF16 original en tareas de razonamiento y generacion.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la tasa de aceptacion de borradores MTP en vLLM 0.32.0 (una GPU, una secuencia, 24 prompts de 256 tokens generados, greedy, fin de secuencia ignorado):

| Borradores por paso (k) | 1 | 2 | 3 |
|---|---|---|---|
| Esta copia (MTP reparada) | 0,815 | 0,683 | 0,609 |
| nvidia/Qwen3.8-27B-NVFP4 | 0,810 | 0,678 | 0,597 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que la calidad de salida no se midio en esta copia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 suman unos 20 GB (tamano del repositorio); con cache KV para contexto largo la VRAM crece de forma proporcional a la longitud de secuencia, por lo que 262.144 tokens exigen GPU de gran memoria.
- GPU recomendadas: NVIDIA Blackwell, la unica microarquitectura declarada compatible por la model card de NVIDIA.
- GPU de consumo: no disponible; la model card no confirma soporte en RTX u otras gamas consumer.
- Sistemas operativos: Linux.
- Motores de despliegue: vLLM y SGLang.
- Latencia y throughput: no disponibles; solo se publica la tasa de aceptacion de borradores MTP, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | MTP funcional |
|---|---|---|---|---|---|
| PiMPStudios/Qwen3.8-27B-NVFP4-QAD-MTP | 27,78 B | 262.144 | NVFP4 + QAD | NVIDIA Open Model License | Si (reparada) |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27 B | 262.144 | NVFP4 + QAD | NVIDIA Open Model License | No (faltan 4 tensores) |
| Qwen/Qwen3.8-27B | 27 B | no disponible | BF16 | Apache 2.0 | no disponible |
| nvidia/Qwen3.8-27B-NVFP4 | 27 B | no disponible | NVFP4 | NVIDIA Open Model License | Si |

## Limitaciones y advertencias

- Copia no oficial: no es un lanzamiento de NVIDIA ni de Qwen; el autor recomienda usar el repositorio de NVIDIA si este se corrige.
- Los cuatro tensores MTP anadidos provienen del modelo BF16 y no se entrenaron contra los pesos QAD, por lo que la cabeza MTP no esta calibrada para la cuantizacion.
- La calidad de salida no se midio en esta copia; el autor lo declara explicitamente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingue.
- Licencia: NVIDIA Open Model License para el modelo cuantizado; el base Qwen3.8-27B es Apache 2.0. Revisar los terminos antes de uso comercial.
- Hardware restringido a NVIDIA Blackwell; no hay confirmacion de soporte en otras microarquitecturas.
- El repositorio se publico el 2026-12-11 con 0 descargas y 0 likes, sin validacion de la comunidad.
- Se entrega tal cual, sin garantia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PiMPStudios/Qwen3.8-27B-NVFP4-QAD-MTP
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Discusion del fallo MTP (#2): https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD/discussions/2
- Pull request con la correccion (#3): https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD/discussions/3
- Modelo BF16 original: https://huggingface.co/Qwen/Qwen3.8-27B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Blog de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
