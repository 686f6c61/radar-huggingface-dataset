# prabanta-dev/Mellum2.1-12B-A2.5B-Thinking-JNS

## Resumen

Mellum2.1-12B-A2.5B-Thinking-JNS es una conversión al formato JNS del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de mezcla de expertos (MoE) de 12 billion parámetros totales con 2.5 billion activos, orientado a generación de texto, código y razonamiento con modo "thinking". El modelo original lo desarrolla JetBrains y esta versión la publica prabanta-dev dentro del proyecto Janas, un motor de inferencia escrito en C para ordenadores convencionales con o sin GPU.

El propósito de esta versión no es mejorar el modelo original, sino reempaquetarlo para que lo lea exclusivamente Janas-LLM: el archivo GGUF Q4_K_M de JetBrains se reescribe en el formato JNS para agrupar las tres matrices de cada experto de forma contigua y permitir lecturas de memoria más eficientes. El resultado es un único archivo de 9.42 GB que incorpora el bloque MTP (multi-token prediction) del modelo original, con 78% de aceptación en los borradores según las mediciones del autor.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de 12B en CPU, GPU (Arc) y NPU (AI Boost) mediante un motor en C, con verificaciones de equivalencia numérica frente a llama.cpp (coincidencia en 298 de 300 posiciones en una conversación corta y 1,717 de 1,842 en una cadena larga). No hay publicados todavía datos de velocidad, idiomas declarados ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con bloque MTP; arquitectura `mellum` |
| Parámetros totales | 12B |
| Parámetros activos | 2.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF de origen, reescrito a JNS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (exclusivo de Janas-LLM); GGUF original disponible en JetBrains |
| Tamaño del archivo | 9.42 GB (`mellum2.1-12b-a2.5b-thinking-q4km.jns`) |
| Dimensión de experto | 896 (escrita a 1,024 con ceros en el fichero JNS) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 12B parámetros totales y 2.5B activos, es decir, una ratio de activación de aproximadamente 1/5. Incorpora un bloque MTP (multi-token prediction) que permite decodificación especulativa: en una prueba de respuesta greedy de 120 tokens, los tokens generados son idénticos con y sin borradores, y el 78% de los primeros borradores se aceptan.

Esta versión JNS no ha sido reentrenada ni podada. La conversión, realizada con la herramienta `gguf2jns` del proyecto Janas, reordena el GGUF Q4_K_M original para que las tres matrices de cada experto queden juntas en memoria; los expertos, de 896 de ancho, se escriben con 1,024 de ancho (rellenando con ceros), lo que explica que el fichero JNS sea mayor que el GGUF de origen. La metadata se conserva. No hay información sobre los datos de entrenamiento originales, número de tokens, composición del dataset ni métodos de alineamiento (RLHF, DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo "thinking", configurable para activarse o desactivarse mediante la plantilla de chat del modelo (etiquetas think).
- Generación de código, según las etiquetas del repositorio (`code`).
- Llamada a herramientas (tool calling) soportada a través de la plantilla de chat, que Janas-LLM interpreta igual que Jinja2 de Python (36 de 36 conversaciones verificadas).
- Decodificación especulativa nativa mediante bloque MTP, con 78% de aceptación de borradores.
- Tokenizador compatible con llama.cpp: 254 de 254 tokens coinciden en una prueba con nueve alfabetos, emoji y espacios consecutivos.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades multimodales (visión, audio): no disponibles; la tarea declarada es text-generation.

## Casos de uso

- **Inferencia local en CPU sin GPU**: el modelo está pensado para ejecutarse en ordenadores convencionales con Janas-LLM. En un Intel Core Ultra 9 185H reproduce el token más probable de llama.cpp en 298 de 300 posiciones, con perplejidad de 1.82 frente a 1.83 de llama.cpp en la conversación corta.
- **Asistentes de programación en equipo**: al estar orientado a código y soportar tool calling, encaja en asistentes que generan, explican o refactorizan código en local, sin depender de servicios en la nube.
- **Razonamiento paso a paso bajo demanda**: el modo thinking activable permite cambiar entre respuestas directas y cadenas razonadas según la tarea, sin cambiar de modelo.
- **Aceleración híbrida en portátiles Intel**: la verificación cubre CPU, GPU Arc, NPU AI Boost y combinaciones CPU+GPU, con coincidencias de 252 a 254 de 256 en bloques de 64, lo que permite distribuir capas entre dispositivos.
- **Procesamiento de conversaciones largas de forma experimental**: se ha medido con 1,842 tokens, por encima de la ventana del modelo, alcanzando 1,717 de 1,842 coincidencias con llama.cpp, útil para aplicar técnicas de extensión de contexto en Janas.
- **Integración en pipelines de CI/CD para validación de inferencia**: el modelo y su motor sirven para comparar logits y distribuciones frente a llama.cpp (divergencia KL media de 0.003) al verificar conversiones de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor sí publica verificaciones de equivalencia frente a llama.cpp, no de calidad ni de velocidad:

| Prueba (Intel Core Ultra 9 185H) | Coincidencia con llama.cpp |
|---|---|
| CPU, token a token, 300 tokens | 298 de 300 |
| CPU, token a token, 1,842 tokens | 1,717 de 1,842 |
| CPU, bloques de 64 | 255 de 256 |
| GPU, bloques de 64 | 254 de 256 |
| GPU, pasada completa, bloques de 64 | 251 de 256 |
| GPU, pasada completa, token a token, 1,842 tokens | 1,724 de 1,842 |
| NPU, capas completas (FP16), bloques de 64 | 253 de 256 |
| GPU y NPU juntos, bloques de 64 | 252 de 256 |

Perplejidad en la conversación corta: 1.83 (llama.cpp) y 1.82 (Janas-LLM). Divergencia media entre distribuciones: 0.003 (KL). Diferencia media de logits: 0.57, mayor que en otros modelos según el autor. No se han medido cifras de velocidad.

## Requisitos de hardware

- **VRAM/tamaño en memoria**: aproximadamente 9.42 GB para el fichero JNS en Q4_K_M, más overhead del motor. No hay cifras publicadas de consumo adicional en RAM o VRAM.
- **Capacidad de almacenamiento**: 9.42 GB para el archivo; el GGUF Q4_K_M original de JetBrains es más pequeño al no rellenar los expertos con ceros.
- **GPU:** el autor verifica ejecución en la GPU Arc integrada de un Intel Core Ultra 9 185H; no hay listados de compatibilidad con A100, H100, RTX 4090 u otras.
- **NPU:** soporta ejecución en NPU AI Boost del Core Ultra 9 185H en FP16 por capas completas.
- **¿Cabe en GPU de consumo?** Con 9.42 GB en Q4_K_M entra en GPUs de consumo con 12 GB o más de memoria, siempre que el motor Janas-LLM soporte la arquitectura `mellum` (versión posterior a 0.2; la release 2026-12-28 de Janas y Brebus no es compatible y se requiere la rama `develop`). No hay confirmación de ejecución en GPU dedicadas de consumo en la información disponible.
- **Opciones de despliegue**: Janas-LLM (exclusivo para los ficheros JNS); llama.cpp puede usarse como referencia con el GGUF original de JetBrains. vLLM, Ollama y TGI no están soportados en esta información.
- **Latencia y throughput**: no disponibles; el autor indica explícitamente que no se midieron cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fichero/quantización | Licencia | Motor |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-JNS | 12B totales / 2.5B activos | no disponible | JNS, Q4_K_M, 9.42 GB | Apache 2.0 | Janas-LLM |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (GGUF) | 12B totales / 2.5B activos | no disponible | GGUF Q4_K_M | Apache 2.0 | llama.cpp |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (original) | 12B totales / 2.5B activos | no disponible | safetensors (según formato original) | Apache 2.0 | diversos |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación externa con otros modelos MoE de tamaño similar no está disponible en la información proporcionada. Las dos alternativas directas son el GGUF de JetBrains y el modelo original, de los que esta versión JNS difiere únicamente en el formato.

## Limitaciones y advertencias

- **Compatibilidad restrictiva**: los ficheros son legibles únicamente por Janas-LLM. La release actual de Janas y Brebus (2026-12-28) no es compatible; se requiere la rama `develop`. No funcionan en llama.cpp, Ollama, vLLM ni TGI.
- **Licencia del motor distinta de la del modelo**: los pesos son Apache 2.0, pero el motor Janas-LLM se distribuye bajo GPL-3.0-or-later (la licencia del motor no se aplica a los ficheros de pesos).
- **Sin datos de velocidad**: no hay mediciones de latencia ni throughput, por lo que no se puede valorar la idoneidad para cargas en producción antes de medir.
- **Sesgos y alucinación**: no hay información sobre sesgos ni sobre tasas de alucinación del modelo original.
- **Idiomas**: no se declaran idiomas soportados; las capacidades multilingües reales no están verificadas más allá de la tokenización.
- **Contexto**: la longitud de contexto no está indicada. El modelo fue probado con 1,842 tokens, descrito por el autor como superior a su ventana, lo que confirma un contexto nativo menor.
- **Divergencia numérica**: la diferencia media de logits frente a llama.cpp es de 0.57, mayor que en otros modelos según el autor, en tokens sin peso; conviene verificar tareas sensibles.
- **Tamaño mayor que el GGUF de origen**: el relleno de expertos a 1,024 de ancho aumenta el consumo de disco y, previsiblemente, de memoria.
- **Repositorio sin uso público**: 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (actualizado el 31 de diciembre de 2026) y sin validación comunitaria.

## Enlaces

- Modelo JNS en Hugging Face: https://huggingface.co/prabanta-dev/Mellum2.1-12B-A2.5B-Thinking-JNS
- Modelo base original: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- GGUF de origen de JetBrains: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Repositorio del motor Janas (rama develop): https://github.com/prabanta-dev/janas/tree/develop
- Repositorio del motor Janas: https://github.com/prabanta-dev/janas
