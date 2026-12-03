# RivinduT/qwen2.5-1.5b-receipt-extractor

## Resumen

Qwen2.5-1.5B receipt extractor es un ajuste fino supervisado del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario RivinduT, especializado en la extraccion estructurada de informacion a partir de texto OCR de recibos y tickets de compra. El modelo recibe como entrada el texto plano de un recibo (tal como lo devuelve un motor OCR) y genera un objeto JSON con los campos desglosados: lista de articulos con nombre, cantidad, precio unitario y precio total, ademas de subtotal, impuestos, cargo por servicio, descuento, total, efectivo, cambio, tarjeta de credito y numero de articulos. Los valores se copian literalmente del recibo de entrada.

Tecnicamente se trata de un modelo transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), derivado de la familia Qwen2.5, sobre el que se ha aplicado un adaptador LoRA que posteriormente se ha fusionado con los pesos base y se ha exportado en formato estandar de Hugging Face (safetensors) para su uso con la libreria transformers. La model card indica que esta version fusionada es la que se emplea en la imagen Docker de CPU del proyecto del autor, y que tambien existe una variante en GGUF cuantizada a Q4_K_M para despliegue en contenedor.

Su relevancia practica es acotada pero clara: demuestra que un modelo de tan solo 1,5 mil millones de parametros, ajustado sobre el dataset CORD v2, puede igualar o superar ligeramente a un modelo propietario de referencia (gemini-3.5-flash-lite) en F1 de campo y exactitud de documento completo para esta tarea concreta, con una latencia de 2,86 s de mediana en el entorno de evaluacion del autor. Es un ejemplo de especializacion vertical barata de ejecutar y de bajo coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajuste fino supervisado con LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct, sin confirmar en la model card) |
| Tipos de cuantizacion | safetensors en precision original; variante GGUF Q4_K_M mencionada en la evaluacion |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF Q4_K_M en la variante Docker CPU |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2, y se especializa mediante un adaptador LoRA entrenado sobre el dataset naver-clova-ix/cord-v2, un corpus publico de recibos con anotaciones estructuradas. El adaptador se fusiona con los pesos base y el resultado se exporta en formato estandar de transformers. No se detallan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de CORD v2, ni si se aplicaron tecnicas de RLHF o DPO; tampoco se especifican hiperparametros del ajuste (rango del LoRA, tasa de aprendizaje, epocas).

La innovacion tecnica principal no esta en la arquitectura sino en el enfoque de producto: extraccion de JSON verbatim desde texto OCR, con un esquema de salida fijo y validacion de JSON en el primer intento (0,99 de tasa en la evaluacion). El autor publica ademas el codigo de entrenamiento, evaluacion, API, servidor MCP y demo en su repositorio de GitHub, lo que facilita la reproducibilidad del pipeline completo.

## Capacidades

- Extraccion de informacion estructurada: convierte texto OCR de recibos en JSON con articulos (nombre, cantidad, precio unitario, precio) y totales (subtotal, impuestos, cargo por servicio, descuento, total, efectivo, cambio, tarjeta de credito, numero de articulos).
- Copia literal de valores: los campos numericos y de texto se transcriben tal cual aparecen en el recibo, sin normalizacion ni calculo.
- Generacion de JSON valido en el primer intento con una tasa de 0,99 en el conjunto de prueba evaluado.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct, aunque el ajuste esta orientado a la tarea de extraccion.
- Soporte de tool calling y function calling: no documentado en la model card para esta variante ajustada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta especializado en una unica transformacion de entrada a salida.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma de la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es solo texto.

## Casos de uso

- Digitalizacion masiva de tickets de compra: el modelo recibe el texto OCR de un recibo y devuelve el JSON con articulos y totales, lo que permite ingerir grandes volumenes de tickets en un sistema de contabilidad sin intervencion manual. Su tamano de 1,5 B permite ejecutarlo en CPU con la variante GGUF Q4_K_M.
- Automatizacion de gastos de empresa: integrado en un pipeline que recibe fotos de recibos, aplica OCR y llama al modelo para extraer los campos, alimentando directamente el sistema de reembolso o ERP con datos estructurados.
- Procesamiento en el borde (edge) o en contenedores sin GPU: al existir una imagen Docker de CPU y una variante GGUF Q4_K_M, el modelo puede desplegarse en entornos con recursos limitados, como servidores pequenos o dispositivos locales, manteniendo una latencia de mediana de 3,88 s en la evaluacion del autor.
- Servidor MCP para asistentes: el autor publica un servidor MCP en su repositorio, lo que permite conectar el modelo a asistentes compatibles y exponer la extraccion de recibos como una herramienta invocable.
- Validacion y conciliacion contable: el JSON generado (subtotal, impuestos, descuento, total, efectivo, cambio, tarjeta) puede compararse con los datos del TPV o del banco para detectar discrepancias en la contabilidad.
- Prototipado rapido de pipelines de extraccion: al ser un modelo pequeno y con licencia Apache 2.0, sirve como linea base reproducible para experimentar con esquemas de extraccion y comparar contra modelos propietarios, como hace la propia model card con gemini-3.5-flash-lite.
- Investigacion en ajuste fino de modelos pequenos: el repositorio del autor incluye el codigo de entrenamiento y evaluacion, lo que lo convierte en un caso de estudio para replicar el ajuste LoRA sobre CORD v2 con otros modelos base.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de CORD v2 (100 recibos):

| Ejecucion | F1 de campo | Exactitud de documento completo | JSON valido (primer intento) | Latencia p50 |
|---|---:|---:|---:|---:|
| base-qwen2.5-1.5b | 0,300 | 0,00 | 0,97 | 3,76 s |
| gemini-3.5-flash-lite | 0,900 | 0,43 | 0,99 | 0,94 s |
| lora-gguf-q4km-docker-cpu | 0,925 | 0,56 | 0,99 | 3,88 s |
| lora-qwen2.5-1.5b | 0,928 | 0,57 | 0,99 | 2,86 s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision original (fp16/bf16) los 1,54 B de parametros ocupan aproximadamente 3,1 GB, por lo que se necesitan en torno a 4-6 GB de VRAM incluyendo cache de activaciones y contexto. En la variante GGUF Q4_K_M el peso se reduce a aproximadamente 1 GB, permitiendo ejecucion en CPU.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente para la version en precision original; para la variante GGUF basta con CPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas graficas actuales con 6 GB o mas; tambien en CPU mediante llama.cpp o la imagen Docker del autor.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp / Ollama para la variante GGUF, Docker CPU, y text-generation-inference segun la etiqueta endpoints_compatible de Hugging Face.
- Latencia y throughput estimados: la model card reporta una latencia p50 de 2,86 s para la version transformers y 3,88 s para la variante GGUF Q4_K_M en Docker CPU, sobre el conjunto de evaluacion de 100 recibos. No se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de campo (CORD v2) | Exactitud de documento | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen2.5-1.5B receipt extractor (este modelo) | 1,54 B | no disponible | 0,928 | 0,57 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base sin ajustar) | 1,54 B | no disponible | 0,300 | 0,00 | Apache 2.0 | Hugging Face |
| gemini-3.5-flash-lite | no disponible | no disponible | 0,900 | 0,43 | propietaria | API de Google |

La comparativa se limita a los datos publicados en la model card. No se dispone de informacion sobre otros modelos especializados en extraccion de recibos con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para extraccion de recibos en ingles; su uso fuera de ese dominio o idioma producira resultados poco fiables.
- Riesgo de alucinacion en campos ausentes o ilegibles del OCR: aunque la consigna es copiar valores verbatim, el modelo puede inventar importes o articulos si el texto de entrada es ambiguo o esta incompleto.
- La exactitud de documento completo es de 0,57, lo que significa que aproximadamente el 43 % de los recibos del conjunto de prueba contienen al menos un error en algun campo; no es adecuado para uso sin validacion en procesos contables criticos.
- Dependencia de la calidad del OCR de entrada: errores en el texto reconocido se propagan directamente al JSON de salida.
- La model card no documenta sesgos conocidos, comportamiento multilingue, ni el impacto de entradas fuera de distribucion (recibos de otros paises o formatos).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de los datos extraidos; el usuario asume la responsabilidad de validar los resultados.
- No se documentan limitaciones de longitud de contexto ni el comportamiento con recibos muy largos.
- El modelo no incorpora vision: requiere un motor OCR externo que convierta la imagen del recibo en texto antes de la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RivinduT/qwen2.5-1.5b-receipt-extractor
- Repositorio del proyecto (entrenamiento, evaluacion, API, servidor MCP y demo): https://github.com/RivinduT/receipt-extractor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
