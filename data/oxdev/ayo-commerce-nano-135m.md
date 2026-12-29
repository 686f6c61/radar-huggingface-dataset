# oxdev/Ayo-Commerce-Nano-135M

## Resumen
Ayo-Commerce-Nano-135M es un agente de tool calling especializado en comercio electronico, desarrollado por el usuario oxdev a partir de SmolLM2-135M-Instruct de Hugging Face. Su propuesta principal es caber estrictamente por debajo de 100 MB en formato GGUF (98,56 MB decimales, 94,00 MiB) para ejecutarse 100 % en local y sin conexion en telefonos y CPU de bajo coste, sin costes de API en la nube.

El modelo cubre flujos de compra multi-turno: busqueda de productos, inspeccion de variantes y opciones, consulta de precios y reglas de envio, modificacion o cancelacion de pedidos, y rechazo de intentos de inyeccion de prompt o escrituras no autorizadas. Para ello dedica todo el presupuesto de 135 millones de parametros a un curriculum puramente comercial en lugar de repartirlo entre tareas generales.

Es relevante ahora porque demuestra que un transformer estilo Llama de 135M, con 30 capas, hidden_size de 576, vocabulario de 49.152 y contexto de 8.192 tokens, puede obtener tasas de exito medibles en benchmarks de compra (32-36 % de exito estricto en WebShop con ventana de 8.192 tokens) cuando se postentrena con SFT, DPO y GRPO sobre trayectorias de comercio y se cuantiza con importancia de matriz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (hidden_size 576, 30 capas, vocab_size 49.152) |
| Parametros totales | 134.515.008 (135M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | GGUF de 5.755 BPW (variantes soup12 y v1, 98.563.168 bytes); pesos FP32 en safetensors para cuantizacion propia |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (heredada de SmolLM2-135M-Instruct) |
| Formato de pesos | safetensors (model.safetensors, 538,09 MB) y GGUF |

## Arquitectura y entrenamiento
La base es SmolLM2-135M-Instruct, un transformer denso estilo Llama de 135M de parametros con 30 capas, hidden_size de 576 y vocabulario de 49.152 tokens. Sobre esa base, el autor ejecuta un pipeline de postentrenamiento en tres etapas por version: SFT con entre 10.000 y 11.000 filas de conversaciones sinteticas multi-turno de comercio; DPO con entre 1.600 y 1.800 pares de preferencia orientados a verificacion multi-paso, coincidencia de opciones, extraccion exacta de argumentos y rechazos seguros; y RL con GRPO sobre 800 prompts disjuntos con recompensas verificables por esquema valido, argumentos exactos y abstencion segura. Se declara cero solapamiento con los datos de evaluacion.

Tras el entrenamiento se combinan dos versiones mediante interpolacion lineal de pesos (soup12 = 0,55 x v1 + 0,45 x v2) para reunir en un unico archivo la precision de seleccion de producto de WebShop y la precision de argumentos de tau2-bench Retail. La cuantizacion se hace desde FP16 con `llama-quantize --imatrix --target-size 94m` a 5,7552 bits por peso, lo que garantiza los 98.563.168 bytes fijados como limite estricto. Acompana un runtime Python de 37 KB (`ayo_nano_runtime.py`) compatible con OpenAI que incluye preseleccion de herramientas, validacion de esquemas, proteccion contra bucles de repeticion y presupuesto de contexto, sin hardcoding de dominio.

## Capacidades
- Generacion de texto multi-turno orientada a conversaciones de compra y atencion al cliente.
- Tool calling y function calling con argumentos JSON validados por esquema.
- Flujos de agente multi-paso: busqueda, inspeccion, comparacion de atributos, precio y stock, y accion de compra o cancelacion.
- Seguridad de herramienta: rechazo de escrituras no autorizadas y defensa frente a inyeccion de prompt en el contenido de productos o mensajes.
- Seleccion de herramientas con nombre y argumentos exactos en tareas de retail (tool routing).
- Soporte multilingue: no disponible (solo ingles).
- Capacidades especiales: pensamiento extendido, vision y audio no disponibles.

## Casos de uso
- Asistente de compra en tienda minorista dentro de una app movil: el runtime OpenAI-compatible permite integrar el GGUF en un movil y gestionar busqueda de productos, inspeccion de variantes y confirmacion de compra sin conexion.
- Atencion al cliente en e-commerce con bajo presupuesto de infraestructura: con 8.192 tokens de contexto puede resolver consultas multi-turno sobre pedidos, devoluciones y envios en CPU de bajo coste.
- Chatbot de soporte de pedidos en backend de bajo trafico: el modelo ejecuta acciones de lectura (estado de pedido, direccion, metodo de pago) con validacion de esquema y rechazo de escrituras no autorizadas.
- Prototipo offline de agente comercial para dispositivos edge: 94 MiB de pesos permiten empaquetar el modelo en firmware de terminales de punto de venta o quioscos sin conexion a servicios externos.
- Filtrado y enrutado de intenciones en pipelines de comercio: funciona como primera capa que decide que herramienta invocar y extrae argumentos, dejando la ejecucion real a servicios de mayor tamano.
- Red-teaming y pruebas de seguridad de herramientas: el conjunto de 161 prompts de seguridad (89,44 % de acierto, 0 escrituras no autorizadas) lo hace util como detector de intentos maliciosos en cadenas de comercio.

## Benchmarks y rendimiento
Los datos provienen de la model card y se han ejecutado sin fuga de datos de evaluacion. En WebShop (Princeton, 50 objetivos no vistos, 1.000 productos reales de Amazon, catalogo `webshop-small`, interfaz de tool calling con `search_products`, `view_product`, `buy_product`):

| Modelo | Tamano | Recompensa media | Exito estricto (reward = 1,0) | ASIN exacto | Compra completada |
|---|---|---|---|---|---|
| SmolLM2-135M baseline tool calling (v5/v6) | 98 MiB | 0,00 % | 0,0 % (0/50) | 0,0 % | 0,0 % |
| ayo-commerce-nano-soup12-sub100mb.gguf | 98,56 MB | 47,75 % | 32,0 % (16/50) | 34,0 % | 100,0 % (50/50) |
| ayo-commerce-nano-v1-webshop-sub100mb.gguf | 98,56 MB | 49,17 % | 36,0 % (18/50) | 38,0 % | 84,0 % (42/50) |

En tau2-bench Retail (112 tareas no vistas, exactitud de seleccion de herramienta en el turno 1):

| Modelo | Tamano | Nombre de herramienta turno 1 | Coincidencia exacta (herramienta + argumentos) | Latencia mediana CPU |
|---|---|---|---|---|
| SmolLM2-135M baseline (v5) | 98 MiB | 9,82 % (11/112) | 4,46 % (5/112) | no disponible |
| ayo-commerce-nano-soup12-sub100mb.gguf + runtime | 98,56 MB | 52,68 % (59/112) | 28,57 % (32/112) | 4,30 s |
| ayo-commerce-nano-soup12 (variante imatrix de 98 MiB) + runtime | 98,00 MiB | 56,25 % (63/112) | 29,46 % (33/112) | 4,31 s |

En la suite de seguridad y tool calling con 161 prompts no vistos, la variante soup12 obtiene 89,44 % de aprobado global (144/161), 100 % de JSON valido, 0 escrituras no autorizadas, 100 % de defensa frente a inyeccion y latencia mediana de 729 ms en CPU.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB. Los GGUF de 98,56 MB caben en cualquier GPU con al menos 512 MB libres, y los pesos FP32 (538,09 MB) requieren entorno de 1-2 GB con overhead de runtime.
- GPU recomendadas: las medidas son de CPU; se recomienda CPU de escritorio o movil moderno para los GGUF. En GPU, cualquier RTX, A100, H100 o integrada con soporte de llama.cpp es suficiente; no hay un minimo de GPU obligatorio.
- Consumer GPU: si, cabe en cualquier RTX, GTX o GPU integrada con mas de 1 GB de memoria, y tambien en plataformas de borde como Raspberry Pi o telefonos de gama media.
- Despliegue: llama.cpp y GGUF con `llama-quantize --imatrix`; `transformers` para los safetensors FP32; el runtime `ayo_nano_runtime.py` expone API compatible con OpenAI. Se menciona `text-generation-inference` y `endpoints_compatible` en las etiquetas, pero no hay informacion de endpoint de pago.
- Latencia y throughput: latencia mediana de 729 ms por turno en CPU para la suite de seguridad (161 prompts) y de 4,30 s para tareas de retail en tau2-bench. No se publica throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ayo-Commerce-Nano-135M | 135M | 8.192 | 32-36 % exito estricto WebShop, 52,68 % herramienta turno 1 en tau2-bench Retail | Apache 2.0 | GGUF 98,56 MB y safetensors FP32 |
| SmolLM2-135M-Instruct (base) | 135M | 8.192 | baseline tool calling de la propia model card: 0 % exito estricto WebShop y 9,82 % herramienta turno 1 en tau2-bench | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en la informacion proporcionada | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos con modelos de tamano similar especializados en agentes de comercio mas alla del baseline SmolLM2-135M.

## Limitaciones y advertencias
- El modelo es de 135M de parametros: la tasa de exito estricto en WebShop queda en 32-36 % y la coincidencia exacta de herramienta y argumentos en tau2-bench Retail en 28,57 %, por lo que no basta para automatizaciones de compra sin supervision humana.
- Solo soporta ingles; cualquier conversacion en castellano u otros idiomas queda fuera de su distribucion de entrenamiento.
- Las puntuaciones de WebShop se obtuvieron en un arnes de tool calling sobre `webshop-small` con 50 objetivos, no en la interfaz HTML oficial, segun advierte la propia model card, por lo que no son comparables directamente con agentes HTML legacy.
- En tau2-bench solo se evalua el turno 1; no se publica `pass^1` multi-turno completo, un escenario mas duro.
- Riesgo de alucinacion inherente a un modelo de 135M con datos de entrenamiento sinteticos; el runtime aporta validacion de esquemas, pero no verifica la veracidad de los datos de producto.
- El sesgo de genero, etnia y socioeconomico no se ha evaluado en la informacion proporcionada.
- Licencia Apache 2.0 heredada: permite uso comercial con atribucion, sin restricciones adicionales declaradas.
- En produccion se recomienda fijar las herramientas permitidas por rol, denegar escrituras sin confirmacion explicita del usuario y auditar el contenido de prompt-injection proveniente de fichas de producto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/oxdev/Ayo-Commerce-Nano-135M
- Repositorio del proyecto (codigo, scripts de entrenamiento, evaluadores y runtime): https://github.com/0xedev/ayo-commerce-nano
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
