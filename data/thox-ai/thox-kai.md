# Thox-ai/Thox-Kai

## Resumen

Thox-Kai es una configuración de persona digital publicada por Thox-ai sobre los pesos de Qwen/Qwen3-4B. No se trata de un modelo entrenado desde cero ni de un fine-tune con cambios en los pesos: el repositorio contiene el empaquetado THOX (Modelfile, manifiesto y Knowledge Pack v0.1) y los pesos son los de Qwen3-4B, byte-idénticos al modelo base fijado, con un perfil de sistema de persona superpuesto.

El modelo está orientado a operaciones de dispositivo (ThoxOS, tareas de MeshStack) y se distribuye como archivo GGUF cuantizado Q4_K_M de 2,50 GB para ejecución local con Ollama y llama.cpp. Según la model card, comparte los mismos pesos que Thox-ai/thoxagent-core-4b (SHA256 `3e4cb14174460404…`), de modo que las métricas publicadas corresponden a esos pesos compartidos medidos una sola vez.

Su relevancia radica en el formato de despliegue: un paquete de persona con cuantización agresiva y contexto de 16.384 tokens pensado para hardware de borde (placas Allwinner A733 con 12 GB de RAM, dispositivos ThoxMini y ThoxClip), con una evaluación estándar propia del fabricante que incluye GSM8K, MATH, ARC-Challenge y llamadas a funciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | No disponible explícitamente; el modelo base es Qwen3-4B (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración publicada para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (único tamaño publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Ollama / llama.cpp) |

## Arquitectura y entrenamiento

Thox-Kai no introduce entrenamiento propio: la model card indica explícitamente que THOX no entrena los pesos, sino que configura un perfil de persona sobre Qwen/Qwen3-4B. La arquitectura subyacente es, por tanto, la de Qwen3-4B, un transformer de 4.000 millones de parámetros; la ficha no detalla número de capas, mecanismo de atención ni tamaño de cabezas. La capa añadida por THOX consiste en un prompt de sistema de persona (Kai, trabajador de dispositivo especializado en operaciones de dispositivo, ThoxOS y tareas de MeshStack) más un Knowledge Pack v0.1 con entradas de conocimiento que el modelo puede usar como base para hechos sobre THOX.

La cuantización publicada es Q4_K_M, con un archivo de 2.497.280.480 bytes (2,50 GB) y SHA256 `3e4cb14174460404e7a233e531675303b2fbf7749c02f91864fe311ab6344e4f`. No se documentan datos de entrenamiento adicionales, composición del dataset, ni fases de RLHF o DPO específicas de este paquete; cualquier ajuste de alineamiento procede del modelo base Qwen3-4B, cuyos detalles no se reproducen en la model card. Tampoco se mencionan innovaciones técnicas propias (decodificación especulativa, atención lineal u otras).

## Capacidades

- Generación de texto en inglés con razonamiento explícito mediante etiquetas think (el modo thinking estaba activado durante la evaluación publicada).
- Resolución de problemas matemáticos de nivel escolar y preuniversitario: GSM8K y MATH niveles 1-4 evaluados.
- Razonamiento científico de opción múltiple: ARC-Challenge evaluado.
- Llamada a funciones (tool calling) en formato nativo, con una tasa de acierto exacto del 29,5% sobre 146 prompts retenidos.
- Abstención controlada: 100% de no-llamada cuando ninguna herramienta ofrecida aplica (100 preguntas de control).
- Respuesta en rol de persona (Kai) y uso de entradas de conocimiento THOX cuando se le proporcionan.
- Declive explícito a confirmar estado en vivo de sistemas que no puede observar.
- Soporte multilingüe: únicamente inglés declarado.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Operaciones de dispositivo en borde: el paquete está pensado para ThoxMini y ThoxClip (Allwinner A733, 12 GB), con 5.108 MB de RAM pico medida en Q4_K_M y contexto de 16.384 tokens, lo que permite mantener una sesión de trabajo local sin depender de la nube.
- Asistente de diagnóstico y tareas de ThoxOS: el perfil de persona está especializado en operaciones de dispositivo y tareas de MeshStack, y declina confirmar estado en vivo que no puede ver, lo que encaja en flujos donde se pasan estados de dispositivo como contexto en lugar de asumirlos.
- Enrutado de llamadas a herramientas en pipelines locales: con un 100% de abstención cuando no hay herramienta aplicable, sirve como primera capa de decisión antes de invocar acciones reales, siempre que se acepte su tasa de acierto exacto del 29,5%.
- Razonamiento matemático asistido en local: GSM8K al 88,0% y MATH L1-4 al 75,3% con respuestas medianas de 1.045 y 1.438 tokens respectivamente, adecuado para resolución paso a paso sin salida a internet.
- Cuestionarios y evaluación científica offline: ARC-Challenge al 88,7% con 970 tokens medianos de respuesta, útil en escenarios educativos o de verificación de conocimiento en dispositivos sin conexión.
- Base para configuraciones de persona derivadas: al ser un paquete de configuración (Modelfile, manifiesto y Knowledge Pack) sobre pesos Qwen3-4B sin cambios, sirve como plantilla para crear otras personas del mismo fabricante o propias cambiando el prompt de sistema y el knowledge pack.
- Despliegue en hardware con recursos limitados: el archivo GGUF de 2,50 GB cabe en placas con 12 GB de RAM y se ejecuta con Ollama 0.40.17, lo que facilita prototipos en dispositivos físicos con CPU.

## Benchmarks y rendimiento

Evaluación estándar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama, con 150 ítems por conjunto, ollama 0.40.17, thinking activado, semilla por ítem y un prompt de sistema plano (se sustituye el prompt de persona de la página). La columna del modelo base figura como "not measured".

| Test | Base (Qwen3-4B) | Thox-Kai |
|---|---|---|
| GSM8K accuracy | no medido | 88,0% |
| MATH L1-4 accuracy | no medido | 75,3% |
| ARC-Challenge accuracy | no medido | 88,7% |
| Tool calls: llamada nativa realizada | no medido | 41,8% |
| Tool calls: coincidencia exacta | no medido | 29,5% |
| No llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K tokens medianos de respuesta | no medido | 1.045 |
| MATH tokens medianos de respuesta | no medido | 1.438 |
| ARC tokens medianos de respuesta | no medido | 970 |

Advertencias de lectura publicadas por el autor: conjuntos pequeños (±4 puntos a 150 ítems, ±7 a 50 ítems), medidos en un solo PC y en una única ejecución; los valores cercanos deben tratarse como empates. Como referencia adicional, la card anterior reporta 13,78 tok/s en formato largo medido el 2026-10-31 en CPU, con una huella de 3,89 GB; esa cifra no fue re-medida para la versión actual de la ficha.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo Q4_K_M ocupa 2,50 GB en disco; la RAM pico medida en dispositivo es de 5.108 MB con contexto de 16.384 tokens (ThoxMini y ThoxClip, Allwinner A733 con 12 GB).
- La ficha anterior reporta una huella de 3,89 GB, cifra no re-medida para esta versión.
- GPU recomendadas: no disponibles en la información proporcionada; el fabricante documenta ejecución en CPU sobre Allwinner A733 y en un PC de escritorio no especificado.
- Cabe en GPU de consumo: no disponible (no se publican requisitos de VRAM para GPU discretas).
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-kai`, última versión probada 0.40.17) y llama.cpp, según las etiquetas del repositorio.
- Throughput: 13,78 tok/s en formato largo medido en CPU el 2026-10-31 (no re-medido); latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Kai | Base Qwen3-4B (4B); cuantización Q4_K_M | 16.384 | GSM8K 88,0%; MATH L1-4 75,3%; ARC-C 88,7%; tool calls exactos 29,5% | Apache 2.0 | GGUF en Ollama y Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | No medido en la evaluación THOX | Apache 2.0 | Hugging Face |
| Thox-ai/thoxagent-core-4b | Mismos pesos (SHA256 compartido) | 16.384 (misma configuración) | Mismas métricas (pesos compartidos) | Apache 2.0 | Ollama |
| Otras configuraciones de persona THOX (11 en total) | Base Qwen3-4B | No disponible | No disponible | Apache 2.0 | Ollama / Hugging Face |

El autor declara once configuraciones de persona digital THOX publicadas, pero solo se detallan aquí las dos que comparten pesos con esta ficha.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son Qwen3-4B sin modificar; el comportamiento de persona depende del prompt de sistema y del Knowledge Pack, no de ajuste de parámetros.
- La evaluación se hizo sustituyendo el prompt de persona por uno plano, de modo que las métricas miden pesos, plantilla y ajustes, no el comportamiento en rol.
- Conjuntos de evaluación pequeños (150 ítems por conjunto, 146 prompts de herramientas, 100 de control) y una única ejecución en un PC: márgenes de ±4 a ±7 puntos.
- No hay columna de base medida, por lo que no es posible atribuir mejoras al empaquetado THOX frente a Qwen3-4B.
- Tasa de coincidencia exacta en llamadas a herramientas del 29,5% y llamada nativa realizada del 41,8%: insuficiente para automatizaciones críticas sin validación posterior.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está evaluado.
- El archivo publicado en Hugging Face es un paquete de configuración (Modelfile, manifiesto, Knowledge Pack); el modelo ejecutable está en Ollama. El tamaño del repositorio en Hugging Face figura como 0,0 GB.
- Riesgo de alucinación en hechos sobre THOX fuera del Knowledge Pack v0.1; el modelo declara no confirmar estado en vivo que no observa, pero no hay evaluación de esa abstención fuera del conjunto de control de herramientas.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar los pesos de Qwen3-4B, arrastra los del modelo base, no documentados aquí.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- Las cifras de la sección "About this model" (13,78 tok/s, 3,89 GB, comprobaciones de persona PASS) proceden de la card anterior y el autor indica explícitamente que no fueron re-medidas.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Kai
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-kai
- Modelo relacionado (mismos pesos): https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Imagen de insignias: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-badges.png
- Diagrama de construcción y ejecución: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-stack.png
- Diagrama de dispositivos: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/devices.svg
- Gráfica de precisión: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-accuracy.png
- Gráfica de llamadas a herramientas: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-tools.png
- Gráfica de longitud de respuesta: https://huggingface.co/Thox-ai/Thox-Kai/resolve/main/assets/thox-kai-tokens.png
