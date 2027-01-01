# yixuanzheng/Thinking-Jev-PAR-GSM8K

## Resumen

Thinking-Jev PAR-GSM8K es un conjunto de modelos de investigación derivados de Qwen/Qwen2.5-0.5B que resuelven problemas aritméticos cortos (estilo GSM8K) mediante razonamiento latente: ocho capas intermedias del modelo base se ejecutan repetidamente sobre un pequeño bloque, y luego se escribe directamente la respuesta numérica sin pasos intermedios. Lo desarrolla el usuario de Hugging Face yixuanzheng y forma parte de un proyecto de investigación sobre "pensamientos latentes" y parada adaptativa (early stopping).

Los modelos se entrenaron en ciclos de 60 a 90 minutos sobre problemas de 1 a 5 pasos y se publican todos los resultados, incluidos los fallidos, del primer ciclo de GSM8K cerrado el 2026-12-28. Se ofrecen cuatro variantes principales (`vertical-s0`, `vertical-s1`, `horizontal-s0`, `single-pass-s0`), además de un baseline que escribe las ecuaciones (`written-steps-s0`) y reglas de parada entrenadas.

La relevancia ahora es metodológica más que práctica: el trabajo mide si el bucle de cómputo mejora la precisión (sí, +6,8 y +5,8 puntos con más pensamientos en las dos semillas verticales) y si una regla de parada aprendida ahorra trabajo sin perder precisión (sí en promedio, pero no de forma consistente entre semillas). El propio autor advierte de que no son modelos de propósito general y de que son inferiores a modelos con razonamiento escrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de 8 capas intermedias de Qwen2.5-0.5B; variantes vertical (bloque sobrescrito) y horizontal (bloque nuevo por iteración) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B); tamaño del repo 9,0 GB por incluir todas las variantes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada modelo parte de Qwen2.5-0.5B y reemplaza su cómputo por un bucle sobre las ocho capas centrales ("pensamientos" latentes). En la variante `vertical`, un único bloque se sobreescribe en cada iteración y el texto vuelve a pasar por el núcleo en cada pensamiento; en la variante `horizontal`, cada iteración añade un bloque que ve a todos los anteriores y el texto se lee una sola vez. El número de pensamientos es configurable (1 a 8 probados) o puede dejarse a una regla de parada entrenada.

El entrenamiento de cada variante requiere entre 60 y 90 minutos; el baseline `written-steps-s0` (que escribe las ecuaciones paso a paso) se entrena en 11 minutos. No se ha publicado información sobre composición del dataset más allá de que son problemas de 1 a 5 pasos, ni sobre uso de RLHF o DPO. El proyecto incluye código de evaluación, protocolo registrado y reglas de parada en el repositorio GitHub `kyle8581/Thinking-Jev` (rama `student-latent-research`, privada).

## Capacidades

- Resolución de problemas aritméticos cortos de 1 a 5 pasos con respuesta numérica directa (sin pasos escritos).
- Número configurable de pensamientos latentes (1 a 8) por consulta.
- Parada adaptativa mediante reglas entrenadas que deciden cuándo detener el bucle.
- Trazado interno (`trace`) que expone respuestas, probabilidades y estados tras cada pensamiento para construir reglas de parada propias.
- No soporta diálogo, explicaciones ni rechazo; no hay evidencias de tool calling, function calling ni uso como agente.

## Casos de uso

- Investigación sobre razonamiento latente: permite estudiar si el número de pasos de cómputo mejora la precisión en aritmética elemental, con todas las variantes y resultados publicados para reproducir el experimento.
- Estudio de parada adaptativa: las reglas de parada entrenadas y la API `Stopping` permiten evaluar cuánto trabajo se ahorra (32% en television-s0, 21% en horizontal) y a qué coste de precisión.
- Medición de coste real en producción: el proyecto documenta que el trabajo ahorrado no es tiempo ahorrado (3% más rápido por problema individual, 2% menos problemas por segundo con 32 en paralelo), lo que sirve para decisiones de infraestructura.
- Prototipado de modelos pequeños de razonamiento: como punto de partida para experimentar con arquitecturas de bucle en modelos de 0,5B antes de escalar.
- Evaluación de robustez: el trazado interno permite comparar distribuciones de probabilidad por pensamiento y detectar respuestas erróneas con confianza alta.
- Educación e investigación académica: el conjunto, incluidos los modelos fallidos, sirve para replicar resultados negativos y entender regímenes de entrenamiento cortos.

## Benchmarks y rendimiento

| Modelo | Desarrollo (1.879 problemas) | Final (5.000 problemas) | GSM8K validación (500 problemas) |
|---|---|---|---|
| vertical-s0 | 51,4% (1 pensamiento), 59,6% (3) | 52,4%, 59,3% | 34,6% / 35,6% (3) |
| vertical-s1 | 55,4%, 60,9% | 54,8%, 60,6% | 28,8% / 35,6% (3) |
| horizontal-s0 | 58,2% (1), 60,6% (5) | 57,4%, 59,9% | 32,2% (5) |
| single-pass-s0 | 62,9% | 62,6% | 35,6% |
| written-steps-s0 | 77,8% | 79,1% | 60,2% |

Reglas de parada (5.000 finales):

| Modelo | Número fijo | Adaptativo | Menos pensamientos | Menos trabajo (capas x tokens) |
|---|---|---|---|---|
| vertical-s0 | 59,2% con 4 | 59,4% con 2,72 | 32% | 23% |
| vertical-s1 | 60,6% con 3 | 60,5% con 2,38 | 21% | 14% |
| horizontal-s0 | 59,8% con 4 | 59,8% con 3,14 | 21% | 7% |

No se ha publicado puntuación en el test oficial de GSM8K, MMLU ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: no disponible; la descarga de la variante `vertical-s0` ocupa aproximadamente 1 GB, por lo que cabe en GPU consumer recientes (8 GB o más) en bf16.
- GPU recomendadas: no especificadas; el autor indica diferencias entre CPU (donde se generan las respuestas almacenadas) y GPU en bf16.
- Cabe en GPU consumer: sí, por el tamaño de 0,5B.
- Despliegue: carga con la librería propia `gsm_par.py` (PAR, Stopping) mediante `huggingface_hub`; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor informa de 3% más rápido por problema individual, 2% menos problemas por segundo con 32 en paralelo y 9% más con 256 en paralelo al aplicar las reglas de parada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Final GSM8K (5k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thinking-Jev PAR-GSM8K (vertical-s1) | 0,5B | no disponible | 60,6% (3 pensamientos) | Apache 2.0 | Hugging Face, research |
| Thinking-Jev PAR-GSM8K (single-pass-s0) | 0,5B | no disponible | 62,6% | Apache 2.0 | Hugging Face, research |
| Thinking-Jev written-steps-s0 (baseline) | 0,5B | no disponible | 79,1% | Apache 2.0 | Hugging Face, research |
| Qwen2.5-0.5B original | 0,5B | 32k (según documentación oficial de Qwen) | no disponible | Apache 2.0 | Hugging Face |

El propio trabajo muestra que el baseline de pasos escritos supera a todas las variantes latentes en el conjunto final.

## Limitaciones y advertencias

- Un solo tamaño de modelo, dos semillas verticales a partir de un único modelo inicial y una horizontal.
- Entrenados en problemas de 1 a 5 pasos; los de 6 a 8 pasos quedan en 4-7% de precisión.
- Solo aceptan un número no negativo como respuesta; sin diálogo, explicación ni rechazo.
- Las respuestas incorrectas pueden tener probabilidad alta.
- El conjunto `final` es más fácil que GSM8K y se leyó dos veces; los problemas de desarrollo se usaron muchas veces.
- No se probaron más de 8 pensamientos.
- En GPU las capas corren en bf16, por lo que las respuestas individuales pueden diferir de las de CPU.
- No se ha evaluado en el test oficial de GSM8K; los resultados no son comparables con benchmarks generales.
- Ahorro de trabajo no implica ahorro de tiempo: escribir la respuesta domina el coste.
- El repositorio de GitHub con protocolo y código está privado (petición a los autores).

## Enlaces

- Hugging Face: https://huggingface.co/yixuanzheng/Thinking-Jev-PAR-GSM8K
- Modelo relacionado (ProsQA): https://huggingface.co/yixuanzheng/Thinking-Jev-PAR
- Repositorio GitHub (privado, rama `student-latent-research`, documentación en `docs/gsm8k-pilot-protocol.md`, `docs/gsm8k-findings.md`, `HANDOVER.md`): `kyle8581/Thinking-Jev`
