# RivinduT/qwen2.5-1.5b-receipt-extractor-mlx-4bit

## Resumen

Qwen2.5-1.5B receipt extractor (merged, MLX 4-bit) es un modelo de extraccion de informacion estructurada a partir de texto OCR de tickets de compra, publicado por el usuario RivinduT en Hugging Face. Se trata de un ajuste fino (LoRA fusionado) del modelo base Qwen/Qwen2.5-1.5B-Instruct, convertido a formato MLX cuantizado a 4 bits para su ejecucion en Apple Silicon. El modelo recibe como entrada el texto OCR de un ticket y devuelve un objeto JSON con los articulos (nombre, cantidad, precio unitario, precio) y los totales (subtotal, impuestos, cargo por servicio, descuento, total, efectivo, cambio, tarjeta de credito y numero de articulos).

La relevancia del modelo es practica: demuestra que un transformer denso de 1.500 millones de parametros, ajustado sobre el dataset CORD v2 (100 tickets de test), puede alcanzar un F1 de campo de 0,928 y un 57 por ciento de coincidencia exacta a nivel de documento, frente al 0,300 y 0 por ciento del modelo base sin ajustar. Con un tamano de repositorio de 0,9 GB y licencia Apache 2.0, es desplegable en portatiles con chip Apple de forma local, sin depender de APIs externas.

El modelo esta pensado exclusivamente para ingles y para la tarea concreta de extraccion de tickets; no es un modelo generalista. Su interes para desarrolladores e investigadores radica en que ofrece un caso reproducible de ajuste fino de bajo coste con evaluacion publicada sobre un benchmark estandar de extraccion de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien una variante GGUF Q4_K_M |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); variante GGUF disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2. Sobre esa base se aplico un ajuste fino supervisado con LoRA, posteriormente fusionado en los pesos del modelo y convertido a MLX con cuantizacion de 4 bits para inferencia en Apple Silicon. El dataset de entrenamiento es naver-clova-ix/cord-v2, un corpus de recibos con anotaciones estructuradas, aunque la model card no detalla el numero de ejemplos usados ni la composicion exacta del conjunto de entrenamiento.

La innovacion principal no esta en la arquitectura, sino en el pipeline: el autor publica en su repositorio de GitHub el codigo de entrenamiento, evaluacion, API, servidor MCP y demo. La evaluacion se realiza sobre 100 recibos del split de test de CORD v2, midiendo F1 de campo, coincidencia exacta a nivel de documento, validez del JSON al primer intento y latencia p50. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Extraccion de informacion estructurada: convierte texto OCR de tickets en JSON con campos de articulos y totales.
- Salida JSON con campos definidos: name, quantity, unit_price, price, subtotal, tax, service_charge, discount, total, cash, change, credit_card e item_count.
- Copia literal de valores: segun el autor, los valores se copian textualmente del recibo, sin normalizacion.
- Generacion de texto conversacional: heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de vision o audio: no disponibles (la entrada es texto OCR, no imagen).

## Casos de uso

- Digitalizacion de tickets en aplicaciones de finanzas personales: el modelo recibe el texto OCR de un ticket y devuelve los articulos y totales en JSON, listo para insertar en una base de datos de gastos.
- Automatizacion contable para pequenas empresas: procesamiento por lotes de recibos escaneados para generar asientos con subtotal, impuestos y total de forma consistente.
- Gestion de reembolsos y notas de gastos: extraccion de los campos necesarios (total, tarjeta de credito, cambio) para validar solicitudes de reembolso en un flujo interno.
- Procesamiento local en portatiles Apple: al ser un modelo MLX de 4 bits y 0,9 GB, permite ejecutar la extraccion en un MacBook sin enviar datos financieros a la nube.
- Integracion en servidores MCP: el autor publica un servidor MCP en su repositorio, lo que facilita conectar el extractor a asistentes que necesiten consultar recibos como herramienta.
- Prototipado e investigacion en extraccion de documentos: sirve como linea base reproducible sobre CORD v2 para comparar nuevas estrategias de ajuste fino o cuantizacion.
- Pipeline de validacion en CI: la salida JSON estricta y la metrica de validez al primer intento (0,99) permiten usar el modelo en pruebas automatizadas de extraccion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de CORD v2 (100 recibos):

| Ejecucion | F1 de campo | Coincidencia exacta por documento | JSON valido al primer intento | Latencia p50 |
|---|---:|---:|---:|---:|
| base-qwen2.5-1.5b | 0,300 | 0,00 | 0,97 | 3,76 s |
| gemini-3.5-flash-lite | 0,900 | 0,43 | 0,99 | 0,94 s |
| lora-gguf-q4km-docker-cpu | 0,925 | 0,56 | 0,99 | 3,88 s |
| lora-qwen2.5-1.5b | 0,928 | 0,57 | 0,99 | 2,86 s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,9 GB en 4 bits MLX, por lo que la inferencia requiere aproximadamente 1 GB de memoria unificada, mas el espacio para el contexto.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4) mediante MLX. Para la variante GGUF Q4_K_M, cualquier GPU consumer con al menos 2 GB de VRAM.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y en GPU de gama baja para la variante GGUF.
- Opciones de despliegue: mlx_lm para la version MLX; llama.cpp, Ollama o Docker con la variante GGUF Q4_K_M; el autor menciona un servidor API y un servidor MCP en su repositorio.
- Latencia y throughput: latencia p50 de 2,86 s para la version LoRA sobre Qwen2.5-1.5B y 3,88 s para la variante GGUF Q4_K_M en Docker sobre CPU, segun los datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de campo (CORD v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B receipt extractor (MLX 4-bit) | 1,54 B | no disponible | 0,928 | apache-2.0 | Hugging Face, MLX y GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | no disponible | 0,300 | apache-2.0 | Hugging Face |
| Gemini-3.5-flash-lite (API) | no disponible | no disponible | 0,900 | propietaria | API de Google |

La comparativa se limita a las ejecuciones reportadas por el autor; no se dispone de datos de otros modelos especializados en extraccion de recibos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta ajustado exclusivamente para extraccion de tickets; su rendimiento fuera de esa tarea no esta evaluado.
- Idioma: solo soporta ingles segun la model card; los tickets en otros idiomas pueden degradar la extraccion.
- Dependencia del OCR: la calidad de la salida depende de la calidad del texto OCR de entrada; errores de reconocimiento se propagan al JSON.
- Riesgo de alucinacion: aunque el autor indica copia literal de valores, un modelo de 1,5 B puede omitir campos o inventar importes en tickets atipicos.
- Coincidencia exacta limitada: el 57 por ciento de coincidencia exacta por documento implica que casi la mitad de los tickets requieren revision o correccion.
- Contexto: no se especifica la longitud maxima de contexto, lo que dificulta planificar tickets largos o lotes de varios documentos.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del dataset CORD v2 para el reentrenamiento.
- Madurez: el modelo tiene 35 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RivinduT/qwen2.5-1.5b-receipt-extractor-mlx-4bit
- Repositorio con codigo de entrenamiento, evaluacion, API, MCP y demo: https://github.com/RivinduT/receipt-extractor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
