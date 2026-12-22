# Twu31/Skydive-Style-Looped-Transformer

## Resumen

Skydive-Style-Looped-Transformer (SkyWiggle) es un modelo de visión por computador orientado a GUI grounding desarrollado por el usuario Twu31. Se trata de una política visual ligera que, dada una instrucción en lenguaje natural y una captura de pantalla, propone la siguiente acción (punto de clic, scroll, Escape o finalización) para operar interfaces de escritorio. El checkpoint completo ocupa 1.023.332 bytes y contiene seis componentes: un controlador de 114.414 parámetros que elige entre 30 intenciones y cinco redes visuales pequeñas que aportan evidencias de página y coordenadas.

Su relevancia radica en la eficiencia: la inferencia se ejecuta en CPU sin GPU, con una mediana de 5,78 ms cuando la imagen cambia y 0,18 ms cuando solo cambia el objetivo, medidos en un benchmark de seis imágenes en un Apple M5. El controlador aplica un bloque Transformer de 4.872 parámetros dos veces con los mismos pesos (looped transformer), un diseño que separa la profundidad de cómputo fija (dos pasadas) de la secuencia de acciones a lo largo de los fotogramas.

El modelo se entrenó mediante destilación de conocimiento desde una versión cuantizada a INT4 con group size 32 de Qwen4-35B-A3B, usada únicamente de forma offline durante el entrenamiento. Los pesos liberados no requieren cargar el modelo profesor ni ejecutar un runtime de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (bloque Transformer aplicado dos veces con pesos compartidos) combinado con cinco redes visuales pequeñas |
| Parametros totales | 252.065 (metadatos del Hub); el controlador tiene 114.414 parámetros y el bloque Transformer 4.872 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el controlador procesa 45 tokens por pasada) |
| Tipos de cuantizacion | No disponible; la política se ejecuta en FP32 en CPU |
| Idiomas soportados | No disponibles (instrucciones de ejemplo en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 1.023.332 bytes con los seis componentes) |

## Arquitectura y entrenamiento

El modelo combina un controlador de 114.414 parámetros que selecciona entre 30 intenciones con cinco redes de visión pequeñas que suministran evidencias de página y coordenadas. El núcleo es un bloque Transformer de 4.872 parámetros que se aplica dos veces con los mismos pesos: en la primera pasada se actualizan los 45 tokens y en la segunda el token de contexto atiende a esos tokens actualizados para elegir la siguiente intención. Esta profundidad fija de dos pasadas es independiente del número de pasos de la sesión, que puede ser mucho mayor.

El entrenamiento se realizó por destilación de conocimiento desde Qwen4-35B-A3B cuantizado a INT4 con group size 32, utilizado offline. El bloque Transformer compartido de TinyLoop se transfirió al controlador visual. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- GUI grounding: propone puntos de clic, scroll, pulsación de Escape, parada y finalización sobre capturas de pantalla.
- Selección de intención entre 30 posibles a partir de una instrucción en lenguaje natural.
- Razonamiento multi-paso en secuencias de hasta diez decisiones a partir de una única instrucción.
- Cambio de panel o ventana: localiza un elemento en un panel y lo utiliza en otro (por ejemplo, leer un dígito y pulsar la tecla correspondiente).
- Navegación por menús y cierre de diálogos (File, Edit, View, Help).
- Inferencia en CPU sin GPU ni servidor de modelos.
- Soporte de instrucciones en inglés y chino en los ejemplos publicados.
- No dispone de tool calling, function calling ni generación de texto libre.

## Casos de uso

- Automatización de escritorio en equipos sin GPU: el modelo propone acciones de ratón y teclado en CPU con latencias de milisegundos, adecuado para portátiles y entornos con recursos limitados.
- Agentes de computer use en Windows y Mac: integrado en la aplicación SkyWiggle, que añade selección de ventana, apertura de apps, OCR, dictado y confirmación manual.
- Navegación por menús de aplicaciones: localiza elementos como Help → About o File → Open y ejecuta la secuencia, con cierre de diálogos mediante Escape.
- Tareas de búsqueda y correspondencia entre paneles: localizar un valor en un panel con scroll y aplicarlo en otro, útil en flujos de configuración o formularios.
- Pruebas automatizadas de interfaces: el modelo puede generar trazas de acciones sobre layouts sintéticos para validar flujos de UI.
- Prototipado de políticas visuales en investigación: el controlador puede inspeccionarse en NumPy sin cargar el modelo profesor, lo que facilita experimentos de arquitecturas looped.
- Asistencia a usuarios con movilidad reducida: propuesta de siguiente acción con confirmación y toma de control manual por parte del usuario.

## Benchmarks y rendimiento

| Tarea | Resultado |
|---|---|
| Buscar número amarillo y pulsar tecla correspondiente | 48/54 sesiones completadas |
| Abrir About desde Help y cerrar | 18/18 sesiones completadas |
| Abrir diálogo de archivo desde File y cancelar | 15/18 sesiones completadas |
| Latencia mediana (imagen cambiante, Apple M5 CPU) | 5,78 ms |
| Latencia mediana (solo cambia el objetivo, Apple M5 CPU) | 0,18 ms |

Las latencias son tiempos de propuesta en memoria sobre un benchmark de seis imágenes, incluyendo fallos, y excluyen captura de pantalla, voz y entrega de eventos. En la tarea de búsqueda, la consulta del dígito acertó en las 54 sesiones y los seis fallos se concentraron en la tecla 1. En un test separado sin objetivo visible y con pantalla congelada, el modelo propuso scroll durante los ocho pasos, por lo que se recomienda limitar el número de pasos y detener la ejecución cuando la pantalla no cambie.

## Requisitos de hardware

- VRAM: no requiere GPU; el checkpoint completo ocupa 1.023.332 bytes y se ejecuta en FP32 en CPU.
- GPU recomendadas: no aplica; el diseño es explícitamente GPU-free.
- Cabe en cualquier CPU consumer; las mediciones publicadas son sobre un Apple M5.
- Opciones de despliegue: ejecución directa en CPU con el checkpoint safetensors; el controlador puede inspeccionarse en NumPy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 5,78 ms de mediana con imagen cambiante y 0,18 ms cuando solo cambia el objetivo, en el benchmark de seis imágenes.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Los modelos de GUI grounding habituales (por ejemplo, políticas visuales basadas en modelos de visión-lenguaje de mayor tamaño) no se mencionan en la model card, por lo que no se dispone de datos objetivos para establecer una comparación.

## Limitaciones y advertencias

- Los resultados provienen de simuladores con controles sintéticos y layouts repetidos; no miden el éxito autónomo en aplicaciones desconocidas.
- Lectura y apuntado pueden fallar de forma independiente: en la tarea de búsqueda, el modelo apuntó a la tecla 3 cuando el dígito era 1 y aun así informó de finalización.
- Sin objetivo visible y con pantalla congelada, el modelo propone scroll de forma indefinida; es necesario limitar pasos y detener la ejecución cuando la pantalla no cambie.
- El checkpoint independiente no puede capturar la pantalla, escribir texto arbitrario ni enviar eventos; esas funciones dependen de la aplicación SkyWiggle y de servicios del sistema operativo.
- Los tests usan la fuente incluida en Pillow; distintas versiones de fuentes pueden alterar los píxeles renderizados.
- No se dispone de información sobre sesgos, cobertura de idiomas ni comportamiento fuera de los layouts sintéticos evaluados.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- El modelo tiene 0 descargas y 5 likes en el Hub en el momento de la consulta; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Skydive-Style-Looped-Transformer
- Aplicación SkyWiggle (releases): https://github.com/twu3202/SkyWiggle/releases/latest
- Repositorio SkyWiggle: https://github.com/twu3202/SkyWiggle
- Modelo profesor Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Versión INT4 del profesor: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/199fc3d80034e295a5ea8746db6d7e1e70c42e03
