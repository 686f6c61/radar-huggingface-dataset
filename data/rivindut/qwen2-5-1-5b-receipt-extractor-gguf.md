# RivinduT/qwen2.5-1.5b-receipt-extractor-GGUF

## Resumen
El modelo `RivinduT/qwen2.5-1.5b-receipt-extractor-GGUF` es un ajuste fino de Qwen2.5-1.5B-Instruct especializado en la extraccion de informacion estructurada a partir de texto OCR de tickets y recibos de compra. Lo desarrolla el usuario independiente RivinduT y se distribuye como un unico fichero GGUF cuantizado en Q4_K_M, pensado para ejecutarse en CPU mediante llama.cpp. Su tarea concreta es convertir texto plano desordenado de un ticket en un objeto JSON con campos normalizados: lista de items (nombre, cantidad, precio unitario, precio total), subtotal, impuestos, cargo por servicio, descuento, total, efectivo, cambio, tarjeta de credito y numero de items.

La relevancia de esta ficha es practica: se trata de un modelo pequeno (1.543.714.304 parametros, aproximadamente 1,5 mil millones) que demuestra que un ajuste fino con LoRA sobre una base instruct de Qwen2.5 puede multiplicar por tres la F1 de extraccion de campos respecto al modelo base, pasando de 0,300 a 0,925 en el split de test de CORD v2 con solo 100 recibos de evaluacion. El modelo esta pensado para despliegues de bajo coste en contenedores Docker sobre CPU, sin GPU dedicada.

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos. La ventana de contexto nativa de la familia Qwen2.5-1.5B es de 32.768 tokens, aunque en este ajuste concreto el uso previsto es de entradas cortas (texto OCR de un ticket) y salidas JSON breves. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las que impone la licencia base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), sin MoE |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; la base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de ajuste | naver-clova-ix/cord-v2 |
| Tamano del repo | 1,0 GB |
| Descargas | 269 |
| Likes | 0 |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE) para la codificacion posicional. Sobre esa base se aplico un ajuste fino supervisado con LoRA orientado a la tarea de extraccion de campos de recibos. El dataset de entrenamiento es naver-clova-ix/cord-v2, un corpus publico de recibos con anotaciones estructuradas (items, precios, impuestos, totales) ampliamente usado en la literatura de extraccion de informacion de documentos.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; solo indica que el modelo resultante se fusiono (merge) y se cuantizo a Q4_K_M para el despliegue en CPU mediante llama.cpp. La innovacion tecnica destacable no esta en la arquitectura, sino en el enfoque: un ajuste LoRA de bajo coste sobre un modelo de 1,5B que iguala o supera a un modelo propietario grande (gemini-3.5-flash-lite) en F1 de campos sobre CORD v2, con un coste de inferencia en CPU de aproximadamente 3,9 segundos de latencia p50 por recibo.

## Capacidades
- Extraccion de informacion estructurada: recibe texto OCR de un ticket y devuelve JSON con items (name, quantity, unit_price, price) y totales (subtotal, tax, service_charge, discount, total, cash, change, credit_card, item_count).
- Copia verbatim de valores: segun la model card, los valores numericos y de texto se copian literalmente del recibo, lo que reduce el riesgo de normalizacion incorrecta.
- Generacion de JSON valido en el primer intento en el 99 % de los casos evaluados (segun la tabla de resultados de CORD v2).
- Generacion de texto conversacional heredada de la base Qwen2.5-1.5B-Instruct (el modelo es de tipo conversational).
- Soporte de tool calling y function calling: no documentado especificamente para este ajuste; la base Qwen2.5-1.5B-Instruct lo soporta, pero el ajuste fino puede haber degradado esa capacidad.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque la base Qwen2.5 soporta multiples idiomas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Digitalizacion masiva de tickets en contabilidad: el modelo convierte lotes de texto OCR de recibos en JSON normalizado para su ingesta en un ERP o sistema de gastos, con 0,925 de F1 de campos y 0,56 de coincidencia exacta de documento en CORD v2, suficiente para automatizar la mayoria de tickets y derivar solo los casos dudosos a revision humana.
- Procesamiento en CPU sin GPU: al estar cuantizado a Q4_K_M y disenado para llama-server, puede desplegarse en contenedores Docker sobre servidores sin GPU, lo que abarata la operacion en volumen alto de tickets.
- Extraccion de lineas de detalle para conciliacion de compras: los campos name, quantity, unit_price y price permiten reconstruir el desglose de cada ticket y cruzar con facturas de proveedor.
- Deteccion de impuestos y cargos por servicio: los campos tax y service_charge permiten validar la fiscalidad de tickets de restauracion y comercio, util en auditorias de gastos.
- Conciliacion de medios de pago: los campos cash, change y credit_card permiten cuadrar el importe pagado con el total del ticket en sistemas de caja.
- Prototipado rapido de pipelines de extraccion de documentos: al ser un modelo pequeno y con licencia Apache 2.0, sirve como linea base para comparar con modelos mayores o con reglas heuristicas antes de invertir en infraestructura.
- Integracion via API compatible con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse con la API de llama.cpp o un wrapper compatible, lo que facilita su inclusion en servicios HTTP existentes.

## Benchmarks y rendimiento
Resultados publicados por el autor en el split de test de CORD v2 (100 recibos):

| Ejecucion | F1 de campos | Coincidencia exacta de documento | JSON valido (primer intento) | Latencia p50 |
|---|---:|---:|---:|---:|
| base-qwen2.5-1.5b | 0,300 | 0,00 | 0,97 | 3,76 s |
| gemini-3.5-flash-lite | 0,900 | 0,43 | 0,99 | 0,94 s |
| lora-gguf-q4km-docker-cpu | 0,925 | 0,56 | 0,99 | 3,88 s |
| lora-qwen2.5-1.5b | 0,928 | 0,57 | 0,99 | 2,86 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no requiere GPU; el fichero GGUF Q4_K_M ocupa aproximadamente 1,0 GB, por lo que la RAM necesaria para cargarlo ronda 1-2 GB mas el overhead del contexto.
- GPU recomendadas: no aplica para el despliegue previsto; cualquier GPU con al menos 2-4 GB de VRAM podria ejecutarlo, pero el caso de uso declarado es CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (GTX 1060 6 GB o superior) si se quisiera acelerar, aunque el autor lo orienta a CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF. El comando documentado es `llama-server -hf RivinduT/qwen2.5-1.5b-receipt-extractor-GGUF:Q4_K_M --alias receipt-extractor`.
- Latencia y throughput estimados: latencia p50 de 3,88 s por recibo en la configuracion Docker CPU evaluada por el autor; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de campos (CORD v2) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| RivinduT/qwen2.5-1.5b-receipt-extractor-GGUF | 1,54 B | no disponible (base 32.768) | 0,925 | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 | 0,300 | Apache 2.0 | Hugging Face |
| gemini-3.5-flash-lite | no disponible | no disponible | 0,900 | propietaria | API de Google |
| lora-qwen2.5-1.5b (pesos completos, sin cuantizar) | 1,54 B | 32.768 | 0,928 | Apache 2.0 | repositorio del autor |

La comparativa muestra que el ajuste fino aporta la mayor parte de la mejora (de 0,300 a 0,925 de F1) y que la cuantizacion Q4_K_M apenas degrada el rendimiento (0,925 frente a 0,928 del modelo sin cuantizar), a cambio de permitir el despliegue en CPU.

## Limitaciones y advertencias
- Dominio muy restringido: el modelo esta ajustado exclusivamente para extraccion de campos de recibos; su uso fuera de esa tarea probablemente degrade el rendimiento respecto a la base Qwen2.5-1.5B-Instruct.
- Idioma: la model card declara solo ingles; recibos en castellano u otros idiomas no estan cubiertos y podrian producir extracciones incorrectas.
- Riesgo de alucinacion: aunque la model card afirma que los valores se copian verbatim, un modelo de 1,5B puede inventar cifras o campos ante OCR ruidoso o tickets con formatos atipicos; se recomienda validacion posterior (sumas de items contra total, comprobacion de campos obligatorios).
- Evaluacion limitada: los resultados se basan en solo 100 recibos del split de test de CORD v2, lo que reduce la significancia estadistica de las diferencias frente a otros sistemas.
- Contexto: no se documenta la ventana de contexto efectiva del ajuste; entradas OCR muy largas podrian truncarse.
- Capacidades conversacionales y de tool calling potencialmente degradadas por el ajuste fino; no estan documentadas para este modelo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de la base Qwen2.5-1.5B-Instruct y del dataset CORD v2 para usos derivados.
- Sin soporte declarado de vision: el modelo consume texto OCR, no imagenes; requiere un paso previo de OCR externo.
- Modelo con 0 likes y 269 descargas: comunidad muy pequena, sin validacion independiente de los resultados publicados.

## Enlaces
- Hugging Face: https://huggingface.co/RivinduT/qwen2.5-1.5b-receipt-extractor-GGUF
- Repositorio de codigo (entrenamiento, evaluacion, API, servidor MCP y demo): https://github.com/RivinduT/receipt-extractor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
