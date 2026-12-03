# webbrain-one/WebBrain-RingLoop-16B-A1.4B

## Resumen

WebBrain-RingLoop-16B-A1.4B es un modelo de lenguaje derivado de inclusionAI/Ring-mini-2.0, un Mixture-of-Experts (MoE) de 16.400 millones de parámetros totales con 1.400 millones activos. Lo desarrolla webbrain-one, el equipo detrás del agente de navegador de código abierto WebBrain, y su innovación principal es la incorporación de profundidad recurrente al estilo de Inkling 2 Mini: las 10 capas centrales del modelo base (capas 5 a 14) se ejecutan dos veces por cada token, de modo que el modelo pasa de 20 capas físicas a 30 capas efectivas.

La modificación es extremadamente ligera: solo añade 10,5 millones de parámetros nuevos (+0,06 % sobre el total), mantiene congelados los pesos originales de Ring-mini-2.0 y utiliza 10,5 millones de pesos ligeros como puente entre las dos pasadas. El objetivo es proporcionar "inteligencia instantánea" con presupuestos de razonamiento mínimos: el modelo obtiene ganancias notables incluso con cero tokens de razonamiento o con límites de generación de 192 tokens, algo relevante para despliegues en producción con latencia estricta.

El modelo es relevante ahora porque demuestra que es posible mejorar el rendimiento de un MoE sin reentrenar los pesos base y manteniendo un coste de inferencia reducido. La edición cuantizada Q3_K_S en GGUF ocupa 7,00 GiB de VRAM y alcanza 406 tok/s en una RTX 5090, lo que lo sitúa en el rango de GPU de consumo de 8 GB. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped transformer); capas 5-14 ejecutadas dos veces por token (30 capas efectivas sobre 20 físicas) |
| Parametros totales | 16.266.170.112 (16,27 B) |
| Parametros activos | 1,4 B por pasada; aproximadamente 2,1 B efectivos por token considerando las dos pasadas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (principal); NF3-g64 en expertos + INT8 en embeddings y LM-head (edición INT3); GGUF Q2_K, Q3_K_S, Q3_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, requiere `trust_remote_code=True`); GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Ring-mini-2.0, un MoE con arquitectura Bailing-MoE de 16,4 B parámetros totales y 1,4 B activos, y le añade profundidad recurrente inspirada en el enfoque de Inkling 2 Mini de Thinking Machines Lab. En concreto, las capas 5 a 14 del modelo base se ejecutan dos veces por cada token, con 10,5 millones de parámetros ligeros que actúan de puente entre la primera y la segunda pasada. Los pesos del modelo base permanecen congelados; solo se entrenan esos 10,5 M de parámetros nuevos, lo que representa un incremento del 0,06 % respecto al total.

La model card menciona un informe técnico con ablaciones causales, controles LoRA emparejados por parámetros, análisis de Pareto entre 2 y 3 pasadas y diagnósticos de las compuertas del MoE, pero no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales sobre el modelo base. La innovación técnica destacable es el uso de profundidad recurrente como sustituto parcial del razonamiento explícito: el modelo obtiene cómputo interno adicional dentro de cada token en lugar de depender de cadenas de razonamiento largas.

## Capacidades

- Generación de texto conversacional con formato de roles `<role>SYSTEM</role>`, `<role>HUMAN</role>`, `<role>ASSISTANT</role>` y etiquetas think para el razonamiento.
- Razonamiento matemático: mejoras muy significativas en GSM8K (+56 puntos porcentuales) y MATH-500 (+15 puntos) frente al modelo base.
- Razonamiento con presupuesto mínimo: gana rendimiento incluso con cero tokens de razonamiento o con límites de 192 tokens, gracias al cómputo interno por token.
- Tool calling y function calling: evaluado en BFCL single-turn con una mejora de 7,5 puntos porcentuales sobre Ring-mini-2.0.
- Razonamiento multi-paso y agentes: hereda las capacidades del modelo base y está orientado al agente de navegador WebBrain.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think, activable mediante el prompt.
- Despliegue dual: compatible con PyTorch/transformers y con llama.cpp mediante una rama específica.

## Casos de uso

- Agente de navegador WebBrain: el modelo está diseñado para tareas de automatización de navegador, chat con páginas y PDF, y ejecución local; su bajo coste de VRAM permite ejecutarlo en el mismo equipo del usuario junto al agente.
- Razonamiento matemático en producción con latencia estricta: con un límite de 1.024 tokens y cuantización Q4_K_M alcanza un 74 % en GSM8K, adecuado para asistentes de cálculo o verificación de operaciones en tiempo real.
- Automatización de tareas con tool calling: su mejora en BFCL single-turn (42,5 % frente a 35,0 %) lo hace apto para pipelines donde el modelo debe invocar funciones externas con una sola llamada.
- Despliegue en GPU de consumo de 8 GB: la edición INT3 (7,01 GiB, pico de 7,31 GiB) y los GGUF Q3 permiten servir el modelo en estaciones de trabajo modestas o portátiles con GPU dedicada.
- Inferencia de alta velocidad en local: con Q3_K_S y 406 tok/s en RTX 5090, es viable para aplicaciones interactivas que requieren respuestas casi instantáneas sin depender de la nube.
- Razonamiento con presupuesto de cómputo controlado: útil en entornos donde no se pueden permitir cadenas de razonamiento de cientos o miles de tokens, como sistemas embebidos o APIs con SLA de latencia.
- Experimentación académica sobre profundidad recurrente: al mantener los pesos base congelados y añadir solo 10,5 M de parámetros, sirve como banco de pruebas reproducible para estudiar el efecto del looped depth en MoE.

## Benchmarks y rendimiento

Resultados publicados en la model card. Ambas variantes se ejecutaron como Q4_K_M GGUF sobre los mismos casos muestreados; GSM8K y MATH-500 con un límite de generación de 1.024 tokens.

| Suite | Casos por modelo | Ring-mini-2.0 | WebBrain-RingLoop |
|---|---:|---:|---:|
| Media de ocho suites | — | 25,1 % | 32,9 % |
| GSM8K | 100 | 18,0 % | 74,0 % |
| MATH-500 | 100 | 3,0 % | 18,0 % |
| BFCL single-turn | 80 | 35,0 % | 42,5 % |

La media global pondera por igual las ocho suites evaluadas. No se detallan en la información disponible las cinco suites restantes ni sus resultados individuales.

## Requisitos de hardware

- BF16 completo: aproximadamente 30,3 GiB de VRAM; requiere GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100).
- Edición INT3 (NF3-g64 en expertos + INT8 en embeddings y LM-head): 7,01 GiB de VRAM con pico de 7,31 GiB; cabe en GPU de consumo de 8 GB (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB, RTX 5060 Ti 8 GB, entre otras).
- GGUF en llama.cpp: rango de 6,05 a 7,66 GiB según cuantización (Q2_K, Q3_K_S, Q3_K_M, Q4_K_M).
- Throughput medido: 406 tok/s con Q3_K_S en RTX 5090.
- Opciones de despliegue: transformers con `trust_remote_code=True` (BF16 o INT3) y llama.cpp mediante la rama `feat/bailingmoe2-loop` del repositorio de esokullu (PR ggml-org/llama.cpp#33298). No se mencionan integraciones con vLLM, TGI u Ollama en la información disponible.
- Latencia: no disponible más allá del dato de throughput en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebBrain-RingLoop-16B-A1.4B | 16,27 B / 1,4 B (2,1 B efectivos) | no disponible | Media 32,9 % en ocho suites; GSM8K 74,0 % | MIT | Hugging Face (BF16, INT3, GGUF) |
| Ring-mini-2.0 (modelo base) | 16,4 B / 1,4 B | no disponible | Media 25,1 %; GSM8K 18,0 % | no disponible en la información | Hugging Face (inclusionAI) |
| Inkling 2 Mini (referencia arquitectónica) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a la referencia arquitectónica citada en la model card; no se dispone de datos de otros modelos de tamaño o tarea comparable en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar los pesos de Ring-mini-2.0, arrastra los sesgos del modelo base.
- Riesgo de alucinación: no cuantificado; los benchmarks publicados se centran en matemáticas y tool calling, no en fidelidad factual.
- Los benchmarks proceden del propio autor del modelo, con muestras pequeñas (80 a 100 casos por suite) y sin validación independiente; la media de ocho suites no detalla las cinco suites restantes.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con documentos largos sin verificación previa.
- Los idiomas soportados no están documentados; no se puede asumir un rendimiento multilingüe equivalente al del modelo base sin evaluarlo.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de usarlo en producción.
- El soporte en llama.cpp depende de una rama no fusionada (PR ggml-org/llama.cpp#33298), por lo que la integración puede cambiar o romperse.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; los resultados de benchmarks se obtuvieron con Q4_K_M, no con las variantes de menor tamaño.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales derivadas de los datos de entrenamiento del modelo base.

## Enlaces

- Modelo principal (BF16): https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B
- Edición INT3 para GPU de 8 GB: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-INT3
- Edición GGUF: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-GGUF
- Modelo base Ring-mini-2.0: https://huggingface.co/inclusionAI/Ring-mini-2.0
- Informe técnico: https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B/blob/main/TECHNICAL_REPORT.md
- Sitio del proyecto WebBrain: https://webbrain.one/
- Repositorio WebBrain: https://github.com/webbrain-one/webbrain
- Rama de llama.cpp con soporte BailingMoE2 loop: https://github.com/esokullu/llama.cpp/tree/feat/bailingmoe2-loop
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33298
