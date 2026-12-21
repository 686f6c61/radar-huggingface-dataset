# Xerv-AI/Torus-0.3

## Resumen

Torus 0.3 es un modelo de lenguaje de 500,4 millones de parámetros desarrollado por Xerv-AI, entrenado desde cero sobre 12.000 millones de tokens con una ventana de contexto de 2048 tokens. Su rasgo diferencial es una arquitectura de transformer circular: 12 bloques únicos de transformer que se aplican en dos bucles consecutivos, lo que da una profundidad efectiva de 24 capas manteniendo el número de parámetros de un modelo de 12 capas. Incorpora Grouped-Query Attention (GQA), SwiGLU, RMSNorm y RoPE con theta de 50.000.

El modelo introduce dos innovaciones técnicas: un esquema de actualización local de error con bloques desacoplados (`ipc_step`, con factor de amortiguación gamma_x = 0,90) y un calentamiento circular progresivo que arranca con un solo bucle activo durante los primeros 1.800 millones de tokens. Gracias al desacoplamiento de bloques, el modelo puede salir de forma temprana en la primera pasada sin cabezas auxiliares, reduciendo el coste de inferencia en aproximadamente un 31-37 % de los tokens generados.

Es relevante ahora porque explora una vía poco habitual para reducir el coste de inferencia en modelos pequeños: en lugar de aumentar parámetros, reutiliza bloques en bucle y aprovecha la salida temprana. Publica además benchmarks honestos frente a modelos de tamaño y tokens comparables, incluyendo resultados donde versiones anteriores del propio modelo superan a esta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer circular (12 bloques únicos × 2 bucles = 24 capas efectivas), GQA, SwiGLU, RMSNorm, RoPE (theta = 50.000) |
| Parámetros totales | 500.356.864 (500,4 M); capacidad efectiva ~910 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Dimensiones internas: d_model = 1792, n_heads = 28, n_kv_heads = 7 (GQA), d_ff = 4864.

## Arquitectura y entrenamiento

La arquitectura es un transformer circular con 12 bloques únicos de transformer que se recorren dos veces, alcanzando 24 capas efectivas. El mecanismo de aprendizaje, denominado `ipc_step`, desacopla los límites entre bloques (`h.detach().requires_grad_(True)`) y aplica actualizaciones locales de error amortiguadas (gamma_x = 0,90) por bloque. Esto preserva la capacidad de salida temprana en la primera pasada sin necesidad de cabezas auxiliares separadas. El calentamiento circular progresivo usa un bucle activo durante los pasos 1 a 27.465 (1.800 millones de tokens, ~15 % del entrenamiento, a ~97.300 tok/s en una AMD MI300X) y dos bucles activos durante los pasos 27.466 a 183.105 (10.200 millones de tokens, ~85 %, a ~52.500 tok/s en la misma GPU).

El conjunto de datos de preentrenamiento suma 12.000 millones de tokens repartidos en 12 shards: 50 % FineWeb-Edu, 15 % Wikipedia (20231101.en), 15 % Cosmopedia-v2, 10 % CodeParrot-clean y 10 % Project Gutenberg (inglés). Posteriormente se aplicó un ajuste supervisado (SFT) de 600 pasos sobre yahma/alpaca-cleaned con secuencia de 1024, batch de 32, y una pérdida que bajó de 2,6494 a 2,4214.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 2048 tokens.
- Continuación narrativa y de texto expositivo; la model card muestra ejemplos de continuación de narrativa y de texto de física.
- Razonamiento de un solo paso y predicción de tokens en contexto largo (mejor resultado de la familia en LAMBADA).
- Salida temprana (early exit) por bloques en la primera pasada, con umbral de confianza configurable (por ejemplo, conf ≥ 0,35), que acelera la inferencia.
- Capacidad multilingüe: limitada al inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card señala debilidad en razonamiento multi-hop.
- Capacidades especiales: no dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de investigación en arquitecturas circulares: sirve como referencia reproducible (pesos safetensors, licencia Apache 2.0) para estudiar el impacto del desacoplamiento de bloques y la salida temprana en modelos pequeños.
- Generación de texto en entornos con presupuesto de cómputo muy ajustado: con salida temprana a confianza 0,35 rinde 83,0 tok/s en MI300X a batch 1, con un coste de 3.139 kJ por millón de tokens, adecuado para servicios de baja concurrencia y bajo consumo.
- Experimentos de destilación y ajuste fino: al ser un modelo de 500 M con licencia permisiva, puede ajustarse en una sola GPU de gama alta para tareas concretas de generación de texto en inglés.
- Evaluación comparativa de eficiencia energética: la model card publica métricas de potencia media (259 W) y coste por millón de tokens, útil como línea base en estudios de eficiencia de inferencia.
- Generación de continuaciones narrativas cortas: el ejemplo de la model card muestra continuaciones coherentes de prompts literarios dentro de 2048 tokens, aplicable a demos y prototipos editoriales.
- Docencia y divulgación sobre transformers: su tamaño reducido y su estructura circular lo hacen manejable para explicar mecanismos de atención agrupada, RoPE y bucles de bloques en un entorno académico.
- Benchmark de sistemas de inferencia: útil para medir el efecto de la salida temprana en latencia y consumo frente a un modelo denso equivalente.

## Benchmarks y rendimiento

Evaluación con EleutherAI lm-eval 0.4.13 sobre particiones oficiales completas:

| Modelo | Parámetros | Tokens de entrenamiento | WikiText PPL ↓ | WikiText BPB ↓ | LAMBADA Acc ↑ | ARC-Easy acc_norm ↑ | HellaSwag acc_norm ↑ | PIQA acc_norm ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Torus 0.1 (Base) | 128,6 M | 1,05 B | 71,52 | 1,1520 | 17,87 % | 43,06 % | 28,68 % | 59,58 % |
| GPT-2 Small | 124,4 M | ~40 B | 37,79 | 0,9799 | 30,80 % | 39,90 % | 31,23 % | 62,73 % |
| Torus 0.2 (Base) | 360,4 M | 7,21 B | 35,18 | 0,9606 | 30,45 % | 52,74 % | 39,37 % | 66,76 % |
| Torus 0.2 (SFT) | 360,4 M | 7,21 B + SFT | 37,17 | 0,9755 | 29,63 % | 51,56 % | 39,63 % | 66,21 % |
| Torus 0.3 (Base) | 500,4 M | 12,0 B | 46,30 | 1,0347 | 31,30 % | 38,13 % | 29,11 % | 57,78 % |
| Torus 0.3 (SFT) | 500,4 M | 12,0 B + SFT | 47,74 | 1,0429 | 33,94 % | 38,22 % | 29,36 % | 58,11 % |
| Pythia-410M @ step4000 | 405,3 M | ~8,4 B | 39,92 | 0,9947 | 28,55 % | 38,76 % | 29,19 % | 60,77 % |
| GPT-2 Medium | 354,8 M | ~40 B | 27,07 | 0,8899 | 41,45 % | 43,35 % | 39,32 % | 66,16 % |
| OPT-350M | 331,2 M | 180 B | 25,48 | 0,8736 | 46,75 % | 40,28 % | 36,83 % | 64,04 % |

Rendimiento de sistemas (MI300X, amd-smi, batch_size = 1):

| Modelo / modo | Throughput ↑ | Potencia media | Energía / 1M tok ↓ | Coste sin batching ($1,99/h) | Tasa de salida temprana |
|---|---:|---:|---:|---:|---:|
| Torus 0.3 Base (24 capas completas) | 71,2 tok/s | 259,0 W | 3635,2 kJ | $7,76 | 0,0 % |
| Torus 0.3 Base (early-exit, conf ≥ 0,35) | 83,0 tok/s | 260,7 W | 3139,2 kJ | $6,66 | 31,6 % |
| Torus 0.3 SFT (early-exit, conf ≥ 0,35) | 82,7 tok/s | 257,6 W | 3114,6 kJ | $6,68 | 36,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16/bf16 el modelo ocupa aproximadamente 1 GB de pesos (500 M × 2 bytes), más overhead de activaciones y KV-cache; en la práctica cabe en cualquier GPU con 4 GB o más.
- GPU recomendadas: el modelo se entrenó y evaluó en AMD MI300X; para inferencia cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de centro de datos como A100 o H100.
- Cabe en GPU de consumo: sí, dado su tamaño reducido.
- Opciones de despliegue: los pesos están en safetensors; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, por lo que habría que convertirlos o cargarlos con la implementación de referencia del autor.
- Latencia y throughput: 71,2 tok/s (24 capas completas) y 83,0 tok/s (early-exit, conf ≥ 0,35) en MI300X a batch 1; no se publican datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | LAMBADA | ARC-Easy | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Torus 0.3 (SFT) | 500,4 M | 2048 | 12 B + SFT | 33,94 % | 38,22 % | Apache 2.0 | Hugging Face |
| Torus 0.2 (Base) | 360,4 M | no disponible | 7,21 B | 30,45 % | 52,74 % | Apache 2.0 (no confirmado) | Hugging Face |
| Pythia-410M | 405,3 M | 2048 (típico) | ~8,4 B en el paso 4000 | 28,55 % | 38,76 % | Apache 2.0 | Hugging Face |
| GPT-2 Medium | 354,8 M | 1024 | ~40 B | 41,45 % | 43,35 % | MIT | Hugging Face |
| OPT-350M | 331,2 M | 2048 | 180 B | 46,75 % | 40,28 % | OPT-175B License | Hugging Face |

Torus 0.3 supera a Pythia-410M en el punto de entrenamiento comparable en LAMBADA (33,94 % frente a 28,55 %) pero queda por debajo en PIQA (58,11 % frente a 60,77 %). Frente a GPT-2 Medium y OPT-350M, que han visto muchas más tokens, las diferencias son notables en WikiText y LAMBADA.

## Limitaciones y advertencias

- Sesgos: entrenado únicamente en inglés y con mezcla de corpus (incluye 10 % de ficción del siglo XIX de Project Gutenberg), por lo que puede reflejar sesgos de esas fuentes.
- Riesgo de alucinación: la model card reconoce explícitamente que en QA factual zero-shot y en Python algorítmico el checkpoint de 500 M tiende a alucinar (por ejemplo, confunde CO₂ atmosférico con fotosíntesis o devuelve `(arr[0], target)` en lugar de una búsqueda binaria).
- Limitaciones de contexto e idioma: ventana de 2048 tokens y soporte exclusivo de inglés.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; no obstante, la model card advierte que se trate como un modelo de investigación.
- Caveats para producción: el modelo rinde peor que Torus 0.2 en ARC-Easy, HellaSwag, PIQA y WikiText; la model card atribuye esto al límite de profundidad del `ipc_step` con bloques desacoplados y a la dilución del currículo (solo 6.000 millones de tokens de FineWeb-Edu frente a 7.210 millones en 0.2). No se han publicado datos de cuantización ni de soporte en frameworks de despliegue estándar.
- Sin datos de tool calling, agentes ni multimodalidad; no apto para tareas que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.3
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
