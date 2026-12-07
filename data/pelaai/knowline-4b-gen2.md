# PelaAI/KnowLine-4B-Gen2

## Resumen

KnowLine-4B-Gen2 es un modelo de decisión de 4B parámetros desarrollado por PelaAI, un fine-tune de Qwen/Qwen3.5-4B entrenado con LoRA SFT (rango 32, alpha 64) sobre la parte de lenguaje del modelo base y fusionado en pesos bf16. No es un modelo generativo al uso: recibe un estado (texto o conversación) y hasta 64 preguntas tipadas (sí/no, elección entre k opciones, o puntuación sobre rúbrica) y devuelve, en un único forward pass por pregunta, una distribución de probabilidad sobre las etiquetas de cada opción, sin generar texto. Se enmarca en la categoría de modelos "System One" o de decisión rápida, orientados a clasificación y enrutamiento.

La relevancia del modelo está en su posicionamiento en el Decision Index 0.3 (suite pública): 62.54, frente a 60.47 de Gen1, 57.96 de Jev 1.13 y 50.82 del mejor modelo ≤5B del tablero. Además, presenta una calibración mejor que la mediana del tablero (ECE ~0.06-0.07 frente a 0.084). El modelo está pensado como sustituto directo de Gen1 y de clientes compatibles con Jev, cambiando únicamente la URL base o el nombre del modelo.

La ficha se basa en la información publicada en Hugging Face y en la model card del autor; los resultados son autoinformados y no verificados por terceros. Existen versiones posteriores (Gen3, Gen4) con puntuaciones superiores en el mismo índice.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B); fine-tune LoRA fusionado, solo language model |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 en pesos publicados; FP8 al cargar en SGLang; no se documentan otras |
| Idiomas soportados | inglés, chino simplificado, chino tradicional |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16); repo de 9.3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (Apache-2.0) y se entrena mediante LoRA SFT con rango 32 y alpha 64, aplicado únicamente al modelo de lenguaje; los adaptadores se fusionan en los pesos bf16 finales. La torre de visión y la cabeza MTP son las del modelo base, y la configuración, tokenizer y plantilla de chat son idénticas a las de Gen1, lo que garantiza compatibilidad de interfaz y de ajustes de servicio. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

La innovación principal no está en la arquitectura sino en el paradigma de inferencia: una pasada por pregunta, salida como probabilidad del token de etiqueta de cada opción, sin decodificación de texto. Esto permite servir el modelo con SGLang 0.5.21 y transformers 5.12.1, con un endpoint `/v1/systemone` que expone el formato de preguntas tipadas. No se documenta RLHF ni DPO en la información proporcionada.

## Capacidades

- Clasificación y decisión sobre estados de texto o chat: preguntas sí/no, elección entre k opciones y puntuación sobre rúbrica.
- Salida calibrada: distribución de probabilidad por opción, con ECE ~0.06-0.07 y Brier ~0.31-0.33 según la metodología del tablero.
- Hasta 64 preguntas tipadas por estado en una sola llamada.
- Soporte multilingüe en inglés, chino simplificado y chino tradicional.
- Capacidades de visión heredadas del modelo base (torre de visión incluida), aunque la model card no detalla su uso en el pipeline de decisión.
- Operación web y selección de elementos en páginas (evaluado en Mind2Web con protocolo simplificado).
- Compatibilidad con clientes Jev existentes cambiando la URL base, y con Gen1 cambiando solo el nombre del modelo.
- Enrutamiento y recuperación (puntuación alta en el área de Retrieval & routing del Decision Index).
- Herramientas y agentes (puntuación alta en Tools & agents del Decision Index).

## Casos de uso

- Atención al cliente automatizada: clasificar el tono del cliente, decidir si procede reembolso o escalado, y enrutar el caso al equipo adecuado mediante preguntas tipadas (sí/no y elección entre opciones) en una sola pasada.
- Enrutamiento de consultas en pipelines RAG: decidir qué recuperador o índice usar para cada consulta, aprovechando la puntuación de 71.3 en Retrieval & routing del Decision Index público.
- Automatización RPA y operación web: seleccionar el elemento objetivo entre candidatos de una página (evaluado en Mind2Web con selección de elemento ~90-93 y operación balanceada ~97) para flujos de automatización de interfaz.
- Moderación y triaje de contenido: asignar probabilidades calibradas a categorías de riesgo o gravedad, usando la calibración del modelo para fijar umbrales operativos con confianza cuantificable.
- Evaluación automática de respuestas: puntuar salidas de otros modelos sobre rúbricas, con distribución de probabilidad por nivel en lugar de una etiqueta dura.
- Decisión en agentes multi-paso: como "System One" rápido que resuelve subdecisiones (qué herramienta invocar, si continuar o parar) antes de delegar en un modelo generativo mayor.
- Clasificación multilingüe en inglés y chino: triaje de tickets o documentos en entornos con esos idiomas, aprovechando la puntuación de 63.3 en el área de Language.
- Sustitución directa de Gen1 o de clientes Jev: migración sin cambios de código más allá de la URL o el nombre del modelo, manteniendo ajustes de servicio.

## Benchmarks y rendimiento

Resultados autoinformados, no verificados por terceros.

| Suite / métrica | KnowLine-4B-Gen2 | KnowLine-4B-Gen1 | Referencia |
|---|---|---|---|
| Decision Index 0.3 (público) | 62.54 | 60.47 | Jev 1.13: 57.96; Clef 27B: 61.71; mejor ≤5B del tablero: 50.82 |
| Knowledge & reasoning (DI 0.3 público) | 42.7 | 37.7 | Jev 1.13 (0.2.1): 51.4 |
| Language (DI 0.3 público) | 63.3 | 60.8 | Jev 1.13 (0.2.1): 62.0 |
| Retrieval & routing (DI 0.3 público) | 71.3 | 70.9 | Jev 1.13 (0.2.1): 55.4 |
| Tools & agents (DI 0.3 público) | 86.6 | 86.8 | Jev 1.13 (0.2.1): 75.1 |
| Arts & taste (DI 0.3 público) | 50.2 | 49.5 | Jev 1.13 (0.2.1): 37.7 |
| C-Eval (4 categorías, macro) | 78.6 | 77.9 | no disponible |
| Mind2Web test_task, selección de elemento | 92.9 | 93.1 | no disponible |
| Mind2Web test_task, operación balanceada | 97.0 | 96.6 | no disponible |
| Mind2Web test_website, selección de elemento | 90.8 | 90.7 | no disponible |
| Mind2Web test_website, operación balanceada | 97.3 | 96.5 | no disponible |
| Mind2Web test_domain, selección de elemento | 91.7 | 91.5 | no disponible |
| Mind2Web test_domain, operación balanceada | 97.4 | 98.5 | no disponible |
| ECE (metodología del tablero) | ~0.06-0.07 | ~0.08-0.09 | mediana del tablero: 0.084 |
| Brier score | ~0.31-0.33 | no disponible | ~3.º de 113 modelos del tablero |

Nota: los resultados de Mind2Web usan un protocolo simplificado (selección entre el objetivo y hasta 5 candidatos muestreados de la página) y no son comparables con el leaderboard oficial de Mind2Web.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4.66B parámetros ocupan aproximadamente 9.3 GB de pesos; con overhead de activaciones y caché, se recomienda al menos 16-24 GB de VRAM para servicio cómodo. En FP8 (carga en SGLang) se reduce a unos 4.7 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para servicio con SGLang y concurrencia; RTX 4090 (24 GB) es viable en bf16 para una instancia; RTX 3090 (24 GB) también, con menor margen.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 24 GB o más en bf16; en FP8 podría caber en GPUs de 16 GB, aunque no se documenta oficialmente.
- Opciones de despliegue: SGLang 0.5.21 (recomendado, con FP8 al cargar y endpoint `/v1/systemone`), o `knowline_server.py` con backend HF (solo transformers, más lento, bf16). Requiere transformers 5.12.1.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser una pasada por pregunta sin generación de texto, la latencia esperada es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tamaño | DI 0.3 público | DI 0.3 completo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowLine-4B-Gen2 | 4B | 62.54 | no puntuado | Apache-2.0 | pesos abiertos en HF |
| KnowLine-4B-Gen1 | 4B | 60.47 | no puntuado | Apache-2.0 | pesos abiertos en HF |
| Clef | 27B | 61.71 | 53.08 | no disponible | tablero |
| Jev 1.13 | API | 57.96 | 60.11 | no disponible | API |
| RSI-Jev v6.1-VL | 4B | 50.98 | no listado | no disponible | autoinformado |
| ezjev 4B s2 | 4B | 50.82 | 46.95 | no disponible | tablero |
| jiwo 4B | 4B | 45.76 | 42.86 | no disponible | tablero |
| Nox 4B | 4B | 44.21 | 44.95 | no disponible | tablero |

KnowLine-4B-Gen2 destaca por ser el modelo de 4B con mayor puntuación pública del tablero y por superar a Clef (27B) en la suite pública, aunque por debajo de Jev 1.13 en la puntuación completa. Las versiones Gen3 (63.11) y Gen4 (64.90) del mismo autor superan a Gen2 en la suite pública.

## Limitaciones y advertencias

- Resultados autoinformados: todas las puntuaciones son ejecuciones propias del autor y no han sido verificadas por terceros.
- El modelo no genera texto: solo devuelve distribuciones sobre etiquetas; no sirve para generación libre, resumen ni diálogo abierto.
- Idiomas limitados a inglés y chino (simplificado y tradicional); no se documenta soporte de castellano.
- Puntuación baja en Knowledge & reasoning (42.7) frente a Jev 1.13 (51.4): no es adecuado para tareas que exijan razonamiento factual complejo.
- La evaluación Mind2Web usa un protocolo simplificado y no es comparable con el leaderboard oficial.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-4B hereda los del modelo base, no detallados en la información disponible.
- Riesgo de alucinación en la interpretación de preguntas mal formuladas: al tratarse de clasificación probabilística, una pregunta ambigua produce una distribución poco informativa; se recomienda usar la calibración para fijar umbrales.
- La longitud de contexto no está documentada; conviene verificar los límites del modelo base antes de usarlo con estados largos.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación en producción recae en el integrador.
- Existen versiones posteriores (Gen3 y Gen4) con mejores puntuaciones; Gen2 puede quedar obsoleto para nuevas integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PelaAI/KnowLine-4B-Gen2
- Versión anterior Gen1: https://huggingface.co/PelaAI/KnowLine-4B-Gen1
- Versión posterior Gen3: https://huggingface.co/PelaAI/KnowLine-4B-Gen3
- Versión posterior Gen4: https://huggingface.co/PelaAI/KnowLine-4B-Gen4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guía de inferencia (INFERENCE.md): referenciada en la model card, no se proporciona URL directa
- README en chino (README.zh.md): referenciado en la model card, no se proporciona URL directa
- Decision Index: referenciado en la model card como tablero, no se proporciona URL directa
- Mind2Web: referenciado como benchmark, no se proporciona URL directa
