# RWKV-Agent-Lab/RWKV7-Decision-2.9B

## Resumen

RWKV7-Decision-2.9B es un modelo de decisión (*decision model*) desarrollado por RWKV-Agent-Lab, construido mediante un ajuste fino completo del modelo base RWKV7-G1l-2.9B (2.948.065.280 parámetros). A diferencia de un LLM generativo, no produce texto: recibe un estado (texto libre o JSON estructurado) y un conjunto de preguntas tipadas, y devuelve una probabilidad calibrada para cada opción en una única pasada. Soporta tres modalidades de consulta: `choice` (elección entre hasta 255 opciones nombradas), `noul` (verdadero/falso) y `score` (distribución sobre 2 a 10 niveles ordenados).

El modelo está enfocado a toma de decisiones de "sistema 1" (*system-one*): clasificación de tickets, enrutamiento de peticiones entre modelos (LLM routing), guardrails, puntuación de urgencia y calibración de confianza. Al apoyarse en una arquitectura recurrente RWKV-7, el estado se lee una sola vez y queda como un vector de tamaño fijo por capa, de modo que todas las preguntas que se lanzan sobre ese estado continúan desde una copia del mismo, sin recomputar el contexto. Esto reduce drásticamente el coste frente a un transformer cuando se hacen múltiples preguntas sobre un mismo estado largo.

La versión v1.1 (2026-12-29) introduce un lector de baja latencia: sobre una GPU L4 los ítems públicos de JevBench pasan de 342 ms a 66 ms en la mediana, y sobre una T4 de 409 ms a 138 ms, sin cambios en los pesos ni en las respuestas. Los pesos se distribuyen en safetensors con licencia Apache-2.0, y existe también una versión GGUF para llama.cpp (F16, Q8_0, Q6_K, Q5_K_M). El modelo está publicado en inglés y chino, y la longitud de contexto con la que se entrenó el base es de 34.304 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, estado por capa de tamano fijo) |
| Parametros totales | 2.948.065.280 (2,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 34.304 tokens (contexto de entrenamiento del base) |
| Tipos de cuantizacion | bfloat16 (runtime); GGUF F16, Q8_0, Q6_K, Q5_K_M en el repo GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout oficial de Transformers, `trust_remote_code`); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo se basa en RWKV-7, una arquitectura recurrente de tipo RNN lineal con estado fijo por capa, en lugar de atención cuadrática. Es un ajuste fino completo (*full fine-tune*) sobre RWKV7-G1l-2.9B-20261031, entrenado por RWKV-Agent-Lab. La innovación clave para el caso de uso es el patrón de lectura: el estado se procesa una vez y el estado recurrente resultante queda en un vector por capa; cada pregunta posterior parte de una copia de ese vector. Las respuestas no se generan como texto, sino que se leen en los logits de códigos de opción de un solo token, en una posición determinada de un renderizado fijo. Por eso las decisiones requieren el *runtime* específico (`rwkv7_decision`), aunque los pesos cargan con `AutoModelForCausalLM`.

No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Sí se indica que las temperaturas de calibración se ajustaron sobre filas de calibración propias, nunca sobre los ítems de benchmark, y que el índice Decision Index 0.3 público se obtuvo con protocolos fijados antes de la evaluación y ejecutados por el propio equipo. La versión v1.1 no cambia los pesos; añade un lector de baja latencia en GPU y mantiene las respuestas idénticas salvo redondeo.

## Capacidades

- Clasificación de elección multiple (`choice`): selecciona una opción entre N candidatas nombradas, hasta 255 en una pasada y más en dos rondas.
- Preguntas de verdadero/falso (`noul`): devuelve la probabilidad de que una afirmación sobre el estado sea cierta.
- Puntuación ordinal (`score`): distribución sobre 2 a 10 niveles ordenados (por ejemplo, urgencia de un ticket).
- Lectura de estado en una sola pasada: múltiples preguntas sobre el mismo estado comparten el estado recurrente, sin recomputar el contexto.
- Entrada de estado en texto libre o JSON estructurado.
- Enrutamiento de LLM (*LLM routing*) y generación de guardrails mediante probabilidades calibradas.
- Soporte de contexto largo de hasta 34.304 tokens.
- Idiomas inglés y chino.
- Exposición opcional como servidor HTTP (`POST /v1/systemone`), con un request a la vez.

## Casos de uso

- Enrutamiento de tickets de soporte: a partir de un estado JSON con asunto, plan del cliente e historial, el modelo devuelve la probabilidad por equipo (`billing`, `tech`, `sales`) en una sola pasada. Adecuado porque la salida es una distribución calibrada que permite umbrales de confianza y escalado a humano.
- Clasificación con opciones múltiples: adjudicar un documento o petición entre cientos de etiquetas predefinidas (hasta 255 en una pasada) sin generar texto, útil para taxonomías cerradas con menor coste que un LLM generativo.
- Guardrails de contenido: usar la modalidad `noul` para puntuar la probabilidad de que una entrada cumpla una política (por ejemplo, petición de reembolso) y decidir si se deja pasar, se marca o se bloquea.
- Puntuación de urgencia y prioridad: con la modalidad `score` sobre 2 a 10 niveles, ordenar una cola de trabajo o triage sin depender de etiquetas binarias.
- Enrutamiento de consultas entre modelos: decidir si una petición va a un modelo grande, a uno pequeño o a un flujo determinista, calculando la probabilidad de cada destino a partir del estado de la conversación.
- Evaluación de confianza en agentes: dado el estado de un agente multibucle, puntuar la probabilidad de que la siguiente acción sea correcta o de que una afirmación sea verdadera, como señal de calibración.
- Procesamiento de estados largos en lote: al leer el estado una única vez y clonar el vector recurrente por pregunta, es viable lanzar decenas de preguntas sobre documentos de hasta 34.304 tokens con coste casi constante por pregunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica resultados propios con la suite Decision Index 0.3, comparando el modelo ajustado con el base sin ajustar:

| Metrica | RWKV7-Decision-2.9B | Base sin ajustar |
|---|---:|---:|
| Decision Index 0.3 public index (auto-ejecutado, completo) | 47.04 | 15.4 (muestra de 6.406 peticiones; este modelo sobre esa muestra: 45.4) |
| Tareas no vistas (filas holdout propias, exactitud por tarea) | 71.5% | 56.5% |
| Estados largos (filas holdout propias, exactitud por tarea) | 66.5% | 23.6% |
| Contexto de entrenamiento del base | 34.304 tokens | 34.304 tokens |

| Metrica de latencia (JevBench, mediana) | L4 | T4 |
|---|---:|---:|
| v1.0 | 342 ms | 409 ms |
| v1.1 (lector de baja latencia) | 66 ms | 138 ms |

Los resultados son auto-ejecutados por el autor con protocolos fijados antes de la ejecución; las temperaturas de calibración se ajustaron sobre filas propias, no sobre ítems de benchmark.

## Requisitos de hardware

- VRAM estimada: en bfloat16, ~5,9 GB de pesos más overhead de activaciones (el repo pesa 5,9 GB); el runtime usa bfloat16 en CUDA cuando hay GPU. En GGUF, Q8_0 ≈ 3 GB, Q6_K ≈ 2,5 GB, Q5_K_M ≈ 2,2 GB (estimación a partir del recuento de parámetros; no publicada por el autor).
- GPU recomendadas: NVIDIA L4 (66 ms en v1.1) y T4 (138 ms en v1.1) son las medidas por el autor; por tamaño, también debería caber en RTX 4090 y GPUs con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~8 GB para bfloat16 o ~3 GB para cuantizaciones GGUF Q5_K_M.
- Despliegue: el runtime propio `rwkv7_decision` (GPU con lector de baja latencia o `runtime="reference"`), servidor HTTP incluido `systemone_server.py` en `/v1/systemone`, y GGUF con llama.cpp para CPU o GPU. Los pesos son un checkpoint RWKV-7 estándar que carga con `AutoModelForCausalLM` (`trust_remote_code`), pero las decisiones requieren el runtime.
- Latencia y throughput: mediana de 66 ms (L4) y 138 ms (T4) por ítem de JevBench en v1.1. El servidor incluido atiende un request a la vez; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| RWKV7-Decision-2.9B | 2,95 B | 34.304 | Decision Index 0.3: 47.04; no vistas 71.5%; estados largos 66.5% | Apache-2.0 | HF (safetensors + GGUF) |
| RWKV7-G1l-2.9B-20261031 (base) | 2,95 B | 34.304 | Decision Index 0.3: 15.4 en muestra; no vistas 56.5%; estados largos 23.6% | no disponible | HF |
| Jev-Style-2B-Decision-v4 (serie anterior) | ~2 B | no disponible | no disponible | no disponible | HF |

No se dispone de comparativas con modelos de la misma categoría (clasificadores de decisión de backbone transformer) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no puede responder fuera del conjunto de opciones proporcionado: no genera texto libre ni admite opciones abiertas.
- Las decisiones requieren el runtime `rwkv7_decision`; `AutoModelForCausalLM` carga los pesos pero no produce decisiones, porque la respuesta se lee de los logits en una posición fija de un renderizado específico.
- La entrada es exclusivamente de texto; no hay modalidades de visión ni audio.
- Idiomas soportados limitados a inglés y chino; no hay evaluación publicada en castellano.
- Los resultados de benchmarks son auto-ejecutados por el autor con protocolos propios y filas de holdout internas, no benchmarks públicos de terceros; no hay resultados de MMLU, HumanEval o GSM8K.
- Las últimas cifras decimales de las probabilidades varían ligeramente entre GPUs.
- El servidor HTTP incluido no tiene autenticación, escucha en 127.0.0.1 por defecto y atiende un request a la vez; para producción requiere un proxy o capa de autenticación y concurrencia externa.
- Riesgo de alucinación reducido por diseño al forzar opciones cerradas, pero la calibración puede degradarse en dominios fuera de la distribución de calibración; se recomienda recalibrar con datos propios.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución; el modelo base es un ajuste fino de RWKV7-G1l-2.9B-20261031.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B
- Repo GGUF para llama.cpp: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B-GGUF
- Versión v1.0: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Decision-2.9B/tree/v1.0
- Modelo base: https://huggingface.co/RWKV/RWKV7-G1l-2.9B-20261031
- Serie Jev-Style: https://jevstyle.com
- Modelo anterior de la serie: https://huggingface.co/chaoliangUNSW/Jev-Style-2B-Decision-v4
