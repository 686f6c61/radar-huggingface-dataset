# Nishanthax/Audora

## Resumen

Audora es un adaptador LoRA (PEFT) de rango 8 sobre el modelo base `mistralai/Mistral-7B-Instruct-v0.2`, desarrollado por el usuario Nishanthax. Su objetivo es especializar un modelo de 7.000 millones de parametros en tareas breves en hinglish (mezcla de hindi romanizado e ingles) y en devanagari: calculos de porcentajes, tablas de multiplicar, conversiones de unidades y tiempo, redaccion de correos y explicaciones rapidas. El adaptador se entreno con 1.666 ejemplos escritos especificamente para el proyecto, sin conversaciones de usuarios ni datos raspados.

Es relevante porque demuestra un caso de uso muy concreto y poco cubierto: la atencion de consultas cotidianas en hinglish con un coste de entrenamiento minimo (un adaptador de rango 8, alpha 16, sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`). El autor publica metricas propias en un conjunto de evaluacion de 50 items de tarea y 30 de tono, donde el adaptador mejora la tasa de acierto del 42% al 78% y reduce el tiempo mediano de respuesta de 12,5 s a 4,3 s. El repositorio incluye tambien una guia de fine-tuning y una demo en Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.2) con adaptador LoRA de rango 8 y alpha 16 sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | 7.000 millones (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Mistral-7B-Instruct-v0.2, 32.768 tokens segun la documentacion publica de Mistral) |
| Tipos de cuantizacion | 4-bit NF4 con `BitsAndBytesConfig` (ejemplo oficial); el adaptador en si se distribuye en safetensors |
| Idiomas soportados | Hindi (`hi`) e ingles (`en`), con enfasis en hinglish (hindi romanizado) y devanagari |
| Licencia | MIT para el adaptador y los datos del proyecto; el modelo base es Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` y `adapter_config.json` (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mistralai/Mistral-7B-Instruct-v0.2`, un transformer decoder-only de 7.000 millones de parametros con atencion por ventanas deslizantes y atencion completa alternadas (arquitectura Mistral). El adaptador LoRA tiene rango 8 y alpha 16, y se inserta en las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`. No se ha modificado ni reentrenado el modelo base.

El entrenamiento se realizo con 1.666 ejemplos escritos a medida para el proyecto, sin conversaciones de usuarios ni datos raspados. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el adaptador esta pensado para responder en hinglish romanizado o en devanagari segun lo que pida el usuario, y que las preguntas computables (porcentajes, conversiones, aritmetica de fechas) se derivan en la demo a un verificador determinista en codigo, mientras que las preguntas de codigo se redirigen al modelo base.

## Capacidades

- Generacion de texto en hinglish romanizado y en devanagari, con cambio de idioma segun la peticion del usuario.
- Calculo de porcentajes, tablas de multiplicar, conversiones de unidades y de tiempo.
- Redaccion de correos breves y explicaciones rapidas.
- Respuestas en formato tabla cuando la tarea lo requiere.
- Soporte de chat mediante la plantilla de chat del modelo base (`apply_chat_template`).
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues limitadas a hindi, ingles y su mezcla (hinglish).

## Casos de uso

- Atencion al cliente en hinglish: el adaptador responde consultas breves de usuarios que escriben en hindi romanizado o devanagari (porcentajes de descuento, plazos, conversiones de unidades) con un tiempo mediano de 4,3 s en el conjunto de evaluacion del autor, lo que lo hace adecuado para respuestas rapidas en canales de mensajeria.
- Calculo de porcentajes y descuentos en comercio: preguntas del tipo "500 ka 18% kitna hota hai?" se resuelven en la demo mediante el adaptador o, cuando la pregunta es computable, mediante un verificador determinista en codigo, lo que reduce errores aritmeticos.
- Conversion de unidades y de tiempo: el adaptador esta entrenado para responder conversiones de horas y minutos, aunque el propio autor documenta fallos en algunos casos (por ejemplo, "2 ghante 45 minute" devuelve 120 en lugar de 165), por lo que conviene combinarlo con un verificador.
- Redaccion de correos breves: el adaptador genera correos cortos en hinglish o devanagari a partir de una instruccion, util para equipos que gestionan comunicaciones con usuarios indios.
- Explicaciones rapidas para soporte tecnico: el adaptador responde dudas sencillas de concepto en hinglish; para preguntas de programacion el autor recomienda redirigir al modelo base, ya que el adaptador no las resuelve bien.
- Demo interactiva en Spaces: el repositorio incluye un Space (`audora-hinglish-demo`) que permite probar el adaptador en el navegador sin codigo ni cuenta, util para validar el comportamiento antes de integrarlo.
- Fine-tuning sobre datos propios: el repositorio incluye `GUIDE.md` con el flujo completo para cargar el modelo base, cargar el adaptador, preparar filas propias y reentrenar con PEFT, lo que permite adaptar el modelo a dominios concretos con poco coste.

## Benchmarks y rendimiento

El autor publica metricas propias sobre un conjunto de evaluacion de 50 items de tarea y 30 items de tono, ejecutado el 2026-12-16 con el mismo harness para el adaptador y el modelo base sin adaptador:

| Metrica | Adaptador | Base sin adaptador |
|---|---|---|
| Tasa de acierto en tarea | 39/50 (78%) | 21/50 (42%) |
| Tiempo mediano de respuesta | 4,3 s | 12,5 s |
| Tasa de acierto en tono | 9/30 (30%) | 1/30 (3%) |
| Primer token (5 items, max_tokens=1) | 464 ms | 424 ms |

El autor documenta tres items obligatorios que el adaptador falla por si solo: `7 ka table batao` (devuelve una raiz cuadrada), `2 ghante 45 minute me kitne minute hote hain` (responde 120 en lugar de 165) y `python me list ke duplicates kaise hataaye` (devuelve codigo de listas no relacionado). Tambien indica que el interes simple y la aritmetica de fechas fallan cuando el adaptador responde por si mismo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en cuantizacion 4-bit NF4 (el autor indica que funciona en una GPU de 16 GB en 4-bit); en `float16` completo se necesita mas memoria, del orden de 14-16 GB para el modelo base de 7.000 millones de parametros.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para la configuracion 4-bit del ejemplo oficial; el autor menciona explicitamente 16 GB. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas en 4-bit; el autor no detalla modelos concretos.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `bitsandbytes` (`BitsAndBytesConfig` con `load_in_4bit=True`, `bnb_4bit_quant_type="nf4"`, `bnb_4bit_compute_dtype=torch.float16`) y `device_map="auto"`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta 464 ms hasta el primer token en 5 items con `max_tokens=1`, y un tiempo mediano de respuesta de 4,3 s en el conjunto de evaluacion (3,3 s en la demo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audora (adaptador LoRA sobre Mistral-7B-Instruct-v0.2) | 7.000 millones (base) + LoRA rango 8 | No disponible en la informacion (heredado del base) | 78% en tarea y 30% en tono en el conjunto propio del autor | MIT (adaptador); Apache-2.0 (base) | Hugging Face, 68 descargas, 0 likes |
| `mistralai/Mistral-7B-Instruct-v0.2` (base sin adaptador) | 7.000 millones | 32.768 tokens (documentacion publica de Mistral) | 42% en tarea y 3% en tono en el mismo conjunto del autor | Apache-2.0 | Hugging Face |
| Otros modelos especializados en hinglish | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks publicos de modelos comparables especializados en hinglish en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador falla en tareas aritmeticas y de conversion cuando responde por si mismo: el autor documenta errores en tablas de multiplicar, conversion de horas y minutos, interes simple, aritmetica de fechas y preguntas de programacion en Python. En la demo y en el producto Audora estas preguntas se derivan a un verificador determinista o al modelo base.
- La tasa de acierto en tono es baja (9/30, 30%), aunque mejora respecto al 3% del modelo base; el tono de las respuestas no es fiable en todos los casos.
- El adaptador depende del modelo base `mistralai/Mistral-7B-Instruct-v0.2`; no es un modelo autonomo y requiere cargar ambos pesos.
- La licencia MIT cubre el adaptador y los datos del proyecto, pero el modelo base es Apache-2.0 y sus avisos de atribucion deben acompanar cualquier redistribucion de los pesos.
- El conjunto de evaluacion es pequeno (50 items de tarea y 30 de tono) y ha sido disenado por el propio autor, por lo que las metricas no son comparables con benchmarks estandar.
- El repositorio tiene un tamano de 0,0 GB y 68 descargas, lo que sugiere un proyecto reciente y poco validado por la comunidad.
- No se documentan sesgos conocidos, limites de contexto especificos del adaptador ni restricciones de uso comercial adicionales a las licencias indicadas.
- El soporte multilingue se limita a hindi, ingles y hinglish; no se documentan otros idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nishanthax/Audora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Demo en Spaces: https://huggingface.co/spaces/Nishanthax/audora-hinglish-demo
- Guia de fine-tuning: https://huggingface.co/Nishanthax/Audora/blob/main/GUIDE.md
