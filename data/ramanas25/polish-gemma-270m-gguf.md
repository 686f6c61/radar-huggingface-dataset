# RamanaS25/polish-gemma-270m-gguf

## Resumen

Polish (Gemma 3 270M) GGUF es un ajuste fino del modelo google/gemma-3-270m-it, desarrollado por RamanaS25, especializado en una única tarea: limpiar transcripciones de dictado. Recibe texto generado por un sistema de reconocimiento de voz y devuelve el mismo contenido con puntuación, mayúsculas, correcciones resueltas, muletillas eliminadas, listas numeradas y cifras formateadas, sin responder ni comentar nunca lo dictado, incluso cuando el hablante formula una pregunta o una instrucción.

El modelo conserva la arquitectura y el tamaño del Gemma 3 270M original (268.098.176 parámetros) y se distribuye en un único archivo GGUF cuantizado a Q8_0 de 290 MB. Su relevancia radica en que demuestra que un modelo de menos de 300 millones de parámetros puede resolver con precisión una tarea de postprocesado de voz en local, con unos 232 ms de latencia mediana en CPU, lo que permite integrarlo en aplicaciones de dictado sin depender de servicios en la nube.

El ajuste se realizó sobre 8.438 ejemplos sintéticos en diez idiomas generados con un Qwen3-4B-Instruct-2507 local, y está pensado para la aplicación de dictado lastickflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), ajuste fino completo de google/gemma-3-270m-it |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única publicada) |
| Idiomas soportados | en, es, fr, de, pt, it, nl, pl, ru, hi |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de los pesos de google/gemma-3-270m-it (obtenidos mediante un espejo sin gating) y se ajustó por completo en bfloat16 durante 1.000 pasos, aproximadamente 2 épocas, sobre 8.438 ejemplos, con la pérdida calculada únicamente sobre la respuesta. La conversión a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp (build b12061) y la cuantización posterior a Q8_0.

Los datos de entrenamiento son sintéticos: un Qwen3-4B-Instruct-2507 local (Apache 2.0) generó 2.764 textos limpios (mensajes, correos, notas, listas, cifras, direcciones, preguntas que no deben responderse, etc.) en inglés, español, francés, alemán, portugués, italiano, neerlandés, polaco, ruso e hindi. Después, unos scripts transformaron cada texto en lo que produce un sistema de reconocimiento de voz: sin puntuación, con muletillas y repeticiones, con detalles dichos mal y corregidos, y con listas y números expresados oralmente. El texto limpio original actúa como respuesta objetivo. El modelo espera un prompt de sistema específico y el mensaje del usuario entre etiquetas `<transcript>`, con temperatura 0 y el modo de razonamiento desactivado.

## Capacidades

- Limpieza de transcripciones de voz: añade puntuación, mayúsculas y saltos de párrafo a partir del significado.
- Resolución de autocorrecciones del hablante ("martes, no, miércoles" pasa a "miércoles").
- Eliminación de muletillas, falsos arranques y palabras repetidas por error.
- Conversión de enumeraciones habladas ("primero... segundo...", "número uno...") en listas numeradas.
- Formateo de horas, precios, fechas y porcentajes según la convención escrita (3:30 PM, $15,000, 12.5%).
- Comportamiento estricto de no respuesta: nunca contesta, explica ni comenta lo dictado, aunque sea una pregunta o una orden.
- Multilingüe en diez idiomas (en, es, fr, de, pt, it, nl, pl, ru, hi).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Dictado en aplicaciones de escritorio y móviles: el modelo actúa como capa de postprocesado entre el ASR y el editor de texto, añadiendo puntuación y mayúsculas con 232 ms de latencia mediana en CPU, lo que permite funcionar en tiempo real en equipos sin GPU.
- Notas de reuniones a partir de transcripciones: convierte enumeraciones habladas ("primero el presupuesto, segundo el calendario") en listas numeradas limpias, manteniendo el orden y los términos técnicos del hablante.
- Correos y mensajes dictados: resuelve autocorrecciones ("el jueves, no, el viernes a las diez") y formatea horas, importes y porcentajes antes de insertar el texto en un cliente de correo.
- Accesibilidad para usuarios con movilidad reducida: integrado en un flujo de dictado continuo, permite redactar documentos largos sin teclado, con un modelo de 290 MB ejecutable en cualquier portátil.
- Procesado por lotes de transcripciones en servidor: con llama.cpp server y peticiones de chat estilo OpenAI, puede limpiar grandes volúmenes de transcripciones en diez idiomas con coste de cómputo mínimo.
- Asistentes de voz con entrada libre: al no responder nunca a preguntas ni instrucciones dictadas, evita que el sistema confunda una pregunta transcrita con una orden dirigida al asistente.
- Limpieza de subtítulos y guiones: normaliza cifras y listas en transcripciones de vídeo o pódcast antes de su publicación.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a Gemma 3 270M original con el mismo prompt:

| Test | Exact | Close (95% similar) | Usable |
|---|---|---|---|
| 30 frases difíciles en 8 idiomas (este modelo) | 60% | 83% | 97% |
| 30 frases difíciles en 8 idiomas (Gemma 3 270M original) | 7% | 17% | 67% |
| 408 pares reservados en 10 idiomas (este modelo) | 70% | 96% | 100% |

"Usable" indica que la comprobación de seguridad de la aplicación aceptó la salida como formateo y no como respuesta. Tiempo mediano en procesador: 232 ms por frase.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 290 MB; la inferencia cabe en menos de 1 GB de RAM o VRAM, incluyendo el contexto.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU sin GPU.
- Cabe en cualquier GPU consumer y en equipos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (servidor con API de chat estilo OpenAI), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: 232 ms medianos por frase en CPU según el autor; el throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polish (Gemma 3 270M) GGUF | 268 M | no disponible | Limpieza de dictado | Gemma Terms of Use | GGUF en Hugging Face |
| google/gemma-3-270m-it | 268 M | no disponible | Generacion de texto general | Gemma Terms of Use | Pesos originales en Hugging Face |
| Qwen3-4B-Instruct-2507 | 4 B | no disponible | Generacion de texto general | Apache 2.0 | Pesos en Hugging Face |

Frente a Gemma 3 270M original, este ajuste multiplica la tasa de acierto exacto en la tarea de limpieza (60% frente a 7% en frases difíciles) a igual tamaño y licencia. Frente a un modelo generalista como Qwen3-4B, ofrece una fracción del tamaño (268 M frente a 4 B) y una latencia de CPU de 232 ms, a cambio de estar restringido a una única tarea de formateo.

## Limitaciones y advertencias

- Las autocorrecciones no siempre se resuelven: "thursday no friday at ten thirty" puede salir confuso.
- Los números dichos en voz alta dentro de frases largas pueden formatearse mal.
- Puede conservar un "so" inicial que debería eliminarse.
- Requiere exactamente el prompt de sistema y el formato `<transcript>` con los que fue entrenado; fuera de ese formato el comportamiento no está garantizado.
- Debe usarse con temperatura 0 y el modo de razonamiento desactivado.
- El autor recomienda que la aplicación verifique la salida (lastickflow conserva el texto original si el resultado parece algo distinto de un formateo).
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy (sección 3.2).
- Riesgo de alucinación bajo por diseño (el prompt prohíbe añadir hechos), pero no eliminado por completo.
- No hay datos publicados sobre sesgos, longitud de contexto efectiva ni rendimiento fuera de los diez idiomas declarados.

## Enlaces

- Hugging Face: https://huggingface.co/RamanaS25/polish-gemma-270m-gguf
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use
