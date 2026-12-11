# OpenTARS/Gargantua-2.5-Lite

## Resumen

Gargantua-2.5-Lite es un modelo de lenguaje multimodal (texto, imagen y audio) de tipo Gemma 4 E2B, afinado por MastLLM para el asistente openTARS. Está pensado para equipos sin tarjeta gráfica dedicada: se distribuye en formato GGUF cuantizado Q4_K_M (3,4 GB) junto con un proyector multimodal F16 (0,99 GB), y se ejecuta con llama.cpp u Ollama. El modelo base es `unsloth/gemma-4-E2B-it`, con licencia Apache-2.0.

El modelo resuelve el problema de dotar a un asistente local de capacidades de acción sobre el sistema (abrir programas, escribir, buscar en la web, ejecutar comandos) mediante un contrato fijo de 19 herramientas, además de lectura y descripción de imágenes. Está orientado a un uso de escritorio y portátil con recursos limitados, con un consumo medido de 5,6 GB de RAM en CPU.

La relevancia actual radica en su enfoque de despliegue local sin GPU, su licencia permisiva y su integración con el ecosistema llama.cpp/Ollama. No obstante, el modelo está afinado únicamente para portugués e inglés, y su autor documenta limitaciones concretas en tareas de interfaz gráfica y audio experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 E2B (base `unsloth/gemma-4-E2B-it`), con proyector de visión y audio |
| Parámetros totales | 4.628.569.635 |
| Parámetros activos | no disponible |
| Longitud de contexto | 8.192 tokens (valor usado en el comando de ejemplo con `-c 8192`) |
| Tipos de cuantización | Q4_K_M (pesos del modelo) y F16 (proyector multimodal) |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un transformer multimodal con proyector para imagen y audio. MastLLM realizó un ajuste fino sobre su propio conjunto de datos de uso de herramientas y acciones de texto, manteniendo el mismo contrato de 19 herramientas que los modelos Gargantua anteriores. El entrenamiento se realizó durante una única época en Google Colab.

El autor documenta que una segunda época, medida el 13 de noviembre de 2026, no mejoró los resultados en acciones de texto ni en tareas y aumentó las respuestas inventadas (11 de 48 frente a 4), por lo que se conservó la versión de la primera época. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye con `think=false` en la aplicación openTARS, lo que indica que no se emplea el modo de razonamiento extendido con etiquetas think.

## Capacidades

- Generación de texto y acciones de texto: reescritura, resumen, traducción, preguntas sobre el texto y resistencia a instrucciones ocultas en el contenido.
- Uso de herramientas (tool calling) mediante un contrato fijo de 19 herramientas: abrir programas, escribir, buscar en la web y ejecutar comandos.
- Lectura y descripción de imágenes mediante el proyector multimodal.
- Entrada de audio a través del proyector, aunque llama.cpp la marca como experimental.
- Ejecución local en CPU sin tarjeta gráfica.
- Soporte multilingüe limitado a portugués e inglés.
- Integración con llama.cpp (`llama-server`) y Ollama.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional.

## Casos de uso

- Asistente de escritorio local: el modelo puede abrir programas, escribir texto y ejecutar comandos en un equipo sin GPU, con 5,6 GB de RAM en CPU y latencias de 0,7 s para respuestas cortas.
- Automatización de tareas cotidianas: el conjunto de pruebas portable de openTARS (48 tareas) se resuelve al 100 %, lo que lo hace adecuado para flujos repetitivos de productividad personal.
- Procesamiento de documentos con instrucciones ocultas: su capacidad de ignorar instrucciones embebidas en el texto (parte del test de acciones de texto, 75/76) lo hace útil en pipelines donde se procesa contenido no confiable.
- Descripción de imágenes en local: con el proyector F16 puede responder preguntas sobre imágenes en 1,8 s en CPU, útil para catalogación o accesibilidad básica.
- Enrutamiento de herramientas en asistentes: la elección de herramienta (18/21 en prueba directa, 0,6 s por petición en GPU) permite integrarlo como capa de decisión en asistentes con múltiples acciones.
- Despliegue en entornos con recursos limitados: al caber en 3,4 GB y ejecutarse con Ollama (`ollama run ProjectOpenTARS/Gargantua-2.5:lite`), es viable en portátiles y equipos de oficina sin acelerador.
- Traducción y resumen pt/en: adecuado para flujos bilingües portugués-inglés en atención al usuario o gestión documental.

## Benchmarks y rendimiento

Los datos siguientes son pruebas propias del autor con la aplicación openTARS en una RTX 3050 de 6 GB, no benchmarks públicos.

| Prueba | Resultado |
|---|---|
| Acciones de texto (reescribir, resumir, traducir, preguntar, ignorar instrucciones ocultas) | 75/76 |
| Respuestas inventadas o erróneas en 48 preguntas (modelo solo / dentro de la app) | 4 / 6 |
| Elección de herramienta (21 casos) | 18/21 en prueba directa, 0,6 s por petición en GPU |
| Prueba portable openTARS (48 tareas cotidianas) | 48/48 |
| Prueba openTARS de 80 tareas | 70/80 |

Rendimiento en CPU (llama.cpp b12032, 16 hilos, una medición por caso): 0,7 s para respuesta corta, 1,8 s para responder sobre una imagen, 7,8 s para un prompt de 1.200 tokens, 5,6 GB de RAM.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo cuantizado Q4_K_M ocupa 3,4 GB y el proyector 0,99 GB.
- RAM en CPU: 5,6 GB medidos con llama.cpp y 16 hilos.
- GPU recomendadas: el autor valida con una RTX 3050 de 6 GB; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 3050 de 6 GB; también funciona solo en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, build b12032 probada) y Ollama.
- Latencia y throughput: 0,7 s por respuesta corta en CPU; 0,6 s por petición de herramienta en RTX 3050; 7,8 s para prompt de 1.200 tokens en CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gargantua-2.5-Lite | 4.628.569.635 | 8.192 | Apache-2.0 | GGUF en Hugging Face, Ollama | Afinado para tool use y acciones locales, pt/en |
| Gemma 4 E2B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo base sin el ajuste de herramientas de openTARS |
| Modelos Lite anteriores de Gargantua | no disponible | no disponible | no disponible | no disponible | El autor indica que el actual es más grande (3,4 GB) que el Lite al que sustituye |

No se dispone de datos de benchmarks públicos que permitan una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- No puede señalar elementos de interfaz por posición: 0 de 40 en la prueba de pantalla del autor; no fue entrenado con capturas de pantalla.
- La entrada de audio está marcada como experimental en llama.cpp; para voz, openTARS usa Gargantua 2.5 o Whisper como respaldo.
- Fallan 4 de 80 tareas de editor de texto y 4 de 80 de "mirar este archivo de imagen".
- En la prueba directa, la petición "usar la calculadora" se convierte en una búsqueda web; la aplicación openTARS lo corrige con una pista adicional.
- Riesgo de alucinación documentado: 4 respuestas inventadas o erróneas de 48 en el modelo solo y 6 de 48 dentro de la app.
- Idiomas limitados a portugués e inglés; no se declara soporte de castellano.
- Licencia Apache-2.0, permisiva para uso comercial, pero sin garantías del autor sobre rendimiento en producción.
- El modelo es más grande (3,4 GB) que el Lite anterior al que reemplaza.
- Los resultados son pruebas propias del autor, no benchmarks públicos reproducibles de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTARS/Gargantua-2.5-Lite
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- openTARS: https://mastllm.github.io/OpenTARS/
- MastLLM: https://huggingface.co/Mast-LLM
- MastLLM web: https://mastllm.com
- Ollama: `ProjectOpenTARS/Gargantua-2.5:lite`
