# Nishanthax/audora-hinglish-lora

## Resumen

Audora Hinglish LoRA es un adaptador LoRA de rango 8 desarrollado por Nishanthax, pensado para responder preguntas cortas en Hinglish (mezcla de hindi y ingles) sobre aritmetica, tablas, conversiones de unidades y tiempo, tareas cotidianas, rechazos y respuestas en escritura devanagari. Se construye sobre el modelo base mistralai/Mistral-7B-Instruct-v0.2 mediante PEFT y se entrena exclusivamente con 1.666 ejemplos propios, sin conversaciones de usuarios ni datos scrapeados.

El adaptador es relevante como ejemplo de fine-tuning ligero y reproducible: el repositorio incluye el script de entrenamiento, los conjuntos de datos de entrenamiento y evaluacion, un verificador aritmetico determinista en JavaScript y Python, y un servidor HTTP minimo para probar el adaptador de extremo a extremo en una GPU. Los resultados publicados muestran mejoras claras en tasa de exito de tareas (78% frente a 42% del base) y en tono (30% frente a 3%), aunque el autor advierte que el adaptador todavia falla tres items criticos que el modelo base si resuelve.

El estado actual del proyecto es experimental y no esta en produccion: los pesos del adaptador no estan subidos al repositorio porque se perdieron junto con la maquina virtual de entrenamiento, y el modelo no se usa de cara al usuario hasta que supere los items obligatorios. Para preguntas computables, el autor recomienda usar el verificador determinista en lugar del LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Mistral-7B-Instruct-v0.2 |
| Parametros totales | No disponible (adaptador de aproximadamente 27 MB en safetensors; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi), ingles (en), Hinglish |
| Licencia | MIT (adaptador y dataset); el modelo base mantiene su propia licencia |
| Formato de pesos | safetensors (adapter_model.safetensors, ~27 MB) + adapter_config.json |
| Rango LoRA | 8 (alpha 16) |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj |
| Dataset de entrenamiento | 1.666 ejemplos propios en JSONL |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 con alpha 16 sobre las proyecciones de atencion q_proj, k_proj, v_proj y o_proj del modelo base Mistral-7B-Instruct-v0.2. El entrenamiento se realiza con Unsloth, TRL, PEFT, Accelerate, BitsAndBytes y Datasets, segun el script `train_lora.py` incluido en el repositorio. El script consume un JSONL con filas `{"messages": [...]}` y genera `adapter_config.json` y `adapter_model.safetensors`; termina con codigo de error si el adaptador supera los 300 MB o falta algun archivo requerido.

El dataset de entrenamiento contiene 1.666 ejemplos escritos especificamente para el proyecto, sin conversaciones de usuarios ni datos scrapeados. Los conjuntos de evaluacion son `data/eval50.jsonl` (50 items de tarea) y `data/emotional_eval30.jsonl` (30 items de tono). No se mencionan en la informacion disponible datos sobre RLHF, DPO ni tecnicas de decodificacion especulativa. El autor indica que el checkpoint exacto del modelo base esta fijado en `train_lora.py`.

## Capacidades

- Generacion de texto en Hinglish con respuestas en hindi, ingles o mezcla segun el contexto.
- Aritmetica basica: porcentajes, interes simple, descuentos y operaciones con palabras, aunque con errores documentados en interes simple y fechas.
- Tablas de multiplicar (con fallos documentados en el item `7 ka table batao`).
- Conversiones de unidades y de tiempo (con fallo documentado en la conversion de 2 h 45 min a minutos).
- Tareas cotidianas y respuestas de rechazo ante peticiones inadecuadas.
- Respuestas en escritura devanagari cuando se solicita.
- Ajuste de tono: mejora la tasa de acierto en items emocionales de 3% a 30%.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Asistente de consultas breves en Hinglish: el adaptador responde preguntas cortas sobre conversiones, tablas y tareas cotidianas en hindi, ingles o mezcla, con una mediana de 4,3 s por respuesta frente a 12,5 s del modelo base.
- Verificacion aritmetica asistida: combinado con `arith.mjs` o `arith.py`, el modelo puede redactar la explicacion mientras el verificador determinista calcula el numero, evitando inconsistencias en porcentajes, intereses, descuentos y conversiones.
- Prototipado de interfaces conversacionales en devanagari: util para equipos que necesitan respuestas en escritura devanagari sin entrenar un modelo completo desde cero.
- Experimentos academicos de fine-tuning ligero: el repositorio incluye script, datos y configuracion para reproducir el adaptador con `python train_lora.py --data data/train.jsonl --out out`.
- Evaluacion de tecnicas LoRA de bajo rango: el caso documenta el rendimiento de rango 8 sobre cuatro proyecciones de atencion en un modelo de 7B.
- Despliegue minimo en una GPU: `serve.py` expone un servidor HTTP que carga el modelo base con el adaptador y responde a `POST {"messages": [...]}`, adecuado para pruebas de integracion.
- Filtrado de tono en respuestas: el adaptador mejora la tasa de acierto en items emocionales del 3% al 30%, util como capa de ajuste de estilo en respuestas breves.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a un conjunto reservado de 50 items de tarea y 30 items de tono, con el mismo arnes de evaluacion para ambas columnas.

| Metrica | Adaptador | Base (sin adaptador) |
|---|---|---|
| Tasa de acierto en tareas | 39/50 (78%) | 21/50 (42%) |
| Mediana de tiempo de respuesta | 4,3 s | 12,5 s |
| Tasa de acierto en tono | 9/30 (30%) | 1/30 (3%) |
| Primer token (5 items, max_tokens=1) | 464 ms | 424 ms |

El autor senala explicitamente que el adaptador es 40 ms mas lento en el primer token y que falla tres items obligatorios que el modelo base si supera: `7 ka table batao` (responde con una raiz cuadrada en lugar de la tabla), `2 ghante 45 minute me kitne minute hote hain` (responde 120 en lugar de 165) y `python me list ke duplicates kaise hataaye` (responde con codigo no relacionado). Tambien documenta errores aritmeticos propios en interes simple (`6000 pe 7% saalana 3 saal` devuelve 630 en lugar de 1260) y en aritmetica de fechas. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al cargar el modelo base de 7B en precision completa se necesitan aproximadamente 14-16 GB; con cuantizacion de 4 bits, alrededor de 4-6 GB, pero el autor no publica cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor menciona que el servidor `serve.py` se uso para probar el adaptador de extremo a extremo en una GPU.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `serve.py` (servidor HTTP minimo incluido en el repositorio) y el flujo de entrenamiento con Unsloth, TRL, PEFT, Accelerate, BitsAndBytes y Datasets. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 4,3 s por respuesta con el adaptador frente a 12,5 s del base; primer token de 464 ms frente a 424 ms. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia, el adaptador se compara internamente con su propio modelo base, mistralai/Mistral-7B-Instruct-v0.2, sin adaptador.

| Modelo | Parametros | Contexto | Rendimiento en el arnes del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audora Hinglish LoRA | LoRA rango 8 sobre 7B | No disponible | 78% tareas, 30% tono | MIT (adaptador) | Pesos no subidos; reproducible con el script |
| Mistral-7B-Instruct-v0.2 (base) | 7B | No disponible | 42% tareas, 3% tono | Licencia del modelo base | Disponible en Hugging Face |

## Limitaciones y advertencias

- Los pesos del adaptador (`adapter_model.safetensors`, ~27 MB) no estan en el repositorio: se perdieron con la maquina virtual de entrenamiento y la siguiente ejecucion esta pendiente de una GPU gratuita. Solo se puede reproducir ejecutando `train_lora.py`.
- El adaptador falla tres items obligatorios que el modelo base si resuelve: tabla del 7, conversion de 2 h 45 min a minutos y eliminacion de duplicados en listas de Python.
- Errores aritmeticos documentados en interes simple y en aritmetica de fechas.
- Es 40 ms mas lento en el primer token que el modelo base (464 ms frente a 424 ms), por lo que no mejora la responsividad inicial.
- Estado experimental: no se usa de cara al usuario hasta que supere los items obligatorios; para preguntas computables se recomienda el verificador determinista `arith.mjs` en lugar del LLM.
- Dataset pequeno (1.666 ejemplos) y generado por el propio autor, con posible sesgo hacia los patrones de esas preguntas.
- Riesgo de alucinacion en calculos y en respuestas a preguntas no cubiertas por el dataset.
- Licencia MIT para adaptador y dataset; el modelo base mantiene su propia licencia, que debe respetarse en uso comercial.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- No se publican datos de cuantizacion ni de despliegue en frameworks estandar como vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Nishanthax/audora-hinglish-lora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
