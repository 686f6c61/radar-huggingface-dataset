# OpenTARS/Gargantua-2.5

## Resumen

Gargantua 2.5 es un modelo multimodal (texto, imagen y audio) publicado por OpenTARS, el proyecto de asistente local de la empresa brasileña MastLLM. Se trata de un ajuste fino del modelo base Gemma 4 E4B (variante instruct, en su versión de Unsloth) orientado específicamente al uso de herramientas: el modelo está entrenado para abrir programas, escribir, buscar en la web, ejecutar comandos y leer imágenes dentro del asistente openTARS, manteniendo un contrato fijo de 19 herramientas idéntico al de las versiones anteriores de la familia Gargantua.

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp y Ollama, con una cuantización Q4_K_M de 4,9 GB y un proyector multimodal F16 de 0,99 GB para imagen y audio. Los pesos en safetensors suman 7.463.013.674 parámetros, aunque el modelo base pertenece a la familia Gemma 4 "E4B", de arquitectura eficiente con parámetros efectivos reducidos. La licencia es Apache 2.0 y los idiomas declarados son portugués e inglés.

Su relevancia práctica está en que demuestra un flujo de ajuste fino de bajo coste (una época, 1.949 pasos, repartidos entre una T4 de Colab y una RTX 3050 de 6 GB) para convertir un modelo base pequeño en un agente local con tool calling fiable, ejecutable en hardware de consumo. No obstante, el propio autor advierte de que los resultados publicados provienen de sus suites internas, no de benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 4 E4B (familia eficiente; detalles de atención y capas no disponibles) |
| Parametros totales | 7.463.013.674 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la invocación de ejemplo de llama.cpp (`-c 8192`); máximo nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (4,9 GB) para el modelo; F16 (0,99 GB) para el proyector multimodal |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp y Ollama); no se publican safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B en su variante instruct (`unsloth/gemma-4-E4B-it`) y añade un proyector multimodal separado que habilita la entrada de imagen y audio, en línea con el soporte experimental de audio de llama.cpp. El ajuste fino lo realizó MastLLM sobre datos propios de uso de herramientas y acciones de texto, con el mismo contrato de 19 herramientas que las versiones anteriores de Gargantua. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

El entrenamiento documentado es deliberadamente modesto: una sola época de 1.949 pasos. Los pasos 1 a 1.200 se ejecutaron en una GPU T4 de Colab en fp16 y los 749 restantes en una RTX 3050 de 6 GB en bf16, con las capas del decodificador cuantizadas a 4 bits y excluyendo el 1,8 % de ejemplos más largos (por encima de 2.048 tokens) para que el proceso cupiera en 6 GB de VRAM. Es un caso ilustrativo de ajuste fino de bajo presupuesto, no de un entrenamiento a gran escala.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Tool calling y function calling con un contrato fijo de 19 herramientas (abrir programas, escribir, buscar en la web, ejecutar comandos).
- Ejecución de acciones de texto: reescritura, resumen, traducción, preguntas sobre un texto y resistencia a instrucciones ocultas en el propio texto.
- Comprensión de imágenes: lectura y descripción de imágenes mediante el proyector multimodal.
- Entrada de audio con transcripción de voz a texto (soporte experimental en llama.cpp).
- Comportamiento de agente local de un solo paso por petición, orquestado por la aplicación openTARS.
- Modo de razonamiento desactivable: la aplicación envía `think=false` para este modelo.

## Casos de uso

- Asistente de escritorio local: el modelo puede abrir aplicaciones, escribir texto y ejecutar comandos del sistema a través de las 19 herramientas definidas, lo que lo hace adecuado para un asistente personal que funciona sin conexión y sin enviar datos a la nube.
- Automatización de tareas cotidianas en el escritorio: la suite portable de 48 tareas cotidianas obtuvo 47/48 en las pruebas del autor, lo que respalda su uso en flujos guiados de productividad personal.
- Procesamiento de documentos con instrucciones no confiables: las pruebas de acciones de texto incluyen ignorar instrucciones ocultas en el texto (75/76), un escenario relevante para resumir o reescribir contenido de terceros con cierto grado de protección frente a inyección de prompts.
- Transcripción de voz a texto en local: con 6/6 en frases cortas sintéticas y 2 a 3,5 s por petición en CPU, sirve para dictado breve o comandos de voz en equipos sin GPU.
- Descripción y consulta de imágenes: útil para preguntar por el contenido de una imagen o un archivo gráfico, aunque el autor advierte de fallos ocasionales en esta tarea dentro de su suite de 80 tareas.
- Despliegue en hardware de consumo: con 4,9 GB en Q4_K_M y 8,6 GB de RAM en CPU para un prompt de 1.200 tokens, encaja en portátiles y equipos sin GPU dedicada para asistentes personales o demos.
- Integración en pipelines de agentes vía API compatible con OpenAI: la etiqueta `endpoints_compatible` y el servidor `llama-server` permiten exponerlo como endpoint local para orquestadores existentes.

## Benchmarks y rendimiento

Los datos siguientes son pruebas internas del autor (suites de openTARS, RTX 3050 de 6 GB, 13 de noviembre de 2026, con los atajos de la aplicación desactivados). No son benchmarks públicos y no deben compararse directamente con MMLU, HumanEval o GSM8K.

| Prueba | Resultado |
|---|---|
| Elección de herramienta (21 casos) | 21/21; 1,2 s por petición en GPU, 3,1 s en CPU |
| Acciones de texto (reescribir, resumir, traducir, preguntar, ignorar instrucciones ocultas) | 75/76 |
| Respuestas inventadas o erróneas en 48 preguntas (modelo solo / dentro de la app) | 6 / 7 |
| Test portable openTARS (48 tareas cotidianas) | 47/48 |
| Test openTARS de 80 tareas | 68/80 |
| Voz a texto, 6 peticiones cortas (3 en inglés, 3 en portugués, voces sintéticas, solo CPU) | 6/6; 2 a 3,5 s cada una |

Rendimiento en CPU únicamente (llama.cpp b12032, 16 hilos, exportación anterior del mismo modelo): 1,4 s para una respuesta corta, 3,9 s para responder sobre una imagen, 14,1 s para un prompt de 1.200 tokens y 8,6 GB de RAM.

## Requisitos de hardware

- VRAM estimada: alrededor de 5 GB para el modelo Q4_K_M más el proyector F16; con contexto de 8.192 tokens y caché KV conviene reservar 6-8 GB en GPU.
- GPU recomendadas: RTX 3050 de 6 GB (probada por el autor), RTX 3060/4060 de 8 GB o superiores; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en la cuantización Q4_K_M.
- Ejecución en CPU: viable con 8,6 GB de RAM para prompts de 1.200 tokens, con latencias de 1,4 a 14,1 s según la tarea.
- Opciones de despliegue: llama.cpp (`llama-server`, probado con build b12032) y Ollama (`ProjectOpenTARS/Gargantua-2.5:latest`).
- Latencia y throughput: 1,2 s por petición de tool calling en GPU y 3,1 s en CPU; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gargantua 2.5 | 7,46 mil millones (safetensors) | 8.192 en el ejemplo de llama.cpp | Agente local multimodal con 19 herramientas | Apache 2.0 | GGUF en Hugging Face y Ollama |
| Gemma 4 E4B it (base) | Familia E4B (parámetros efectivos no disponibles) | no disponible | Modelo generalista instruct | Apache 2.0 | Pesos originales de Google/Unsloth |
| Gargantua anteriores | no disponible | no disponible | Mismo contrato de 19 herramientas | Apache 2.0 | GGUF |

La comparación con alternativas de la misma categoría (por ejemplo, otros ajustes de Gemma para tool calling o modelos pequeños tipo Qwen) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Punto débil en localización de elementos de interfaz por posición: 0 de 40 en la prueba de pantalla del autor; no fue entrenado con capturas de pantalla y la aplicación resuelve los clics por nombres de accesibilidad.
- Audio solo probado con frases cortas sintéticas; voces reales, ruido y grabaciones largas no están medidos, y llama.cpp marca la entrada de audio como experimental.
- Fallos ocasionales en tareas del editor de texto y en "mirar este archivo de imagen" dentro de la suite de 80 tareas (68/80).
- Riesgo de alucinación: el autor registra 6 respuestas inventadas o erróneas de 48 preguntas con el modelo solo y 7 dentro de la aplicación, que añade avisos y comprobaciones web.
- Idiomas limitados a portugués e inglés; no se declara soporte de castellano.
- Entrenamiento de una sola época y 1.949 pasos, con exclusión de ejemplos largos: la cobertura de contextos extensos y casos límite es limitada.
- Los resultados publicados son pruebas internas del autor, no benchmarks públicos ni auditados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Gemma 4; conviene revisar los términos de Google aplicables a la familia Gemma antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTARS/Gargantua-2.5
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Autor (MastLLM): https://huggingface.co/Mast-LLM
- Web de MastLLM: https://mastllm.com
- Ollama: `ProjectOpenTARS/Gargantua-2.5:latest`
