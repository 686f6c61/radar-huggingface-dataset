# PelaAI/KnowLine-4B-Gen1

## Resumen

KnowLine-4B-Gen1 es un modelo de decisión de 4B parámetros desarrollado por PelaAI, construido como un fine-tuning del modelo base Qwen/Qwen3.5-4B. Su función no es generar texto libre, sino responder hasta 64 preguntas tipadas (sí/no, elección entre k opciones, o puntuación sobre una rúbrica) a partir de un estado de entrada en texto o chat, devolviendo una distribución de probabilidad sobre las opciones de cada pregunta en un único forward pass por pregunta. Se enmarca en la categoría que el autor denomina "System One": decisiones rápidas y deterministas sin cadena de razonamiento generada.

El modelo se distribuye con los pesos LoRA fusionados en el base en bf16, manteniendo intactos la torre de visión y la cabeza MTP del Qwen3.5-4B original. Incorpora una API compatible con clientes de Jev (basta cambiar la URL base) y se sirve mediante SGLang o un servidor propio basado en transformers. Su relevancia radica en que ofrece una alternativa open source (Apache-2.0) a modelos de decisión propietarios, con una puntuación de 60,47 en la suite pública Decision Index 0.3, por encima de Jev 1.13 (57,96) en esa misma métrica.

La licencia Apache-2.0 y el formato safetensors lo hacen apto para uso comercial, aunque el propio autor advierte de debilidades claras en razonamiento intensivo en conocimiento y matemáticas. Es la primera generación de una familia que ya cuenta con Gen2, Gen3 y Gen4, todas publicadas en octubre de 2026 con puntuaciones crecientes en la misma suite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B) con torre de visión y cabeza MTP; fine-tuning LoRA fusionado |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en la release; FP8 al cargar en SGLang |
| Idiomas soportados | inglés, chino simplificado, chino tradicional |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction), y aplica un fine-tuning LoRA supervisado (SFT) de rango 32 y alpha 64 sobre el modelo de lenguaje, durante una sola época. Los pesos LoRA se fusionan en el base y se publican en bf16; la torre de visión y la cabeza MTP permanecen sin cambios respecto al modelo original. El pipeline declarado es text-classification, y la salida se obtiene leyendo la probabilidad del token de etiqueta de cada opción, sin generación de texto.

Los datos de entrenamiento son tareas sintéticas escritas y etiquetadas por profesores LLM, con filtrado de etiquetas pero sin verificación humana completa. El autor declara decontaminación: cada texto componente (estado, instrucciones, textos de opciones) se comparó contra cada fila del Decision Index y contra los benchmarks públicos reportados, eliminando filas idénticas o que compartieran 50 caracteres consecutivos. También afirma que no se usaron salidas de Jev ni de otros modelos de decisión como etiquetas. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Respuesta a preguntas tipadas: sí/no (noul), elección entre k opciones (choice) y puntuación sobre rúbrica, hasta 64 preguntas por estado.
- Salida como distribución de probabilidad por opción en un solo forward pass, sin texto generado.
- Compatibilidad con clientes existentes de Jev mediante cambio de URL base.
- Soporte de entrada multimodal (image-text-to-text) heredado de la torre de visión del base.
- Capacidades multilingües en inglés, chino simplificado y chino tradicional.
- Rendimiento destacado en tareas de herramientas y agentes (86,8 en la suite pública 0.3) y en recuperación y enrutado (70,9).
- Operación web: selección de elementos y operaciones sobre páginas en los splits oficiales de Mind2Web.
- No dispone de modo de razonamiento explícito ni de cadena de pensamiento generada; las respuestas matemáticas se emiten sin razonamiento.

## Casos de uso

- Enrutado de consultas en atención al cliente: el modelo clasifica el estado de una conversación en categorías (tono del cliente, intención, necesidad de escalado) con una sola pasada por pregunta, lo que permite integrarlo en un pipeline de triaje de bajo coste y latencia.
- Automatización RPA y operación web: con los resultados de Mind2Web (93,1 en selección de elementos en Cross-Task), puede elegir el elemento objetivo entre candidatos de una página para flujos de automatización de interfaz.
- Moderación y clasificación de contenido: las preguntas de tipo sí/no y de elección permiten etiquetar estados de texto según políticas definidas como rúbricas, sin generar texto.
- Evaluación de respuestas y control de calidad: las preguntas de puntuación sobre rúbrica sirven para asignar notas a salidas de otros modelos o a transcripciones, con calibración de temperatura sobre datos propios.
- Decisión en agentes multi-paso: al responder preguntas de herramientas y agentes con 86,8 en la suite pública, puede actuar como componente de decisión (¿qué herramienta invocar?, ¿es seguro continuar?) dentro de un orquestador.
- Enrutado de recuperación (RAG): con 70,9 en recuperación y enrutado, puede decidir si una consulta requiere búsqueda, qué índice consultar o si la respuesta está contenida en el contexto recuperado.
- Clasificación multilingüe en inglés y chino: útil para productos con base de usuarios en esos idiomas, aprovechando el soporte de chino simplificado y tradicional.

## Benchmarks y rendimiento

Todos los resultados son autoinformados por el autor y no han sido verificados por terceros.

| Suite / metrica | KnowLine-4B-Gen1 |
|---|---|
| Decision Index 0.3, suite pública | 60,47 |
| Decision Index 0.3, completa | no puntuada aún |
| C-Eval (4 categorías, macro) | 77,9 |
| GSM8K (reconstruido 0.3) | 29,5 |
| Mind2Web test_task, selección de elemento | 93,1 |
| Mind2Web test_task, operación (balanceada) | 96,6 |
| Mind2Web test_website, selección de elemento | 90,7 |
| Mind2Web test_website, operación (balanceada) | 96,5 |
| Mind2Web test_domain, selección de elemento | 91,5 |
| Mind2Web test_domain, operación (balanceada) | 98,5 |

Desglose por área en la suite pública Decision Index 0.3, frente a Jev 1.13 (0.2.1):

| Area | KnowLine-4B-Gen1 | Jev 1.13 |
|---|---|---|
| Conocimiento y razonamiento | 37,7 | 51,4 |
| Lenguaje | 60,8 | 62,0 |
| Recuperación y enrutado | 70,9 | 55,4 |
| Herramientas y agentes | 86,8 | 75,1 |
| Artes y gusto | 49,5 | 37,7 |

El autor advierte que el protocolo de Mind2Web usado es más fácil que el original (selección entre el objetivo y hasta 5 candidatos muestreados de la página), por lo que no es comparable con la tabla de líderes de Mind2Web.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GB para servir con comodidad.
- En FP8 al cargar con SGLang, el consumo de pesos se reduce a la mitad (en torno a 4,7 GB), permitiendo despliegue en GPUs de 12-16 GB.
- GPUs recomendadas: A100 o H100 para producción con concurrencia; RTX 4090 (24 GB) para bf16 en una sola tarjeta; RTX 4080/3090 (16-24 GB) viables en FP8.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 en bf16, y en GPUs de 12 GB con cuantización FP8.
- Opciones de despliegue: SGLang 0.5.21 (recomendado, expone /v1/systemone), servidor propio knowline_server.py con backend transformers (más lento, bf16), y transformers 5.12.1 como dependencia.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un único forward pass por pregunta sin generación, la latencia por pregunta es sustancialmente menor que la de un modelo generativo del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Tamano | DI 0.3 pública | DI 0.3 completa | Licencia / disponibilidad |
|---|---|---|---|---|
| KnowLine-4B-Gen1 | 4B | 60,47 | no puntuada | Apache-2.0, pesos abiertos |
| Clef | 27B | 61,71 | 53,08 | no disponible |
| Jev 1.13 | API | 57,96 | 60,11 | propietario, solo API |
| RSI-Jev v6.1-VL | 4B | 50,98 | no listada | autoinformado |
| ezjev 4B s2 | 4B | 50,82 | 46,95 | no disponible |
| jiwo 4B | 4B | 45,76 | 42,86 | no disponible |
| Nox 4B | 4B | 44,21 | 44,95 | no disponible |

Frente a Clef (27B), KnowLine queda ligeramente por debajo en la suite pública (60,47 frente a 61,71) con casi siete veces menos parámetros, aunque Clef sí tiene puntuación completa (53,08) y KnowLine no. Frente a Jev 1.13, el modelo de PelaAI supera en la suite pública pero queda por debajo en la completa (60,11), y Jev solo está disponible como API propietaria, sin pesos.

## Limitaciones y advertencias

- Razonamiento intensivo en conocimiento: el área de conocimiento y razonamiento obtiene 37,7 en la suite 0.3; MMLU-Pro, GPQA y HLE están cerca del modelo base, sin mejora sustancial.
- Matemáticas: responde sin razonamiento; GSM8K reconstruido puntúa 29,5, muy bajo para tareas aritméticas.
- Inyección de prompt: una instrucción plantada en el estado de entrada puede alterar la respuesta; el texto no confiable debe delimitarse explícitamente.
- Calibración: para preguntas de puntuación es necesario ajustar una temperatura sobre datos propios; el ECE calculado al estilo de la tabla de líderes no está disponible en la información proporcionada.
- Datos sintéticos etiquetados por profesores LLM, no verificados íntegramente por humanos, lo que puede introducir sesgos y errores sistemáticos en las etiquetas.
- La suite pública es pública y las pruebas privadas pueden arrojar puntuaciones inferiores; la puntuación completa del modelo aún no está calculada.
- El modelo no genera texto: no es adecuado para tareas de generación, resumen o diálogo abierto.
- Idiomas limitados a inglés y chino (simplificado y tradicional); no hay soporte declarado de castellano.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre los resultados autoinformados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PelaAI/KnowLine-4B-Gen1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión posterior Gen2: https://huggingface.co/PelaAI/KnowLine-4B-Gen2
- Versión posterior Gen3: https://huggingface.co/PelaAI/KnowLine-4B-Gen3
- Versión posterior Gen4: https://huggingface.co/PelaAI/KnowLine-4B-Gen4
- Guía de inferencia (INFERENCE.md): incluida en el repositorio del modelo
- README en chino (README.zh.md): incluido en el repositorio del modelo
