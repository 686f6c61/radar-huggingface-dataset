# Rithaji-AI/devajith-4b-lora

## Resumen

devajith-4b-lora es un ajuste fino (LoRA) publicado por el usuario Rithaji-AI sobre el modelo base unsloth/Qwen3.5-4B, un transformer denso de aproximadamente 4.000 millones de parametros de la familia Qwen3.5. El repositorio se distribuye en formato safetensors y esta etiquetado para su uso con transformers, text-generation-inference y TRL, con el soporte de entrenamiento acelerado de Unsloth.

El problema que resuelve es, en principio, la especializacion del modelo base en un dominio o estilo concreto mediante un ajuste economico (el autor indica que el entrenamiento se realizo con Unsloth, 2 veces mas rapido que el flujo habitual). Es relevante ahora porque representa el patron tipico de la comunidad: derivar variantes de un modelo fundacional de 4B para tareas especificas y desplegarlas en infraestructura modesta.

La informacion disponible es muy escasa: el repositorio ocupa 0,1 GB (compatible con un adaptador LoRA mas que con pesos completos en fp16, que rondarian los 8 GB), no consta licencia, no hay descripcion del dataset de entrenamiento y no se publican resultados de evaluacion. Cualquier decision de produccion debe tomarse tras validar el modelo contra el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (hereda la del modelo base unsloth/Qwen3.5-4B) |
| Parametros totales | Aproximadamente 4.000 millones (modelo base) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (el base admite cuantizacion a 4 y 8 bits mediante GGUF/AWQ segun el ecosistema, pero el repositorio no lo documenta) |
| Idiomas soportados | Ingles (etiqueta `language: en`); el multilingue del base no se confirma en esta ficha |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 0,1 GB, compatible con adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base unsloth/Qwen3.5-4B: un transformer decoder-only denso de unos 4.000 millones de parametros. Sobre ese base se ha aplicado un ajuste fino supervisado (y presumiblemente LoRA/PEFT, dado el nombre del repo y el tamano de 0,1 GB) realizado con la libreria TRL y la aceleracion de Unsloth, segun las etiquetas y el texto de la model card.

No se detalla el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO ni hiperparametros (rango LoRA, alpha, learning rate). Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio flujo de entrenamiento acelerado de Unsloth.

## Capacidades

- Generacion de texto en ingles y, por herencia del base, capacidad de razonamiento y codigo (no verificada en esta variante).
- Soporte de tool calling / function calling: no disponible en la documentacion de esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la card solo declara ingles.
- Modo de razonamiento extendido (etiquetas think): no disponible; el base Qwen3.5 suele incluir la posibilidad de hacerlo con la libreria de inferencia adecuada, pero no se documenta aqui.
- Cualquier capacidad especial (vision, audio) no disponible.

## Casos de uso

- Prototipado rapido de un asistente de dominio: el modelo pesa unos 4B y cabria en una GPU consumer cuantizado, lo que permite iterar sobre el adaptador sin infraestructura de clase cluster.
- Experimentacion Academica: el repositorio es adecuado para comparar el efecto de un ajuste LoRA frente al base unsloth/Qwen3.5-4B en tareas concretas.
- Generacion de texto en ingles en aplicaciones de baja latencia: al ser denso de 4B, ofrece decodificacion rapida en vLLM o TGI.
- Evaluacion de pipelines TRL/PEFT: sirve como ejemplo reproducible de un entrenamiento con Unsloth para validar un flujo de CI/MLOps interno.
- Base para nuevos ajustes apilados: al disponer de safetensors y soporte transformers, se puede partir de este checkpoint para continuar el fine-tuning.
- Integracion en entornos con restricciones de memoria: cuantizado a 4-bit (alrededor de 2,5 GB de pesos) podria correr en una RTX 4090 o incluso en un portatil con GPU de 8 GB, siempre que se valide calidad antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos completos en bf16: alrededor de 8 GB de pesos, mas KV cache, por lo que se recomiendan 12-16 GB.
- Con cuantizacion 4-bit (GGUF/AWQ): en torno a 2,5-3 GB de pesos, lo que cabe en GPUs con 6-8 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para servido en produccion; RTX 4090, RTX 3090 o similares para experimentation; portatiles con GPU de 8 GB para pruebas puntuales.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference`), vLLM; tambien es posible convertir a GGUF para llama.cpp/Ollama, aunque no esta documentado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| devajith-4b-lora | ~4B (base) | No disponible | No disponible | Hugging Face |
| unsloth/Qwen3.5-4B (base) | ~4B | No disponible | Segun el base (no disponible) | Hugging Face |
| Qwen3.5 (tamano equivalente) | ~4B | No disponible | Apache 2.0 en versiones oficiales usuales (verificar) | Hugging Face / Alibaba |
| Llama 3.2 3B | 3B | 128K tokens aprox. en la version instruct (verificar) | Llama 3.2 Community License | Hugging Face / Meta |

Los datos de contexto y licencia de los comparadores no estan confirmados en la informacion proporcionada; deben verificarse antes de usarlos en produccion.

## Limitaciones y advertencias

- La model card no describe el dataset de entrenamiento; el modelo puede reproducir sesgos del dataset no documentado.
- Riesgo de alucinacion: no hay evaluaciones publicadas; en un ajuste LoRA de 0,1 GB se recomienda validar contra el base antes de usar en tareas criticas.
- Contexto maximo y comportamiento en idiomas distintos del ingles no estan confirmados en esta variante.
- Licencia no disponible: no puede asumirse uso comercial sin revisar el base unsloth/Qwen3.5-4B y la licencia aplicable.
- Es un repositorio con 0 descargas y 0 likes: no existe evidencia publica de calidad ni de mantenimiento.
- Si se trata de un adaptador LoRA, es necesario cargar el base unsloth/Qwen3.5-4B y aplicar el adaptador; no es un checkpoint autonomo.
- No se documenta cuantizacion ni el comportamiento en vLLM/TGI mas alla de las etiquetas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rithaji-AI/devajith-4b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Unsloth: https://github.com/unslothai/unsloth
