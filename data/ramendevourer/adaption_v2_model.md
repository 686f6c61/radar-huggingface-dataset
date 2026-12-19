# RamenDevourer/adaption_v2_model

## Resumen

`adaption_v2_model` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario RamenDevourer. No es un modelo completo, sino un conjunto de pesos de adaptacion de bajo rango que se aplican sobre el modelo base para especializarlo mediante ajuste supervisado (SFT) en un dominio concreto de atencion y soporte al cliente. El adaptador fue entrenado con la plataforma AutoScientist de Adaption Labs.

El adaptador tiene un rango LoRA de 16 y alpha de 32, con un total de 809 filas de datos de entrenamiento en formato de chat, orientado a consultas de soporte (envios, facturacion, tecnologia, cuentas, devoluciones, asesoramiento de producto, finanzas personales, etc.). El modelo esta etiquetado unicamente para ingles (`en`) y su licencia es `other`, sin mayor especificacion en la informacion disponible.

Su relevancia es limitada: se trata de un experimento de ajuste fino de bajo coste sobre un modelo de 2B parametros, con 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks publicados mas alla de una tasa de victoria del 55% frente al modelo base en un test general. Es util como ejemplo de pipeline de adaptacion LoRA y para tareas de soporte en ingles, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre modelo base de 2B; tamano del repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se guardan en FP32 sin cuantizar, entrenados en BF16 mixto |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (sin detalle en la informacion disponible) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2.000 millones de parametros. El adaptador LoRA modifica las proyecciones `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj` con rango `r=16`, `lora_alpha=32` y `lora_dropout=0.05`. El entrenamiento se realizo en precision mixta BF16, manteniendo los pesos entrenables en FP32 como master weights y guardando el adaptador directamente en FP32 sin cuantizacion.

Los hiperparametros del ajuste SFT incluyen: 2 epocas, `learning_rate=3e-5`, scheduler coseno con 0,5 ciclos, `warmup_ratio=0.03`, `weight_decay=0`, `max_grad_norm=1`, `batch_size=max`, `train_on_inputs=false` y 5 evaluaciones intermedias. El conjunto de entrenamiento consta de 809 filas en formato chat, con distribucion por dominio: `other` (30%), `delivery` (14%), `billing` (12%), `technology` (8%), `account` (8%), `return` (7%), `product-advice` (6%), `personal-finance` (5%), `clarify` (3%), `fashion-beauty` (2%), `transportation` (1%), `corporate-business` (1%), `how-to` (1%) y dominios residuales con 0% (`governance`, `code`, `geography`, `travel`, `medical`). No se documenta el uso de RLHF ni DPO; el metodo indicado es SFT.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen3.5-2B.
- Ajuste especializado en conversaciones de soporte al cliente y atencion al usuario en dominios como envios, facturacion, cuentas, devoluciones y asesoramiento de producto.
- Formato de chat (entrenado con `data_format: chat`), compatible con plantillas de mensajes de tipo `role`/`content`.
- Capacidad de fusionar el adaptador con el modelo base (`merge_and_unload`) para inferencia sin sobrecoste de LoRA.
- Capacidades heredadas del modelo base (razonamiento, codigo, matematicas, tool calling, multilingue) no verificadas ni documentadas en la ficha del adaptador; el adaptador esta etiquetado solo como ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada en ingles: el adaptador esta ajustado sobre 809 ejemplos de conversaciones de soporte en dominios como envios, facturacion y devoluciones, por lo que puede gestionar respuestas de primer nivel en esos temas con el modelo base de 2B como motor.
- Clasificacion y enrutamiento de tickets: el dominio `clarify` (3%) y las categorias de soporte permiten usar el adaptador para pedir aclaraciones o categorizar consultas antes de escalarlas a un agente humano.
- Asistente de FAQ para comercio electronico: las categorias `delivery`, `return` y `product-advice` cubren consultas frecuentes de tiendas online, donde un modelo de 2B con adaptador ligero reduce coste de inferencia.
- Soporte de facturacion y cuentas: los dominios `billing` (12%) y `account` (8%) permiten respuestas sobre cargos, suscripciones y gestion de cuenta en un entorno controlado.
- Prototipado de pipelines de ajuste fino: el adaptador sirve como referencia reproducible de un flujo SFT + LoRA con AutoScientist, util para equipos que quieran replicar el proceso con sus propios datos.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 2B, puede ejecutarse en GPU de consumo o CPU con cuantizacion del modelo base, para demos y pruebas internas.
- Evaluacion de generalizacion de adaptadores: el autor reporta una tasa de victoria del 55% frente al base en un test general, lo que permite usar el adaptador como caso de estudio de sobreajuste o deriva de dominio.

## Benchmarks y rendimiento

| Dominio | Tasa de victoria frente al modelo base |
|---|---|
| general | 55% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de victoria del 55% en un test general, sin detalle del conjunto de evaluacion ni del protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 0,1 GB; el modelo base Qwen3.5-2B en BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponibles en la informacion; por tamano del modelo base, cabria en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, siempre que se disponga de VRAM suficiente para el modelo base de 2B (estimacion orientativa).
- Opciones de despliegue: el autor documenta `transformers` + `peft` + `accelerate` con fusion del adaptador (`merge_and_unload`). No se documentan vLLM, llama.cpp, Ollama ni TGI, aunque al fusionar el adaptador el modelo resultante seria compatible con los formatos habituales del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_v2_model (adaptador sobre Qwen3.5-2B) | Adaptador LoRA r=16 sobre base de 2B | No disponible | 55% win rate vs. base en test general | `other` | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | Referencia base | No disponible | Hugging Face |
| Otros adaptadores LoRA sobre Qwen de 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas. La comparacion natural es con el propio modelo base Qwen3.5-2B, frente al que el adaptador reporta un 55% de tasa de victoria en el test general.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar `Qwen/Qwen3.5-2B` y aplicar los pesos PEFT; no puede usarse de forma aislada.
- Entrenado solo en ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Conjunto de entrenamiento muy pequeno (809 filas) y con un 30% de la categoria `other`, lo que limita la cobertura y aumenta el riesgo de sobreajuste a los dominios de soporte representados.
- Riesgo de alucinacion inherente a un modelo de 2B y a un ajuste SFT sin RLHF ni DPO documentados.
- Licencia `other` sin detalle: es necesario revisar los terminos antes de cualquier uso comercial o redistribucion.
- Tasa de victoria del 55% frente al base es marginal y no se acompana de intervalos de confianza ni de detalle del protocolo de evaluacion.
- Sin benchmarks estandar publicados; no hay evidencia de rendimiento en tareas generales de razonamiento, codigo o matematicas.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.
- No se documentan capacidades de tool calling, agentes ni vision para el adaptador; cualquier capacidad de ese tipo dependeria del modelo base y no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/RamenDevourer/adaption_v2_model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
