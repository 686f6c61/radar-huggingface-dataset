# thedauns/softline-qwen3-32b-v2-lora

## Resumen

Softline Qwen3-32B Interpret LoRA v2 es un adaptador PEFT LoRA desarrollado por el usuario thedauns sobre el modelo base Qwen/Qwen3-32B. Su proposito es actuar como capa de interpretacion de lenguaje natural en un agente de atencion al cliente y seleccion de software en ruso, transformando la intervencion del cliente, el contexto de la conversacion y los requisitos ya guardados en un objeto JSON estructurado que un backend pueda validar y resolver contra un catalogo de productos.

El adaptador no genera la respuesta final al cliente: se limita al paso `interpret` de un pipeline mayor en el que una aplicacion FastAPI/Java valida el esquema, busca en catalogo y gestiona precios, ofertas y escalado a un comercial. Se entreno con supervision sobre 635 ejemplos anotados, combinando conversaciones reales de soporte y escenarios sinteticos, y se distribuye como pesos LoRA en Safetensors junto con los ficheros del tokenizador.

Es relevante ahora porque ejemplifica el patron de adaptadores pequenos y especializados sobre modelos grandes para tareas de extraccion estructurada en produccion: el adaptador ocupa unos 0,5 GB y se sirve con vLLM habilitando LoRA, lo que permite reutilizar una unica instancia de Qwen3-32B para multiples tareas de interpretacion. La informacion publica es limitada y no incluye datos de licencia ni de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder Qwen3-32B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-32B tiene 32 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento e inferencia recomendada (`--max-model-len 2048`) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16; el modelo base admite las cuantizaciones habituales de Qwen3-32B) |
| Idiomas soportados | Ruso (unico idioma declarado en la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT LoRA), con ficheros de tokenizador incluidos |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alfa 32, sin dropout, aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen3-32B en precision BF16. El entrenamiento se realizo con Unsloth y PEFT 0.22.0 durante 2 epocas, con longitud maxima de 2048 tokens, learning rate de 0,0001, acumulacion de gradientes de 4 y semilla 73, sobre una GPU NVIDIA RTX PRO 6000 Blackwell Server Edition.

El conjunto de entrenamiento consta de 635 ejemplos anotados con supervision, mezcla de conversaciones reales de soporte y escenarios sinteticos. Las etiquetas cubren intencion (`known_product`, `needs_solution`, `product_question`), consulta de producto, operaciones sobre requisitos (`set` y `clear`) con cita literal obligatoria del turno actual, y candidatos de aclaracion. No se documenta el uso de RLHF ni DPO; el ajuste es puramente supervisado sobre el formato JSON objetivo. La innovacion principal es el diseno del esquema de salida y la exigencia de evidencia literal para cada valor nuevo, que permite validacion estricta en servidor.

## Capacidades

- Extraccion de intencion en conversaciones de soporte y compra de software en ruso, con tres clases: producto conocido, necesidad de solucion y pregunta de producto.
- Generacion de JSON estructurado conforme a un esquema fijo, con validacion de tipos y de citas literales.
- Extraccion de requisitos: edicion, tipo y plazo de licencia, numero de usuarios, plataforma, despliegue, presupuesto, requisito de registro de software ruso y descripcion de la tarea del cliente.
- Resolucion de referencias a turnos anteriores del dialogo, como "entonces para 20 usuarios".
- Propuesta de campos de aclaracion para que la aplicacion decida la siguiente pregunta.
- Soporte de modo sin razonamiento explicito mediante `enable_thinking: false` en el chat template de Qwen3.
- No soporta tool calling autonomo, vision, audio ni razonamiento multi-paso: su funcion es una unica llamada de interpretacion.

## Casos de uso

- Atencion al cliente automatizada en ruso: el adaptador interpreta cada turno del cliente y devuelve intencion y cambios de requisitos en JSON, que un backend usa para decidir la siguiente pregunta o consultar el catalogo.
- Configuracion de pedidos de licencias de software: a partir de frases como "entonces para 20 usuarios", actualiza el campo `seats` manteniendo el producto y la edicion ya fijados, con evidencia literal para auditoria.
- Enrutado de conversaciones: la clasificacion en `known_product`, `needs_solution` y `product_question` permite derivar al flujo de busqueda por catalogo, al de recomendacion por tarea o al de soporte tecnico.
- Captura de requisitos de cumplimiento: extrae el requisito de registro de software ruso y otros campos regulatorios para filtrar productos no validos antes de ofertar.
- Asistencia a comerciales: el JSON estructurado alimenta la generacion de ofertas y presupuestos en el sistema Java, reduciendo la transcripcion manual de requisitos.
- Prototipado rapido de agentes de soporte: al ser un LoRA servido con vLLM junto a Qwen3-32B, permite anadir esta capacidad a una infraestructura existente sin desplegar un modelo adicional completo.
- Investigacion en extraccion estructurada: sirve como referencia de esquema con evidencia literal y validacion estricta para experimentos de interpretacion de dialogo.

## Benchmarks y rendimiento

Evaluacion interna sobre 64 ejemplos (40 de conversaciones reales verificadas y 24 escenarios de control), referida unicamente al paso `interpret` y a su esquema de entrenamiento:

| Metrica | LoRA v2 |
|---|---:|
| JSON valido segun el evaluador | 95,31% |
| Precision de intencion | 73,44% |
| Precision de producto | 73,44% |
| Cambios de requisitos, micro-F1 | 0,6234 |
| Campos de aclaracion, micro-F1 | 0,7273 |
| Coincidencia exacta con la anotacion objetivo | 37,50% |

El modelo base no supero la validacion de formato en ningun ejemplo de este conjunto; el autor advierte que los ceros del modelo base reflejan un validador estricto y no una comparacion semantica justa. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador ocupa unos 0,5 GB; el modelo base Qwen3-32B debe cargarse por separado y determina el grueso de los requisitos.
- Inferencia en BF16 del modelo base: aproximadamente 64 GB de VRAM, lo que exige una A100 80 GB, H100 80 GB o similar.
- Con cuantizacion de 8 bits el modelo base ronda los 32-35 GB; con 4 bits, alrededor de 18-20 GB, lo que permite ejecutarlo en una RTX 4090 de 24 GB o en una RTX PRO 6000.
- Despliegue recomendado por el autor: vLLM con `--enable-lora --max-lora-rank 16` y `--max-model-len 2048`; tambien es viable con TGI o transformers + PEFT.
- El adaptador puede servirse junto a otros LoRA sobre una misma instancia de Qwen3-32B en vLLM, compartiendo el coste de memoria del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Softline Qwen3-32B Interpret LoRA v2 | LoRA sobre 32B | 2048 | Extraccion JSON para soporte en ruso | No disponible | Hugging Face (87 descargas) |
| Qwen3-32B base | 32B | 32 768 nativos (ampliable) | Modelo generalista multilingue | Apache 2.0 (segun el modelo base) | Hugging Face |
| Adaptadores LoRA especializados en extraccion JSON | Variable | Variable | Extraccion estructurada por dominio | Variable | Hugging Face |

No se dispone de datos publicos de benchmarks comparativos con alternativas equivalentes; la comparacion se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- El adaptador esta optimizado exclusivamente para consultas en ruso sobre seleccion de software y soporte; su evaluacion no se extiende a otros idiomas ni dominios.
- Puede fallar al cambiar de producto, ante aclaraciones ambiguas o al distinguir entre deseo y requisito obligatorio.
- Un JSON que supera la validacion de esquema puede contener valores erroneos; es imprescindible validar tipos y citas literales antes de aplicar cambios.
- La compatibilidad exacta, disponibilidad, descuentos y precios deben provenir de datos verificados de la aplicacion; el modelo no los conoce.
- La licencia no esta declarada, por lo que el uso comercial requiere consultar al autor y verificar la licencia del modelo base Qwen3-32B.
- El dataset y las conversaciones originales no se publican, lo que limita la reproducibilidad y la evaluacion independiente.
- La ventana de contexto practica es de 2048 tokens; conversaciones mas largas deben truncarse o resumirse antes de la llamada.
- El rendimiento medido procede de un conjunto interno pequeno (64 ejemplos) y no de benchmarks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thedauns/softline-qwen3-32b-v2-lora
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Revision concreta del modelo base usada en el entrenamiento: https://huggingface.co/Qwen/Qwen3-32B/tree/9216db5
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio vLLM: https://github.com/vllm-project/vllm
