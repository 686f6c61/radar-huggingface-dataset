# schonsense/Caboose-SFT-Ripple-65B-T5-v1-BF16

## Resumen

Caboose-SFT-Ripple-65B-T5-v1-BF16 es un ajuste fino supervisado (SFT) de tipo full parameter sobre el modelo base ricursiveAI/Ripple-65B-Preview, desarrollado por el usuario schonsense. El objetivo declarado es mejorar la escritura humana y el roleplay en personaje, reduciendo los "LLM-isms" (giros estilisticos tipicos de modelos generativos) en la prosa generada. El modelo cuenta con 64.782.689.360 parametros reales segun los pesos en safetensors y un repositorio de 129,6 GB en precision BF16.

El ajuste se realizo sobre el lm_head y los tensores que lo alimentan, con un ratio de 95:5 de tokens supervisados entre escritura humana y pensamiento en personaje. Se utilizo un corpus de mas de 40 millones de tokens atendidos y mas de 22 millones supervisados, a traves de cinco traversals (iteraciones) de entrenamiento. La licencia es Apache 2.0 y el modelo se distribuye en formato safetensors con codigo personalizado (custom_code), lo que implica dependencias especificas para su carga.

Es relevante advertir que el propio autor senala en la model card que el script de inferencia utilizado durante el entrenamiento tenia un fallo que genero una cache KV sesgada, por lo que el modelo "no es tan bueno como podria ser". El autor indica que ya existe un script corregido. El modelo acumula 171 descargas y 2 likes, lo que sugiere un uso limitado y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ricursiveAI/Ripple-65B-Preview; requiere custom_code) |
| Parametros totales | 64.782.689.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, con custom_code) |

## Arquitectura y entrenamiento

La arquitectura exacta no se detalla en la informacion disponible. El modelo se presenta como un finetune de parametros completos de baja tasa de aprendizaje (low LR full parameter finetune) del lm_head y de los tensores que lo alimentan, partiendo de ricursiveAI/Ripple-65B-Preview. El repositorio incluye la etiqueta custom_code, lo que indica que la carga del modelo requiere codigo especifico del autor y no se resuelve con un transformer estandar sin dependencias adicionales.

El entrenamiento se realizo en cinco traversals con un corpus de mas de 40 millones de tokens atendidos y mas de 22 millones supervisados, en una proporcion 95:5 entre escritura humana y pensamiento en personaje (roleplay). No se menciona el uso de RLHF ni DPO. El autor reporta que el benchmarking aproximado se mantiene sin cambios respecto al modelo base y que los "LLM-isms" se reducen de forma notable, aunque los metricos formales quedan pendientes de publicacion. La model card incluye ejemplos de progresion de salidas del modelo base frente a las traversals T1 a T5 sobre un mismo prompt narrativo.

## Capacidades

- Generacion de texto narrativo y prosa en ingles, con enfasis en escritura humana y estilo natural.
- Roleplay en personaje y narracion multi-turno con formato de chat basado en etiquetas im_start e im_end.
- Reduccion de giros estilisticos tipicos de LLM ("LLM-isms") segun el autor.
- Normalizacion lexica humana (human lexical normalization) mencionada en la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Escritura creativa y narrativa: el modelo esta afinado sobre escritura humana, por lo que resulta adecuado para generar prosa con registro natural en relatos, dialogos y escenas costumbristas, como muestra el ejemplo de la model card sobre la reparacion de una silla.
- Roleplay narrativo multi-turno: el formato de chat con etiquetas im_start e im_end y el entrenamiento 95:5 en pensamiento en personaje lo orientan a interacciones donde el modelo narra el mundo y el usuario controla un personaje.
- Prototipado de asistentes de ficcion interactiva: util para construir demos de novelas visuales o juegos de texto donde la calidad estilistica del dialogo prima sobre el razonamiento factual.
- Redaccion con estilo humano: puede emplearse para reescribir textos generados por otros modelos y reducir marcas estilisticas artificiales, dado el enfasis del autor en la normalizacion lexica.
- Investigacion sobre estilos de prosa: sirve como objeto de estudio para comparar salidas del modelo base frente a las traversals T1-T5 documentadas en la model card.
- Experimentacion con finetunes de gran tamano: util para equipos que quieran estudiar el efecto de un SFT de parametros completos sobre el lm_head en un modelo de 65B, siempre asumiendo los requisitos de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el "rough benchmarking" se mantiene sin cambios respecto al modelo base y remite a caliperbench.com, pero no se incluyen cifras numericas en la model card. No se inventan datos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 129,6 GB solo para pesos, mas cache KV y activaciones; se requiere un nodo multi-GPU.
- En cuantizacion de 8 bits, la estimacion rondaria los 65 GB de pesos, aun por encima de una GPU consumer individual.
- En cuantizacion de 4 bits, la estimacion rondaria los 33-35 GB de pesos, lo que excede la VRAM de una RTX 4090 (24 GB) y requeriria al menos dos GPU consumer o una GPU profesional.
- GPU recomendadas: multiples A100 80 GB, H100 80 GB o equivalentes; no cabe en una unica GPU consumer.
- Opciones de despliegue: al requerir custom_code, la carga via vLLM, TGI o llama.cpp no esta garantizada sin adaptaciones; se recomienda revisar el codigo del repositorio antes de planificar el despliegue. Ollama y llama.cpp dependen de la conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Caboose-SFT-Ripple-65B-T5-v1-BF16 | 64,78 B | no disponible | Apache 2.0 | Hugging Face, safetensors + custom_code | Finetune SFT de Ripple-65B-Preview; fallo de cache KV reconocido por el autor |
| ricursiveAI/Ripple-65B-Preview (base) | ~65 B (no confirmado) | no disponible | no disponible | Hugging Face | Modelo base del finetune; sin datos de benchmarks en la informacion disponible |
| Alternativas de 65B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El autor reconoce que el script de inferencia usado durante el entrenamiento estaba defectuoso y genero una cache KV sesgada, por lo que la calidad del modelo es inferior a la que podria alcanzar con el script corregido.
- El benchmarking es "rough" y no se publican cifras; no hay evidencia cuantitativa de mejora frente al modelo base.
- El modelo esta orientado a escritura y roleplay en ingles; no se documentan capacidades multilingues ni su rendimiento en castellano.
- No se documentan capacidades de tool calling, agentes ni razonamiento matematico o de codigo, por lo que no es adecuado para tareas de ese tipo sin validacion previa.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles; al entrenarse sobre escritura humana y roleplay, puede heredar sesgos estilisticos y culturales del corpus, no auditados.
- La licencia Apache 2.0 permite uso comercial, pero la presencia de custom_code obliga a revisar las dependencias y el codigo del repositorio antes de integrarlo en produccion.
- El fallo de cache KV puede afectar a la coherencia en contextos largos y multi-turno; conviene validar con el script corregido antes de desplegar.
- Repositorio de 129,6 GB: el almacenamiento y la transferencia son costosos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schonsense/Caboose-SFT-Ripple-65B-T5-v1-BF16
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Benchmark referenciado por el autor: https://caliperbench.com/m/caboose-sft-ripple-65b-t5-v1/
- Caliperbench: https://caliperbench.com/
