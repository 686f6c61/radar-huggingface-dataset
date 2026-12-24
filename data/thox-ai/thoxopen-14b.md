# Thox-ai/ThoxOpen-14B

## Resumen

ThoxOpen-14B es un derivado de Qwen/Qwen3-14B publicado por Thox-ai el 1 de noviembre de 2026 y pensado como la gama alta de su familia de modelos para portátil. No es un ajuste fino de los pesos: el repositorio solo contiene el empaquetado de THOX (Modelfile, manifiesto y Knowledge Pack v0.1), mientras que los pesos son los originales de Qwen3-14B, descargados por Ollama desde la base fijada. La diferenciación viene de un perfil de sistema propio («THOX Open», respuestas directas y control del usuario) y de un paquete de conocimiento versionado.

El modelo usa la arquitectura de Qwen3-14B, un transformer denso de 14.000 millones de parámetros con ventana de contexto de 128.000 tokens (dato no confirmado en la model card, pero sí en la documentación de la base), y se distribuye en formato GGUF con cuantización Q4_K_M de 9,28 GB para ejecución con llama.cpp, Ollama y similares. Su relevancia ahora es acotada: apunta a un nicho de ejecución local con Ollama en un portátil de gama alta, pero el propio autor reconoce que el archivo Q4_K_M no cabe en los dispositivos de THOX (12 GB de RAM).

La model card incluye una evaluación estándar de THOX medida el 12 de diciembre de 2026 sobre el modelo publicado en Ollama (GSM8K, MATH niveles 1–4, ARC-Challenge y pruebas de llamada a herramientas), pero no compara con el modelo base, que no fue evaluado. No hay evidencia publicada de mejoras derivadas del empaquetado más allá de esas métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-14B) |
| Parametros totales | 14B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (la base Qwen3-14B soporta 128.000 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Ollama Modelfile, llama.cpp) |

## Arquitectura y entrenamiento

ThoxOpen-14B no introduce cambios en la arquitectura ni en los pesos: hereda íntegramente Qwen3-14B, un transformer denso de 14.000 millones de parámetros desarrollado por Qwen. THOX no entrenó los pesos; el repositorio aloja únicamente el empaquetado (Modelfile, manifiesto y Knowledge Pack v0.1). El propio autor indica que la liberación no es un ajuste fino «sin censura» ni de mínima negativa, y que su directividad proviene exclusivamente del perfil de sistema.

El empaquetado incluye el perfil de sistema «THOX Open» y el Knowledge Pack v0.1, un paquete de conocimiento versionado. El archivo publicado tiene 9.276.184.896 bytes con SHA256 `a8cc1361f3145dc01f6d77c6c82c9116b9ffe3c97b34716fe20418455876c40e`, y comparte pesos con Thox-ai/thoxhuman-reason-14b. No se publican datos sobre volumen de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto en inglés.
- Razonamiento matemático: GSM8K con 90,0 % de acierto y MATH L1–4 con 74,7 %.
- Razonamiento de sentido común: ARC-Challenge con 94,0 %.
- Llamada nativa a herramientas (function calling): el 100 % de las 146 peticiones realizadas generaron una llamada nativa; el 61,0 % coincidió de forma exacta con la esperada.
- Abstención de usar herramientas: 100 % de acierto al no invocar ninguna cuando ninguno de los ofrecidos era aplicable.
- Modo de razonamiento con las etiquetas think activadas en la evaluación.
- Uso local con Ollama mediante el comando `ollama run Thox-ai/thoxopen-14b`.
- Capacidades de visión, audio o agentes multi-paso: no disponibles.

## Casos de uso

- Asistente local para portátiles de gama alta: el modelo se distribuye como GGUF Q4_K_M de 9,28 GB y está probado en Ollama, por lo que puede ejecutarse en un portátil con 16 GB de RAM y GPU integrada o dedicada modesta, sin uso de servicios externos y con la privacidad que eso implica.
- Resolución de problemas matemáticos en entornos offline: los resultados de 90,0 % en GSM8K y 74,7 % en MATH L1–4 lo hacen adecuado para asistencia estructurada de ejercicios cuando no hay conexión disponible.
- Automatización de herramientas en local: la tasa de llamada nativa del 100 % y la abstención correcta del 100 % permiten construir agentes locales con un catálogo de herramientas acotado, asumiendo que solo el 61 % de las llamadas será exactamente correcta y que requerirán validación posterior.
- Enrutamiento y decisión con base de conocimiento: el Knowledge Pack v0.1 obtiene 8/8 en la prueba de grounding y supera la de enrutamiento, por lo que puede usarse como capa de recomendación sobre un catálogo de recursos propio de THOX.
- Prototipado de asistentes conversacionales sin infraestructura en la nube: el formato Ollama y la licencia Apache 2.0 lo permiten en entornos de desarrollo con recursos moderados.
- Evaluación y comparación de bases de la familia thoxopen: dado que el perfil de sistema es el principal diferenciador, puede servir como referencia frente a ThoxOpen-8B y a Thox-ai/thoxhuman-reason-14b, que comparte pesos.

## Benchmarks y rendimiento

Los datos proceden de una única ejecución de la evaluación estándar de THOX el 12 de diciembre de 2026, sobre el modelo publicado en Ollama, 150 ítems por conjunto, Ollama 0.40.20, modo de razonamiento activado y semilla por ítem. Los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50), por lo que las diferencias cerradas deben tratarse como empates. No se evaluó el modelo base.

| Test | Base Qwen3-14B | ThoxOpen-14B |
|---|---|---|
| GSM8K accuracy | No medido | 90,0 % |
| MATH L1–4 accuracy | No medido | 74,7 % |
| ARC-Challenge accuracy | No medido | 94,0 % |
| Tool calls: llamada nativa realizada | No medido | 100,0 % |
| Tool calls: coincidencia exacta | No medido | 61,0 % |
| Sin llamada cuando ninguna herramienta aplica | No medido | 100,0 % |
| Tokens medianos en respuesta GSM8K | No medido | 1.076 |
| Tokens medianos en respuesta MATH | No medido | 2.010 |
| Tokens medianos en respuesta ARC | No medido | 402 |

En la medición del 1 de noviembre de 2026 en CPU en la nube se registró un rendimiento de 1,04 tokens/s en respuestas largas, con 8/8 en grounding del Knowledge Pack y rechazo correcto de una «trampa» de topología fabricada.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 9,28 GB; con overhead de contexto se recomienda al menos 12 GB de memoria total combinada.
- El propio autor aclara que el archivo publicado no está dimensionado para los dispositivos de THOX (ThoxMini y ThoxClip tienen 12 GB de RAM): funciona en un PC o GPU a través de Ollama.
- GPU recomendadas: no disponibles; el modelo está pensado para portátil y ejecución local con cuantización Q4_K_M.
- Cabe en GPU de consumo: probablemente sí en tarjetas de 12–16 GB de VRAM (no confirmado en la información disponible).
- Opciones de despliegue: Ollama (probado en Ollama 0.40.20), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: 1,04 tokens/s en respuestas largas en CPU en la nube (medido el 1 de noviembre de 2026). No hay mediciones de GPU o de decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOpen-14B | 14B | No disponible | GSM8K 90,0 %; MATH L1–4 74,7 %; ARC-C 94,0 % | Apache 2.0 | Ollama y Hugging Face |
| Thox-ai/thoxhuman-reason-14b | 14B (mismos pesos) | No disponible | Comparte los resultados de ThoxOpen-14B | Apache 2.0 | Ollama |
| Qwen3-14B (base) | 14B | 128.000 tokens | No evaluado en la información disponible | Apache 2.0 | Hugging Face y Ollama |
| ThoxOpen-8B | 8B | No disponible | No disponible | Apache 2.0 | Ollama |

## Limitaciones y advertencias

- Es un empaquetado, no un entrenamiento: los pesos son los de Qwen3-14B y THOX no los ha ajustado. Cualquier mejora observada proviene del perfil de sistema y del Knowledge Pack, no de un fine-tune.
- No es un modelo «sin censura» ni de mínima negativa; la directividad depende únicamente del prompt de sistema, que puede sustituirse o perderse en producción.
- Solo inglés: la model card no reporta soporte multilingüe.
- La coincidencia exacta en llamadas a herramientas es del 61,0 %, por lo que un 39 % de las llamadas nativas pueden requerir corrección o validación en un pipeline automatizado.
- Las métricas provienen de conjuntos pequeños (150 ítems) y de una sola ejecución, con sesgos de medición propios de una única máquina; ±4 puntos a 150 ítems.
- Riesgo de alucinación no cuantificado fuera de la prueba de trampa de topología; el modelo mantiene los sesgos heredados de Qwen3-14B, que no se detallan en la información disponible.
- El repositorio en Hugging Face tiene tamaño 0,0 GB: los pesos reales se descargan desde Ollama a partir de la base fijada, lo que complica la reproducibilidad en entornos sin acceso a ese servicio.
- No cabe en los dispositivos propios de THOX (12 GB de RAM); requiere un PC o una GPU con más memoria.
- Licencia Apache 2.0: permite uso comercial con atribución, pero sin garantías del empaquetado ni del Knowledge Pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-14B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxopen-14b
- Modelo hermano (mismos pesos): https://ollama.com/Thox-ai/thoxhuman-reason-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Recursos gráficos de la model card: https://huggingface.co/Thox-ai/ThoxOpen-14B/resolve/main/assets/thoxopen-14b-badges.png
- Gráfico de arquitectura del empaquetado: https://huggingface.co/Thox-ai/ThoxOpen-14B/resolve/main/assets/thoxopen-14b-stack.png
- Gráfico de precisión en razonamiento: https://huggingface.co/Thox-ai/ThoxOpen-14B/resolve/main/assets/thoxopen-14b-accuracy.png
- Gráfico de llamada a herramientas: https://huggingface.co/Thox-ai/ThoxOpen-14B/resolve/main/assets/thoxopen-14b-tools.png
- Gráfico de longitud de respuesta: https://huggingface.co/Thox-ai/ThoxOpen-14B/resolve/main/assets/thoxopen-14b-tokens.png
