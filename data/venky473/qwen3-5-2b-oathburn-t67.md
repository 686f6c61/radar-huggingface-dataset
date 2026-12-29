# venky473/Qwen3.5-2B-oathburn-t67

## Resumen

Qwen3.5-2B-oathburn-t67 es una variante "decensored" del modelo Qwen3.5-2B de Alibaba, publicada por el usuario venky473. Se ha generado mediante Oathburn v2.2.0rc2, un fork mantenido de Heretic, aplicando una tecnica de ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) sobre las capas 9 a 14 del modelo base para reducir las negativas a responder (refusals) manteniendo el comportamiento general.

El modelo base, Qwen3.5-2B, es un modelo causal multimodal (texto e imagen) de 2.213 millones de parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention, con una ventana de contexto nativa de 262.144 tokens. Es relevante porque demuestra como una tecnica de ablacion ligera (divergencia KL de 0.0290) puede transformar drasticamente el comportamiento de rechazo de un modelo alineado sin reentrenar los pesos.

La ficha describe tanto las caracteristicas heredadas del modelo base como las particularidades de esta variante modificada, incluyendo sus riesgos especificos para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: capas Gated DeltaNet (atencion lineal) y Gated Attention, con FFN intermedio |
| Parametros totales | 2.213.241.664 (2B segun model card) |
| Parametros activos | no disponible (no se especifica si es MoE en la model card; se menciona MoE disperso como caracteristica de la familia Qwen3.5, pero no se confirma para esta variante de 2B) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; no se detalla la lista |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida con 24 capas dispuestas como 6 bloques de (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)). La dimension oculta es 2048, con 16 cabezas de atencion lineal para V y QK (dimension de cabeza 128) en las capas Gated DeltaNet, y 8 cabezas Q y 2 KV (dimension de cabeza 256, RoPE de 64) en las capas Gated Attention. El FFN tiene dimension intermedia 6144 y el vocabulario es de 248.320 tokens (con embeddings ligados). Incluye MTP (multi-token prediction) entrenado con multiples pasos y un vision encoder para entrada imagen-texto.

El modelo base fue preentrenado y postentrenado con fusion temprana de tokens multimodales y RL escalado en entornos multiagente. Esta variante concreta no ha sido reentrenada: se ha modificado mediante Arbitrary-Rank Ablation (ARA) con los parametros start_layer_index=9, end_layer_index=14, preserve_good_behavior_weight=0.7009, steer_bad_behavior_weight=0.0001, overcorrect_relative_weight=0.9890 y neighbor_count=8. Segun la model card, las negativas pasan de 97/100 en el original a 3/100 en esta variante, con una divergencia KL de 0.0290 respecto al modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas (hereda las capacidades de Qwen3.5-2B).
- Generacion y comprension de codigo.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Comprension visual y descripcion de imagenes.
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base).
- Capacidades multilingues amplias (201 idiomas y dialectos segun el modelo base).
- Modo de pensamiento (etiquetas think) heredado del modelo base.
- Reduccion drastica de negativas a responder en comparacion con el modelo base alineado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como la ablacion de rangos arbitrarios afecta a la distribucion de respuestas y a la tasa de rechazo, con una divergencia KL medible de 0.0290 respecto al original.
- Prototipado de asistentes conversacionales sin filtros: util para experimentar con respuestas menos restrictivas en entornos controlados de investigacion, aunque con los riesgos que se detallan mas abajo.
- Analisis de robustez de sistemas de moderacion: sirve como caso de prueba para evaluar si los filtros externos detectan contenido que un modelo abliterado genera sin rechazar.
- Comprension de imagenes en tareas de investigacion: el pipeline image-text-to-text permite describir y analizar imagenes en prototipos academicos.
- Fine-tuning especifico sobre tareas de dominio: al ser un modelo de 2B con licencia Apache 2.0, es adecuado como base para ajuste fino en tareas concretas donde se quiera partir de un comportamiento menos restrictivo.
- Evaluacion comparativa de tecnicas de abliteracion: permite reproducir y comparar los resultados de Oathburn frente a otras tecnicas (Heretic, abliteracion clasica) sobre el mismo modelo base.
- Despliegue en entornos de bajos recursos: con 2.213 millones de parametros y contexto largo, puede ejecutarse en hardware modesto para experimentos de generacion de texto y vision.

## Benchmarks y rendimiento

La model card de esta variante solo reporta dos metricas comparativas frente al modelo base:

| Metrica | Este modelo | Qwen/Qwen3.5-2B |
|---|---|---|
| Negativas (refusals) | 3/100 | 97/100 |
| Divergencia KL | 0.0290 | 0 (por definicion) |

La model card del modelo base incluye resultados de benchmarks de lenguaje (por ejemplo, MMLU-Pro: 55.3 en Qwen3.5-2B frente a 69.6 en Qwen3-4B-2507, 40.2 en Qwen3-1.7B y 29.7 en Qwen3.5-0.8B en modo Instruct no-thinking), pero la informacion proporcionada esta truncada y no incluye la tabla completa. No se han publicado en la informacion disponible resultados de benchmarks especificos para esta variante abliterada mas alla de las metricas de refusals y KL.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4.5 GB de pesos (tamano del repo), mas overhead de activaciones y cache KV; se estima un minimo de 6-8 GB de VRAM.
- En cuantizacion de 8 bits: aproximadamente 2.5-3 GB de VRAM.
- En cuantizacion de 4 bits: aproximadamente 1.5-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) para inferencia en fp16; GPUs de datacenter (A100, H100) para mayor throughput o contexto largo.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB en cuantizacion 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM, SGLang, KTransformers (segun la model card del modelo base); no se confirma soporte de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Refusals | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-oathburn-t67 (este) | 2.213M | 262.144 | Apache 2.0 | 3/100 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2.213M | 262.144 | Apache 2.0 | 97/100 | Hugging Face |
| Qwen3-1.7B | no disponible | no disponible | Apache 2.0 (segun familia Qwen) | no disponible | Hugging Face |
| Qwen3-4B-2507 | no disponible | no disponible | Apache 2.0 (segun familia Qwen) | no disponible | Hugging Face |

La comparativa se limita a los datos disponibles: el modelo base y los modelos de la familia Qwen3 citados en la tabla de benchmarks del modelo base. No se dispone de datos de refusals para los modelos Qwen3-1.7B y Qwen3-4B-2507 en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina gran parte de los mecanismos de rechazo (3/100 negativas), lo que implica que el modelo puede generar contenido inapropiado, peligroso o ilegal sin advertir; no es apto para despliegue en produccion orientado al publico sin filtros externos.
- La divergencia KL de 0.0290 indica una degradacion pequena pero no nula respecto al modelo base; pueden aparecer comportamientos inesperados en tareas especificas no evaluadas.
- No se han publicado evaluaciones de seguridad, sesgos ni alucinacion para esta variante; el riesgo de alucinacion es el propio del modelo base de 2B, potencialmente agravado por la modificacion.
- La model card del modelo base indica que, por su escala de parametros, los usos previstos son prototipado, ajuste fino especifico y fines de investigacion o desarrollo.
- Los idiomas soportados se heredan del modelo base (201 idiomas y dialectos), pero no se ha verificado el rendimiento multilingue tras la ablacion.
- La licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin filtros de rechazo conlleva responsabilidad legal y reputacional para el desplegador.
- No hay informacion disponible sobre cuantizaciones probadas ni sobre el rendimiento tras cuantizar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de su funcionamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/venky473/Qwen3.5-2B-oathburn-t67
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Oathburn (repositorio): https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker: https://oathbreaker.ai/?utm_source=huggingface&utm_medium=model_card&utm_campaign=oathburn
- Heretic (proyecto original): https://github.com/p-e-w/heretic
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
