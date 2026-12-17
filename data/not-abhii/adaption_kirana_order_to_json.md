# not-abhii/adaption_kirana_order_to_json

## Resumen

`not-abhii/adaption_kirana_order_to_json` es un adaptador LoRA (PEFT) entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `not-abhii` y ha sido generado con la plataforma AutoScientist de Adaption Labs. Su proposito es especializar un modelo generalista de 2.000 millones de parametros en la conversion de pedidos de tiendas kirana (comercio minorista de proximidad en el sur de Asia) a representaciones JSON estructuradas.

El adaptador se distribuye como pesos LoRA en precision completa FP32 (r=16, alpha=32) sobre las proyecciones q, k, v, o, gate, up y down del transformer, con un tamano de repositorio de 0,1 GB. Al ser un adaptador y no un modelo completo, requiere cargar el modelo base Qwen3.5-2B y fusionar o aplicar los pesos LoRA en tiempo de inferencia. El entrenamiento se realizo sobre 8.596 filas de datos de dominio "code" (100% de la distribucion declarada) durante 6 epocas, con BF16 en mezcla de precision y pesos maestros FP32.

Es relevante por su caracter de ejemplo de especializacion ligera y de bajo coste: demuestra el flujo tipico de adaptar un LLM pequeno a una tarea de extraccion estructurada (pedido en texto libre a JSON) sin reentrenar el modelo base, lo que permite desplegarlo en hardware modesto. Su publicacion es muy reciente (diciembre de 2026) y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | 2B en el modelo base; el adaptador LoRA no declara numero de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones soportadas por Qwen3.5-2B (no detalladas en la ficha) |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el modelo base se carga en safetensors via transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Qwen3.5 en su variante de 2B. Los modulos entrenables del LoRA son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, todas las proyecciones de atencion y del MLP. La configuracion LoRA usa rango 16, alpha 32 y dropout 0, lo que implica que no se aplica regularizacion por dropout en las capas adaptadas.

El entrenamiento fue un SFT en formato de chat (`data_format: chat`) con 6 epocas, batch size "max", learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0 y `max_grad_norm` 1. Se realizaron 5 evaluaciones intermedias (`n_evals: 5`). La precision fue BF16 en mezcla con pesos maestros FP32, de los que se exporta directamente el adaptador en FP32. El conjunto de datos consta de 8.596 filas, con distribucion de dominio declarada 100% "code", 0% "data-analysis-visualization" y 0% "how-to". No se menciona uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y conversion de pedidos en lenguaje natural a JSON estructurado (tarea objetivo del adaptador).
- Razonamiento y codigo heredados del modelo base Qwen3.5-2B, aunque el adaptador esta especializado en la tarea de extraccion.
- Soporte de conversaciones multi-turno en formato chat (`data_format: chat`).
- Capacidad multilingue limitada: los metadatos declaran unicamente ingles (`en`), aunque el modelo base Qwen3.5-2B puede tener cobertura adicional no reflejada en el adaptador.
- No se declara soporte explicito de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de pedidos de tiendas kirana: el adaptador convierte mensajes de clientes (texto libre con productos, cantidades y unidades) en JSON con campos estructurados, util para integrar pedidos en sistemas de gestion de inventario o POS.
- Automatizacion de pedidos por WhatsApp o SMS: al estar entrenado en formato chat, puede recibir el mensaje del cliente como turno de usuario y devolver el JSON del pedido, reduciendo el trabajo manual de transcripcion en comercios de proximidad.
- Integracion en pipelines de e-commerce de bajo coste: al ser un adaptador sobre un modelo de 2B, puede desplegarse en una GPU consumer o en CPU con cuantizacion del base, sirviendo a pequenos comercios con presupuesto limitado.
- Extraccion estructurada para analitica de ventas: los JSON generados pueden alimentar bases de datos o dashboards para analizar productos mas vendidos, ticket medio o frecuencia de pedidos.
- Prototipado de asistentes de voz para pedidos: combinado con un modulo de ASR, el adaptador puede cerrar el bucle texto-a-JSON en un asistente telefonico de pedidos.
- Generacion de datos sinteticos de pedidos: el adaptador puede usarse para producir pares texto-JSON que sirvan como datos de entrenamiento o validacion para otros modelos de extraccion estructurada.
- Validacion de esquemas en formularios: puede emplearse como paso previo a la validacion con JSON Schema, detectando pedidos incompletos o mal formados antes de persistirlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluaciones sobre un conjunto de test held-out in-distribution y un conjunto de test de dominio mas amplio para medir generalizacion, e incluye imagenes de metricas de entrenamiento y de "win rates", pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K u otras) en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-2B en BF16 requiere aproximadamente 4-5 GB de VRAM; en cuantizacion de 8 bits, alrededor de 2,5-3 GB; en 4 bits, alrededor de 1,5-2 GB. El adaptador LoRA en FP32 anade un overhead minimo (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion con throughput alto; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y cargas medias.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) usando cuantizacion del modelo base; en 4 bits puede caber en GPUs de 6-8 GB.
- Opciones de despliegue: transformers + peft (flujo oficial documentado en la model card con `merge_and_unload`), vLLM (soportando adaptadores LoRA), TGI, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. La model card solo documenta el flujo con `transformers`, `peft` y `accelerate`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_kirana_order_to_json (este) | 2B base + LoRA r=16 | no disponible | Adaptador LoRA para pedidos kirana a JSON | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | LLM generalista | no disponible en esta ficha | Hugging Face |
| Adaptadores LoRA PEFT de la comunidad sobre Qwen | variable | heredado del base | Especializaciones de tarea | variable | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada, por lo que la comparativa se limita a senalar el modelo base y la categoria del adaptador. No se conocen alternativas publicas equivalentes para la tarea concreta de conversion de pedidos kirana a JSON.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos en la informacion disponible, por lo que el uso comercial requiere revisar la licencia del modelo base Qwen3.5-2B y los terminos de Adaption Labs antes de desplegar.
- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado sobre 8.596 filas de dominio "code" con 100% de la distribucion en esa categoria, puede degradarse en tareas fuera de la extraccion de pedidos.
- Riesgo de alucinacion: como cualquier LLM, puede inventar campos o valores en el JSON si el pedido es ambiguo o incompleto; se recomienda validar la salida con un JSON Schema.
- Limitaciones de idioma: los metadatos declaran solo ingles (`en`), aunque el nombre de la tarea sugiere contexto de comercio kirana del sur de Asia; no hay evidencia de soporte para hindi, urdu u otros idiomas en el adaptador.
- Limitaciones de contexto: la longitud de contexto no se declara en la ficha; depende enteramente del modelo base Qwen3.5-2B.
- Caveat para produccion: el adaptador se guarda en FP32 sin cuantizar, lo que aumenta ligeramente el peso del repositorio; para inferencia rapida conviene fusionar (`merge_and_unload`) como indica la model card.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documentan evaluaciones cuantitativas publicas (solo imagenes de metricas), por lo que el rendimiento real en produccion no esta verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/not-abhii/adaption_kirana_order_to_json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma de entrenamiento Adaption Labs: https://adaptionlabs.ai
