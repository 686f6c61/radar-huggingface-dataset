# semitune/tinyintent-qwen2.5-0.5b

## Resumen

TinyIntent es un ajuste fino mediante LoRA de Qwen2.5-0.5B-Instruct, desarrollado por el usuario semitune, cuyo objetivo es convertir comandos de voz o texto en movil en un unico objeto JSON con una intencion y sus entidades asociadas. Resuelve un problema muy concreto: la interpretacion local de comandos de dispositivo sin depender de la nube, con un modelo lo bastante pequeno para ejecutarse en un telefono Android de gama baja de 2021 (Samsung Galaxy A32 4G) en CPU y sin conexion.

El modelo parte de la arquitectura transformer densa de Qwen2.5-0.5B-Instruct, con 494 millones de parametros, y se distribuye tanto como adaptador LoRA (r=16, alpha=32) como en formato GGUF cuantizado a Q4_K_M (398 MB), que es la variante pensada para el dispositivo. Su relevancia radica en demostrar que un modelo de menos de 500 millones de parametros, ajustado con solo 7.210 ejemplos sinteticos, puede superar ampliamente a su modelo base en una tarea de extraccion estructurada: 98,5% de coincidencia exacta frente al 31,3% del base con prompt few-shot.

La ficha se centra en una tarea de clasificacion de intenciones con salida JSON estricta, en ingles, con licencia Apache 2.0 y soporte para llama.cpp y PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ajuste fino con LoRA sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (398 MB); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado cuantizado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA del transformer denso Qwen2.5-0.5B-Instruct. El adaptador tiene rango r=16, alpha=32 y se aplica a todas las capas lineales. Tras el entrenamiento, el adaptador se fusiona con el modelo base, se convierte a GGUF y se cuantiza a Q4_K_M con llama.cpp. El repositorio conserva por separado el adaptador LoRA (carpeta `v1/lora/`) y el modelo fusionado cuantizado (`v1/tinyintent-qwen2.5-0.5b-ft-v1-Q4_K_M.gguf`).

El entrenamiento uso 7.210 ejemplos generados a partir de plantillas y listas de palabras del propio autor, durante 3 epocas, con learning rate 2e-4 (cosine, 5% warmup), batch de 16 y calculo de la perdida unicamente sobre la respuesta JSON. No se menciona RLHF ni DPO. El prompt de sistema es fijo, sin ejemplos few-shot, y se recomienda decodificacion greedy. Los pesos v1 corresponden al commit de dataset `848b7eeecb6d9b984a49d317b330fd90e88cb4a7`; el dataset de trabajo posterior se reviso para sustituir texto de ejemplo con apariencia de contactos y credenciales, sin reentrenar los pesos v1.

## Capacidades

- Generacion de texto orientada a una unica tarea: conversion de comandos de movil en un objeto JSON con `intent` y `entities`.
- Clasificacion de intenciones entre 14 clases: set_timer, set_alarm, create_reminder, send_message, call_contact, play_media, open_app, flashlight, set_volume, open_setting, web_search, navigate, add_note y unknown.
- Extraccion de entidades estructuradas (texto, fecha, hora, contacto, etc.) dentro del JSON de salida.
- Ejecucion totalmente offline en dispositivo, sin llamadas a red.
- Compatibilidad con llama.cpp (servidor y CLI) y con PEFT sobre el modelo base.
- No dispone de tool calling generico, razonamiento multi-paso, vision, audio ni modo thinking; su alcance es la tarea de parsing de comandos.

## Casos de uso

- Asistentes de voz en movil sin conexion: el modelo traduce el comando dictado a JSON estructurado en el propio telefono, con latencia p50 de 1,6 s en un Galaxy A32 4G en CPU, lo que permite funcionar en modo avion o sin datos.
- Automatizacion de tareas del sistema: a partir de la intencion `set_alarm`, `set_timer` o `create_reminder`, la app puede invocar directamente las APIs del sistema operativo con los campos de fecha y hora ya extraidos.
- Integracion en asistentes de terceros: al devolver un contrato JSON fijo, el resultado se puede mapear a llamadas de funcion en frameworks de agentes sin post-procesado de lenguaje natural.
- Prototipado rapido de interfaces conversacionales: el adaptador LoRA permite reentrenar o ajustar la taxonomia de intenciones sobre el mismo base con un coste de computo minimo.
- Enrutamiento de comandos en aplicaciones de accesibilidad: interpretacion local de ordenes para usuarios con movilidad reducida, sin enviar audio ni texto a servidores externos.
- Filtrado y validacion previa en pipelines de voz: usar el modelo como primer clasificador de intencion antes de derivar a un modelo mayor solo cuando la intencion sea `unknown` o de baja confianza, reduciendo coste y latencia.
- Educacion y experimentacion: ejemplo reproducible de ajuste fino LoRA con dataset sintetico y despliegue en GGUF para cursos de IA en dispositivo.

## Benchmarks y rendimiento

Resultados sobre 342 comandos en ingles reservados, ejecutados en el telefono (6 hilos, Q4_K_M, decodificacion greedy):

| Modelo | Coincidencia exacta | Precision de intencion | Latencia p50 |
|---|---|---|---|
| TinyIntent (este modelo) | 98,5% | 99,7% | 1,6 s |
| Qwen2.5-0.5B-Instruct con prompt few-shot | 31,3% | 52,3% | 2,4 s |

El autor advierte que todos los datos (entrenamiento y test) fueron escritos por una sola persona y comparten su fraseo, por lo que las cifras son probablemente optimistas para usuarios reales. Solo ingles.

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 398 MB en disco y cabe holgadamente en cualquier GPU consumer; en CPU requiere aproximadamente 0,5 GB de RAM.
- GPU recomendadas: no necesita GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) puede servirlo con margen amplio.
- Cabe en GPU consumer: si, en practicamente todas, incluida la gama de entrada.
- Despliegue: llama.cpp (`llama-server` con `--jinja --temp 0`), Ollama (via GGUF), PEFT + transformers para el adaptador LoRA.
- Latencia y throughput: p50 de 1,6 s por comando en un Samsung Galaxy A32 4G (CPU, 6 hilos); en hardware de escritorio la latencia sera muy inferior, aunque no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyIntent (este) | 494 M | No disponible | Parsing de comandos a JSON | Apache 2.0 | HF (LoRA + GGUF) |
| Qwen2.5-0.5B-Instruct | 494 M | No disponible | Generacion general | Apache 2.0 | HF |
| Qwen2.5-1.5B-Instruct | 1,5 B | No disponible | Generacion general | Apache 2.0 | HF |
| Modelos de clasificacion de intenciones clasicos (p. ej. DistilBERT) | ~66 M | 512 tokens | Clasificacion de intenciones | Apache 2.0 | HF |

La ventaja de TinyIntent frente al base es la especializacion en salida JSON estricta con una taxonomia fija. Frente a clasificadores tipo DistilBERT, ofrece generacion de entidades estructuradas ademas de la intencion, a costa de un tamano mayor y mayor latencia.

## Limitaciones y advertencias

- Solo ingles; no se ha evaluado en otros idiomas.
- Las metricas provienen de un unico autor y de datos con su mismo estilo, por lo que pueden sobreestimar el rendimiento con usuarios reales.
- Taxonomia cerrada de 14 intenciones; cualquier comando fuera de ese conjunto cae en `unknown` o produce salida incorrecta.
- Riesgo de alucinacion en entidades (fechas, horas, nombres) si el comando es ambiguo o esta mal transcrito.
- No soporta tool calling generico, razonamiento multi-paso ni multimodalidad.
- El dataset de trabajo se reviso para eliminar texto con apariencia de contactos y credenciales, pero los pesos v1 no se reentrenaron; conviene revisar el origen de los datos si se reutilizan.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe respetarse.
- Requiere el prompt de sistema exacto y decodificacion greedy para reproducir los resultados; otros prompts degradan la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semitune/tinyintent-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de codigo, datos y scripts: https://github.com/Samarth0016/tinyintent
- Articulo del autor: https://samarthai.me/writing/teaching-a-budget-phone
