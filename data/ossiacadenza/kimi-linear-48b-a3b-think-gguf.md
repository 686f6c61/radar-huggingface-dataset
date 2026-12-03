# ossiaCadenza/Kimi-Linear-48B-A3B-Think-GGUF

## Resumen

Kimi-Linear-48B-A3B-Think es un ajuste fino por destilación del modelo `moonshotai/Kimi-Linear-48B-A3B-Instruct`, desarrollado por el usuario ossiaCadenza. El objetivo del ajuste es enseñar al modelo a razonar antes de responder (modo thinking) y a usar herramientas con criterio, habilidades destiladas desde Kimi K3.1 Pro. El modelo base es un transformer con mezcla de expertos (MoE) de 49.122.681.728 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que lo sitúa en la categoría A3B (active 3B). Esta ficha documenta la versión cuantizada en GGUF, publicada para su uso con llama.cpp y derivados.

La relevancia de esta variante radica en dos factores. Primero, el ajuste modifica comportamientos medibles: en tareas de matemáticas de nivel 4-5 pasa del 69,5% al 81,0%, y en conversaciones largas con herramientas el modelo reconoce cuándo no ha podido confirmar un dato en el 91-94% de los casos, frente al 1% del original. Segundo, la publicación de múltiples cuantizaciones (desde BF16 hasta 1-bit) permite desplegar un modelo de casi 50.000 millones de parámetros en hardware de consumo, con las advertencias de calidad que el propio autor detalla.

La versión GGUF incluye la plantilla de chat embebida en cada archivo y está pensada para `llama-server`. La licencia es MIT, lo que facilita el uso comercial, aunque el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), linaje Kimi-Linear; detalles completos de atención lineal no disponibles en la información proporcionada |
| Parametros totales | 49.122.681.728 (49,1B) |
| Parametros activos | Aproximadamente 3B por token (designación A3B) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de ejecución usa `-c 16384` |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q3_K_M, IQ2_M, IQ1_M (expertos en 1-bit y resto en 6-bit) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (plantilla de chat embebida); safetensors en bf16 en el repositorio base |
| Tamaño del repositorio | 231,8 GB |
| Descargas | 1.887 |
| Fecha de creación | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 49,1B parámetros totales y unos 3B activos por token, heredado de `moonshotai/Kimi-Linear-48B-A3B-Instruct`. La información disponible no detalla la composición exacta de la arquitectura de atención lineal ni el número de tokens de entrenamiento del modelo original. El ajuste fino se realizó por destilación desde Kimi K3.1 Pro, enseñando al modelo dos comportamientos principales: razonar antes de responder y emplear herramientas con criterio. La model card menciona que el método de entrenamiento, el tiempo de GPU empleado y la grabación del profesor se documentan en la ficha del repositorio principal, no en esta.

La innovación técnica más destacable de esta publicación es el proceso de cuantización. Todos los archivos excepto Q8_0 se cuantizaron con una importance matrix calculada sobre 330.000 tokens de conversaciones con el formato propio del modelo (razonamiento, llamadas a herramientas, código y matemáticas). Antes de la subida, cada archivo se cargó en `llama-server` para verificar que la plantilla embebida reproduce exactamente el formato de entrenamiento y se probó en tres conversaciones con herramientas en vivo. El modelo soporta tres niveles de esfuerzo de razonamiento (`high` por defecto, `low` y `max`) y un presupuesto de razonamiento opcional.

## Capacidades

- Generación de texto conversacional con modo de razonamiento previo a la respuesta (thinking mode) configurable en tres niveles de esfuerzo.
- Razonamiento matemático, con mejora sustancial en problemas de nivel 4-5 tras el ajuste.
- Generación de código: 89,6% en HumanEval y 85,2% en MBPP con los pesos BF16.
- Uso de herramientas (tool calling) con decisión de cuándo buscar información: consulta un hecho en el 75,3% de las preguntas con herramienta de búsqueda disponible, y en el 95,3% con el mensaje de sistema por defecto.
- Razonamiento multi-paso en flujos de trabajo de código: 83, 86 y 90 de 120 flujos superados en tres ejecuciones.
- Manejo de conversaciones largas con herramientas: reconoce cuándo una búsqueda no resuelve la pregunta y declara lo que no ha podido confirmar en el 91-94% de los casos, y sigue un resultado que contradice su respuesta anterior en el 86-90%.
- Soporte multilingüe limitado al inglés según la model card.
- Presupuesto de razonamiento opcional (`--reasoning-budget`) para cerrar el bloque de razonamiento tras un número de tokens y responder desde ahí.

## Casos de uso

- Agentes de búsqueda con verificación: el modelo decide cuándo consultar una fuente externa y, si la búsqueda no resuelve la pregunta, declara explícitamente lo que no ha podido confirmar. Es adecuado para asistentes de investigación o atención al cliente donde la honestidad sobre la incertidumbre es crítica.
- Generación de código en pipelines de CI/CD: con un 89,6% en HumanEval en BF16 y soporte de tool calling, puede integrarse en flujos de revisión o generación de parches, aunque conviene validar con tests automáticos.
- Resolución de problemas matemáticos de nivel avanzado: la mejora del 69,5% al 81,0% en MATH niveles 4-5 lo hace útil para tutores automáticos o herramientas de verificación de cálculos, especialmente con 32.768 tokens por respuesta (87,5%).
- Automatización de flujos de trabajo multi-paso: los resultados de 83-90 de 120 flujos de código superados lo sitúan como candidato para orquestación de tareas encadenadas con herramientas.
- Despliegue en hardware de consumo: la cuantización Q4_K_M (29,7 GB) permite ejecutar un modelo de 49B en una GPU de consumo de gama alta con 32 GB o más, manteniendo un 82,9% en HumanEval.
- Experimentación con cuantizaciones extremas: el archivo IQ1_M (12,0 GB) permite probar el modelo en hardware muy limitado, aunque el autor lo restringe a experimentos y no a trabajo real.
- Asistentes conversacionales con razonamiento controlado: el nivel `low` reduce el razonamiento a un tercio y permite ajustar el coste por consulta en aplicaciones de alto volumen.

## Benchmarks y rendimiento

Resultados publicados en la model card. Los números entre corchetes indican cuántas respuestas no terminaron dentro del límite de tokens. La fila BF16 corresponde a la ejecución en vLLM; el resto, a `llama-server` con decodificación greedy y esfuerzo `high`.

| Archivo | Bits por peso | HumanEval (164) | MBPP (257) | SVAMP (300) | MATH niveles 1-3 (200) | Consulta un hecho (150) |
|---|---|---|---|---|---|---|
| BF16 | 16,01 | 89,6% [7] | 85,2% [12] | 90,0% [5] | 98,0% [3] | 75,3% [3] |
| Q8_0 | 8,51 | 86,6% [6] | 83,7% [15] | 89,7% [6] | 98,5% [3] | 66,7% [3] |
| Q4_K_M | 4,84 | 82,9% [10] | 82,9% [15] | 89,3% [6] | 98,5% [1] | 66,7% [7] |
| Q3_K_M | 3,83 | 80,5% [13] | 81,7% [20] | 89,7% [6] | 96,5% [6] | 71,3% [10] |
| IQ2_M | 2,63 | 53,0% [40] | 78,2% [29] | 80,7% [31] | 88,0% [22] | 56,0% [12] |
| IQ2_M (temp. 0,6) | 2,63 | 62,8% [16] | 75,5% [30] | 79,0% [39] | 88,5% [17] | – |
| IQ1_M | 1,95 | – | – | – | – | – |

Resultados adicionales del ajuste frente al modelo original (pesos bf16, esfuerzo `high`):

| Métrica | Original | Ajustado |
|---|---|---|
| MATH niveles 4-5 | 69,5% | 81,0% |
| MATH niveles 4-5 (32.768 tokens) | 77,5% | 87,5% |
| Consulta un hecho con herramienta | 12,7% | 75,3% |
| Consulta un hecho con mensaje de sistema por defecto | – | 95,3% |
| Declara lo no confirmado en conversaciones largas | 1% | 91-94% |
| Sigue resultado contradictorio | – | 86-90% |
| Flujos de código multi-paso (de 120, tres ejecuciones) | 79 | 83, 86, 90 |

## Requisitos de hardware

- VRAM estimada para inferencia según archivo: BF16 98,3 GB; Q8_0 52,2 GB; Q4_K_M 29,7 GB; Q3_K_M 23,5 GB; IQ2_M 16,1 GB; IQ1_M 12,0 GB. Hay que añadir la memoria del contexto KV, cuyo tamaño exacto no se detalla en la información disponible.
- GPU recomendadas: para BF16, A100 80 GB o H100; para Q8_0, A100 80 GB o dos GPU de 40 GB; para Q4_K_M, una RTX 4090 de 24 GB no basta (29,7 GB de pesos), por lo que se requiere una GPU de 32 GB o más, o bien repartir entre dos GPU.
- Cabe en GPU de consumo con Q3_K_M (23,5 GB) en una RTX 4090 de 24 GB, con margen ajustado para el contexto; IQ2_M e IQ1_M caben en GPU de 16 GB y 12 GB respectivamente, con la pérdida de calidad documentada.
- Opciones de despliegue: `llama-server` de llama.cpp con `--jinja` para usar la plantilla embebida; para los pesos safetensors, vLLM y transformers con `trust_remote_code`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración recomendada: temperatura 0,6 y top-p 0,95; penalización de repetición y DRY desactivados (DRY redujo los flujos de código multi-paso de 55 a 5 de 120); presupuesto de razonamiento opcional de 3.000 tokens, que redujo las respuestas sin terminar de 213 a 46 sobre 2.799 prompts y acortó las respuestas un 15-45%.

## Comparativa con modelos similares

La model card menciona comparaciones con Qwen3.8-27B e Inkling-2-Mini en la evaluación del repositorio principal, pero los datos numéricos de esa comparación no están disponibles en la información proporcionada. La siguiente tabla recoge solo los datos confirmados.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Think | 49,1B totales, ~3B activos | No disponible | MIT | GGUF y safetensors en Hugging Face | Ajuste por destilación con thinking y tool use |
| Kimi-Linear-48B-A3B-Instruct (original) | 49,1B totales, ~3B activos | No disponible | No disponible en la información | Hugging Face (moonshotai) | Sin ajuste de razonamiento; 69,5% en MATH 4-5 y 12,7% de consultas con herramienta |
| Qwen3.8-27B | No disponible | No disponible | No disponible | No disponible | Mencionado como comparación en la ficha del repositorio principal; datos no disponibles |
| Inkling-2-Mini | No disponible | No disponible | No disponible | No disponible | Mencionado como comparación en la ficha del repositorio principal; datos no disponibles |

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; el ajuste mejora la declaración de incertidumbre en conversaciones con herramientas, pero no elimina el problema en otros contextos.
- La cuantización IQ2_M pierde calidad real: con decodificación greedy, un cuarto de sus respuestas de HumanEval entra en bucle dentro del razonamiento y no termina, y las matemáticas caen unos diez puntos. El autor recomienda Q3_K_M o superior cuando haya memoria disponible.
- El archivo IQ1_M es solo para experimentos: en conversaciones con herramientas en vivo seguía buscando y nunca se detenía, el comportamiento que el ajuste pretendía corregir.
- A temperatura 0 una respuesta larga puede entrar en bucle dentro de su razonamiento; se recomienda temperatura 0,6.
- La penalización DRY rompe el código y las llamadas a herramientas; debe permanecer desactivada.
- El uso de `--jinja` es necesario para que el modelo aplique su plantilla de razonamiento y de llamadas a herramientas.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de destilación pueden estar sujetos a condiciones adicionales no detalladas en la información disponible.
- El tamaño del repositorio (231,8 GB) exige espacio de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ossiaCadenza/Kimi-Linear-48B-A3B-Think-GGUF
- Repositorio base con pesos safetensors: https://huggingface.co/ossiaCadenza/Kimi-Linear-48B-A3B-Think
- Modelo original: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
