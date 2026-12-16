# tkhshtsh0917/torenia-4B

## Resumen

torenia-4B es un modelo de decisión especializado en japonés desarrollado por el usuario tkhshtsh0917, afinado a partir de Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). Su función no es generar texto libre, sino resolver un problema concreto de los agentes de búsqueda: dado un estado compuesto por una pregunta y la evidencia recuperada hasta el momento, devuelve la probabilidad de que esa evidencia ya sea suficiente para responder, permitiendo al agente detener el bucle de búsqueda.

El modelo se distribuye con pesos en safetensors para Transformers (4.841.450.496 parámetros, repositorio de 9,7 GB) y con versiones GGUF para llama.cpp (`torenia-4b-Q8_0.gguf`, recomendada, y `torenia-4b-BF16.gguf`), servidas mediante el endpoint `/v1/systemone` de `llama-server`. La licencia Apache-2.0 permite uso comercial. La generación de texto plano no está soportada: el modelo emite una puntuación calibrada que el agente compara con un umbral (0,0407 para Q8_0) para decidir si sigue buscando o responde.

Su relevancia radica en que convierte una heurística habitual en los agentes de búsqueda (decidir cuándo parar) en un clasificador dedicado y ligero, con umbrales calibrados por formato y una evaluación sobre un conjunto de 264 preguntas japonesas con búsqueda web real en tres rondas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; tag `qwen3_5_text`) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuración de servicio recomendada (`-c 8192`) |
| Tipos de cuantizacion | Q8_0 y BF16 (GGUF); safetensors en precisión nativa |
| Idiomas soportados | japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se presenta como un afinado (finetune) con arquitectura transformer estándar, etiquetada en el Hub como `qwen3_5_text`. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El elemento técnico distintivo es el contrato de prompt: el modelo recibe un estado (pregunta y lista de evidencias numeradas) junto con una instrucción y dos criterios etiquetados (`false`/`true`), y en un único forward pass devuelve dos puntuaciones; la probabilidad asociada a `true` se interpreta como la probabilidad de que la evidencia sea suficiente. El repositorio incluye `decision_inference.json`, que fija ese contrato. Las etiquetas de entrenamiento proceden de respuestas graduadas generadas por modelos de lenguaje, no por personas, según indica la model card. Los umbrales de decisión se calibraron sobre 660 preguntas de desarrollo con búsqueda web en vivo durante tres rondas, fijando el punto en que el número medio de búsquedas es 1,6.

## Capacidades

- Clasificación binaria de suficiencia de evidencia: devuelve la probabilidad de que la evidencia recopilada responda por completo a la pregunta.
- Evaluación estricta de requisitos: el criterio `false` cubre información ausente, desajuste de objeto, condición o fecha, y contradicciones entre evidencias.
- Soporte de decisiones multi-criterio mediante el campo `questions`, con tipos como `noul` y criterios etiquetados.
- Integración como endpoint de decisión en llama.cpp (`/v1/systemone`) y como clase `DecisionModel` en el repositorio de código.
- Uso en japonés exclusivamente.
- No soporta generación de texto plano ni tool calling convencional; su salida es una puntuación, no texto.

## Casos de uso

- Agentes de búsqueda web en japonés: el modelo actúa como controlador del bucle de recuperación, deteniendo la búsqueda cuando la probabilidad supera el umbral (0,0407 en Q8_0) y ahorrando consultas y latencia.
- Sistemas RAG con presupuesto de recuperación: en pipelines donde cada consulta adicional tiene coste, torenia-4B decide si la evidencia acumulada basta, reduciendo el número medio de búsquedas a 1,6 en el conjunto de desarrollo.
- Atención al cliente con base documental: tras recuperar fragmentos de manuales o FAQ, el modelo verifica si cubren todos los requisitos de la consulta antes de generar la respuesta final con otro modelo.
- Verificación de consistencia de fuentes: el criterio `false` penaliza evidencias contradictorias, por lo que sirve para detectar cuándo la documentación recuperada se contradice y conviene seguir buscando.
- Enrutado en sistemas multi-agente: un orquestador puede usar la puntuación como señal para decidir entre responder con el modelo generativo o lanzar una nueva ronda de búsqueda.
- Evaluación de calidad de recuperación: la probabilidad de suficiencia puede registrarse como métrica por consulta para analizar qué tipos de pregunta requieren más evidencia.
- Despliegue en entornos con recursos limitados: la versión Q8_0 en llama.cpp permite servir la decisión con un solo proceso (`--parallel 1`) y contexto de 8192 tokens.

## Benchmarks y rendimiento

La model card describe una evaluación sobre un conjunto de 264 preguntas japonesas (la mitad procedentes de once tipos de objetivo de búsqueda) medida únicamente con el archivo Q8_0, pero los resultados numéricos de esa evaluación no están incluidos en la información disponible.

Sí se publican datos de consistencia entre formatos:

| Comparación | Diferencia media | Diferencia máxima | Decisiones distintas |
|---|---|---|---|
| BF16 vs. Transformers (40 registros sintéticos) | < 0,0001 | no disponible | 0 a umbral 0,5 |
| Q8_0 vs. Transformers (40 registros sintéticos) | < 0,0001 | no disponible | 0 a umbral 0,5 |
| BF16 vs. Transformers (1188 estados reales) | 0,004 | 0,17 | 3 en su umbral |
| Q8_0 vs. Transformers (1188 estados reales) | 0,006 | 0,17 | 3 en su umbral |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 4.841.450.496 parámetros, la versión BF16 requiere aproximadamente 9,7 GB de pesos; la Q8_0 alrededor de 5 GB, más el espacio de contexto y la caché KV para 8192 tokens.
- GPU recomendadas: no se indican modelos concretos. El código de ejemplo admite `device="cuda"`, `"mps"` y `"cpu"`.
- GPU de consumo: la cuantización Q8_0 (unos 5 GB de pesos) es compatible con tarjetas de 8 GB o más; la BF16 requiere al menos 12 GB para pesos y contexto.
- Despliegue: llama.cpp con `llama-server` y endpoint `/v1/systemone` (vía recomendada, commits `1014775` y `3f4c934` verificados), o Transformers mediante `torenia.decision.DecisionModel` dentro del repositorio de código.
- Latencia y throughput: no disponible. La configuración recomendada usa `--flash-attn on --no-context-shift --parallel 1`.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de decisión stop-or-search para japonés. Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| torenia-4B | 4.841.450.496 | 8192 (config. recomendada) | Decisión de suficiencia de evidencia (japonés) | Apache-2.0 |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Generación de texto general | no disponible |

## Limitaciones y advertencias

- No soporta generación de texto plano; usarlo fuera del contrato de decisión produce resultados sin sentido.
- Solo japonés: no hay evidencia de funcionamiento en otros idiomas.
- Las etiquetas de entrenamiento fueron generadas por modelos de lenguaje, no por anotadores humanos, lo que puede introducir sesgos sistemáticos en la frontera de decisión.
- El umbral es específico de cada formato (0,0407 en Q8_0, 0,0404 en BF16, 0,0420 en Transformers); usar el valor equivocado degrada la precisión de la decisión.
- Bajar el umbral reduce el número de búsquedas pero aumenta el riesgo de detenerse con evidencia insuficiente, según advierte la propia model card.
- La evaluación se midió solo con el archivo Q8_0; el rendimiento de los demás formatos no está cuantificado en la evaluación principal.
- Requiere una build de llama.cpp que incluya el endpoint `/v1/systemone`; las versiones sin ese endpoint no son compatibles.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/torenia-4B
- GGUF: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF
- Repositorio de código: https://github.com/tkhshtsh0917/torenia
- Guía de servicio: https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/serve.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
