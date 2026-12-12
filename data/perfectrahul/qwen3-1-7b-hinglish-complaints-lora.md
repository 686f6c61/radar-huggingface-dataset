# PerfectRahul/qwen3-1.7b-hinglish-complaints-lora

## Resumen

El modelo `PerfectRahul/qwen3-1.7b-hinglish-complaints-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario PerfectRahul sobre el modelo base `Qwen/Qwen3-1.7B`. Su funcion es transformar mensajes de clientes de comercio electronico, alimentacion, supermercado o farmacia en la India (en ingles o en hinglish escrito en alfabeto latino) en un objeto JSON estructurado con campos como intencion, sentimiento, identificador de pedido, nombre de producto, ciudad e importe en rupias. Resuelve el problema de la extraccion de informacion estructurada a partir de texto conversacional ruidoso y multilingue en el dominio de atencion al cliente.

El adaptador es de tipo PEFT (Parameter-Efficient Fine-Tuning) con rango r=16, alpha=32 y 17.432.576 parametros entrenables, aplicado sobre las proyecciones de atencion y de la MLP del transformer Qwen3. El modelo base Qwen3-1.7B aporta una ventana de contexto amplia y capacidades multilingues, mientras que el adaptador especializa la salida hacia un esquema JSON cerrado de ocho intenciones y tres polaridades de sentimiento. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

La relevancia actual reside en la combinacion de un modelo pequeno (1.700 millones de parametros) con un adaptador ligero, lo que permite desplegar un extractor de entidades y clasificador de intenciones en infraestructura modesta, incluida una unica GPU de consumo, manteniendo salidas estrictamente validas en JSON. El autor reporta una mejora sustancial frente al modelo base sin ajuste en exactitud de coincidencia exacta (de 0,433 a 0,929) sobre un conjunto de prueba sintetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); 17.432.576 parametros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de 640 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el modelo base admite cuantizacion estandar de la familia Qwen3) |
| Idiomas soportados | en, hi (hinglish en alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. La configuracion LoRA emplea rango r=16, alpha=32, dropout de 0,05 y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, cubre tanto la atencion como las proyecciones de la MLP. El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje 0,0002, programacion coseno, tamano de lote efectivo 16 y longitud maxima de 640 tokens, en precision fp16 sobre una GPU Tesla T4 con semilla 6173. Los tokens del prompt se enmascaran en la funcion de perdida, de modo que solo se optimiza la generacion de la respuesta JSON.

Los datos de entrenamiento son 1.620 filas sinteticas generadas de forma procedural, con aproximadamente un 40 % en hinglish, y 210 filas de validacion. La perdida de validacion final reportada es 0,0048645054921507835. El conjunto de prueba de 210 filas proviene del mismo generador que los datos de entrenamiento, con algunas plantillas, productos y ciudades reservados, por lo que el autor advierte que las metricas son optimistas respecto al trafico real. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida JSON.

## Capacidades

- Extraccion de informacion estructurada: convierte un mensaje de cliente en un JSON con los campos `intent`, `sentiment`, `order_id`, `product_name`, `city` y `amount_inr`.
- Clasificacion de intencion en ocho categorias: `late_delivery`, `missing_item`, `damaged_item`, `wrong_item`, `refund_status`, `payment_issue`, `cancel_order` y `other`.
- Analisis de sentimiento con tres polaridades: `positive`, `neutral` y `negative`.
- Manejo de campos ausentes: los campos no presentes en el mensaje se emiten como `null`.
- Procesamiento bilingue de entrada: ingles y hinglish en alfabeto latino.
- Generacion de JSON estrictamente valido: el autor reporta 1,000 de validez estricta en el conjunto de prueba.
- Decodificacion greedy con un system prompt fijo, segun el script `predict.py` del repositorio del proyecto.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje automatico de reclamaciones en comercio electronico: el adaptador clasifica cada mensaje entrante en una de las ocho intenciones y extrae el `order_id` y el `amount_inr`, lo que permite enrutar el ticket al equipo adecuado (logistica, pagos, devoluciones) sin intervencion manual.
- Extraccion de entidades para sistemas de ticketing: los campos `product_name` y `city` alimentan bases de datos de incidencias y permiten agregar reclamaciones por producto o region para analisis operativo.
- Analisis de sentimiento a escala en resenas y quejas: al devolver `sentiment` de forma estructurada, se puede construir un panel de seguimiento de satisfaccion por canal o por categoria de producto.
- Normalizacion de mensajes en hinglish para pipelines downstream: el modelo traduce lenguaje coloquial romanizado a campos canonicos en ingles, lo que simplifica el posterior procesamiento con reglas o busquedas.
- Automatizacion de respuestas de primer nivel: la intencion detectada puede activar plantillas de respuesta predefinidas (por ejemplo, estado de reembolso o cancelacion) antes de escalar a un agente humano.
- Enriquecimiento de datos historicos: aplicar el adaptador por lotes sobre conversaciones archivadas para poblar un almacen de datos con intenciones, sentimientos e importes, habilitando analitica retrospectiva.
- Despliegue en infraestructura modesta: al ser un modelo de 1.700 millones de parametros con adaptador ligero, puede ejecutarse en una unica GPU de consumo para prototipos o entornos de bajo volumen.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de prueba sintetico de 210 filas:

| Modelo | JSON valido (estricto) | JSON parseable | Micro-F1 por campo | Coincidencia exacta |
|---|---|---|---|---|
| Qwen3-1.7B base (sin ajuste) | 0,995 | 1,000 | 0,860 | 0,433 |
| Qwen3-1.7B + este LoRA | 1,000 | 1,000 | 0,986 | 0,929 |

Exactitud por campo:

| Modelo | intent | sentiment | order_id | product_name | city | amount_inr |
|---|---|---|---|---|---|---|
| Qwen3-1.7B base (sin ajuste) | 0,800 | 0,724 | 0,962 | 0,814 | 0,952 | 0,962 |
| Qwen3-1.7B + este LoRA | 0,971 | 0,976 | 1,000 | 0,981 | 1,000 | 1,000 |

El autor advierte que el conjunto de prueba es sintetico y proviene del mismo generador que los datos de entrenamiento, por lo que estas cifras son optimistas para trafico real.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.700 millones de parametros requiere aproximadamente 3,4 GB en fp16; con cuantizacion de 8 bits alrededor de 1,7 GB y en 4 bits cerca de 0,9 GB, mas el overhead del adaptador y del contexto.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), RTX 3090, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: el autor proporciona `predict.py` con carga del adaptador via PEFT y decodificacion greedy; tambien es compatible con vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a los formatos correspondientes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-1.7B + LoRA) | 1.700 M + 17,4 M entrenables | no disponible | Extraccion JSON en dominio de reclamaciones hinglish | Apache 2.0 | Hugging Face |
| Qwen3-1.7B base | 1.700 M | no disponible | Generacion general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion de informacion hinglish | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables en la misma categoria y dominio en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con datos sinteticos generados proceduralmente, puede reflejar los sesgos de las plantillas y del vocabulario empleado.
- Riesgo de alucinacion: aunque el autor reporta 1,000 de validez estricta en el conjunto de prueba, el modelo puede generar valores de campos no presentes en el mensaje o inventar identificadores de pedido en entradas fuera de distribucion.
- Limitaciones de idioma: solo cubre ingles y hinglish en alfabeto latino; no se ha validado para hindi en devanagari ni para otras lenguas de la India.
- Limitaciones de contexto: el entrenamiento uso una longitud maxima de 640 tokens; mensajes mas largos pueden degradar la extraccion.
- Dominio restringido: las ocho intenciones y los campos del esquema JSON son fijos; no cubre otros dominios de atencion al cliente.
- Evaluacion optimista: el conjunto de prueba procede del mismo generador que el entrenamiento, por lo que el rendimiento en trafico real probablemente sea inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3-1.7B.
- Caveat para produccion: conviene validar el JSON de salida con un esquema y establecer un mecanismo de fallback ante campos nulos o valores inesperados.

## Enlaces

- Hugging Face: https://huggingface.co/PerfectRahul/qwen3-1.7b-hinglish-complaints-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto con `predict.py`: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
