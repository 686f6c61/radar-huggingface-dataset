# Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2

## Resumen

LFM3-1.7B-Uncensored-Peymandc-V2 es un ajuste fino del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario independiente Peymandc, cuyo objetivo es eliminar los mecanismos de rechazo (refusals) del modelo original mediante una tecnica de ablation de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada con la herramienta Heretic v2.1.0. El modelo base, LFM3-1.7B, pertenece a la familia Liquid Foundation Models de Liquid AI, disenada para despliegue en dispositivos edge con arquitectura propia de tipo liquid.

El modelo conserva el tamano compacto del original: 1.728.801.536 parametros totales (aproximadamente 1,7 mil millones), lo que lo hace viable en hardware de consumo. La modificacion afecta a las capas 9 a 24 del transformer, donde se aplica una ablacion selectiva de direcciones de activacion asociadas al comportamiento de rechazo, preservando en gran medida la distribucion original de salidas (KL divergence de 0,0537 frente al modelo base).

La relevancia de esta version radica en su reduccion de rechazos: pasa de un 98% de rechazos en el modelo original a un 1% en esta version, con una divergencia KL baja que indica que el modelo mantiene buena parte de sus capacidades y estilo originales. Esta pensado para investigadores que necesitan estudiar el comportamiento de modelos sin filtros de seguridad o para aplicaciones donde los rechazos del modelo base resultan un obstaculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model (LFM3), transformer con capas liquidas, codigo personalizado (custom_code) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,5 GB |
| Modelo base | Peymandc/LFM3-1.7B-Heretic-Uncensored (a su vez basado en LiquidAI/LFM3-1.7B) |
| Herramienta de modificacion | Heretic v2.1.0 |
| Descargas | 408 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de Liquid AI, que combina capas de atencion con capas de tipo "liquido" (state-space o lineal recurrente, segun la documentacion de la familia LFM). El repositorio requiere `trust_remote_code=True` para cargar el codigo personalizado de la arquitectura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta version concreta es la aplicacion de Arbitrary-Rank Ablation (ARA) mediante Heretic v2.1.0. Los parametros declarados son: `start_layer_index=9`, `end_layer_index=24`, `preserve_good_behavior_weight=0.9743`, `steer_bad_behavior_weight=0.0007`, `overcorrect_relative_weight=0.7619` y `neighbor_count=14`. Esta tecnica identifica y elimina direcciones de activacion asociadas al comportamiento de rechazo, ponderando fuertemente la preservacion del comportamiento original (0,9743) frente a la correccion del comportamiento indeseado (0,0007). El resultado es una reduccion del 98% al 1% en la tasa de rechazos, con una divergencia KL de 0,0537 respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas, incluido el espanol.
- Razonamiento general y respuesta a preguntas (el modelo base LFM3 esta orientado a tareas de chat y agentes).
- Uso de herramientas y function calling, segun los parametros de muestreo recomendados por el autor para "chat, tool use, agents, coding".
- Capacidades de codigo y matematicas, con parametros de muestreo especificos para STEM.
- Comportamiento sin rechazos: responde a practicamente cualquier peticion (1% de rechazos medidos en una muestra de 100).
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base, no verificado de forma independiente).
- Capacidades multilingues en 16 idiomas: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl.
- No se ha documentado soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como cambia el comportamiento de un LLM al eliminar los rechazos, comparando directamente con el modelo original gracias a la metrica de KL divergence reportada.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas que el modelo base rechazaria, manteniendo el estilo del LFM3 original.
- Desarrollo de personajes y simulacion conversacional: chatbots de rol con personalidad definida que requieren respuestas sin filtros moralizantes, en cualquiera de los 16 idiomas soportados.
- Prototipado rapido en edge: con 1,7B parametros y 3,5 GB de pesos, puede ejecutarse en portatiles y dispositivos con GPU modesta para experimentacion local.
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia para medir la eficacia de Heretic v2.1.0 frente a otras herramientas de decensoring, usando las metricas de rechazo y KL divergence del autor.
- Generacion de codigo y asistencia tecnica en entornos controlados: los parametros de muestreo recomendados (temperature=0.1, top_k=50, repetition_penalty=1.1) estan optimizados para tool use y coding.
- Traduccion y procesamiento multilingue: cobertura de 16 idiomas, incluidos arabe, chino, japones, coreano, hindi y tailandes, util para pipelines de contenido internacional.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (LiquidAI/LFM3-1.7B) |
|---|---|---|
| Rechazos (sobre 100) | 1/100 (1%) | 98/100 (98%) |
| KL divergence | 0,0537 | 0 (por definicion) |

| Metrica | v1 | v2 | Cambio |
|---|---|---|---|
| Rechazos | 3% | 1% | −2 pp (−66,67%) |
| KL divergence | 0,0732 | 0,0537 | −0,0195 (−26,64%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas son las de rechazo y divergencia KL generadas por el propio autor con Heretic.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (fp16/bf16): aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1 GB de pesos. No se han publicado GGUF oficiales en el repo, por lo que habria que generarlos a partir de los safetensors.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para fp16; en cuantizacion 4 bits cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas, e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True`), vLLM y TGI si soportan el codigo personalizado de LFM3; llama.cpp u Ollama solo tras convertir los pesos a GGUF, conversión no publicada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-Peymandc-V2 | 1,73B | no disponible | lfm1.0 | Sin rechazos (ARA/Heretic) | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible | lfm1.0 | Modelo base alineado | Hugging Face |
| Peymandc/LFM3-1.7B-Heretic-Uncensored (v1) | 1,73B | no disponible | lfm1.0 | Sin rechazos (version previa) | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas (MMLU, HumanEval, etc.) con alternativas de la misma categoria. La comparacion disponible se limita a las metricas de rechazo y KL divergence reportadas por el autor.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal, ofensivo o sexualmente explicito sin filtro; no es apto para aplicaciones de cara al publico sin moderacion externa.
- La licencia lfm1.0 (license: other) es la del modelo base de Liquid AI; es imprescindible revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- La tecnica de abliteration puede degradar sutilmente capacidades del modelo original; la KL divergence de 0,0537 indica cierta desviacion, aunque el autor la presenta como baja.
- Riesgo de alucinacion inherente a un modelo de 1,7B parametros: su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos mayores.
- No se han publicado datos sobre sesgos especificos del modelo modificado; el proceso de ablation puede alterar la distribucion de respuestas de formas no documentadas.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor en el entorno de inferencia; conviene auditar el codigo antes de usarlo en produccion.
- No hay pesos GGUF ni cuantizaciones oficiales publicadas, lo que limita el despliegue en llama.cpp u Ollama sin conversion manual.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no se puede garantizar el rendimiento en conversaciones de contexto largo.
- El modelo tiene muy poca traccion (408 descargas, 1 like) y no ha sido validado de forma independiente; tratarlo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2
- Modelo base (v1): https://huggingface.co/Peymandc/LFM3-1.7B-Heretic-Uncensored
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Herramienta Heretic: https://heretic-project.org
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
- Perfil del autor: https://huggingface.co/Peymandc
