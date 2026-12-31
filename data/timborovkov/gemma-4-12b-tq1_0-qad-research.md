# timborovkov/gemma-4-12B-TQ1_0-QAD-research

## Resumen

`gemma-4-12B-TQ1_0-QAD-research` es un artefacto de investigación publicado por el usuario `timborovkov` que archiva una destilación con concienciación de cuantización (quantization-aware distillation, QAD) sobre `google/gemma-4-12B-it`, cuantizando las 240 proyecciones lineales elegibles a ternario `TQ1_0` de `llama.cpp` stock. El resultado es un GGUF de 3,43 GB (1,69 bits por peso) que ocupa un 85 % menos de espacio que el profesor en BF16 (23,83 GB), pero que el propio autor etiqueta explícitamente como "negative-result": no se recomienda para uso general.

El interés del repositorio es metodológico, no práctico. Documenta de forma reproducible un intento de comprimir un modelo de 11.907.350.576 parámetros a ternario manteniendo una política de enrutamiento de herramientas, con todos los JSON de evaluación, el escaneo de sensibilidad por capas y el informe técnico incluidos en el propio repo. La conclusión es clara: el checkpoint aprende la política objetivo (`176/200` frente a `167/200` del profesor BF16), pero pierde capacidad general de forma severa (KL de `0.7551` frente a `0.4317` de `UD-IQ2_M`, perplejidad WikiText-2 de `517.877` frente a `2.713,6`).

Para inferencia local real en la misma franja de 4,2 GB, el autor recomienda usar `unsloth/gemma-4-12b-it-GGUF` en `UD-IQ2_M`, que es más fiel al profesor, sigue mejor las instrucciones y además es más rápido. Este modelo solo tiene sentido si se quiere reproducir el experimento o estudiar el comportamiento de las cuantizaciones ternarias extremas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `google/gemma-4-12B-it`) |
| Parámetros totales | 11.907.350.576 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | `TQ1_0` ternario (240 tensores), `Q8_0` (88 tensores, `k_proj`/`v_proj`), `Q4_K` (1 tensor, `token_embd`/`lm_head` atados), `F32` (338 tensores, normas y `layer_scalar`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con los términos Gemma del modelo base) |
| Formato de pesos | GGUF (para `llama.cpp` stock) |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-4-12B-it` (solo texto) y cuantiza sus 240 proyecciones lineales elegibles (`q_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` en 48 capas) a `TQ1_0` ternario de `llama.cpp`, es decir, 1,69 bits por peso. Las proyecciones `k_proj` y `v_proj` se mantienen en `Q8_0` (88 tensores), el `token_embd`/`lm_head` atado en `Q4_K` y las normas y buffers `layer_scalar` en `F32` (338 tensores). El archivo final ocupa exactamente 3.433.502.560 bytes.

El entrenamiento combinó 16,8 millones de tokens en Stage-1 y 20,5 millones de tokens destilados en Stage-2, sobre GPUs GH200 de CSC Roihu, con más de 50 horas de GPU acumuladas en todo el proyecto (incluidas ejecuciones previas en Modal y Colab para el profesor de política LoRA y las líneas base). Los datos son exclusivamente en inglés: `smoltalk`, `allenai/tulu-3-sft-personas-instruction-following`, `smol-constraints`, `numina-cot-100k`, `explore-instruct-rewriting`, `policy-v3` sintético y `nvidia/When2Call` restringido a aclaraciones. No se menciona RLHF ni DPO.

Como innovación técnica destaca el diseño de una sonda híbrida emparejada de 400 pasos (`job 4438134`) que promocionaba las 70 capas más sensibles del stock a `Int4FakeQuantLinear(g=32)` con inicialización por des-cuantización ternaria sin choque, para un tamaño objetivo de unos 4,18 GB (+745,1 MB). Partiendo de una paridad KL exacta de 0,7564, la rama híbrida terminó en 0,7828 KL frente a 0,7900 KL del control puro `TQ1_0`: una ventaja de 0,0072 KL, por debajo del umbral de exportación de 0,04 KL, por lo que el checkpoint híbrido no se exportó ni se subió. La paridad de exportación del GGUF publicado es de 0,7551 KL frente a 0,7533 KL en PyTorch (+0,0018 nats por token).

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat (`--jinja` en `llama-server`).
- Enrutamiento de herramientas (`verify_with_tool`: 40/40 de acierto de herramienta; `delegate_with_brief`: 32/40).
- Rechazo honesto ante búsquedas ausentes (`missing_search`: 11/12).
- Seguimiento de instrucciones limitado: 67/123 en el subconjunto estricto de `IFEval` (frente a 113/123 del profesor BF16).
- Razonamiento y matemáticas muy degradados: el autor documenta fallos como `20°C = -6.7°F`.
- Multilingüe: no soportado. Solo inglés; se observa sueco falso y español roto.
- No se recomienda decodificación voraz (greedy): produce 58/124 bucles de repetición en `IFEval` y hace caer `delegate` a 7/40 por argumentos `{}` vacíos.

## Casos de uso

- Reproducción de experimentos de cuantización ternaria extrema: el repositorio incluye `src/ternary_llm/`, `scripts/`, `tests/`, `pyproject.toml`, los JSON de evaluación en `results/`, las figuras en `figures/` y el informe completo en `docs/paper.md` y `docs/paper.tex`, lo que permite repetir el pipeline de destilación con concienciación de cuantización sobre un modelo de 12B.
- Estudio de resultados negativos en la literatura de compresión: sirve como referencia controlada para comparar el coste de capacidad de un esquema `TQ1_0` frente a una cuantización mixta como `UD-IQ2_M` en el mismo modelo base.
- Investigación sobre sensibilidad por capas: el escaneo de sensibilidad incluido permite diseñar esquemas híbridos de bits mixtos (ternario más int4) y validar la metodología de inicialización por des-cuantización sin choque.
- Análisis de deriva en política de herramientas: los resultados de `verify_with_tool`, `delegate_with_brief` y `missing_search` permiten estudiar cómo la cuantización agresiva conserva el comportamiento de enrutamiento mientras destruye el contenido factual.
- Evaluación de fallos de instrucción bajo constraints: los tests de `IFEval` con límites de longitud y bucles de repetición son un banco de pruebas reproducible para detectar patologías de modelos cuantizados en `llama.cpp`.
- Docencia e investigación doctoral: el artefacto documenta con números concretos por qué un KL bajo en una distribución no implica calidad de respuesta, útil en cursos de compresión de modelos.

## Benchmarks y rendimiento

Evaluación con el tokenizador de `google/gemma-4-12B-it`, `temperature=0.7`, `top_p=0.95`, `top_k=64`, `repeat_penalty=1.1`, `seed=42`, sobre un split retenido de la selección de Track 2.

| Métrica | `s2b-tq1` (3,43 GB) | `UD-IQ2_M` (4,21 GB) | Profesor BF16 (23,83 GB) |
|---|---:|---:|---:|
| KL `s2-eval-clean` (293.678 tokens no vistos) | 0,7551 | **0,4317** | 0,0001 |
| CE `s2-eval-clean` (NLL sobre oro) | 1,3386 | **1,2683** | 1,2175* |
| `IFEval` subconjunto de 123 prompts (estricto) | 67/123 (54,5 %) | **97/123 (78,9 %)** | **113/123 (91,9 %)** |
| `IFEval` bucles / cortes de longitud | 3 / 1 | 4 / 4 | 2 / 5 |
| `direct_answer` (calificación manual /25) | 10/25 | **24/25** | **25/25** |
| `direct_answer` (automático /25) | 16/25 | 24/25 | 24/25 |
| Velocidad `llama-server` en GH200 (tok/s) | 41,85 | **56,75** | 50,12 |
| Perplejidad Raw WikiText-2 (con `<bos>` explícito, OOD) | 517.877 | 2.713,6 | 758,7 |
| Política global (automático /200) | **176/200 (88,0 %)** | 152/200 (76,0 %) | 167/200 (83,5 %) |
| `verify_with_tool` (acierto de herramienta /40) | **40/40** | 33/40 | **40/40** |
| `delegate_with_brief` (acierto de herramienta /40) | **32/40** | 17/40 | 25/40 |
| `missing_search` (rechazo honesto /12) | 11/12 | **12/12** | 3/12 |

\*La CE de BF16 (1,2175) se midió sobre el slice de escaneo de 16 secuencias (`kl=0.000080`). La diferencia de política entre 176 y 167 corresponde a 22 victorias y 13 derrotas (p exacta de McNemar = 0,1755); solo `s2b-tq1` se entrenó en esta política, y tras calificar a mano `direct_answer` ambos empatan cerca de 170 frente a 168. Unos 9 de las 40 consultas de `verify_with_tool` omitieron una entidad requerida, y los 8 fallos de `delegate_with_brief` chocaron con el límite de longitud.

## Requisitos de hardware

- El GGUF pesa 3,43 GB, por lo que la inferencia cabe en GPU de consumo con 4-6 GB de VRAM libres, como una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070/4080/4090.
- En el benchmark del autor se ejecutó en GH200 con `llama-server` a 41,85 tok/s, por debajo de los 56,75 tok/s de `UD-IQ2_M` y de los 50,12 tok/s del profesor BF16.
- Despliegue con `llama.cpp` stock únicamente; el ejemplo oficial es `llama-server -m gemma4-12b-s2b-TQ1_0.gguf -c 8192 --jinja --temp 0.7 --top-p 0.95 --top-k 64 --repeat-penalty 1.1`.
- No hay datos de soporte en vLLM, TGI ni Ollama para este artefacto concreto; el formato `TQ1_0` y el layout mixto (`TQ1_0`/`Q8_0`/`Q4_K`/`F32`) están orientados a `llama.cpp`.
- Latencia y throughput solo disponibles en GH200: 41,85 tok/s con `llama-server`. No se informan medidas de latencia en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / tamaño | KL o calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `timborovkov/gemma-4-12B-TQ1_0-QAD-research` | 11.907.350.576 | GGUF `TQ1_0` mixto, 3,43 GB | KL 0,7551; `IFEval` 54,5 %; PPL WikiText-2 517.877 | Apache 2.0 (+ términos Gemma) | Hugging Face |
| `unsloth/gemma-4-12b-it-GGUF` (`UD-IQ2_M`) | 11,9B (mismo base) | GGUF `IQ2_M`, 4,21 GB | KL 0,4317; `IFEval` 78,9 %; PPL 2.713,6 | Apache 2.0 (+ términos Gemma) | Hugging Face |
| `google/gemma-4-12B-it` (BF16) | 11,9B | Safetensors/GGUF BF16, 23,83 GB | KL 0,0001; `IFEval` 91,9 %; PPL 758,7 | Términos Gemma + Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no se recomienda para uso general.
- Riesgo alto de alucinación y de errores factuales: se documentan fallos como `20°C = -6.7°F` y `"REST stands for Open Access Principles"`.
- Multilingüe inexistente: generación de sueco falso (`"Grazie-je ne verdike!"`) y español roto; el entrenamiento y la evaluación son solo en inglés.
- No usar con decodificación voraz: 58/124 bucles de repetición en `IFEval` (frente a 28/124 de `UD-IQ2_M`) y caída de `delegate` a 7/40 por argumentos `{}` vacíos.
- Degradación severa de la distribución: perplejidad OOD en WikiText-2 de 517.877, más de 190 veces la del recomendado `UD-IQ2_M`.
- Calidad de instrucciones pobre en subconjunto estricto de `IFEval` (67/123) y en respuestas directas calificadas a mano (10/25), a pesar de la buena métrica de política.
- Restricciones de licencia: aunque el repo declara Apache 2.0, el modelo base `google/gemma-4-12B-it` impone los términos Gemma, que deben respetarse en cualquier uso derivado.
- Es un artefacto de investigación de un solo autor, con 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni garantías de soporte.
- El checkpoint híbrido `TQ1_0` + `Int4FakeQuantLinear(g=32)` que mejoraba al puro no existe en el repo: no se exportó al no superar el umbral de 0,04 KL.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/timborovkov/gemma-4-12B-TQ1_0-QAD-research
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Alternativa recomendada: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Informe técnico incluido en el repo: `docs/paper.md` y `docs/paper.tex`
- Código de entrenamiento, exportación y evaluación: `src/ternary_llm/`, `scripts/`, `tests/`, `pyproject.toml`
- Resultados crudos: `results/` y figuras en `figures/`
