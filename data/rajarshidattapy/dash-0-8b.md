# rajarshidattapy/Dash-0.8b

## Resumen

Dash-0.8b es un modelo Vision-Language-Action (VLA) de 0,8B parámetros desarrollado por Dan Labs (rajarshidattapy) y publicado en Hugging Face. Está afinado a partir de Qwen/Qwen3.5-0.8B y su propósito es actuar como el cerebro de un agente de uso de ordenador ("computer use agent"): recibe una instrucción corta en lenguaje natural y percibe la pantalla como vídeo para ejecutar clics, arrastres, scrolls y otros movimientos del ratón de forma directa.

El modelo resuelve el problema de automatizar tareas de escritorio y navegador sin depender de selectores DOM o APIs específicas, operando sobre píxeles. Es relevante porque propone un pipeline VLA compacto (0,8B) con cuantización implícita en el tamaño del repo (4,4 GB en safetensors) que puede ejecutarse en GPU de consumo y, con degradación de calidad, en Apple Silicon. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en Qwen3.5-0.8B con cabezas de clasificación y predicción de acciones |
| Parámetros totales | 0,8B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el repo ocupa 4,4 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en un backbone VLM (Qwen3.5-0.8B) que procesa en un único forward pass una secuencia compuesta por: la instrucción del usuario, el frame más reciente de pantalla junto con un frame de 200 ms antes, un recorte ampliado (zoom) alrededor del cursor, los últimos 2 segundos de estados del ratón y 4 tokens aprendidos. Sobre esa representación, un clasificador predice el estado de la tarea (en progreso, completada o imposible) y dos cabezas predicen la siguiente acción del cursor: una la posición objetivo y otra el tipo de gesto (move, hold, click, double click, right click, scroll up, scroll down).

El servidor convierte cada predicción en 4 estados de ratón separados 33 ms, generando una nueva predicción aproximadamente cada 133 ms (o según lo permitan la red y la GPU). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no detalla el proceso de entrenamiento más allá de indicar que es un finetune de Qwen/Qwen3.5-0.8B.

## Capacidades

- Percepción visual de pantalla en formato vídeo (dos frames separados 200 ms) y recorte ampliado alrededor del cursor.
- Ejecución de acciones de ratón: mover, mantener pulsado, clic, doble clic, clic derecho, scroll arriba y scroll abajo.
- Clasificación del estado de la tarea: en progreso, completada o imposible.
- Control directo del cursor a partir de instrucciones cortas en inglés (por ejemplo, "Click the 'Apply' button").
- Integración con una capa de agente para tareas largas mediante servidor, cliente y MCP proporcionados en el repositorio de código.
- No se declaran capacidades de generación de texto libre, razonamiento general, código, matemáticas, tool calling genérico ni multilingüismo más allá del inglés.

## Casos de uso

- Automatización de tareas repetitivas de escritorio: el modelo puede ejecutar secuencias de clics y scrolls sobre interfaces gráficas sin selectores DOM, leyendo la pantalla como vídeo y prediciendo la siguiente acción del cursor cada ~133 ms.
- Agentes de navegador para pruebas de regresión visual: al operar sobre píxeles, es adecuado para validar flujos de UI en aplicaciones web donde los selectores cambian con frecuencia.
- Asistentes de accesibilidad: un usuario puede dictar una instrucción corta ("abre el menú de ajustes") y el modelo traduce esa intención en movimientos de ratón concretos sobre la pantalla.
- RPA ligera en entornos sin API: para aplicaciones de escritorio legacy que no exponen interfaces programáticas, el modelo permite automatizar formularios y menús a través de la GUI.
- Orquestación de tareas largas con MCP: la capa de agente del repositorio Dash permite encadenar pasos y usar el clasificador de estado (en progreso / completada / imposible) para decidir cuándo detener o reintentar.
- Investigación en VLA y agentes GUI: al ser un modelo compacto de 0,8B con licencia Apache 2.0, sirve como base para experimentos de control de cursor y percepción de pantalla en entornos académicos o de prototipado.
- Despliegue en hardware modesto: puede ejecutarse en GPU de clase 4090 y, con degradación de calidad (700 ms o más por paso y algunos gestos fallidos), en Apple Silicon, lo que facilita demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de benchmark "se publican aquí" mediante un enlace, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,4 GB en safetensors, por lo que la inferencia en precisión completa requeriría del orden de esa magnitud, y con cuantizaciones (no listadas) podría reducirse.
- GPU recomendadas: GPU de clase RTX 4090 según la model card ("On a 4090-class GPU").
- Compatibilidad con GPU de consumo: sí, se cita explícitamente una 4090-class; no se detallan modelos inferiores.
- Apple Silicon: sí, con inferencia local en Mac con Apple silicon a 700 ms o más por paso, con pérdida de calidad y fallos en algunos gestos.
- Opciones de despliegue: servidor propio del repositorio Dash (`uv run dash-server serve --host 0.0.0.0 --port 8765 --device cuda:0`) y cliente WebSocket en `ws://<host>:8765/ws`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una nueva predicción aproximadamente cada 133 ms (4 estados de ratón separados 33 ms); en Apple Silicon, 700 ms o más por paso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (VLA para computer use) con datos de parámetros, contexto, rendimiento y licencia que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; las instrucciones en otros idiomas no están soportadas oficialmente.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar tareas que requieran historial extenso.
- Calidad en Apple Silicon: la propia model card advierte de que la inferencia local en Mac con Apple silicon tiene 700 ms o más por paso, con calidad degradada y fallos en algunos gestos.
- Dependencia del servidor y cliente del repositorio Dash: la ejecución en vivo requiere el código del repositorio; no se documenta un uso standalone con librerías estándar de inferencia.
- Riesgo de alucinación y errores de acción: al predecir posición y gesto del cursor, un error puede provocar clics en elementos no deseados; no se documentan mecanismos de confirmación ni salvaguardas.
- Estado de la tarea: el clasificador puede marcar "impossible" o "done" de forma errónea; no se aportan métricas de precisión de esa clasificación.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y la licencia del modelo base Qwen/Qwen3.5-0.8B.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia pública de uso en producción.
- Citación: la model card incluye una entrada BibTeX con título "Dexter-1 0.8B" y autoría atribuida a "Qwen Team", lo que no coincide con el nombre del modelo ni con el autor declarado; conviene verificar la procedencia antes de citar.

## Enlaces

- Hugging Face: https://huggingface.co/rajarshidattapy/Dash-0.8b
- Repositorio de código Dash: https://github.com/Dan-Labs-Agi/Dash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
