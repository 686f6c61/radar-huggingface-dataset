# Slomin/lfm3-1.7b-home-assistant-ternary

## Resumen

`Slomin/lfm3-1.7b-home-assistant-ternary` es un ajuste fino (finetune) en formato GGUF del modelo LiquidAI/LFM3-1.7B, especializado en el control de dispositivos y la interacción conversacional dentro de Home Assistant. Lo desarrolla el usuario Slomin y se apoya en Triolet-1.7B (LISN) como base del proceso de cuantización, ofreciendo una versión ternaria de apenas 497 MB que, junto con un fichero de visión de 203 MB, permite manejar tanto texto como imágenes.

El objetivo es resolver la capa de "asistente de hogar": ejecutar comandos sobre herramientas (tool calling) con los nombres exactos de dispositivos, áreas y dominios expuestos por Home Assistant, responder sobre el estado de la casa, gestionar listas de tareas y calendarios, y rechazar de forma limpia peticiones que no puede atender. Su relevancia actual radica en que consigue puntuaciones competitivas frente a modelos comerciales en el Home LLM Leaderboard (media del 93,3 % en la evaluación de v0.3) con un peso de 497 MB, lo que lo hace apto para ejecución local en hardware muy limitado.

La versión actual es v0.3, publicada junto con la v0.2 y la v0.1 en el mismo repositorio; cada versión requiere su propio fichero de visión y se identifica en el nombre del archivo y en los metadatos GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GGUF (modelo base LiquidAI/LFM3-1.7B; cuantización ternaria 1.58-bit) |
| Parametros totales | No disponible (el autor no detalla el recuento verificado; el repositorio ocupa 2,8 GB en total) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (1.58-bit), formato GGUF; fichero principal de 497 MB |
| Idiomas soportados | inglés (`en`) |
| Licencia | `other` / LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | GGUF (requiere fichero de visión aparte `mmproj`, 203 MB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura LFM3 de LiquidAI (familia de modelos de estados líquidos / híbridos de 1,7B de parámetros), y se ha cuantizado en un esquema ternario de 1,58 bits que reduce el fichero principal a 497 MB. Según la model card, la versión ternaria deriva de una versión previa en formato estándar (`lfm3-1.7b-home-assistant`) de 1,05 GB, y se ha construido a partir de Triolet-1.7B de LISN. Para la parte visual incorpora un fichero `mmproj` de 203 MB, con hasta 1.024 tokens de imagen por fotografía y la imagen situada antes de la pregunta.

El ajuste se ha orientado a tool calling y function calling específicos de Home Assistant, sin datos disponibles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. La model card sí indica que no se usaron las frases, casas ni nombres de dispositivos del benchmark en el entrenamiento, y que el entrenamiento de calendario y meteorología se amplió tras inspeccionar qué tipos de pregunta fallaba una versión anterior. En las evaluaciones se emplea el modo "thinking off" (etiquetas think desactivadas). La versión v0.3 incorpora mejoras en la gestión de dispositivos llamados por un nombre aproximado, en el uso de colores cuando existe un script de luces y en scripts personalizados, además de reducir acciones erróneas.

## Capacidades

- Ejecución de comandos con tool calling sobre dispositivos de Home Assistant: encendido/apagado, brillo y color, coberturas y válvulas a posición, ventiladores, reproductores multimedia, aspiradores y cerraduras, usando los nombres exactos de dispositivo, área y dominio, y también apodos o segundos nombres.
- Uso de scripts personalizados del hogar: elige la herramienta y el modo correctos y puede programar comandos diferidos (por ejemplo, "en 20 minutos") cuando el hogar expone una herramienta para ello.
- Consulta de estado: lee el contexto activo una sola vez y responde en una frase corta con el valor y la unidad, sin modificar dispositivos.
- Gestión de listas de tareas y calendarios: añadir, leer, contar y completar elementos, y leer eventos del día o de la semana.
- Pregunta en vez de adivinar cuando una suposición sería errónea o insegura (por ejemplo, "cierra la puerta" sin especificar cuando hay varias cerraduras).
- Rechazo limpio cuando un dispositivo o capacidad no está expuesto, indicando qué alternativas ofrece.
- Respuestas cortas en lenguaje natural sin Markdown, adecuadas para voz; ante preguntas habituales responde sin invocar herramientas (0 % de llamadas a herramientas en 279 prompts ordinarios).
- Capacidad multimodal: acepta imágenes mediante el fichero de visión (pipeline `image-text-to-text`).

## Casos de uso

- Control por voz en el hogar: el modelo traduce órdenes habladas a llamadas de herramienta con los parámetros exactos (dominio, área, dispositivo, valor) y responde en una frase corta, lo que encaja con asistentes de voz por su formato sin Markdown y su baja latencia esperada a 497 MB.
- Automatización de luces, persianas y ventiladores: cubre encendido/apagado, brillo, color, posición de coberturas y válvulas y velocidad de ventilador; la v0.3 mejora específicamente el manejo de colores cuando hay un script de luces.
- Programación de acciones diferidas: al exponer herramientas de temporización, el modelo encamina comandos para más tarde ("en 20 minutos") al script o servicio correspondiente.
- Consultas de estado en tiempo real: lee el contexto vivo una vez y contesta con valor y unidad sin tocar dispositivos, útil para "¿qué temperatura hace en el salón?" o "¿está la puerta cerrada?".
- Gestión de recordatorios y calendario: añade, lee, cuenta y completa ítems de listas de tareas y lee eventos del día o de la semana, por ejemplo para sugerir "hoy tienes dos citas".
- Tareas domésticas asistidas con imagen: al cargar el `mmproj`, el modelo puede responder sobre documentos, texto en fotos o gráficos (DocVQA 75,9 %, TextVQA 63,7 %, ChartQA parcial) aunque en principio su uso previsto es el hogar.
- Integración en automatizaciones con seguridad por diseño: ante peticiones ambiguas pregunta en vez de adivinar, lo que evita acciones peligrosas como cerrar cerraduras indeterminadas.
- Asistente de voz embebido en dispositivos de bajo consumo: el peso de 497 MB permite ejecutarlo en dispositivos "edge" etiquetados por el autor como "potato", por ejemplo Raspberry Pi u ordenadores miniatura.

## Benchmarks y rendimiento

Resultados publicados por el autor (Home Assistant sets, media de dos ejecuciones, mismo build, thinking off). Las cifras de 420 y 349 son pruebas propias con hogares y herramientas no usados en entrenamiento. Comparación entre versiones:

| Prueba | Ternaria v0.3 | Ternaria v0.2 | Ternaria v0.1 | lfm3-1.7b-home-assistant v0.1 |
|---|---|---|---|---|
| Tamaño del fichero | 497 MB | 497 MB | 497 MB | 1.050 MB |
| assist (463 tareas) | 90,5 % | 88,8 % | 89,8 % | 90,9 % |
| assist-mini (196) | 97,7 % | 97,4 % | 98,0 % | 98,0 % |
| questions (370) | 94,6 % | 93,6 % | 96,6 % | 93,9 % |
| Media | 93,3 % | 92,2 % | 93,8 % | 93,3 % |
| scripts, delays, colores (420) | 84,5 % | 82,6 % | 60,7 % | 68,1 % |
| nombres, modos, horas, recordatorios (349) | 79,1 % | 69,1 % | 61,0 % | 72,5 % |
| Acciones erróneas en las 769 | 79 | 89 | 160 | 94 |
| Prompts genéricos de herramienta (89): llama | 100 % | 100 % | 100 % | 100 % |
| Prompts ordinarios (279): llama | 0 % | 0 % | 0 % | 0 % |
| MMLU-Pro (1.000) | 24,6 % | 25,1 % | 24,9 % | 23,2 % |

Comparativa publicada con otros modelos según el Home LLM Leaderboard (estado a 29 de diciembre de 2026). Las filas marcadas con \* son ejecuciones propias del autor en Home Assistant 2026.10.3; el resto procede de publicaciones externas y el ranking es orientativo:

| Posición | Modelo | assist | assist-mini | questions | Media |
|---|---|---|---|---|---|
| 1 | Robam-Shishen-HomeMind | 90,4 % | 99,5 % | 99,5 % | 95,4 % |
| 2 | gemini-3.8-flash | 90,7 % | 98,0 % | 98,6 % | 94,9 % |
| 3 | muse-glimmer | 90,2 % | 98,0 % | 97,6 % | 94,3 % |
| 4 | gemini-3.1-flash-lite | 87,0 % | 98,0 % | 100,0 % | 93,8 % |
| 5 | lfm3-1.7b-home-assistant-ternary v0.1 \* | 89,8 % | 98,0 % | 96,6 % | 93,8 % |
| 6 | lfm3-1.7b-home-assistant-ternary v0.3 \* | 90,5 % | 97,7 % | 94,6 % | 93,3 % |
| 6 | lfm3-1.7b-home-assistant v0.1 \* | 90,9 % | 98,0 % | 93,9 % | 93,3 % |
| 8 | gpt-5.4-mini | 87,8 % | 96,9 % | 97,6 % | 93,1 % |
| 9 | claude-haiku-5-5 | 86,5 % | 98,0 % | 98,1 % | 92,9 % |
| 10 | gemini-3.5-flash-lite | 88,0 % | 97,4 % | 95,9 % | 92,7 % |
| 11 | inkling-2-mini | 85,4 % | 98,0 % | 98,9 % | 92,7 % |
| 12 | gemini-2.5-flash | 88,7 % | 96,9 % | 94,6 % | 92,4 % |
| 13 | gemma4-26b-a4b | 86,3 % | 98,0 % | 97,0 % | 92,4 % |
| 14 | gemma4-12b | 83,5 % | 97,4 % | 100,0 % | 92,1 % |
| 27 | qwen3.5-4b | 81,1 % | 88,3 % | 93,8 % | 87,0 % |
| 44 | LFM3-1.7B-Potato-Ternary v0.2 \* (modelo general, mismo tamaño) | 60,9 % | 79,1 % | 87,7 % | 74,0 % |

Ranking sobre 50 entradas publicadas más las cuatro marcadas.

Resultados de visión (1.200 preguntas en inglés, una ejecución, hasta 1.024 tokens de imagen, thinking off, greedy, imagen antes de la pregunta):

| Test | Ternaria v0.3 | Ternaria v0.2 | Ternaria v0.1 |
|---|---|---|---|
| DocVQA (400): documentos, ANLS | 75,9 % | 75,4 % | 70,8 % |
| TextVQA (400): texto en fotos | 63,7 % | 63,0 % | 57,9 % |
| ChartQA (400): gráficos, relajado | no disponible (truncado) | no disponible | no disponible |

## Requisitos de hardware

- VRAM para inferencia: no hay cifra publicada; el fichero principal ocupa 497 MB en ternaria 1.58-bit y el fichero de visión 203 MB, por lo que el espacio de pesos en memoria es de aproximadamente 700 MB, a los que habría que añadir el contexto y las cachés KV.
- GPU recomendadas: no disponible. El autor etiqueta el modelo como "edge"/"potato", orientado a dispositivos de bajo consumo; no publica pruebas en GPU concretas.
- Cabe en GPU de consumo: sí, de acuerdo con el tamaño del fichero (497 MB) resulta compatible con casi cualquier GPU de consumo actual; no hay validaciones publicadas sobre modelos concretos.
- Opciones de despliegue: al ser GGUF, es compatible con runners de la familia llama.cpp; el repo indica `endpoints_compatible` en sus metadatos, pero no detalla configuraciones de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible; no se publican medidas.

## Comparativa con modelos similares

| Modelo | Tamaño / fichero | Contexto | Rendimiento Home Assistant (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm3-1.7b-home-assistant-ternary v0.3 | 497 MB (ternaria) | No disponible | 93,3 % | LFM 1.0 | Hugging Face |
| lfm3-1.7b-home-assistant v0.1 | 1.050 MB | No disponible | 93,3 % | LFM 1.0 | Hugging Face |
| LFM3-1.7B-Potato-Ternary v0.2 (general) | Mismo orden de tamaño | No disponible | 74,0 % | LFM 1.0 | Hugging Face |
| gemini-3.5-flash-lite (comercial) | API | No disponible | 92,7 % | Propietaria | API |
| gemma4-12b | 12B | No disponible | 92,1 % | Según autor original | Hugging Face |

La comparativa frente a modelos comerciales (gemini, gpt-5.4-mini, claude-haiku-5-5) proviene de publicaciones externas en el Home LLM Leaderboard y debe tomarse como orientativa. No se dispone de más alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no es estándar: es `other`, con licencia LFM Open License v1.0 (`lfm1.0`), por lo que conviene revisar sus términos antes de un uso comercial.
- El modelo solo está entrenado y evaluado en inglés; no tiene soporte declarado de otros idiomas, lo que limita su uso en castellano.
- Es un finetune muy especializado en Home Assistant: fuera de ese dominio su comportamiento general es limitado (MMLU-Pro 24,6 %, muy por debajo de modelos de propósito general).
- Riesgo de alucinación en tool calling: aunque la media es alta, en las 769 pruebas específicas se registraron 79 acciones erróneas en v0.3, y los tests de nombres aproximados, modos y recordatorios bajan al 79,1 %.
- La evaluación se realizó con "thinking off" y con los nombres y el contexto de hogar proporcionados; resultados en otros idiomas o integraciones podrían empeorar.
- Requiere emparejar cada versión (v0.1, v0.2, v0.3) con su fichero de visión correspondiente; mezclarlas puede degradar el rendimiento multimodal.
- Los resultados de visión de ChartQA no están completos en la información disponible.
- El recuento de parámetros no está verificado y no debe inferirse a partir del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Slomin/lfm3-1.7b-home-assistant-ternary
- Versión estándar previa: https://huggingface.co/Slomin/lfm3-1.7b-home-assistant
- Base de cuantización Triolet-1.7B: https://huggingface.co/LISNlab/Triolet-1.7B
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Home LLM Leaderboard (reports): https://github.com/allenporter/home-assistant-datasets/tree/main/reports
