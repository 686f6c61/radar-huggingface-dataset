# RPJ2806-Jagatap/qwen2.5-3b-receipt-json-gguf

## Resumen

El modelo `qwen2.5-3b-receipt-json-gguf` es un ajuste fino mediante QLoRA de `Qwen/Qwen2.5-3B-Instruct`, desarrollado por el usuario RPJ2806-Jagatap y publicado en Hugging Face. Su proposito es muy concreto: convertir texto OCR de recibos y tickets de compra en JSON estructurado y valido, de forma determinista, sobre hardware de consumo (CPU o GPU modesta) mediante Ollama. Se distribuye unicamente como cuantizacion GGUF `Q4_K_M` de aproximadamente 1,93 GB, lo que lo hace desplegable en entornos sin GPU dedicada.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.085.938.688 parametros totales, y anade un ajuste supervisado sobre 800 ejemplos del split de entrenamiento del dataset `naver-clova-ix/cord-v2`. El entrenamiento se realizo con Unsloth, LoRA de rango 16 sobre todas las proyecciones de atencion y MLP, longitud maxima de secuencia de 2048 tokens y 120 pasos de optimizacion.

Su relevancia practica reside en el caso de uso: extraccion de campos de recibos con una tasa de validez de esquema del 100% sobre una muestra de test de 100 ejemplos, con precision del 96,84% en el campo `total_price`. Es un ejemplo tipico de modelo pequeno especializado para una tarea de extraccion estructurada, mas barato y controlable que un modelo generalista grande. La licencia es la Qwen Research License, de uso no comercial salvo licencia separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino QLoRA |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de entrenamiento); contexto nativo del base no especificado en la informacion disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (unico publicado, ~1,93 GB) |
| Idiomas soportados | en, id |
| Licencia | qwen-research (Qwen Research License Agreement; no comercial sin licencia separada) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only denso de 3.085.938.688 parametros. Sobre esa base se aplico un ajuste fino QLoRA con Unsloth: carga del modelo base en 4 bits, LoRA con `r=16`, `lora_alpha=16`, `lora_dropout=0` y adaptadores en todas las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento uso `max_seq_length=2048`, `max_steps=120`, `per_device_train_batch_size=2`, `gradient_accumulation_steps=4`, `learning_rate=2e-4` y el optimizador `adamw_8bit`.

El dataset de ajuste es el split de entrenamiento de `naver-clova-ix/cord-v2`, con 800 ejemplos de recibos. Se trata de un ajuste supervisado sobre pares OCR-JSON, sin que la informacion disponible mencione fases de RLHF o DPO. La innovacion tecnica principal no esta en la arquitectura sino en el pipeline de despliegue: el modelo se sirve mediante Ollama con el formato ChatML exacto usado en entrenamiento, decodificacion con `temperature=0.0` y `num_ctx=2048`, y un esquema Pydantic con decodificacion restringida por JSON-Schema como mecanismo de respaldo cuando la validacion falla. El autor reporta una tasa de activacion de ese respaldo del 8% en la muestra de test.

## Capacidades

- Extraccion de texto OCR de recibos a JSON estructurado y valido segun un esquema predefinido.
- Generacion de salida JSON determinista con temperatura 0,0 y modo `format="json"` de Ollama.
- Comprension de campos tipicos de ticket: items de menu, subtotal, impuestos y total.
- Conversacion multi-turno basica mediante el formato ChatML (heredada de la base Instruct).
- Soporte de plantilla de chat ChatML con tokens de sistema, usuario y asistente.
- Capacidad multilingue limitada a ingles e indonesio segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de tickets de gasto: el modelo recibe el texto OCR de un recibo y devuelve un JSON con items, subtotal, impuestos y total, listo para insertar en un sistema de contabilidad. Su tamano de 3B y su cuantizacion Q4_K_M permiten ejecutarlo en CPU en el propio punto de captura.
- Automatizacion de notas de gastos en aplicaciones de finanzas personales: el JSON estructurado se mapea directamente a un esquema de base de datos, con la ventaja de que el modelo fue evaluado con un 100% de validez de esquema sobre 100 ejemplos.
- Procesamiento por lotes de facturas y recibos en back office: al caber en ~2,1 GB de RAM en Ollama, se pueden levantar varias instancias en un servidor modesto para procesar colas de documentos sin GPU.
- Extraccion en el borde (edge) o en dispositivos sin GPU: el modelo se ejecuta en CPU con Ollama, lo que permite integrarlo en aplicaciones de escritorio o en entornos con recursos limitados.
- Preprocesado para pipelines de contabilidad y ERP: la salida JSON validada con Pydantic reduce la necesidad de postprocesado manual antes de cargar los datos en el sistema destino.
- Prototipado rapido de sistemas de extraccion estructurada: sirve como linea base para comparar con modelos mayores o con pipelines basados en reglas antes de invertir en infraestructura.
- Integracion en flujos de agentes como herramienta de extraccion: aunque el modelo no documenta tool calling, su salida JSON determinista puede envolverse como una funcion en un orquestador externo.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre el split de test reservado de CORD-v2, con n = 100, ejecutada en CPU con Ollama `format="json"` y normalizacion mediante esquema Pydantic, con respaldo de decodificacion restringida por JSON-Schema ante `ValidationError`.

| Metrica | Resultado |
|---|---:|
| Tasa de esquema valido | 100,0% (100/100) |
| Tasa de activacion del respaldo | 8,0% (8/100) |
| Precision de `total_price` | 96,84% (92/95 elegibles) |
| Precision de `subtotal_price` | 84,62% |
| Precision de `tax_price` | 85,37% |
| Precision / recall / F1 de items de menu | 0,8222 / 0,7735 / 0,7971 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,1 GB de RAM en Ollama para la cuantizacion `Q4_K_M` de 1,93 GB; suficiente para ejecucion en CPU.
- GPU recomendadas: no se especifican; al ser GGUF Q4_K_M, cualquier GPU consumer con al menos 4 GB de VRAM puede alojarlo, aunque el caso de uso declarado es CPU.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante); tambien en CPU sin GPU.
- Opciones de despliegue: Ollama es el metodo documentado (con `Modelfile` incluido); llama.cpp es compatible por el formato GGUF. No se documenta soporte de vLLM ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-receipt-json-gguf | 3,09B | 2048 (entrenamiento) | Extraccion de recibos a JSON | qwen-research (no comercial) | GGUF en HF |
| Qwen2.5-3B-Instruct (base) | 3,09B | contexto nativo no indicado en la informacion disponible | Instrucciones generales | qwen-research | safetensors y GGUF en HF |
| Donut (naver-clova-ix) | no disponible en la informacion proporcionada | no disponible | OCR documento a JSON (CORD-v2) | no disponible en la informacion proporcionada | HF |
| LayoutLMv3 | no disponible en la informacion proporcionada | no disponible | Comprension de documentos | no disponible en la informacion proporcionada | HF |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los modelos citados se incluyen por categoria de tarea (extraccion estructurada de documentos) sin datos de rendimiento comparables.

## Limitaciones y advertencias

- Licencia Qwen Research: uso permitido para investigacion y evaluacion no comercial; el uso comercial requiere licencia separada de Alibaba Cloud.
- Entrenado sobre 800 ejemplos de CORD-v2: la generalizacion a otros formatos de recibo, idiomas o dominios no esta validada.
- Idiomas soportados limitados a ingles e indonesio; el castellano no figura entre los idiomas declarados.
- Longitud de contexto de entrenamiento de 2048 tokens: recibos con OCR muy extenso pueden truncarse.
- Precision limitada en `subtotal_price` (84,62%) y `tax_price` (85,37%), inferior a la de `total_price` (96,84%).
- Tasa de activacion del respaldo del 8%: en esos casos la salida depende de la decodificacion restringida por JSON-Schema, no solo del modelo.
- Riesgo de alucinacion en campos numericos o items no presentes en el OCR; se recomienda validacion de esquema y comprobaciones aritmeticas en produccion.
- Un unico formato de cuantizacion publicado (Q4_K_M), lo que limita el ajuste fino de calidad frente a velocidad.
- Sin benchmarks generales publicados; el rendimiento fuera de la tarea de extraccion de recibos no esta caracterizado.
- Modelo con 0 descargas y 1 like en el momento de la ficha: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RPJ2806-Jagatap/qwen2.5-3b-receipt-json-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Unsloth (framework de ajuste): https://github.com/unslothai/unsloth
- Ollama (runtime de despliegue): https://ollama.com
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales especificos de este modelo.
