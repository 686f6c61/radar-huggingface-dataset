# srikanth235/centraid-assist-weights

## Resumen

Centraid Assist v9 (Variant A+) es un paquete de pesos publicado por el usuario srikanth235 en Hugging Face, pensado para un asistente on-device de nombre Centraid. No se trata de un modelo entrenado desde cero, sino de un ensamblaje local-first que combina el modelo base Qwen/Qwen3.5-0.8B (0,8 mil millones de parametros, licencia Apache 2.0) con un adaptador LoRA de rango 16 orientado al enrutamiento de herramientas y un proyector de vision en F16. El resultado se distribuye en formato GGUF cuantizado para ejecucion en CPU.

El problema que aborda es el de un asistente de pequeno tamano que quepa y funcione en dispositivo, con capacidad de invocar herramientas de forma fiable y de procesar imagenes, sin depender de servicios en la nube. La relevancia actual reside en la combinacion de un modelo base compacto con un adaptador especializado y un proyector multimodal, todo empaquetado en unos 0,7 GB de repositorio y con cuantizacion agresiva (Q4_0 en las capas del transformer, Q4_K en los embeddings).

La informacion disponible procede unicamente de la model card del autor y de los metadatos de Hugging Face. No hay ficha de pipeline, idiomas declarados ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); las evaluaciones publicadas son suites propias del autor centradas en el enrutamiento de herramientas y en pruebas multimodales concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B) con adaptador LoRA de rango 16 y proyector de vision multimodal |
| Parametros totales | No disponible (el recuento sin verificar no debe usarse para inferir tamano; el modelo base se denomina 0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (capas del transformer), Q4_K (embeddings `token_embd.weight`), F16 (proyector de vision y LoRA), F32 (normas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres artefactos: base, proyector multimodal y LoRA) |

## Arquitectura y entrenamiento

El paquete se apoya en el modelo base Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parametros. Sobre el se aplica un adaptador LoRA de rango 16 con alpha 32, almacenado en F16 y marcado en la cabecera GGUF con el linaje `centraid.*`. El adaptador esta orientado al enrutamiento de herramientas (tool-routing) dentro del asistente Centraid. Se anade ademas un proyector de vision F16 (`mmproj`) que habilita entrada de imagenes, tomado del repositorio unsloth/Qwen3.5-0.8B-GGUF.

La cuantizacion se realizo con `llama-quantize`: las capas del transformer se conservan en Q4_0 sin modificar, mientras que el peso de embeddings atado (`token_embd.weight`) se recuantiza a Q4_K, lo que segun el autor ahorra unos 121 MiB frente a la version estandar con embeddings Q8_0. Las normas permanecen en F32. No se detalla en la informacion disponible el numero de tokens de entrenamiento del adaptador, la composicion del dataset, ni si hubo RLHF o DPO. La evaluacion del autor menciona el uso de gramaticas GBNF en CPU nativa para restringir la salida.

## Capacidades

- Generacion de texto y conversacion multi-turno sobre el modelo base Qwen3.5-0.8B.
- Enrutamiento de herramientas (tool calling) mediante el adaptador LoRA especializado, con validacion de gramatica GBNF.
- Entrada multimodal de imagenes a traves del proyector F16 (pruebas con PNG reales en la evaluacion).
- Creacion de recordatorios (`reminder_create`), operaciones agregadas (`aggregate`) y operaciones en lote (`bulk`), segun las categorias evaluadas por el autor.
- Manejo de conversaciones con distractores (`distractor-conversation`) y escenarios sin escritura (`no_write`).
- Adaptacion a esquemas de herramientas no vistos previamente (prueba de mutacion de esquema S11).
- Modo de chat simple con el LoRA desactivado (probes de chat plano).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente personal on-device: el paquete esta disenado para ejecutarse localmente en CPU con cuantizacion Q4_0, lo que permite desplegarlo en dispositivos con recursos limitados sin conexion a la nube.
- Enrutamiento de comandos a herramientas: el LoRA de tool-routing permite mapear peticiones del usuario a funciones concretas (crear recordatorios, agregar datos, operaciones en lote) con salida restringida por gramatica GBNF.
- Procesamiento de imagenes en local: el proyector F16 habilita tareas sencillas de comprension de imagenes (por ejemplo, identificar un color dominante en un PNG) sin salir del dispositivo.
- Automatizacion de flujos con esquemas cambiantes: la prueba de mutacion de esquema sugiere uso en pipelines donde las definiciones de herramientas evolucionan y el modelo debe adaptarse sin reentrenamiento.
- Chat de asistencia ligero: con el LoRA desactivado, el modelo base puede usarse para conversacion general de baja latencia en entornos con poca memoria.
- Prototipado de asistentes con restricciones de formato: la validacion de gramatica al 100% en las suites del autor lo hace adecuado para generar salidas estructuradas (JSON de herramientas) en produccion.
- Filtrado de conversaciones con distractores: util en entornos donde el usuario mezcla peticiones relevantes con ruido y se requiere decidir cuando no actuar (`no_write`).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (suites propias, no benchmarks estandar):

| Suite | Resultado |
|---|---|
| RM180 (180 casos, Real-Member Benchmark) | 168/180 (93,33% Strict EM, 94,44% Exec EM, 0,9619 Slot F1, 100% Grammar Valid, 0 fugas de Locker) |
| QA87 (87 casos, con `AstGuard::pick_best_beam`) | 81/87 (93,10% Strict EM, 0,9683 Slot F1, 100% Grammar Valid, 0 fugas de Locker) |
| Multimodal PNG real (S10) | 5/5, mas sonda de pixel rojo con 0 fugas de IR |
| Mutacion de esquema no vista (S11) | 4/4 (100%) |
| Probes de chat plano (LoRA OFF) | 14/15 |

Desglose de QA87 citado por el autor: 22/23 fallos de enrutamiento previos resueltos, 12/12 `distractor-conversation`, 12/12 `conversation`, 3/3 `no_write`, 4/4 `aggregate`, 3/3 `bulk`, 8/8 `reminder_create`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,7 GB; el artefacto base GGUF pesa 415,70 MiB, el proyector 195,49 MiB y el LoRA 19,52 MiB. La inferencia en CPU es el escenario declarado por el autor; en GPU la huella seria del orden de la suma de estos artefactos mas overhead de contexto (estimacion, no dato del autor).
- GPU recomendadas: no disponible en la informacion. Por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) deberia acomodar el paquete con holgura, pero no hay confirmacion del autor.
- Cabe en GPU consumer: si, por el tamano de los artefactos, aunque no hay validacion publicada.
- Opciones de despliegue: llama.cpp y derivados basados en GGUF (Ollama, entre otros) son los formatos compatibles; el autor menciona `llama-quantize` y gramaticas GBNF, propias de llama.cpp. vLLM y TGI no estan confirmados para este paquete GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Centraid Assist v9 (este) | Base 0.8B + LoRA r16 + proyector vision | No disponible | Apache 2.0 | GGUF | Paquete especializado en tool-routing on-device |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | No disponible | Apache 2.0 | safetensors/GGUF | Modelo generalista sin adaptador ni vision propia |
| ggml-org/Qwen3.5-0.8B-GGUF | ~0.8B | No disponible | Apache 2.0 | GGUF | Conversion estandar del base, sin LoRA |
| unsloth/Qwen3.5-0.8B-GGUF | ~0.8B | No disponible | Apache 2.0 | GGUF | Incluye proyector mmproj-F16 usado aqui |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Las evaluaciones son suites propias del autor (RM180, QA87, S10, S11) y no benchmarks estandar; no permiten comparacion directa con otros modelos.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- No se especifica la longitud de contexto del modelo base ni del paquete.
- El recuento de parametros figura como no verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- El adaptador LoRA esta especializado en enrutamiento de herramientas del asistente Centraid; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion inherente a un modelo de 0,8B; la validacion por gramatica GBNF mitiga el formato pero no la veracidad del contenido.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las atribuciones a los modelos upstream (Qwen, ggml-org, unsloth) deben mantenerse.
- El paquete depende de llama.cpp para gramaticas GBNF; otros runtimes pueden no reproducir los resultados de validacion.
- La fecha de creacion (2026-12-10) y actualizacion (2026-12-13) figuran en los metadatos; verificar vigencia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/srikanth235/centraid-assist-weights
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Conversion GGUF upstream: https://huggingface.co/ggml-org/Qwen3.5-0.8B-GGUF
- Proyector de vision upstream: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
