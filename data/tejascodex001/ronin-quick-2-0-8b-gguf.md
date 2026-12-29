# Tejascodex001/ronin-quick-2-0.8b-GGUF

## Resumen

Ronin Quick 2 (0.8B) es un modelo de lenguaje de 752 millones de parámetros, ajustado a partir de Qwen3.5-0.8B por Tejascodex001, diseñado específicamente para actuar como cerebro de un agente de interfaz gráfica (GUI agent) dentro de Ronin, un asistente de voz para macOS. Su tarea no es conversar, sino leer una representación textual de los elementos de una ventana activa (filas, botones, cajas de texto con sus índices) junto con una orden corta en inglés, y devolver un único paso estructurado, como `click row Bluetooth [2]` o `fill text box Search [5] = helvetica`.

El modelo resuelve el problema de mapear comandos de voz ambiguos y brevísimos a acciones concretas sobre controles de interfaz en pantalla, sin necesidad de visión por computador: la aplicación le entrega el árbol de accesibilidad en texto. Su relevancia radica en que puede ejecutarse en local con llama.cpp en hardware modesto (el archivo cuantizado Q4_K_M ocupa 535 MB y ronda los 0,16 segundos por frase en un Apple M5), lo que permite un asistente de escritorio con baja latencia y sin dependencia de la nube.

El modelo está licenciado bajo Apache 2.0, soporta únicamente inglés y fue entrenado con ventanas y órdenes sintéticas generadas por DeepSeek. La versión publicada en el Hub es el blend de las dos últimas rondas de entrenamiento, cuantizada en Q4_K_M para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); no disponible el detalle interno |
| Parametros totales | 752.393.024 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única variante publicada en esta versión GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5-0.8B, un transformer decoder-only de 752 millones de parámetros, cuyos detalles de atención, número de capas, dimensiones u optimizaciones no se especifican en la información disponible. El ajuste se realizó sobre ventanas de aplicación y frases sintéticas generadas por DeepSeek, combinadas con ventanas reales de 7 aplicaciones de macOS convertidas a texto. El archivo publicado fusiona las dos últimas rondas de entrenamiento y se cuantiza a 4 bits en formato Q4_K_M.

No se documenta el uso de RLHF o DPO, ni el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo se entrena con un formato de chat fijo (`<|im_start|>system` / `user` / `assistant` con etiquetas de control como `<|im_end|>`) y se recomienda decodificación determinista (`temperature: 0`, `stop: ["<|im_end|>"]`). El autor advierte que parte de los tests sintéticos guiaron rondas posteriores de entrenamiento, por lo que los resultados en datos nuevos pueden ser algo inferiores a los reportados.

## Capacidades

- Predicción de un único paso de acción sobre una ventana textualizada: los verbos admitidos son `click`, `fill`, `type`, `scroll`, `show`, `answer`, `job` y `quiet`.
- Referencias a elementos por tipo, etiqueta e índice, p. ej. `click row Bluetooth [2]`, `fill text box Search [5] = helvetica`, `scroll down`.
- Selección de opción "apuntar" (`show`) para localizar un control sin actuar sobre él.
- Clasificación de órdenes que requieren varios pasos o no corresponden a la ventana actual (`job`) y de enunciados que no van dirigidos al asistente (`quiet`).
- Respuesta a preguntas cortas sobre lo que muestra la ventana (`answer`).
- Detección de incertidumbre mediante `n_probs` (probabilidades por token), permitiendo al cliente filtrar respuestas poco fiables.
- Pensado para combinarse con un modelo de voz y con Ronin Quick 0.6B, que cubre comandos muy cortos como "louder" o "pause".

## Casos de uso

- Automatización de ajustes del sistema en macOS: dada una orden como "open bluetooth", el modelo devuelve `click row Bluetooth [2]` a partir del listado de filas de Ajustes del Sistema; es adecuado por su precisión declarada en ventanas reales (50 de 57 aciertos) y su latencia de unos 0,16 segundos.
- Asistente de voz local en escritorio: integrado tras un pipeline de ASR, el modelo traduce la transcripción a una acción ejecutable o a `quiet` si la frase no va dirigida al asistente, evitando activaciones erróneas en conversaciones ambientales.
- Rellenado de formularios de una sola vez: la acción `fill text box Search [5] = helvetica` permite cubrir campos de búsqueda y formularios simples; el autor reporta 82 de 89 aciertos en formularios sintéticos.
- Desambiguación en interfaces densas: al recibir la lista completa de botones, filas y cajas de una ventana, el modelo elige el control correcto entre varios similares (por ejemplo, distinguir la fila "Bluetooth" del botón contiguo), reduciendo la carga de lógica heurística en el cliente.
- Enrutado de peticiones complejas: cuando la orden requiere varios pasos o no encaja en la ventana activa, el modelo responde `job` para delegar en un LLM mayor, lo que simplifica el diseño de un sistema jerárquico de agentes.
- Localización de controles para pruebas automatizadas de GUI: con `show` el modelo devuelve la referencia del elemento solicitado ("where is the search box"), útil para generar selectores en scripts de QA sobre aplicaciones de escritorio.
- Búsqueda y navegación por teclado o scroll: acciones `scroll down` y `type` permiten manejar listas largas o campos sin etiqueta, siempre que la aplicación haya entregado el árbol de accesibilidad.
- Filtrado de falsos positivos del micrófono: la etiqueta `quiet` se entrenó para descartar frases que no son órdenes ("hey mom i'll be home late tonight"); no obstante, el autor advierte confusión entre `job` y `quiet`.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor (no hay benchmark estándar tipo MMLU, HumanEval o GSM8K):

| Prueba | Resultado |
|---|---|
| Ventanas reales de 7 apps de macOS en texto, 57 frases | 50 de 57 correctas (42 respuestas fueron acciones en ventana: click, fill, type o scroll; 3 de ellas erróneas) |
| Ventanas sintéticas de tipos de programa no vistos: paso y objeto | 736 de 741 aciertos |
| Las mismas ventanas sintéticas: formularlo completo | 82 de 89 aciertos |
| Juicio de tarea terminada (evaluación interna) | 24 de 67 casos declaró terminado un trabajo inacabado |
| Velocidad en Apple M5 | ~0,16 s por frase; +0,2 s por ventana nueva |
| Tamaño del archivo Q4_K_M | 535 MB |

El autor advierte que parte de las pruebas sintéticas guiaron rondas posteriores de entrenamiento, por lo que los resultados en un conjunto nuevo pueden ser algo menores.

## Requisitos de hardware

- Inferencia en CPU: viable en cualquier máquina moderna con ggml/llama.cpp; el archivo Q4_K_M ocupa 535 MB y el autor midió ~0,16 s por frase en un Apple M5 (ARM64).
- VRAM estimada: no disponible de forma explícita; la cuantización Q4_K_M de 0,75B parámetros cabe holgadamente en GPUs consumer con 4–8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, Apple M-series integrados).
- GPU recomendadas: no se publican pruebas específicas; para un modelo de 0,75B en 4 bits cualquier GPU con ≥4 GB de VRAM es suficiente, y en CPU de escritorio el rendimiento ya es interactivo.
- Opciones de despliegue: llama.cpp (recomendado por el autor vía `llama-server -m ronin-quick-2-0.8b-q4_k_m.gguf`), Ollama y cualquier framework que consuma GGUF (llama-cpp-python, LM Studio); vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput: ~0,16 s por frase y ~0,2 s adicionales al cambiar de ventana en M5; el throughput en tokens/s no está reportado. El uso determinista (`temperature: 0`, `n_probs: 1`) añade un coste mínimo.

## Comparativa con modelos similares

| Modelo | Base / parámetros | Especialidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ronin Quick 2 0.8B (este) | Qwen3.5-0.8B / 752M | Acción de un paso sobre ventana textualizada | no disponible | Apache 2.0 | GGUF en Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Ronin Quick 0.6B | no disponible en la información | Comandos muy cortos ("louder", "pause") | no disponible | no disponible | GGUF en Hugging Face (mismo autor) |
| Qwen3.5-0.8B (base) | 0,8B | Modelo generalista de texto | no disponible | Apache 2.0 | Hugging Face |
| LLM generalista de ~1B (p. ej. Qwen3 / Llama 3.2 1B / Gemma 3 1B) | ~1B | Generación y razonamiento general | no disponible | según modelo | Hugging Face |

El autor recomienda explícitamente el 0.6B para órdenes cortas y reserva el 0.8B para las que requieren identificar un control concreto, de modo que ambos no son intercambiables sino complementarios. Frente a un LLM generalista de tamaño similar, este modelo sacrifica capacidad conversacional y cobertura idiomática para especializarse en el formato de salida de acciones GUI y en la clasificación de órdenes.

## Limitaciones y advertencias

- Solo inglés: cualquier orden o etiqueta en otro idioma queda fuera del dominio de entrenamiento.
- Débil en preguntas sobre el contenido de una ventana ("when is sunrise"), donde el autor reconoce la mayor parte de sus errores; recomienda delegar esas consultas a un modelo mayor.
- Puede tomar el botón contiguo a una fila como si fuera la fila, o hacer clic en la caja de búsqueda en lugar de escribir en ella.
- No debe usarse para decidir si una tarea está terminada: declaró finalizado un trabajo inacabado en 24 de 67 casos.
- Confunde ocasionalmente las etiquetas `job` y `quiet` (ejemplo reportado: "book me a flight to goa" devolvió `quiet`).
- El cliente debe validar cada respuesta contra la ventana: Ronin solo actúa si el nombre y el índice coinciden con un elemento real, y acciones como borrar pasan por un control de seguridad propio.
- El formato de chat es fijo y sensible al formato; desviarse de él (mayúsculas, puntos finales, orden del prompt) previsiblemente degrada el resultado.
- Resultados publicados con posible sesgo de contaminación: parte de las ventanas sintéticas de evaluación guiaron rondas de entrenamiento posteriores.
- Los datos de benchmark provienen únicamente del autor, sin reproducibilidad independiente; el repositorio contaba con 0 descargas y 0 likes en el momento de redactar la ficha.
- Licencia Apache 2.0 permite uso comercial sin restricciones, siempre que se respete la atribución usual de la licencia; no se declaran términos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tejascodex001/ronin-quick-2-0.8b-GGUF
- Repositorio de Ronin (asistente de voz para macOS): https://github.com/Tejascodex001/ronin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ronin Quick 0.6B (compañero para órdenes cortas): https://huggingface.co/Tejascodex001/ronin-quick-0.6b-GGUF
