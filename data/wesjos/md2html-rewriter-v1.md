# wesjos/MD2HTML-rewriter-v1

## Resumen

MD2HTML-rewriter-v1 es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por el usuario wesjos, orientado a una tarea muy concreta: re-renderizar la respuesta en texto plano de un asistente como un unico fragmento HTML semantico (un "card") sin alterar su contenido. El modelo recibe el par formado por la pregunta del usuario y la respuesta del asistente, y devuelve unicamente marcado HTML bien formado del tipo `<div class="ai-view">...</div>`, pensado para integrarse en interfaces conversacionales como OpenWebUI, Hermes o OpenCode.

Se trata de un fine-tune completo sobre la base Qwen3.5-4B (arquitectura qwen3_5, 4.539.265.536 parametros segun metadatos del Hub, 9,1 GB de repo), seguido de una etapa de RL con GRPO y LoRA r16 sobre base cuantizada a 4 bits. Su relevancia es practica: resuelve la capa de presentacion de un asistente convirtiendo texto plano en tarjetas visualizables, manteniendo fidelidad literal sobre hechos, numeros, formulas, tablas, listas y bloques de codigo.

El modelo se distribuye con licencia Apache 2.0, soporta chino e ingles, y su pipeline declarado en el Hub es image-text-to-text (heredado de la clase Qwen3.5), aunque la tarea real es texto a HTML. Esta en una fase v1 temprana, con 80 descargas y 0 likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (arquitectura qwen35 en llama.cpp), con plantilla de chat adaptada |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento SFT se realizo con tope de secuencia de 8192 tokens y la generacion maxima fue de 3072 tokens |
| Tipos de cuantizacion | No documentados oficialmente; el modelo base se uso en 4 bits durante el GRPO; se indica conversion a GGUF mediante `convert_hf_to_gguf.py` |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB); soporta conversion a GGUF |
| Libreria | transformers |
| Tokenizer | Identico al de Qwen/Qwen3.5-4B, `len=248077`, `<|im_end|>`=248046 |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer denso con 4.539.265.536 parametros. El ajuste no modifica la arquitectura ni el tokenizer, sino que adapta el comportamiento mediante una plantilla de chat especifica: envuelve el par usuario-respuesta en las etiquetas `<user_prompt>` y `<assistant_answer>`, inyecta un system prompt que instruye al modelo como renderizador HTML y fija `enable_thinking` a False por defecto (el modelo emite HTML directamente, con etiquetas think vacias cuando aplica).

El entrenamiento consta de dos fases. La primera es un SFT completo sobre 2.464 filas con tope de secuencia de 8192, batch global de 32, learning rate 1e-5 con decaimiento coseno hasta 1e-6, weight decay 0,1 y optimizador Adafactor; se selecciono el checkpoint del paso 60 (epoch 0,78), con perdida de validacion de 0,0368 y de entrenamiento aproximada de 0,021. La segunda fase es GRPO con LoRA r16, alpha 32 y base cuantizada a 4 bits, grupo de tamano 4, batch 4, learning rate 1e-5 coseno, beta 0,04, temperatura 1,0, top_p 0,95 y maximo de 3072 tokens de finalizacion; se detuvo en el paso 390 de 500 y los pesos se fusionaron desde el checkpoint 350.

Las recompensas del GRPO provienen de dos funciones evaluadas con StartLux-Decision-v1.1-9B (puntuacion sobre 4, igual peso, y 0 en ambas si el formato es invalido): `reward_info`, que mide retencion de informacion comparando la respuesta original con el texto plano de la tarjeta renderizada, y `reward_visual`, que puntua la estetica de una captura de pantalla de pagina completa de 940 px. Las medias de recompensa en ventana pasaron de 1,467 (pasos 1-50) a un pico de 1,569 (pasos 251-300) y a 1,499 (pasos 351-390), con KL estable en 0,003-0,004.

## Capacidades

- Renderizado de texto plano a HTML semantico: genera un unico fragmento `<div class="ai-view">...</div>` o `<div class="card">...</div>` a partir de una respuesta del asistente y la pregunta original.
- Fidelidad de contenido: conserva hechos, cifras, formulas, filas de tablas, elementos de lista y bloques de codigo sin anadir ni eliminar informacion.
- Generacion de estructuras HTML: tablas, listas, callouts, summary y tarjetas, con etiquetas equilibradas y bien formadas.
- Multilingue en zh y en: la salida mantiene el idioma de la respuesta de entrada.
- Salida estricta sin texto adicional: solo marcado HTML, sin bloques de codigo Markdown alrededor ni comentarios.
- Soporte de plantilla de chat con dos modos: par implicito usuario-asistente (forma abreviada) o envoltura explicita con system + user que contienen `<user_prompt>` y `<assistant_answer>`.
- Modo thinking desactivable: por defecto `enable_thinking=False`; la plantilla admite el modo con etiquetas think.
- Compatibilidad con la familia Qwen3.5: tokenizer, tokens especiales y arquitectura sin cambios, lo que facilita la conversion a GGUF.
- Conversacional en el sentido de que procesa el par de mensajes previos, pero no es un modelo de dialogo abierto: su funcion es transformar, no responder.

## Casos de uso

- Interfaz de chat en OpenWebUI u OpenCode: el modelo se inserta como posprocesador de la respuesta en texto plano de otro LLM, convirtiendo cada respuesta en una tarjeta HTML semantica que la interfaz renderiza con CSS propio.
- Renderizado de tablas tecnicas: respuestas con comparativas en texto plano se transforman en tablas HTML estructuradas, utiles en paneles de documentacion o asistentes de soporte donde las tablas de especificaciones son frecuentes.
- Presentacion de formulas y codigo: el modelo mantiene bloques de codigo y formulas literales al envolverlos en marcado HTML, lo que sirve para chats de programacion o tutoria tecnica que requieren resaltado y cajas diferenciadas.
- Generacion de tarjetas con callouts y resumenes: con un CSS propio para las clases `.ai-view`, `.card`, `.callout` y `.summary`, el modelo crea jerarquia visual en respuestas largas de caracter divulgativo o academico.
- Pipeline de exportacion de conversaciones a HTML: transcripciones o logs de asistente se reescriben como fragmentos HTML insertables en informes o paginas estaticas, manteniendo el contenido original sin reescritura semantica.
- Prototipado de interfaces conversacionales: permite evaluar el diseno visual de respuestas de un asistente sin reentrenar el LLM principal, separando la capa de generacion de contenido de la de presentacion.
- Normalizacion de respuestas con estructura inconsistente: respuestas de un asistente que mezclan listas, negritas y tablas en texto plano se unifican en una tarjeta HTML coherente con etiquetas equilibradas.

## Benchmarks y rendimiento

Evaluacion sobre validacion reservada con 16 prompts estratificados (gsm8k 4, codigo 4, lima 4, chino 4), comparando con el checkpoint SFT-60 como base:

| Protocolo | SFT-60 base | MD2HTML-rewriter-v1 | Diferencia |
|---|---|---|---|
| Greedy (T=0), puntuacion sobre 8 | 6,267 (gate 15/16) | 6,249 (gate 16/16) | -0,018 (no significativo) |
| Muestreo T=1,0, G=4 (64 muestras), normalizado 0-2 | 1,400 | 1,440 | +0,040, t pareada=0,70, IC 95% [-0,083, +0,163] (no significativo) |

El autor indica explicitamente que la etapa de RL aporto ganancias pequenas y no significativas estadisticamente en esta validacion reducida; la unica mejora clara es la correccion de una tarjeta con `<div>` desequilibrado (gate de formato de 15/16 a 16/16). Las recompensas de la ventana de entrenamiento no transfirieron por completo a validacion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 4.539.265.536 parametros ocupan aproximadamente 9,1 GB solo de pesos, por lo que se recomienda un minimo de 12-16 GB de VRAM para inferencia con overhead de KV cache y activaciones; en 4 bits el modelo puede caber en torno a 3-4 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en precision completa sin problemas; en consumer, RTX 4090 (24 GB) o RTX 4080 (16 GB) deberian alojar el modelo en bfloat16 con margen limitado; GPUs de 8-12 GB requeriran cuantizacion a 4 u 8 bits.
- Despliegue: compatible con transformers (`AutoModelForImageTextToText`), vLLM y TGI por ser un modelo de la familia Qwen3.5; tambien soporta llama.cpp y Ollama tras convertir a GGUF con `convert_hf_to_gguf.py` usando arquitectura `qwen35`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion se realizo con `max_new_tokens=3072` y decodificacion greedy (`do_sample=False`), lo que sugiere salidas largas para respuestas extensas.
- Notas de consumo: el repo ocupa 9,1 GB, coherente con pesos safetensors en bfloat16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MD2HTML-rewriter-v1 | 4,54 B | no disponible (entrenado con 8192) | Texto plano a HTML semantico | Apache 2.0 | Hugging Face, 80 descargas |
| Qwen/Qwen3.5-4B (base) | 4 B | no disponible | LLM generalista texto e imagen | Apache 2.0 | Hugging Face |
| StartLux-Decision-v1.1-9B | 9 B | no disponible | Evaluador de decision y recompensas | no disponible | Usado como recompensa en el GRPO |

No se han identificado en la informacion disponible otros modelos especializados publicos de la misma tarea (reescritura de texto plano a HTML semantico) para una comparativa mas detallada. La alternativa natural es utilizar el Qwen3.5-4B base con prompting para generar HTML, sin el ajuste especifico.

## Limitaciones y advertencias

- Ganancia de RL no significativa: la diferencia frente al checkpoint SFT-60 es de -0,018 en greedy y +0,040 con muestreo, ambas sin significacion estadistica; el autor recomienda tratarlo como linea base v1.
- Alucinacion y alteracion de contenido: aunque el system prompt prohibe anadir o eliminar informacion, el modelo es un LM y puede omitir filas de tabla o modificar formulas en respuestas largas; la fidelidad deberia validarse por muestreo.
- Riesgo de HTML mal formado: aunque la tasa de etiquetas equilibradas es 16/16 en validacion, no hay garantias en entradas fuera de distribucion; conviene validar el HTML de salida en produccion.
- Limitacion de idiomas: solo chino e ingles; el rendimiento en castellano u otros idiomas no esta evaluado y puede degradar la fidelidad.
- Contexto maximo: el entrenamiento se realizo con tope de 8192 tokens; entradas mas largas pueden truncarse o degradar la calidad, y no se documenta la longitud de contexto nativa.
- Requiere CSS externo: la salida es solo marcado; sin hojas de estilo para `.ai-view`, `.card`, `.callout` y `.summary`, el resultado no tiene presentacion visual.
- Uso en produccion: con 80 descargas y 0 likes, es un modelo en fase temprana sin validacion independiente; la evaluacion es sobre 16 prompts, estadisticamente insuficiente para garantizar comportamiento estable.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero el autor no declara responsabilidad sobre la fidelidad del contenido reescrito; en aplicaciones sensibles debe revisarse la salida antes de mostrarla.
- Dependencia del modelo base: esta construido sobre Qwen3.5-4B y comparte sus sesgos y conocimiento previo, aunque su tarea es de transformacion, no de generacion de contenido nuevo.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/MD2HTML-rewriter-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo (ingles, "what is GNU"): https://huggingface.co/wesjos/MD2HTML-rewriter-v1/resolve/main/demo/en_gnu.png
- Demo (chino, "por que Minecraft usa Java"): https://huggingface.co/wesjos/MD2HTML-rewriter-v1/resolve/main/demo/zh_minecraft.png
- Script de conversion a GGUF: `convert_hf_to_gguf.py` (llama.cpp), arquitectura `qwen35`
- Paper, blog o repositorio adicional: no disponibles en la informacion proporcionada
