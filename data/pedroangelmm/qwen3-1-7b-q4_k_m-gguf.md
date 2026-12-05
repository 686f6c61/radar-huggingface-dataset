# PedroAngelMM/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

PedroAngelMM/Qwen3-1.7B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen3-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta ha sido generada por el usuario PedroAngelMM mediante el espacio GGUF-my-repo de ggml.ai y llama.cpp, aplicando la cuantización Q4_K_M (4 bits, variante K-quant medium). El objetivo es ofrecer una versión ligera y ejecutable en hardware de consumo, manteniendo la licencia Apache 2.0 del modelo original.

El modelo base Qwen3-1.7B es un transformer denso de 2.031.739.904 parámetros (aproximadamente 2,03 mil millones) perteneciente a la familia Qwen3, que incorpora modo de razonamiento (thinking mode) y capacidades multilingües. Esta cuantización reduce el peso del fichero a 1,28 GB, lo que permite su despliegue en equipos con 16 GB de RAM e incluso en GPUs de portátil modestas.

La relevancia de esta ficha radica en que documenta una de las pocas cuantizaciones Q4_K_M publicadas de Qwen3-1.7B, con datos empíricos de rendimiento medidos por el autor en un equipo concreto (Intel Core i9-13900H, RTX 5050 Laptop, Windows 11). Es una opción práctica para prototipado local, pruebas de concepto y despliegue en entornos con recursos limitados, aunque con las limitaciones propias de un modelo de 1,7B cuantizado a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (aprox. 2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 2048) |
| Tipos de cuantizacion | Q4_K_M (esta version); el autor tambien publica Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero qwen3-1.7b-q4_k_m.gguf, 1,28 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso de aproximadamente 2,03 mil millones de parámetros. La información disponible en la model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas concretas (atención lineal, decodificación especulativa, etc.) más allá de lo que corresponde a la familia Qwen3.

Esta versión concreta se ha generado mediante el espacio GGUF-my-repo de ggml.ai, que utiliza llama.cpp para convertir los pesos originales de safetensors a GGUF y aplicar la cuantización Q4_K_M. La cuantización Q4_K_M emplea bloques K-quant de 4 bits con escalas y mínimos cuantizados, lo que reduce el tamaño del fichero a 1,28 GB (frente a los 2,17 GB de la variante Q8_0). No se dispone de información sobre el proceso de calibración o el dataset utilizado para la cuantización.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag conversational).
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think), heredado de la familia Qwen3.
- Generación de código y resolución de problemas matemáticos (capacidades típicas de Qwen3, aunque no verificadas en la información proporcionada).
- Soporte multilingüe (heredado del modelo base, aunque los idiomas concretos no se detallan).
- Compatible con endpoints (tag endpoints_compatible).
- Ejecutable con llama.cpp, Ollama y herramientas compatibles con GGUF.
- No se confirma en la información disponible soporte de tool calling, function calling ni visión.

## Casos de uso

- Prototipado local de chatbots: el modelo puede ejecutarse con Ollama en un portátil con 16 GB de RAM, gestionando conversaciones multi-turno con un consumo de memoria de 1,6 GB en Q4_K_M, lo que lo hace adecuado para pruebas de concepto sin infraestructura cloud.
- Asistente de escritorio offline: al caber en 1,28 GB de fichero y ejecutarse a 89,31 tokens/s en una RTX 5050 Laptop, puede integrarse en aplicaciones de escritorio que requieran privacidad total sin conexión.
- Generación de texto en entornos con GPU de consumo: con 1,6 GB de memoria en uso, cabe en GPUs con 4-8 GB de VRAM, permitiendo desplegar asistentes de redacción en equipos modestos.
- Educación y experimentación: sirve para que estudiantes e investigadores experimenten con cuantizaciones GGUF y comparen el impacto de Q4_K_M frente a Q8_0 (el autor reporta 6/10 frente a 10/10 en su batería de pruebas).
- Clasificación y etiquetado de texto simple: para tareas de baja complejidad donde la latencia importa más que la precisión máxima, el throughput de 89,31 tokens/s permite procesar lotes pequeños en tiempo real.
- Filtrado y resumen de documentos cortos: con ventanas de contexto moderadas (el ejemplo usa 2048 tokens) puede resumir correos, notas o fragmentos de documentación en flujos automatizados locales.
- Base para fine-tuning ligero: al ser Apache 2.0 y estar en GGUF, puede servir como punto de partida para experimentos de adaptación en entornos educativos, aunque para fine-tuning convendría partir del modelo original en safetensors.

## Benchmarks y rendimiento

El autor reporta mediciones empíricas en su equipo de prueba (Intel Core i9-13900H, 16 GB RAM, NVIDIA GeForce RTX 5050 Laptop GPU, Windows 11, Ollama 0.40.16):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Velocidad (eval rate) | 89,31 tokens/s | 64,60 tokens/s |
| Memoria en uso (ollama ps) | 1,6 GB | 2,4 GB |
| Tamano del fichero | 1,28 GB | 2,17 GB |
| Puntuacion bateria (5 preguntas, sobre 10) | 6/10 | 10/10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en Q4_K_M (medido con ollama ps); 2,4 GB en Q8_0.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el autor lo probó con una RTX 5050 Laptop. Funciona también en CPU con 16 GB de RAM.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060, RTX 5050 y superiores; también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (CLI y server), Ollama, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: 89,31 tokens/s en Q4_K_M y 64,60 tokens/s en Q8_0 sobre RTX 5050 Laptop (medición del autor).
- Contexto de ejemplo en llama-server: -c 2048 (configuración de ejemplo, no límite máximo confirmado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PedroAngelMM/Qwen3-1.7B-Q4_K_M-GGUF | 2,03B | no disponible | Apache 2.0 | GGUF | Cuantizacion Q4_K_M, 1,28 GB |
| Qwen/Qwen3-1.7B (original) | 2,03B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen3-1.7B-Q8_0 (mismo autor) | 2,03B | no disponible | Apache 2.0 | GGUF | Mayor calidad (10/10 en bateria), 2,17 GB, 64,60 tokens/s |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño: el propio autor advierte que puede inventar datos y que no debe usarse para decisiones importantes.
- La cuantización Q4_K_M degrada la calidad frente a Q8_0: el autor reporta 6/10 frente a 10/10 en su batería de 5 preguntas, una diferencia significativa para un modelo de este tamaño.
- Riesgo de alucinación elevado, inherente a modelos de 1,7B y acentuado por la cuantización agresiva a 4 bits.
- Idiomas soportados no documentados en esta ficha; no se garantiza un rendimiento uniforme en castellano.
- Longitud de contexto no confirmada; el ejemplo de llama-server usa 2048 tokens, lo que limita casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original en el enlace proporcionado.
- No se confirma soporte de tool calling ni function calling en esta cuantización.
- Repositorio con 0 likes y 203 descargas: comunidad pequeña, sin garantías de mantenimiento ni soporte.
- Fecha de creación futura (2026-11-19) en los metadatos, lo que puede indicar inconsistencias en el registro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PedroAngelMM/Qwen3-1.7B-Q4_K_M-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Instrucciones de uso de llama.cpp: https://github.com/ggerganov/llama.cpp?tab=readme-ov-file#usage
