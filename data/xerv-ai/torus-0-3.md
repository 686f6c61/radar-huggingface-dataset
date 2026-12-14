# Xerv-AI/Torus-0.3

## Resumen

Torus 0.3 es un modelo de lenguaje de 500,4 millones de parámetros (590,5 millones contando pesos completos según los metadatos del Hub) desarrollado por Xerv-AI. Se trata de un transformer "circular" con pesos atados: 12 bloques únicos de Transformer que se recorren en dos bucles, dando lugar a 24 capas efectivas. Está preentrenado desde cero sobre 12.000 millones de tokens con una ventana de contexto de 2048 tokens, atención GQA, SwiGLU y RoPE. La propuesta diferencial es la regla de aprendizaje `ipc_step`, que desacopla los límites entre bloques y aplica actualizaciones locales de error amortiguadas, lo que permite salida temprana (early exit) sin cabezas auxiliares.

El modelo se publica bajo licencia Apache 2.0 y está orientado exclusivamente al inglés. Su relevancia radica en explorar una arquitectura alternativa de bajo coste computacional: reutiliza bloques en lugar de apilar capas nuevas, lo que reduce el número de parámetros únicos manteniendo una capacidad efectiva mayor (el autor declara ~910M de capacidad efectiva). Es un modelo de investigación y preentrenamiento, no un asistente de producción.

Los benchmarks publicados por el autor muestran resultados mixtos: mejora a su predecesor Torus 0.2 en LAMBADA (33,94% en la versión SFT frente a 30,45%), pero queda por detrás en ARC-Easy, HellaSwag, PIQA y perplejidad de WikiText. El propio autor atribuye esta caída al límite de profundidad del `ipc_step` y a la dilución del currículum de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer circular con pesos atados, 12 bloques únicos × 2 bucles = 24 capas efectivas; GQA, SwiGLU, RMSNorm, RoPE |
| Parametros totales | 500.356.864 únicos (590.501.632 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE); capacidad efectiva declarada ~910M |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parámetros arquitectónicos adicionales: `d_model = 1792`, `n_heads = 28`, `n_kv_heads = 7` (GQA), `d_ff = 4864`, `RoPE θ = 50.000`.

## Arquitectura y entrenamiento

La arquitectura es un transformer circular: en lugar de apilar 24 bloques independientes, define 12 bloques únicos que se recorren dos veces, compartiendo pesos entre bucles. La regla de aprendizaje `ipc_step` desacopla los límites entre bloques (`h.detach().requires_grad_(True)`) y aplica actualizaciones locales de error amortiguadas con `γ_x = 0.90` por bloque, lo que preserva la capacidad de salida temprana en la primera pasada sin necesidad de cabezas auxiliares separadas. El entrenamiento usa un calentamiento circular progresivo: los primeros 27.465 pasos (1.800 millones de tokens, ~15%) con un solo bucle activo (~97.300 tok/s en 1× AMD MI300X) y los pasos 27.466–183.105 (10.200 millones de tokens, ~85%) con dos bucles (~52.500 tok/s).

El corpus de preentrenamiento suma 12.000 millones de tokens en 12 shards con la siguiente mezcla: 50% FineWeb-Edu, 15% Wikipedia (20231101.en), 15% Cosmopedia-v2, 10% CodeParrot-clean y 10% Project Gutenberg (inglés). Posteriormente se aplica un ajuste supervisado (SFT) de 600 pasos sobre `yahma/alpaca-cleaned` con `seq = 1024`, `batch = 32`, reduciendo la pérdida de 2,6494 a 2,4214. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés: continuación narrativa y de prosa descriptiva con calidad aceptable para su tamaño.
- Continuación de texto técnico: el autor muestra ejemplos de continuación en dominios como física, aunque con errores factuales.
- Salida temprana (early exit): permite abortar el cómputo en la primera pasada cuando la confianza supera un umbral (p. ej. `conf ≥ 0.35`), con tasas de salida temprana del 31,6% (base) y 36,7% (SFT).
- Razonamiento de sentido común limitado: resultados bajos en ARC-Easy, HellaSwag y PIQA.
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el propio autor señala que el `ipc_step` limita el razonamiento multi-hop.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar transformers circulares con pesos atados y reglas de aprendizaje locales (`ipc_step`) frente a transformers apilados convencionales.
- Estudio de salida temprana: permite medir el equilibrio entre calidad y coste energético al activar el early exit con distintos umbrales de confianza, con datos publicados de throughput y energía por millón de tokens.
- Generación de texto creativo en inglés: continuación narrativa y descriptiva (el autor muestra ejemplos de continuación de relatos) adecuada para prototipos de escritura asistida de bajo coste.
- Fine-tuning ligero sobre tareas concretas: al ser un modelo de 500M con licencia Apache 2.0 y pesos safetensors, puede ajustarse en una sola GPU consumer para tareas de clasificación o generación acotada.
- Despliegue en entornos con restricciones energéticas: el early exit reduce el consumo por token (3.139,2 kJ por millón de tokens frente a 3.635,2 kJ en modo completo), útil en inferencia en el borde o en servidores con presupuesto energético ajustado.
- Docencia y experimentación con preentrenamiento: la receta completa (mezcla de datos, calentamiento progresivo, SFT con Alpaca) está documentada y es reproducible a pequeña escala.
- Base para comparativas de escalado: sirve como referencia token-matched frente a Pythia-410M o GPT-2 Medium en estudios de eficiencia de parámetros.

## Benchmarks y rendimiento

Resultados publicados por el autor con `EleutherAI lm-eval==0.4.13` sobre las particiones oficiales completas:

| Modelo | Params | Tokens de entrenamiento | WikiText PPL ↓ | WikiText BPB ↓ | LAMBADA Acc ↑ | ARC-Easy (acc_norm) ↑ | HellaSwag (acc_norm) ↑ | PIQA (acc_norm) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Torus 0.1 (Base) | 128,6M | 1,05B | 71,52 | 1,1520 | 17,87% | 43,06% | 28,68% | 59,58% |
| GPT-2 Small | 124,4M | ~40B | 37,79 | 0,9799 | 30,80% | 39,90% | 31,23% | 62,73% |
| Torus 0.2 (Base) | 360,4M | 7,21B | 35,18 | 0,9606 | 30,45% | 52,74% | 39,37% | 66,76% |
| Torus 0.2 (SFT) | 360,4M | 7,21B + SFT | 37,17 | 0,9755 | 29,63% | 51,56% | 39,63% | 66,21% |
| Torus 0.3 (Base) | 500,4M | 12,0B | 46,30 | 1,0347 | 31,30% | 38,13% | 29,11% | 57,78% |
| Torus 0.3 (SFT) | 500,4M | 12,0B + SFT | 47,74 | 1,0429 | 33,94% | 38,22% | 29,36% | 58,11% |
| Pythia-410M @ step4000 (token-matched) | 405,3M | ~8,4B | 39,92 | 0,9947 | 28,55% | 38,76% | 29,19% | 60,77% |
| GPT-2 Medium | 354,8M | ~40B | 27,07 | 0,8899 | 41,45% | 43,35% | 39,32% | 66,16% |
| OPT-350M | 331,2M | 180B | 25,48 | 0,8736 | 46,75% | 40,28% | 36,83% | 64,04% |

Rendimiento de sistemas y energía (MI300X, `amd-smi`, `batch_size = 1`):

| Modelo / Modo | Throughput ↑ | Potencia media | Energía / 1M tokens ↓ | Coste sin batching ($1,99/h, bs=1) | Tasa de early exit |
|---|---:|---:|---:|---:|---:|
| Torus 0.3 Base (24 capas completas) | 71,2 tok/s | 259,0 W | 3.635,2 kJ | $7,76 | 0,0% |
| Torus 0.3 Base (early exit, conf ≥ 0,35) | 83,0 tok/s | 260,7 W | 3.139,2 kJ | $6,66 | 31,6% |
| Torus 0.3 SFT (early exit, conf ≥ 0,35) | 82,7 tok/s | 257,6 W | 3.114,6 kJ | $6,68 | 36,7% |

## Requisitos de hardware

- VRAM estimada: con 500,4M de parámetros en fp16, el peso ocupa aproximadamente 1,0 GB; en fp32, unos 2,0 GB. El repo completo ocupa 1,2 GB. No se han publicado cifras de VRAM para cuantización.
- GPU recomendadas: el autor reporta entrenamiento e inferencia en 1× AMD MI300X. Para inferencia, cualquier GPU con al menos 4 GB de VRAM en fp16 debería bastar para el modelo completo.
- GPU consumer: sí cabe en GPU consumer. Una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) pueden alojar el modelo en fp16 sin problemas.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI. Los pesos están en safetensors, lo que permite cargarlos con `transformers`. La salida temprana requiere implementación propia, ya que depende de la lógica del `ipc_step`.
- Latencia y throughput: 71,2 tok/s en modo completo y 83,0 tok/s con early exit (conf ≥ 0,35) en 1× AMD MI300X con `batch_size = 1`, según el autor. No hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto | LAMBADA Acc | ARC-Easy | HellaSwag | PIQA | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| Torus 0.3 (SFT) | 500,4M | 2048 | 33,94% | 38,22% | 29,36% | 58,11% | Apache 2.0 |
| Torus 0.2 (SFT) | 360,4M | no disponible | 29,63% | 51,56% | 39,63% | 66,21% | no disponible |
| Pythia-410M @ step4000 | 405,3M | 2048 | 28,55% | 38,76% | 29,19% | 60,77% | Apache 2.0 |
| GPT-2 Medium | 354,8M | 1024 | 41,45% | 43,35% | 39,32% | 66,16% | MIT |
| OPT-350M | 331,2M | 2048 | 46,75% | 40,28% | 36,83% | 64,04% | OPT-175B license |

Torus 0.3 supera a Pythia-410M token-matched en LAMBADA (33,94% frente a 28,55%) y queda ligeramente por debajo en ARC-Easy y HellaSwag, y por debajo en PIQA. Frente a GPT-2 Medium y OPT-350M, que han visto muchas más tokens (40B y 180B respectivamente), Torus 0.3 queda claramente rezagado en todas las métricas de comprensión. Su ventaja es la eficiencia de parámetros y la capacidad de early exit, no el rendimiento bruto.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas de forma fiable.
- Contexto corto: 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Alucinación factual: el propio autor documenta errores en QA factual zero-shot (por ejemplo, confundir el CO₂ atmosférico con la fotosíntesis).
- Código deficiente: en Python algorítmico el modelo devuelve resultados incorrectos (el autor cita un ejemplo de búsqueda binaria mal resuelta). No es apto para generación de código en producción.
- Razonamiento multi-hop limitado: el `ipc_step` con bloques desacoplados y el calentamiento de 1,8B tokens en un solo bucle reducen la agudeza del razonamiento multi-paso.
- Dilución del currículum: solo 6.000 millones de tokens de FineWeb-Edu frente a 7.210 millones en Torus 0.2, lo que explica el peor rendimiento en WikiText y tareas de sentido común.
- Sin datos de sesgos: no se ha publicado ninguna evaluación de sesgos, toxicidad o alineación.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de investigación sin alineación, no se recomienda su despliegue directo en aplicaciones de cara al usuario sin ajuste y filtrado adicionales.
- Sin soporte documentado de tool calling, agentes ni cuantización: cualquier uso en producción requeriría trabajo de ingeniería adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.3
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia (20231101.en): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset SmolLM Corpus (Cosmopedia-v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset CodeParrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset Project Gutenberg: https://huggingface.co/datasets/manu/project_gutenberg
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Framework de evaluación: https://github.com/EleutherAI/lm-evaluation-harness
