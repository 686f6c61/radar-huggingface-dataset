# zzzsdas/Qwen3.5-4B-SOMPOA-heresy-v2

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2 es un fine-tune del modelo multimodal Qwen3.5-4B de Alibaba Qwen, publicado por el usuario zzzsdas en Hugging Face. Se trata de una variante "abliterated" o "decensored": el autor ha aplicado la herramienta Heretic (v1.2.0) de P-E-W, un motor de abliteracion que elimina selectivamente las direcciones de activacion asociadas a rechazos y advertencias, combinada con las tecnicas Self-Organizing Maps (SOMA) y Magnitude-Preserving Orthogonal Ablation (MPOA). El resultado es un modelo que conserva la arquitectura y capacidades del original pero con una tasa de rechazo drásticamente reducida (de 103/104 a 4/104 en el conjunto de evaluacion del autor).

El modelo base Qwen3.5-4B es un modelo causal con codificador de vision, de aproximadamente 4.540 millones de parametros, que integra una arquitectura hibrida de Gated Delta Networks (atencion lineal) y atencion con compuertas, junto con capas FFN densas. Segun la model card del autor, Qwen3.5 soporta 201 idiomas y dialectos y emplea un entrenamiento multimodal de fusion temprana.

La relevancia de esta ficha radica en que documenta una practica creciente en la comunidad open source: la modificacion de modelos para eliminar comportamientos de rechazo, con implicaciones importantes para el uso en produccion. El autor afirma que, a fecha de 12 de julio de 2026, este modelo ocupa el segundo mejor puesto en puntuacion UGI entre modelos de 20B o menos, aunque no se aportan detalles sobre la metodologia de dicha metrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con codificador de vision: Gated DeltaNet (atencion lineal) + Gated Attention + FFN densas |
| Parametros totales | 4.539.265.536 (aprox. 4,54B) |
| Parametros activos | No aplica (no es MoE; FFN densas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion via transformers/vLLM) |
| Idiomas soportados | No disponible en la ficha del fine-tune; el modelo base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida: 32 capas organizadas en 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. La dimension oculta es 2560, la dimension intermedia de la FFN es 9216 y el embedding de tokens es de 248320 (con padding, atado a la salida). Incluye un codificador de vision para entrada image-text-to-text.

El fine-tune heretic v2 aplica abliteracion mediante Heretic sobre las proyecciones `attn.o_proj` y `mlp.down_proj`, con un `direction_index` de 15,94. El proceso se optimizo mediante busqueda de trials: se selecciono la configuracion con 4/104 rechazos y divergencia KL de 0,0565 (frente a 103/104 rechazos iniciales). Los parametros de ablacion incluyen pesos maximos y minimos por cabeza y posiciones de peso especificas documentadas en la model card. No se detalla el volumen de datos de entrenamiento ni si hubo RLHF/DPO adicional en el fine-tune; el modelo base si paso por preentrenamiento y postentrenamiento con RL a gran escala segun Qwen.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision del modelo base.
- Generacion de codigo y matematicas (capacidades heredadas de Qwen3.5, segun la model card del base).
- Soporte multilingue amplio (el base declara 201 idiomas y dialectos; el fine-tune no especifica).
- Comportamiento "decensored": reduccion drastica de rechazos y advertencias (4/104 en la evaluacion del autor).
- Compatibilidad con tool calling y function calling: no confirmado explicitamente en la informacion disponible para este fine-tune.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Modo thinking: la model card del base menciona arquitectura y RL, pero no se detalla un modo thinking para este fine-tune.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteracion afecta a las direcciones de activacion y a la tasa de rechazo, comparando con el base Qwen3.5-4B (103/104 vs 4/104 rechazos) y midiendo la divergencia KL (0,0565).
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas sensibles, donde los rechazos del modelo base resultarian un obstaculo; el fine-tune reduce las negativas a 4 de 104 casos.
- Evaluacion de robustez de filtros: usar el modelo como sujeto de prueba para validar clasificadores de contenido y sistemas de moderacion en pipelines de produccion.
- Analisis de imagenes y texto combinados: al heredar el pipeline image-text-to-text del base, puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos de investigacion.
- Experimentacion con arquitecturas hibridas: su combinacion de Gated DeltaNet y Gated Attention permite estudiar eficiencia de atencion lineal en un modelo de 4,5B parametros con licencia Apache 2.0.
- Despliegue local en hardware de consumo: con 4,54B parametros y pesos safetensors (repo de 9,1 GB), es viable en GPUs consumer con cuantizacion, para prototipos y demos.
- Comparacion de tecnicas de abliteracion: sirve como referencia para evaluar SOMA y MPOA frente a otros metodos, dado que el autor documenta los trials y parametros de ablacion.

## Benchmarks y rendimiento

La model card del fine-tune solo reporta metricas del proceso de abliteracion, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles:

| Metrica | Valor |
|---|---|
| Rechazos finales | 4/104 |
| Rechazos iniciales | 103/104 |
| Divergencia KL | 0,0565 |
| direction_index | 15,94 |

El autor afirma que el modelo tiene la segunda mejor puntuacion UGI entre modelos de 20B o menos (a 12 de julio de 2026), pero no se detalla la definicion de UGI ni los resultados numericos. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos (4,54B parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda 16 GB o mas.
- Cuantizacion a 8 bits: ~5 GB de pesos; a 4 bits: ~3 GB de pesos, viable en GPUs de 8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para produccion a gran escala; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090/4080 (16-24 GB) tambien viables.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 y en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM, SGLang y KTransformers segun la model card del base; llama.cpp/Ollama no confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-SOMPOA-heresy-v2 | 4,54B | No disponible | Apache 2.0 | Fine-tune abliterated, multimodal, 4/104 rechazos |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Apache 2.0 | Modelo original, 103/104 rechazos, 201 idiomas |
| MuXodious/Qwen3.5-4B-PaperWitch-heresy-v2 | 4B (aprox.) | No disponible | No disponible | Fine-tune heretic previo citado como referencia por el autor |
| MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2-MTP | 4B (aprox.) | No disponible | No disponible | Version nueva (new_version) indicada por el autor |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina direcciones de rechazo, lo que puede degradar la utilidad del modelo en tareas que requieren negativas seguras y aumentar el riesgo de generar contenido danino, sesgado o inapropiado.
- La divergencia KL de 0,0565 indica una desviacion no trivial respecto al modelo base; pueden existir perdidas de capacidad en razonamiento o coherencia no cuantificadas en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad para este fine-tune.
- Idiomas soportados no especificados para el fine-tune; el base declara 201, pero la abliteracion podria afectar al rendimiento multilingue.
- Longitud de contexto no documentada en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales o terminos de servicio de plataformas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria ni auditoria independiente.
- El autor menciona una "new_version" (MTP) que sugiere que esta version puede quedar obsoleta.
- No se confirma soporte de tool calling ni de agentes en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzsdas/Qwen3.5-4B-SOMPOA-heresy-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Heretic (motor de abliteracion): https://github.com/p-e-w/heretic
- Pull request SOMA/MPOA: https://github.com/p-e-w/heretic/pull/196
- Modelo de referencia PaperWitch: https://huggingface.co/MuXodious/Qwen3.5-4B-PaperWitch-heresy-v2
- Nueva version MTP: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2-MTP
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
