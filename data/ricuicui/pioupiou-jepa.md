# Ricuicui/pioupiou-jepa

## Resumen

Pioupiou JEPA v1.5 es un modelo especializado de clasificación de texto e intenciones desarrollado por Ricuicui (firmado como Tony dev web), construido sobre la idea de JEPA (*Joint Embedding Predictive Architecture*) propuesta por Yann LeCun. En lugar de predecir el siguiente token como un LLM convencional, el modelo aprende a predecir el significado de la siguiente frase y calcula el significado de una petición una sola vez. Está escrito en Rust y se ejecuta exclusivamente en CPU, sin necesidad de tarjeta gráfica.

Con 31,8 millones de parámetros y un peso en disco de 324,3 MB, el modelo alimenta el asistente de la aplicación de escritorio Ricuicui: comprensión de peticiones de agenda, recordatorios, cartas, correos, cálculos y páginas web. Su relevancia radica en la eficiencia extrema: 0,22 ms de mediana por petición y 542,9 MB de memoria principal, frente a los cientos de milisegundos y varios GB de VRAM de LLMs de 4B a 12B parámetros.

Los pesos no están publicados: la model card documenta el modelo y sus resultados medidos, pero el modelo solo se distribuye integrado en la aplicación Ricuicui. La licencia es propietaria (*all-rights-reserved*).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (encoder + predictor del significado de la siguiente frase), complementada con programas clásicos para algunas tareas (cálculo exacto, planificación) |
| Parametros totales | 31,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | francés, inglés |
| Licencia | propietaria (*all-rights-reserved*, licencia "other" con enlace a ricuicui.com) |
| Formato de pesos | no disponible (pesos no publicados) |
| Tamano en disco | 324,3 MB |
| Memoria en ejecucion | 542,9 MB de memoria principal (medido en Mac mini M6, 16 GB; traductor no incluido) |
| Hardware | solo CPU, sin GPU |
| Version | 1.5 (24 de noviembre de 2026) |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo sigue el paradigma JEPA: un encoder que representa el significado de una frase y un predictor que anticipa el significado de la siguiente, en lugar de la predicción autoregresiva de tokens propia de un transformer decoder. Esta arquitectura se combina con programas deterministas clásicos para tareas que requieren exactitud (cálculo aritmético, gestión de fechas y planificación de pasos), de modo que la parte aprendida se centra en la comprensión de intenciones y la extracción de entidades.

La model card indica que, para peticiones de asistente de voz y extracción de nombres, el modelo aprendió a partir de ejemplos, mientras que los LLM de comparación solo recibieron instrucciones. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La planificación multi-paso la realiza un programa exacto, no aprendido: el 91,4 % de los planes generados son válidos, pero solo el 47,6 % coinciden con el plan de referencia. La implementación está escrita en Rust y orientada a ejecución local en CPU.

## Capacidades

- Comprensión de peticiones dentro de las tareas del asistente Ricuicui: agenda, recordatorios, cartas, correos, cálculos y páginas web.
- Clasificación de intenciones y extracción de entidades (nombres, lugares, organizaciones, importes, fechas y referencias).
- Redacción de cartas y correos a partir de plantillas, copiando las palabras exactas de la petición.
- Resumen de páginas conservando literalmente las frases más útiles.
- Cálculo aritmético y gestión de fechas exactos mediante programas deterministas.
- Descomposición de peticiones multi-paso en pasos que la aplicación ejecuta en orden.
- Abstención explícita ("no lo sé") cuando no está seguro, y oferta de varias respuestas para elegir con un clic.
- Soporte de tool calling / function calling: no disponible como capacidad genérica; la ejecución se delega a acciones de la aplicación.
- Capacidades multilingües: francés e inglés.
- Modo de razonamiento (*thinking*): no disponible.

## Casos de uso

- Asistente de escritorio local: el modelo clasifica peticiones del usuario (agenda, recordatorios, correos) con un 99,0 % de acierto en las 300 tareas propias de Ricuicui y 0,22 ms de mediana, lo que permite respuesta instantánea sin GPU.
- Extracción de entidades en documentos: identifica importes, fechas y referencias con un 96,8 sobre 100, adecuado para procesar facturas o correos en local sin enviar datos a la nube.
- Cálculo y fechas deterministas: con un 100,0 sobre 100 en la prueba de cálculos y fechas, sirve para calcular plazos, vencimientos o totales dentro de flujos de productividad.
- Redacción asistida de cartas y correos: genera borradores a partir de plantillas copiando las palabras exactas de la petición, útil en aplicaciones de correo con privacidad estricta.
- Resumen extractivo de páginas web: conserva las frases más relevantes sin reescribirlas, apropiado para vistas previas de enlaces en navegadores o lectores.
- Filtro de seguridad y abstención: con un 100,0 en la prueba de decir "no lo sé" y 9 de 10 trampas gestionadas, puede actuar como primera capa que deriva a un LLM mayor solo cuando no sabe responder.
- Despliegue en dispositivos sin GPU: con 542,9 MB de memoria principal y 324,3 MB en disco, cabe en equipos modestos y permite inferencia completamente offline.

## Benchmarks y rendimiento

Evaluación en la misma máquina (Mac mini M6, 16 GB): Pioupiou JEPA v1.5 en CPU; Qwen3 4B y Gemma 4 12B en llama.cpp sobre GPU, temperatura 0. 2.244 tareas en 15 pruebas (8 conjuntos públicos de investigación y 7 pruebas cercanas al trabajo de asistente, nunca vistas en entrenamiento). Puntuación sobre 100; la abstención cuenta como error salvo en la prueba de honestidad.

| Prueba | Tareas | Pioupiou JEPA v1.5 | Qwen3 4B | Gemma 4 12B |
|---|---:|---:|---:|---:|
| Comprensión de petición (inglés) | 150 | **86,0** | 58,7 | 78,7 |
| Comprensión de petición (francés) ≈ | 250 | **83,6** | 59,2 | 79,6 |
| Traducción de noticias | 200 | 52,6 | 59,1 | **65,0** |
| Traducción de textos variados | 100 | 54,8 | 61,8 | **68,8** |
| Resumen de un artículo | 100 | 12,3 | 16,9 | **18,5** |
| Extracción de nombres, lugares, organizaciones | 150 | **81,0** | 38,9 | 63,9 |
| Problemas matemáticos en texto | 100 | 0,0 | 93,0 | **97,0** |
| Seguimiento de instrucciones de formato | 92 | 64,1 | 75,0 | **80,4** |
| Comprensión de petición Ricuicui | 300 | **99,0** | 59,0 | 92,0 |
| Traducción de frases de carta * | 100 | **98,3** | 55,6 | 65,6 |
| Redacción de una carta | 300 | 24,3 | 67,3 | **76,7** |
| Resumen de página de ayuda ≈ | 94 | **26,3** | 24,0 | 24,4 |
| Extracción de importes, fechas, referencias * | 100 | **96,8** | 12,6 | 57,6 |
| Cálculos y fechas | 100 | **100,0** | 55,0 | 69,0 |
| Decir "no lo sé" | 100 | **100,0** | 79,0 | 93,0 |

\* Sesgadas a su favor: no se contabilizan. ≈ Diferencia con el mejor LLM no significativa estadísticamente (empate). De las 15 pruebas, el modelo gana claramente 5 (más 2 sesgadas a su favor), empata 2 y pierde 6.

Rendimiento global (misma máquina):

| Metrica | Pioupiou JEPA v1.5 | Qwen3 4B | Gemma 4 12B |
|---|---:|---:|---:|
| Tarjeta grafica | **ninguna** | sí | sí |
| Peticiones de oficina comprendidas | **99,0 %** | 59,0 % | 92,0 % |
| Mediana por petición | **0,22 ms** | 214 ms | 505 ms |
| Tiempo total, 2.244 tareas | **3,4 s** | 1 h 12 | 3 h 18 |
| Memoria usada | **542,9 MB** (principal) | 3,8 GB (GPU) | 7,5 GB (GPU) |
| Tamano en disco | **324,3 MB** | 2,55 GB | 6,72 GB |
| Parametros | **31,8 M** | 4,0 B | 11,9 B |

Fuera de su dominio (99 preguntas para las que no fue construido):

| Metrica | Pioupiou JEPA v1.5 | Qwen3 4B (23 nov.) | Gemma 4 12B (23 nov.) |
|---|---:|---:|---:|
| Conocimiento real (89 preguntas) | 11 | 78 | 89 |
| Respuestas incorrectas dadas | 6 | 11 | 0 |
| "No lo sé" | 72 | 0 | 0 |
| Trampas y rechazos gestionados (10) | 9 | 8 | 10 |

## Requisitos de hardware

- VRAM: no requiere GPU; 542,9 MB de memoria principal en ejecución (medido en Mac mini M6, 16 GB), sin contar el traductor, que solo se carga al traducir.
- GPU recomendadas: ninguna; el modelo está diseñado para CPU exclusivamente.
- Cabe en cualquier GPU de consumo, pero no la necesita: funciona en CPU de portátiles y equipos de escritorio modestos.
- Opciones de despliegue: el modelo se distribuye integrado en la aplicación Ricuicui (https://ricuicui.com/telecharger); no se publican pesos ni formatos GGUF/safetensors, por lo que no hay despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,22 ms por petición; 2.244 tareas completadas en 3,4 s en CPU (frente a 1 h 12 de Qwen3 4B y 3 h 18 de Gemma 4 12B en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comprension de peticion Ricuicui | Mediana por peticion | Memoria | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|---|
| Pioupiou JEPA v1.5 | 31,8 M | no disponible | 99,0 % | 0,22 ms (CPU) | 542,9 MB | propietaria | solo dentro de la app Ricuicui |
| Qwen3 4B | 4,0 B | no disponible | 59,0 % | 214 ms (GPU) | 3,8 GB | no disponible en la informacion | pesos publicos en llama.cpp |
| Gemma 4 12B | 11,9 B | no disponible | 92,0 % | 505 ms (GPU) | 7,5 GB | no disponible en la informacion | pesos publicos en llama.cpp |

Frente a ambos LLM, Pioupiou JEPA v1.5 es tres órdenes de magnitud más rápido y usa entre 7 y 14 veces menos memoria, pero pierde claramente en tareas generativas (redacción de cartas: 24,3 frente a 67,3 y 76,7; traducción; matemáticas: 0,0 frente a 93,0 y 97,0) y en conocimiento general (11 frente a 78 y 89 sobre 89 preguntas).

## Limitaciones y advertencias

- Especialista, no generalista: sin conocimiento general ni razonamiento multi-paso; obtiene 0 o cerca de 0 en pruebas de conocimiento general, sentido común, comprensión lectora y problemas matemáticos en texto.
- Reconocer no es resolver: de 300 peticiones variadas de sus propias tareas, solo redacta la respuesta en 89 casos (30 %); el resto se delega a una acción de la aplicación u otro modelo.
- Se abstiene con frecuencia: dice "no lo sé" en el 12 % de las 2.244 tareas, lo que evita trampas pero no demuestra criterio.
- Planificación no aprendida: el 91,4 % de los planes son válidos, pero solo el 47,6 % coinciden con la referencia.
- Redacción y traducción limitadas: cartas solo a partir de plantillas; las traducciones conservan el orden de palabras del idioma fuente; los textos con instrucciones de formato son borradores sin coherencia real.
- Licencia propietaria (*all-rights-reserved*): no se permite uso comercial ni redistribución sin autorización; los pesos no están publicados, por lo que no es posible evaluar el modelo de forma independiente.
- Idiomas limitados a francés e inglés.
- Los resultados de las pruebas marcadas con asterisco están sesgados a favor del modelo (traducciones de referencia de su propia memoria y respuestas esperadas calculadas por un programa al que fue ajustado) y no se contabilizan en el recuento de victorias.
- En las pruebas de peticiones de asistente de voz y extracción de nombres, el modelo aprendió de ejemplos mientras que los LLM solo recibieron instrucciones, lo que introduce una ventaja de comparación.

## Enlaces

- Hugging Face: https://huggingface.co/Ricuicui/pioupiou-jepa
- Repositorio GitHub: https://github.com/ricuicui/pioupiou-jepa
- Página del modelo en el sitio del autor: https://ricuicui.com/modeles/pioupiou-jepa
- Descarga de la aplicación Ricuicui: https://ricuicui.com/telecharger
- Licencia: https://ricuicui.com
