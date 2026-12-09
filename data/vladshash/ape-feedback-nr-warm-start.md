# VladShash/ape-feedback-nr-warm-start

## Resumen

ape-feedback-nr-warm-start es un ajuste fino completo (full fine-tuning) del modelo formalmathatepfl/qwen3-4b-cpt, un derivado de la familia Qwen3 con 4.022.468.096 parametros. Lo desarrolla el usuario VladShash y se ha entrenado con Llama Factory sobre tres conjuntos de datos propios de tipo SFT: sft_abstractor, sft_planner y sft_executor. El nombre sugiere un entrenamiento orientado a un pipeline de agentes con roles de abstraccion, planificacion y ejecucion, aunque la model card no lo documenta de forma explicita.

El modelo se publica como pesos completos en safetensors (repo de 8,8 GB) y esta pensado para generacion de texto conversacional. Su relevancia es limitada por el momento: no tiene descargas ni likes, la model card es la plantilla autogenerada por el Trainer y no incluye datos de evaluacion, idiomas soportados ni descripcion de uso previsto.

Al estar construido sobre Qwen3-4B, hereda la arquitectura transformer decoder-only de esa familia y su ventana de contexto de 32.768 tokens nativos (extensible hasta 131.072 con YaRN), aunque el autor no confirma estos valores en la ficha. La licencia figura como "other", lo que obliga a revisar los terminos del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, heredada del modelo base) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen3-4B declara 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |
| Modelo base | formalmathatepfl/qwen3-4b-cpt |
| Libreria | transformers 4.57.6 |
| Tamano del repo | 8,8 GB |
| Tipo de entrenamiento | full fine-tuning con Llama Factory |

## Arquitectura y entrenamiento

El modelo parte de formalmathatepfl/qwen3-4b-cpt, un checkpoint de continuacion de preentrenamiento (CPT) sobre Qwen3-4B. La arquitectura es, por tanto, la de Qwen3-4B: transformer decoder-only con atencion por grupos de consultas, normalizacion RMSNorm y activacion SwiGLU. El ajuste se realizo como full fine-tuning, no como LoRA, por lo que todos los parametros del modelo fueron actualizados.

Los hiperparametros documentados son: learning rate de 1e-05, batch total de 8 (8 dispositivos en entrenamiento distribuido multi-GPU), 2 epocas, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 5 % y semilla 42. El conjunto de entrenamiento combina tres datasets SFT denominados sft_abstractor, sft_planner y sft_executor. No se especifica el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en formato de chat (tag conversational).
- Razonamiento multi-paso orientado a pipelines de agentes, segun la nomenclatura de los datasets de entrenamiento (abstractor, planner, executor).
- Capacidad de seguir instrucciones mediante ajuste SFT.
- Herencia de las capacidades del modelo base Qwen3-4B en codigo, matematicas y multilingue, aunque no estan verificadas ni documentadas por el autor.
- Tool calling y function calling: no disponible de forma explicita en la model card.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking: no documentado en esta ficha.

## Casos de uso

- Prototipado de agentes con roles separados: el modelo puede emplearse como componente de un sistema donde un modulo abstrae el problema, otro planifica y otro ejecuta, aprovechando el entrenamiento sobre los tres datasets citados.
- Investigacion sobre ajuste fino de Qwen3: sirve como referencia para estudiar el efecto de un full fine-tuning de 2 epocas con learning rate bajo sobre un checkpoint CPT.
- Experimentacion academica con pipelines SFT: util para comparar estrategias de datos (abstractor/planner/executor) frente a un ajuste monolitico.
- Generacion de texto conversacional en entornos controlados: adecuado para pruebas internas de dialogo multi-turno, sin garantias de calidad en produccion.
- Base para nuevos ajustes: al publicarse los pesos completos, puede reutilizarse como punto de partida para fine-tunings posteriores con LoRA o QLoRA.
- Evaluacion de tecnicas de warm start: el nombre del modelo sugiere un arranque en caliente para un pipeline de feedback, util en experimentos de iteracion sobre modelos previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor contiene una entrada sin resultados (`results: []`) y la seccion de resultados de entrenamiento de la model card esta vacia.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 16-24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,5-3 GB de pesos.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para contexto corto.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 16 GB o mas en cuantizacion; en 8 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers, vLLM, TGI (el tag endpoints_compatible lo indica), llama.cpp y Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ape-feedback-nr-warm-start | 4,02B | no disponible (base: 32.768) | other | Hugging Face, 0 descargas |
| Qwen3-4B | 4,02B | 32.768 nativos (131.072 con YaRN) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen3-4B-Instruct | 4,02B | 32.768 nativos | Apache 2.0 | Hugging Face, muy extendido |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community License | Hugging Face, ampliamente usado |

La comparacion con Qwen3-4B y Qwen3-4B-Instruct es la mas directa, ya que comparten arquitectura y numero de parametros. La diferencia principal es la licencia (Apache 2.0 en los originales frente a "other" en este ajuste) y la ausencia de evaluacion publicada. No hay datos de rendimiento que permitan afirmar si este ajuste mejora o degrada las capacidades del base.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada por el Trainer: no describe usos previstos, limitaciones ni datos de evaluacion.
- No se han publicado benchmarks, por lo que no hay evidencia de que el ajuste mejore al modelo base; podria haber degradado capacidades generales por sobreajuste a los tres datasets SFT.
- Riesgo de alucinacion inherente a los modelos de 4B y agravado por la falta de evaluacion.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento correcto fuera del idioma de los datos de entrenamiento.
- Licencia "other": es imprescindible revisar los terminos del modelo base formalmathatepfl/qwen3-4b-cpt y de Qwen3 antes de cualquier uso comercial.
- Sin descargas ni likes: no hay evidencia de uso en la comunidad ni de validacion externa.
- No se publican pesos GGUF ni cuantizaciones listas para usar; habria que generarlas.
- El contexto maximo efectivo no esta confirmado por el autor; conviene validarlo empiricamente antes de desplegarlo con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VladShash/ape-feedback-nr-warm-start
- Modelo base: https://huggingface.co/formalmathatepfl/qwen3-4b-cpt
- Familia Qwen3 (referencia del modelo base original): https://huggingface.co/Qwen/Qwen3-4B
- Llama Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
