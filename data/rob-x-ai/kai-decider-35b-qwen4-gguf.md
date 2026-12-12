# rob-x-ai/kai-decider-35b-qwen4-GGUF

## Resumen

kai-decider-35b-qwen4 es un modelo de decisión, no un modelo generativo al uso. Desarrollado por rob-x-ai como cuantización GGUF del modelo base kroonen-ai/kai-decider-35b-qwen4, recibe un estado (texto libre) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción de respuesta. Está construido sobre una base Qwen y empaquetado con la licencia Muse Spark Open.

La relevancia de este modelo radica en su enfoque: en lugar de generar texto libre, produce decisiones estructuradas con probabilidades calibradas, lo que lo hace adecuado para sistemas de enrutamiento, clasificación y agentes que necesitan puntuar alternativas de forma determinista. Incluye una plantilla de decisión integrada (`systemone`) y temperaturas específicas por tipo de pregunta, de modo que puede servirse directamente en Ollama (v0.40.21+) y llama.cpp (b12973+) mediante el endpoint `POST /v1/systemone`.

El repositorio contiene dos cuantizaciones: Q8_0 (60 GB, en dos partes por el límite de 50 GB del Hub) y Q4_K_M (36,1 GB). El modelo base declara 56.376.690.560 parámetros reales en safetensors, aunque su nombre comercial haga referencia a "35b".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen, según nomenclatura del modelo); no se detalla en la información disponible |
| Parámetros totales | 56.376.690.560 (dato real en safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 65536` |
| Tipos de cuantización | Q8_0 (60,0 GB, en 2 partes) y Q4_K_M (36,1 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (licencia "other", enlace a LICENSE-MUSE-SPARK-OPEN.md) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Pipeline | text-classification |
| Modelo base | kroonen-ai/kai-decider-35b-qwen4 |
| Tamaño del repo | 96,1 GB |
| Descargas / likes | 240 / 1 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo base es Qwen y que se distribuye en formato GGUF para llama.cpp y Ollama. El modelo es un "decision model": lee un estado y preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad por cada opción. Cada archivo GGUF incluye la plantilla de decisión (`tokenizer.chat_template.systemone`) y las claves `decision.*`, con temperaturas por tipo de pregunta: `choice` 0,973, `noul` 1 y `score` 0,91.

Sobre el entrenamiento, la model card remite a la del modelo base kroonen-ai/kai-decider-35b-qwen4 ("As in kroonen-ai/kai-decider-35b-qwen4"), sin aportar detalles propios sobre número de tokens, composición del dataset o si hubo RLHF/DPO. Sí se documenta un riguroso proceso de descontaminación: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y Decision Index 0.3) mediante hash exacto, MinHash de 5-gramas de caracteres (umbral 0,7) y cualquier secuencia compartida de 13 palabras; se descartaron 45.385 filas. Se reconoce solapamiento a nivel de fuente con datasets públicos como BANKING77, CLINC150, ARC, GoEmotions, UltraFeedback o SQuAD 2.0, entre otros.

## Capacidades

- Decisión estructurada: devuelve probabilidades por opción para preguntas de tipo `choice` (elección entre criterios), `noul` (sí/no) y `score` (puntuación).
- Clasificación de texto y enrutamiento de intenciones a partir de un estado y un conjunto de opciones.
- Puntuación calibrada de alternativas, útil para selección y ranking.
- Servido mediante endpoint dedicado `POST /v1/systemone` en Ollama y llama.cpp, sin Modelfile.
- Manejo de estados largos (trazas de agente): en 200 preguntas de Typed Decisions con estados largos, la coincidencia con bf16 fue del 96,5 %.
- Capacidad conversacional declarada en los tags, aunque el uso principal es la decisión.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket como estado, plantear una pregunta `choice` con criterios (facturación, envíos, técnico) para que el modelo devuelva la probabilidad de cada equipo, como muestra el ejemplo de la model card.
- Detección de solicitudes de reembolso: usar una pregunta `noul` sobre el estado del ticket para decidir si se solicita reembolso, con probabilidad calibrada para umbralizar.
- Clasificación de intenciones en asistentes conversacionales: aprovechar el solapamiento documentado con BANKING77 y CLINC150 para tareas de intent classification sobre conjuntos de etiquetas amplios.
- Moderación y detección de spam: plantear preguntas `score` o `noul` sobre mensajes para puntuar su probabilidad de ser spam o contenido inapropiado.
- Puntuación de alternativas en pipelines de agentes: dado un estado con trazas largas de agente, pedir al modelo que puntúe opciones de siguiente acción y usar las probabilidades para seleccionar.
- Verificación de afirmaciones y respuesta a preguntas: usar preguntas tipadas sobre un estado documental para obtener probabilidades de veracidad o de respuesta correcta.
- Evaluación de preferencias de respuesta: puntuar pares de respuestas mediante preguntas `score` para construir señales de calidad.

## Benchmarks y rendimiento

Resultados reportados en la model card (modelo bf16 base y comparación de la cuantización Q8_0 frente a transformers):

| Benchmark | Métrica | Resultado |
|---|---|---|
| Held-out test set (modelo bf16) | Decision score | 82,09 (frente a 75,19 del modelo base) |
| OpenDecisions (40) | Coincidencia Q8_0 vs bf16 en opción top | 100 % (gap medio de probabilidad 0,004) |
| JevBench (40) | Coincidencia Q8_0 vs bf16 en opción top | 100 % (gap medio 0,008) |
| Typed Decisions (200) | Coincidencia Q8_0 vs bf16 | 96,5 % (gap medio 0,036, máximo 0,175) |
| Typed Decisions (200) | Accuracy Q8_0 vs bf16 | 0,595 vs 0,600 |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K; los resultados por familia y benchmarks públicos se remiten a la model card del modelo base.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 36,1 GB en disco y requiere al menos esa cantidad de memoria (GPU o mixta); Q8_0 ocupa 60,0 GB y requiere ~60 GB o más.
- GPU recomendadas: para Q4_K_M, una A100 40 GB o H100; para Q8_0, A100 80 GB o H100 80 GB. No cabe en GPUs de consumo de 24 GB (RTX 4090) en ninguna de las dos cuantizaciones.
- Opciones de despliegue: Ollama v0.40.21 o superior y llama.cpp b12973 o superior, ambos con soporte del endpoint `/v1/systemone`. El ejemplo de llama.cpp usa `-ngl 999 -c 65536 -fa on`.
- Para Q8_0 en llama.cpp hay que descargar las dos partes en una misma carpeta y apuntar al primer archivo (`...-00001-of-00002.gguf`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (modelos de decisión con salida probabilística por opción). El propio modelo se compara con su base:

| Modelo | Parámetros | Contexto | Decision score | Licencia | Formato |
|---|---|---|---|---|---|
| kai-decider-35b-qwen4 (bf16) | 56,38 B | no disponible | 82,09 | muse-spark-open | safetensors |
| kai-decider-35b-qwen4-GGUF Q8_0 | 56,38 B | no disponible | ~equivalente a bf16 (coincidencia 96,5–100 %) | muse-spark-open | GGUF |
| kai-decider-35b-qwen4-GGUF Q4_K_M | 56,38 B | no disponible | no disponible | muse-spark-open | GGUF |

## Limitaciones y advertencias

- Modelo especializado en decisión: no está pensado como generador de texto libre ni como asistente conversacional general.
- Solo soporta inglés según la model card.
- El nombre "35b" no coincide con los 56,38 mil millones de parámetros reales; conviene dimensionar el hardware sobre el dato real.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datasets públicos diversos (BANKING77, GoEmotions, Civil Comments, etc.) puede heredar sus sesgos.
- Riesgo de alucinación: al emitir probabilidades, el riesgo se traslada a calibración incorrecta; la coincidencia con bf16 en estados largos baja al 96,5 % y la accuracy en Typed Decisions es 0,595, por lo que no es un oráculo.
- Solapamiento a nivel de fuente con benchmarks públicos: aunque se eliminaron ítems exactos y near-duplicates, el mix de entrenamiento contiene ejemplos de datasets de los que se construyen los benchmarks, lo que puede inflar resultados.
- Licencia muse-spark-open: es una licencia "other"; hay que revisar LICENSE-MUSE-SPARK-OPEN.md antes de uso comercial.
- Ollama rechaza un estado vacío (`"state": ""`); llama-server sí lo acepta.
- Requiere versiones mínimas concretas (Ollama v0.40.21+, llama.cpp b12973+) para el endpoint `/v1/systemone`.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4#results
- Licencia Muse Spark Open: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
