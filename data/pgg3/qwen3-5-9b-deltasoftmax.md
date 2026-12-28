# pgg3/Qwen3.5-9B-DeltaSoftmax

## Resumen
Qwen3.5-9B-DeltaSoftmax es un ajuste de precisión completa del modelo base Qwen/Qwen3.5-9B publicado por el usuario pgg3, que sustituye la atención softmax convencional por Delta-Softmax Attention en las 8 capas de atención completa del backbone. El backbone permanece congelado al 100 % y el cambio se introduce mediante un único checkpoint de 33,96 M de parámetros adicionales (130 MB, +0,38 % sobre el modelo base), lo que permite desplegar el modelo bajo cualquier límite de memoria fijado de antemano ("pool").

El problema que resuelve es el crecimiento lineal del estado KV con la longitud de contexto: en lugar de acumular memoria por token, el módulo de borrado selectivo mantiene un coste de 0,0 B/token una vez alcanzado el tope físico del pool, con un estado de 262K de 689 MB frente a 8.241 MB en memoria completa (12,0× menos). Según la model card, en LongBench v2 con un pool de 2.048 MB obtiene 54,87 % frente al 53,28 % del modelo base con memoria completa, y en RULER de 128K con pool de 640 MB alcanza 68,34 % frente al 28,25 % de StreamingLLM en el mismo presupuesto.

Es relevante ahora porque convierte un modelo de 9B en un candidato viable para contextos de 128K–262K en GPUs de gama única con VRAM acotada, sin degradar de forma apreciable tareas de razonamiento, matemáticas o seguimiento de instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con Delta-Softmax Attention en las 8 capas de atención completa; backbone congelado al 100 % |
| Parámetros totales | Modelo base Qwen3.5-9B (9B) más 33.956.096 parámetros adicionales del módulo de borrado (+0,38 %) |
| Parámetros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | Hasta 262K declarado en las evaluaciones (RULER oficial de 4K a 128K; estado evaluado a 262K) |
| Tipos de cuantización | No se especifican cuantizaciones publicadas; las evaluaciones se reportan en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B íntegramente congelado y añade Delta-Softmax Attention en todas las capas de atención completa. El mecanismo combina tres piezas descritas en la model card: borrado de tapa esférica alineado a página (B = 16), que elimina borradores obsoletos sin decaimiento semántico sobre hechos persistentes situados por debajo del tope físico; Survival-Time RoPE, que sustituye el reloj de pared por tiempo de supervivencia en la codificación posicional; y borrado por marca de agua ordenado por la compuerta de escritura cuando los hechos vivos únicos superan el presupuesto fijo de bytes, lo que garantiza 0,0 B/token (Teorema 3.2, apéndices D–E). El checkpoint adicional supone 33,96 M de parámetros y 130 MB.

El ajuste se realiza con RLSE (Reinforcement Learning with Selective Erasure), que combina atención destilada del profesor (`λ_attn`) y GRPO. Las ablaciones controladas en un pool de 2.048 MB muestran que retirar la atención del profesor (`λ_attn = 0`) hace caer LongBench v2 de 54,87 % a 49,70 % en global, retirar Survival-Time RoPE (usando reloj de pared) baja a 52,29 %, y un baseline solo con GRPO se queda en 52,09 %. No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades
- Generación de texto y razonamiento de cadena de pensamiento: las evaluaciones de HMMT Feb25 y Nov25 se realizan con CoT de 32K–64K tokens.
- Matemáticas de competición: HMMT Feb25 y Nov25 con 83,33 % y 80,00 % en modo sin límite de pool, y 66,67 % / 63,33 % con pool de 640 MB y CoT de 64K.
- Razonamiento científico: GPQA-D con 82,32 % en modo sin límite y con pool de 2.048 MB.
- Seguimiento de instrucciones: IFEval 91,31 % e IFBench 63,67 % (sin límite) / 64,00 % (pool de 2.048 MB).
- Contexto largo con memoria constante: recuperación tipo needle-in-a-haystack, multi-query, multi-value y seguimiento de variables en RULER de 4K a 128K.
- Atención con presupuesto de memoria fijo configurable ("pool cap") a coste 0,0 B/token más allá del tope, sin pérdida de velocidad de decodificación superior al 3,0 %.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni etiquetas think.

## Casos de uso
- Atención al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno acumulando historial extenso con un pool de 640–2048 MB, sin que el coste de KV crezca por token más allá del tope, lo que abarata el despliegue en servidores con inferencia compartida.
- Análisis de documentación técnica extensa: resúmenes y preguntas sobre manuales o repositorios que superan 128K tokens, apoyándose en el rendimiento RULER de 68,34 % (128K, pool de 640 MB) y 78,99 % (pool de 2.048 MB).
- Generación de código asistida por contexto largo: el modelo hereda las capacidades base de Qwen3.5-9B y puede recibir varios ficheros de un repositorio en una única ventana de contexto con un presupuesto de memoria acotado y predecible.
- Revisión de contratos o expedientes legales: extracción de cláusulas y comparación entre documentos largos; el borrado selectivo mantiene los hechos persistentes (identificadores, fechas, partes) mientras descarta borradores intermedios.
- Razonamiento matemático con CoT extenso: pipelines de resolución de problemas con cadenas de pensamiento de 32K–64K tokens donde el estado KV sería prohibitivo en memoria completa; con pool de 640 MB mantiene 66,67 % en HMMT Feb25.
- Inferencia en GPU de gama única o en edge: con un pool fijado a la VRAM disponible, el modelo ofrece contexto de 128K–262K en hardware donde la atención completa exigiría varios cientos de GB de estado.
- Evaluación de agentes de memoria: escenarios de "streaming" donde se escriben y descartan borradores continuamente y solo algunos hechos sobreviven, alineados con el diseño de borrado por marca de agua.

## Benchmarks y rendimiento

### EvalScope (BF16, suite oficial de 5 tareas)

| Modelo | Pool | GPQA-D | HMMT Feb25 | HMMT Nov25 | IFEval | IFBench | Media 5 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B (memoria completa) | Sin límite | 81,82 | 73,33 | 80,00 | 91,50 | 61,33 | 77,60 |
| Qwen3.5-9B-DeltaSoftmax | Sin límite | 82,32 | 83,33 | 80,00 | 91,31 | 63,67 | 80,13 |
| Qwen3.5-9B-DeltaSoftmax | 2.048 MB | 82,32 | 80,00 | 76,67 | 91,31 | 64,00 | 78,86 |

Con pool de 640 MB y CoT de 64K: HMMT Feb25 66,67 % y HMMT Nov25 63,33 %.

### LongBench v2 (503 preguntas, CoT de 32K)

| Modelo | Pool | Short (180) | Med (215) | Long (108) | Global (503) |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B (memoria completa) | Sin límite | 61,11 | 49,77 | 47,22 | 53,28 |
| Qwen3.5-9B (StreamingLLM) | 640 MB | 49,44 | 30,70 | 37,04 | 38,77 |
| Qwen3.5-9B-DeltaSoftmax | Sin límite | 61,67 | 53,95 | 48,15 | 55,47 |
| Qwen3.5-9B-DeltaSoftmax | 2.048 MB | 62,22 | 51,63 | 49,07 | 54,87 |
| Qwen3.5-9B-DeltaSoftmax | 640 MB | 61,67 | 36,28 | 43,52 | 46,92 |

### RULER (13 tareas, 500 prompts/tarea, lm-eval 0.4.13)

| Configuración | 4K | 8K | 16K | 32K | 64K | 128K |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B (memoria completa) | 96,00 | 96,03 | 94,29 | 94,32 | 94,04 | 94,00 |
| Qwen3.5-9B (StreamingLLM, 640 MB) | 96,00 | 96,13 | 94,31 | 61,42 | 37,61 | 28,25 |
| DeltaSoftmax (2.048 MB) | 95,99 | 96,09 | 94,51 | 94,22 | 92,68 | 78,99 |
| DeltaSoftmax (640 MB) | 95,99 | 96,09 | 94,51 | 82,19 | 72,51 | 68,34 |

Según la model card, a 128K las subtareas single-needle, multi-query, multi-value y variable-tracking mantienen 88–100 % con pool de 640 MB (15,35 % de KV activa) y 99–100 % con 2.048 MB (49,11 % activa); la brecha frente a memoria completa proviene de haystacks aleatorios densos e incompresibles (`niah_multikey_2/3`).

### Ablaciones controladas (pool de 2.048 MB)

| Variante | EvalScope 5 tareas | LB v2 Med | LB v2 Long | LB v2 Global |
|---|---:|---:|---:|---:|
| DeltaSoftmax (RLSE completo) | 78,86 | 51,63 | 49,07 | 54,87 |
| Sin atención del profesor (`λ_attn = 0`) | 79,11 | 41,40 | 43,52 | 49,70 |
| Sin Survival-Time RoPE (reloj de pared) | No disponible | 47,44 | 46,30 | 52,29 |
| Baseline solo GRPO | 79,59 | 46,98 | 46,30 | 52,09 |

## Requisitos de hardware
- Los pesos del módulo Delta-Softmax ocupan 130 MB (33,96 M de parámetros en safetensors); el resto de pesos corresponde al backbone Qwen3.5-9B original.
- Presupuesto de estado KV configurable: 640 MB, 2.048 MB o sin límite. Con 640 MB el modelo sostiene unas 19,9K posiciones por capa de atención completa a 0,0 B/token; con memoria completa el estado a 262K sería de 8.241 MB (frente a 689 MB en DeltaSoftmax).
- No se especifican GPUs concretas en la información disponible. Como referencia de partida, el modelo base de 9B en BF16 exige alrededor de 18 GB solo de pesos, por lo que no cabe en GPUs de consumo de 8–16 GB en BF16; en esos casos haría falta cuantización del backbone, no descrita en la información.
- Un pool de 640–2.048 MB añade poco al consumo total y permite planificar el despliegue en GPUs de 24 GB (gama RTX 4090/RTX 6000), A100 40/80 GB o H100 con múltiples sesiones concurrentes por tarjeta.
- Opciones de despliegue: la librería propietaria `delta-softmax` (runtime Apache-2.0 desde github.com/pgg3/delta-softmax). No se indican adaptaciones a vLLM, llama.cpp, Ollama ni TGI.
- Throughput: la model card indica que la compressión a 640 MB se mantiene dentro del 3,0 % de la velocidad de decodificación; no se publican tokens/s absolutos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | LB v2 Global | RULER 128K | Licencia |
|---|---|---|---:|---:|---:|---|
| Qwen3.5-9B (memoria completa) | Base | 9B | ≥262K | 53,28 (sin límite) | 94,00 | según repo Qwen (no confirmada en esta ficha) |
| Qwen3.5-9B (StreamingLLM, 640 MB) | Método de streaming sobre el base | 9B | Fijado por ventana | 38,77 | 28,25 | según repo Qwen |
| Qwen3.5-9B-DeltaSoftmax (2.048 MB) | Ajuste de atención selectiva | 9B + 33,96M | Hasta 262K | 54,87 | 78,99 | Apache-2.0 |
| Qwen3.5-9B-DeltaSoftmax (640 MB) | Ajuste de atención selectiva | 9B + 33,96M | Hasta 262K | 46,92 | 68,34 | Apache-2.0 |

No se dispone en la información proporcionada de datos sobre otros modelos de atención lineal o híbrida comparables (por ejemplo variantes de tipo Mamba/SSM), por lo que la comparativa se limita al base y a StreamingLLM.

## Limitaciones y advertencias
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la información disponible.
- Alucinación: no se han publicado métricas específicas; el modelo hereda el comportamiento del backbone congelado y el módulo de borrado puede descartar hechos cuando el número de hechos vivos únicos supera el tope físico del pool.
- Degradación por falta de capacidad: con pool de 640 MB, RULER a 128K cae a 68,34 % frente a 94,00 % en memoria completa, y LongBench v2 global baja a 46,92 %; en RULER la brecha aparece sobre todo en haystacks aleatorios densos e incompresibles (`niah_multikey_2/3`).
- Idiomas: no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Licencia: el repositorio se marca como Apache-2.0, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de uso comercial; los términos de la model card no anulan las condiciones del modelo base.
- Dependencia de runtime propietario: el despliegue requiere la librería `delta-softmax`, no integrada en vLLM, llama.cpp, Ollama ni TGI según la información disponible, lo que limita la portabilidad a producción.
- Adopción muy baja: 200 descargas y 2 likes a la fecha de actualización, sin validación externa independiente ni verificación de terceros de los resultados reportados.
- Las cifras de benchmarks son autoinformadas por el autor en BF16; no se han reproducido con evaluaciones adicionales.
- Cuantización: no se han publicado artefactos cuantizados, de modo que el uso en hardware limitado exigiría convertir el backbone con herramientas externas.

## Enlaces
- Hugging Face: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv:2612.20844): https://arxiv.org/abs/2612.20844
- Página interactiva del proyecto: https://papers.guo-ping.com/delta-softmax/
- Repositorio en GitHub: https://github.com/pgg3/delta-softmax
