# Okura66/Kahn1-Qwen3.5-4B

## Resumen

Kahn1-Qwen3.5-4B es un modelo de clasificación de texto derivado de Qwen/Qwen3.5-4B mediante un ajuste fino con LoRA (r = 16) fusionado en un checkpoint independiente de tipo `Qwen3_5ForCausalLM`. Lo desarrolla Okura66 dentro del proyecto Kahn1, un motor de decisión calibrado que el autor denomina "System 1": lee un documento (el estado) y responde preguntas tipadas sobre él en un único forward pass, leyendo los logits de los tokens de opción, sin generar ni parsear texto libre.

El modelo resuelve el problema de la clasificación estructurada fiable: en lugar de pedir al modelo que escriba una etiqueta y arriesgarse a errores de formato o a respuestas fuera del conjunto permitido, Kahn1 devuelve siempre una de las opciones proporcionadas como valor tipado. Ofrece tres primitivas: Choice (hasta 26 opciones más fallback), Score (niveles ordinales con expectativa continua) y Noul (si el documento respalda una afirmación). Las probabilidades vienen calibradas mediante temperature scaling.

Es relevante por su enfoque de inferencia rápida y determinista para tareas de decisión: con 4.205.751.296 parámetros totales, licencia Apache 2.0 en pesos y MIT en código, y soporte de vLLM, se posiciona como alternativa a pipelines de clasificación basados en generación de texto. El modelo está entrenado y evaluado en inglés y francés, y su model card reporta latencias de p50 88,7 ms y p95 279,3 ms con k = 3 en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), checkpoint `Qwen3_5ForCausalLM` con LoRA r = 16 fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de 4 bits mencionado para la variante de 3B en el playground; para este checkpoint no se detalla |
| Idiomas soportados | Ingles, frances |
| Licencia | Apache 2.0 (pesos); MIT (codigo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y se ajusta con LoRA de rango 16 que después se fusiona en un checkpoint autónomo de tipo `Qwen3_5ForCausalLM`. Conserva la plantilla de chat nativa de Qwen3 y opera con el modo de razonamiento (thinking) desactivado. La innovación central no está en la arquitectura sino en el protocolo de inferencia: el motor lee directamente los logits de los tokens correspondientes a cada opción, de modo que la respuesta es siempre un valor tipado del conjunto permitido y no hay generación de texto ni parseo posterior.

El entrenamiento se orienta a clasificación y entailment con preguntas tipadas (Choice, Score, Noul). La model card menciona debiasing sobre k = 3 órdenes de opciones y calibración de temperatura mediante un fichero `calibration.json` que el motor aplica en inferencia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación tipada con Choice: hasta 26 opciones más una opción de fallback, devolviendo la distribución completa sobre las opciones.
- Puntuación ordinal con Score: niveles ordenados y expectativa continua calculada a partir de la distribución.
- Verificación de afirmaciones con Noul: determina si el documento respalda una afirmación dada (tarea de entailment).
- Probabilidades calibradas mediante temperature scaling, con ECE reportado de 0,072 global y 0,015 en Choice sobre el conjunto held-out.
- Respuestas sin errores de esquema: toda salida es una de las opciones suministradas, como valor tipado.
- Multilingüe limitado a inglés y francés.
- Integración con vLLM para servicio local y con el servidor `sysone` del proyecto Kahn1 (endpoint `/v1/evaluate`).
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio ni tool calling en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: con Choice se asigna una categoría (bug, billing, account) y con Score un nivel de urgencia en una sola pasada, sin generación de texto y con distribución de probabilidad asociada para umbrales operativos.
- Moderación y etiquetado de contenido: clasificación de documentos o mensajes en categorías predefinidas con confianza calibrada, útil para enrutar casos dudosos a revisión humana.
- Detección de riesgo legal o contractual: con Noul se comprueba si un texto contiene una amenaza legal explícita u otras afirmaciones verificables, devolviendo una probabilidad calibrada en lugar de una respuesta libre.
- Enrutamiento en pipelines de atención al cliente: el endpoint `/v1/evaluate` permite encadenar varias preguntas tipadas sobre el mismo estado y usar las distribuciones para decidir la siguiente acción del flujo.
- Análisis de encuestas y feedback: Score ordinal sobre reseñas o respuestas abiertas para obtener una expectativa continua además de la etiqueta discreta.
- Evaluación de consistencia documental: Noul para verificar si un fragmento respalda afirmaciones de un informe o resumen, con salida tipada apta para auditoría automática.
- Agentes y entornos de decisión por pasos: la model card muestra el modelo jugando a Snake eligiendo una opción por tick, lo que ilustra su uso como política de decisión de baja latencia (unos 130 ms por movimiento con k = 3).

## Benchmarks y rendimiento

| Benchmark | Kahn1 4B | Kahn1 3B | JevK5 v0.2 | Jev 1.13.0 |
|---|:---:|:---:|:---:|:---:|
| JevBench Easy (48) | 100 % | 100 % | 100 % | 100 % |
| JevBench Standard (72) | 97,2 % | 84,7 % | 95,8 % | 98,6 % |
| JevBench Hard (111) | 75,7 % | 42,3 % | 73,9 % | 73,0 % |
| JevBench All (231) | 87,4 % | 67,5 % | 86,1 % | 86,6 % |
| Held-out (14.663 items) | 72,4 % (JEV 1.13.0: 73,2 %) | No disponible | No disponible | No disponible |

Datos adicionales reportados en la model card: ECE de 0,072 global y 0,015 en Choice sobre held-out; latencia con k = 3 en una RTX 5070 Ti de p50 88,7 ms y p95 279,3 ms. Las comparaciones son pareadas (mismos ítems, mismos prompts, mismas etiquetas) y las pruebas de McNemar exacto indican paridad con JevK5 (p = 0,68) y con Jev (p = 0,84). No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4,2 mil millones de parámetros, en FP16 requiere aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: la model card cita una RTX 5070 Ti para las mediciones de latencia; por tamaño, cabría también en RTX 4090, A100 y H100.
- GPU de consumo: sí cabe en GPUs de consumo con al menos 12-16 GB de VRAM en FP16; en cuantización de 4 bits el requisito baja sustancialmente, aunque no se detallan los artefactos GGUF de este checkpoint concreto.
- Despliegue: vLLM (citado en los tags y en la model card) y el servidor `sysone` del repositorio Kahn1, instalable con `uv pip install -e ".[gpu]"` y arrancado con `SYSONE_MODEL=Okura66/Kahn1-Qwen3.5-4B uv run sysone serve --port 8000`.
- Latencia y throughput: p50 88,7 ms y p95 279,3 ms con k = 3 en una RTX 5070 Ti; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench All | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kahn1-Qwen3.5-4B | 4,2 B | No disponible | 87,4 % | Apache 2.0 | Hugging Face, repo GitHub, playground |
| Kahn1-Qwen2.5-3B | 3 B (aprox.) | No disponible | 67,5 % | Qwen Research License | Hugging Face |
| JevK5 v0.2 | No disponible | No disponible | 86,1 % (85,3 % en el run propio de JevBench) | No disponible | No disponible |
| Jev 1.13.0 | No disponible | No disponible | 86,6 % | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para clasificación tipada; no es un modelo de generación libre y no debe usarse como tal.
- Idiomas limitados a inglés y francés; el rendimiento fuera de esos idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar documentos largos con garantías.
- Riesgo de alucinación estructuralmente reducido por el formato de opciones, pero la calibración de probabilidades puede degradarse en dominios alejados de los datos de entrenamiento.
- Las cifras de JevBench provienen de tres runners distintos (el propio, el publicado por JevBench y el de los autores de JevK5), lo que introduce heterogeneidad metodológica pese a usar los mismos ítems.
- El checkpoint tiene un volumen de descargas muy bajo (27) y un único like, por lo que la validación comunitaria es escasa.
- Licencia Apache 2.0 en pesos y MIT en código permiten uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- El modo thinking debe permanecer desactivado; activarlo alteraría el comportamiento esperado del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Okura66/Kahn1-Qwen3.5-4B
- Adaptador LoRA: https://huggingface.co/Okura66/Kahn1-Qwen3.5-4B-LoRA
- Variante de 3B: https://huggingface.co/Okura66/Kahn1-Qwen2.5-3B
- Repositorio GitHub: https://github.com/Okura66/kahn1
- Sitio web y playground: https://kahn1.com
- Playground directo: https://kahn1.com/playground/
- Resultados agregados de JevBench v1.4: https://github.com/fstandhartinger/jevbench/blob/main/results/v1.4/measurement-aggregates.json
