# PollikLabs/PollikAI-1.3-Thinking

## Resumen

PollikAI 1.3 Thinking es la variante de razonamiento de PollikAI 1.3 Flash, desarrollada por PollikLabs. Emplea el mismo transformer de 97.536.768 parametros (aproximadamente 97,5 M) con una ventana de contexto de 1.024 tokens, y fue afinada a partir de Flash con unos 214.000 ejemplos para que cada respuesta comience con un bloque de razonamiento delimitado por etiquetas think antes de la respuesta final.

El modelo resuelve el problema de exponer el proceso de planificacion del modelo en tareas conversacionales, matematicas y de codigo de baja escala. Es relevante ahora porque muestra el estado del arte en ajuste fino con datos sinteticos y verificacion de formato a un tamano de 100 M de parametros, y porque publica mediciones honestas sobre donde el bloque de pensamiento ayuda (hechos) y donde perjudica (cadenas largas de memoria, consumo de contexto y bucles).

Se distribuye en safetensors con codigo propio (`modeling_pollik.py`), licencia MIT y soporte unicamente para ingles. Requiere `trust_remote_code` para ejecutarse localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante propia del autor, implementacion en `modeling_pollik.py`) |
| Parametros totales | 97.536.768 (aprox. 97,5 M) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`PollikLabs/PollikAI-1.3-Thinking-GGUF`); medidas exactas de cuantizacion no disponibles |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 97.536.768 parametros con 1.024 tokens de contexto, heredado directamente de PollikAI 1.3 Flash y ejecutado mediante codigo propio (`custom_code`, archivo `modeling_pollik.py`). No emplea expertos mezclados ni mecanismos SSM: es una arquitectura clasica adaptada por el autor, y no se detalla en la informacion disponible el numero de capas, cabezas de atencion ni dimension del modelo.

El ajuste fino se realizo sobre aproximadamente 214.000 ejemplos: matematicas resueltas (GSM8K, OpenMathInstruct), logica y aritmetica sinteticas, y ejemplos de conversacion que recuerdan datos previos o planifican el formato de respuesta; ademas, unos 89.000 ejemplos de peticiones generales (SmolTalk, instrucciones de codigo, prompts de escritura) con un bloque de pensamiento corto que planea la respuesta, con un 60% de estos precedidos por un intercambio anterior no relacionado. Segun la model card, sin esos ejemplos de peticiones generales una version anterior olvidaba escribir codigo e historias y entraba en bucle con la etiqueta de cierre de think. No se reportan detalles sobre RLHF, DPO ni composicion exacta de tokens de entrenamiento.

La innovacion tecnica destacable es el formato obligatorio de razonamiento (etiquetas think al inicio y cierre) y una estrategia de decodificacion recomendada: temperatura 0,3, top-p 0,9, top-k 30, hasta 448 tokens nuevos, y en la demo web una penalizacion que reduce un 8% la magnitud de las puntuaciones de los tokens usados en los ultimos 48 tokens de respuesta para mitigar bucles.

## Capacidades

- Generacion de texto conversacional en ingles con bloques de razonamiento previos a la respuesta.
- Razonamiento matematico y aritmetico en problemas de baja complejidad (GSM8K, OpenMathInstruct en entrenamiento).
- Generacion de codigo corto y HTML sencillo; la model card advierte que el codigo es corto y a menudo incorrecto.
- Escritura creativa basica: poemas, historias, recetas y prompts generales.
- Razonamiento logico sintetico de corta longitud.
- Recuerdo de hechos dentro de conversaciones multi-turno, limitado por la ventana de 1.024 tokens.
- Planificacion explicita del formato de respuesta dentro del bloque de pensamiento.
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Capacidades de agente, vision, audio o thinking mode extendido: no disponibles; el "thinking" se limita al bloque delimitado por etiquetas think.

## Casos de uso

- Asistente conversacional de baja latencia para demos educativas: el modelo cabe en cualquier portatil y muestra el proceso de razonamiento paso a paso, lo que ayuda a explicar a estudiantes como un modelo planifica una respuesta aritmetica o de codigo.
- Chatbot experimental de memoria a corto plazo: con 1.024 tokens de contexto y ejemplos de entrenamiento sobre recuerdo de datos previos, puede sostener dialogos de pocos turnos recordando hechos dados al inicio, siempre que se recorte el historial de pensamiento.
- Generacion de respuestas con trazas de razonamiento para investigacion de interpretabilidad: el bloque de etiquetas think permite auditar por que el modelo eligio una respuesta, aunque la model card advierte que puede contener pasos erroneos con tono seguro.
- Prototipado de ejercicios escolares de aritmetica: dado su entrenamiento en GSM8K y OpenMathInstruct, sirve para generar problemas y soluciones simples de 2 a 4 operaciones en pruebas de concepto, no para produccion.
- Evaluacion comparativa de formatos de razonamiento en entornos limitados: investigadores pueden estudiar el efecto de bloques de pensamiento explicito frente a respuesta directa (Flash) en un modelo de 100 M usando el mismo harness zero-shot.
- Ejecucion en entornos sin GPU y en navegador: el repositorio GGUF y la demo web de Spaces permiten desplegar el modelo como demostracion interactiva en un portatil o en Hugging Face Spaces sin infraestructura GPU.
- Generacion de texto corto para tareas de completado en ingles (poemas, recetas, fragmentos HTML) dentro de pipelines internos de prueba, siempre que no se exija exactitud factica ni de codigo.

## Benchmarks y rendimiento

Resultados en FP32 con el mismo harness zero-shot que las versiones 1.1 y 1.2 (evaluacion por probabilidad de respuesta, sin bloque de razonamiento):

| Tarea | Metrica | Preguntas | 1.2 | 1.3 Flash | 1.3 Thinking | SmolLM2 135M Instruct |
|---|---|---:|---:|---:|---:|---:|
| ARC-Challenge | acc_norm | 1.172 | 25,51% | 26,62% | 27,05% | 27,73% |
| PIQA | acc | 1.838 | 64,15% | 64,47% | 63,93% | 66,59% |
| ARC-Easy | acc | 2.376 | 50,34% | 50,67% | 49,45% | 54,00% |
| Social IQA | acc | 1.954 | 38,89% | 39,00% | 38,74% | 37,77% |
| SciQ | acc | 1.000 | 77,80% | 77,40% | 77,80% | 81,80% |
| SWAG | acc_norm | 20.006 | 50,73% | 52,38% | 51,80% | 58,10% |
| HellaSwag | acc_norm | 10.042 | 32,50% | 33,83% | 33,59% | 42,90% |
| **Macro average** | Pesos iguales | 38.388 | 48,56% | 49,20% | 48,91% | 52,70% |

Resultados en las promociones de la revision de Sulat (decodificacion greedy, bloque de pensamiento eliminado antes de puntuar):

| Prueba | 1.2 | 1.3 Flash | 1.3 Thinking |
|---|---:|---:|---:|
| Memoria | 37/40 | 39/40 | 35/40 |
| Memoria adicional | 9/10 | 10/10 | 9/10 |
| Hechos | 8/12 | 7/12 | 10/12 |
| Aritmetica | 3/10 | 8/10 | 7/10 |
| Instrucciones | 2/10 | 6/10 | 6/10 |
| Preguntas trampa | 4/6 | 6/6 | 6/6 |
| Bucles (menor es mejor) | 0/30 | 2/30 | 6/30 |

Pruebas internas adicionales reportadas: en 24 problemas de razonamiento escritos a mano y fuera de entrenamiento, Thinking resolvio 6/24 frente a 8/24 de Flash; en 300 respuestas de prueba con decodificacion greedy, el bloque abrio 269 veces y cerro 257; en 54 respuestas a 18 peticiones cotidianas con los ajustes del chat web, 0 rompieron el formato.

## Requisitos de hardware

- VRAM estimada en FP32: unos 0,4 GB de pesos, mas memoria de activaciones y cache KV para 1.024 tokens; cabe en cualquier GPU consumer con 2 GB o mas.
- VRAM estimada en cuantizacion GGUF de 4 bits: por debajo de 0,15 GB; ejecutable en CPU en un portatil modesto.
- GPU recomendadas: cualquier RTX 4090, RTX 3060 o superior sobran; no se requiere A100 ni H100. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en todas las actuales; con cuantizacion GGUF cabe en Raspberry Pi o portatiles sin GPU dedicada (latencia no disponible).
- Opciones de despliegue: `transformers` con `trust_remote_code` y Python 3.11 (recomendado por el autor, revisando `modeling_pollik.py` antes de ejecutar); llama.cpp/Ollama mediante los GGUF publicados por PollikLabs; demo web en Hugging Face Spaces. Compatibilidad con vLLM o TGI no disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro average (zero-shot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PollikAI 1.3 Thinking | 97,5 M | 1.024 | 48,91% | MIT | safetensors + GGUF + demo web |
| PollikAI 1.3 Flash | 97,5 M | 1.024 | 49,20% | MIT (por herencia, no confirmado en la informacion) | safetensors |
| PollikAI 1.2 | no disponible | no disponible | 48,56% | no disponible | safetensors |
| SmolLM2 135M Instruct | 135 M | no disponible en la informacion | 52,70% | no disponible en la informacion | solo Hugging Face |

SmolLM2 135M Instruct supera a PollikAI 1.3 Thinking en todas las tareas excepto Social IQA, con un macro promedio de 52,70% frente a 48,91%. Frente a Flash, Thinking es ligeramente peor en promedio (48,91% vs 49,20%) pero mejor en hechos (10/12 vs 7/12) y peor en memoria larga y bucles.

## Limitaciones y advertencias

- Solo ingles: no esta entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto muy corto (1.024 tokens): el bloque de razonamiento consume parte de la ventana, por lo que las conversaciones largas se recortan antes.
- El bloque de pensamiento no mejora la resolucion de problemas nuevos: en 24 problemas fuera de entrenamiento saco 6/24 frente a 8/24 de Flash; la model card afirma explicitamente que pensar no hace que un modelo de 100 M razone mejor en problemas novedosos.
- El bloque puede contener pasos erroneos y sonar seguro; no debe tratarse como justificacion fiable.
- Mas bucles que Flash en respuestas largas (6/30 frente a 2/30 en las pruebas de Sulat), mitigado en la demo web con penalizacion sobre los ultimos 48 tokens de respuesta.
- Riesgo alto de alucinacion factica y de errores en codigo: la model card indica que el codigo generado es corto y a menudo incorrecto.
- Requiere `trust_remote_code` y revision manual de `modeling_pollik.py` antes de ejecutar; es codigo personalizado no auditado por terceros.
- El entrenamiento uso temas parcialmente inspirados en la revision de Sulat, aunque los prompts exactos se excluyeron; riesgo de sobreajuste a ese tipo de pruebas.
- Licencia MIT: permite uso comercial sin restricciones conocidas, pero el autor recomienda explicitamente "usar solo para experimentos"; el tamaño y las puntuaciones desaconsejan cualquier despliegue en produccion.
- Sin datos publicados sobre latencia, throughput, sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking
- Modelo base: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash
- GGUF: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking-GGUF
- Demo web (Spaces): https://huggingface.co/spaces/PollikLabs/PollikAI-1.3-Thinking-Chat
- Resultados en precision completa (CSV): https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking/blob/main/scores.csv
- Version anterior 1.2: https://huggingface.co/PollikLabs/PollikAI-1.2
- Revision de Sulat: https://news.sulat.com/2026/12/30/pollikai/
