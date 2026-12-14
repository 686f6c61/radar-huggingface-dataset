# SJTU-DAI-Sys/Qwen3.8-27B-DFlux

## Resumen

Qwen3.8-27B-DFlux es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por SJTU-DAI-Sys y entrenado con el framework LEGOSpec. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo Qwen/Qwen3.8-27B verifica despues mediante rejection sampling, acelerando asi la inferencia sin alterar la distribucion de salida del modelo grande.

La arquitectura DFlux combina un backbone hibrido SWA-GQA (4 capas de sliding-window attention seguidas de 1 capa de GQA full-attention) con una convolucion agrupada de bloque local, un modulo R-Corrector que aplica correcciones residuales predecesor-sucesor sobre los 16 candidatos principales y una supervision jerarquica que optimiza directamente la longitud de aceptacion a nivel de bloque.

El checkpoint publicado es la version original entrenada solo con texto, antes del fine-tuning multimodal posterior. Con 1.976.833.280 parametros de pesos y un repositorio de 7.9 GB, esta pensado para equipos que ya sirven Qwen3.8-27B y quieren reducir la latencia de decodificacion en produccion sin reentrenar el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA (4 capas SWA + 1 capa GQA full-attention) con convolucion agrupada de bloque local, R-Corrector y supervision jerarquica |
| Parametros totales | 1.976.833.280 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor nominal; evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de carga) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo objetivo | Qwen/Qwen3.8-27B (obligatorio para embeddings compartidos, cabeza de salida y verificacion) |
| Framework de entrenamiento | LEGOSpec |
| Tamano del repositorio | 7.9 GB |
| Descargas en el Hub | 242 |

## Arquitectura y entrenamiento

DFlux es un draft model diseñado para decodificacion especulativa por bloques. El backbone alterna capas de sliding-window attention con capas de GQA full-attention en una proporcion 4:1, y cada capa incorpora una convolucion agrupada de bloque local que preserva dependencias dentro del bloque tanto en contextos cortos como largos, acotando el crecimiento del KV cache historico. Sobre la cabeza del modelo, el R-Corrector calcula correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos principales, manteniendo los logits base de vocabulario completo para preservar la distribucion exacta del modelo objetivo bajo rejection sampling. La supervision es jerarquica: el backbone se entrena con forward KL para cobertura de candidatos y la salida final con la perdida D-PAL para optimizar directamente la longitud de aceptacion a nivel de bloque.

El entrenamiento uso 1,45 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2, 200K de WildChat, 150K de LLaVA-Instruct-150K y 20K de EST-VQA (estas dos ultimas multimodales). Los prompts se conservaron y las respuestas se regeneraron con Qwen/Qwen3.8-27B a temperatura 1, mezclando esfuerzo de razonamiento medio y alto. Se entreno en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa por bloques sobre Qwen3.8-27B.
- Aceleracion de inferencia con preservacion exacta de la distribucion del modelo objetivo gracias al rejection sampling y los logits base de vocabulario completo.
- Cobertura de dominios diversos: conversacion general (Alpaca, MT-Bench), matematicas (GSM8K, MATH-500), codigo (HumanEval, MBPP, LiveCodeBench) y contexto largo (LongBench-v2 MD-QA, SD-QA, L-ICL, SWE-bench).
- Soporte de razonamiento con esfuerzo configurable (medium y high) en el modelo objetivo durante la generacion de datos de entrenamiento.
- Capacidad multimodal latente: el checkpoint incluye muestras de LLaVA-Instruct y EST-VQA, aunque esta version es previa al fine-tuning multimodal.
- No es un modelo autonomo: no soporta tool calling, agentes ni generacion independiente sin el modelo objetivo.

## Casos de uso

- Aceleracion de serving de Qwen3.8-27B: desplegar el draft junto al modelo objetivo en SGLang para reducir la latencia por token en produccion manteniendo la calidad intacta, ya que la verificacion garantiza la distribucion original.
- Reduccion de coste en inferencia a gran escala: al aumentar la longitud de aceptacion (hasta 6.71 en GSM8K con bloque 8), se reducen las llamadas al modelo grande por token generado, bajando el coste computacional en cargas de alto volumen.
- Generacion de codigo asistida: con longitudes de aceptacion de 6.35 en HumanEval y 5.66 en MBPP, es adecuado para pipelines de autocompletado y generacion de codigo donde la latencia importa.
- Razonamiento matematico interactivo: los valores de aceptacion en GSM8K (6.71) y MATH-500 (5.45) lo hacen util en entornos de tutoria o resolucion de problemas con respuesta en tiempo real.
- Procesamiento de documentos largos: los resultados en LongBench-v2 con entradas de 32K-64K tokens (MD-QA 4.20, L-ICL 4.62) permiten acelerar tareas de QA sobre documentos extensos y recuperacion aumentada.
- Agentes de codigo sobre repositorios: la aceptacion de 4.94 en SWE-bench con contextos de 32K-64K indica utilidad en tareas de ingenieria de software con contexto de repositorio.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia para investigadores que comparan DFlux frente a MTP en configuraciones 3-1-4 y 7-1-8.

## Benchmarks y rendimiento

Longitud de aceptacion (τ) con tamano de bloque 8, longitud maxima de generacion 4096 tokens, reasoning_effort=medium y rejection sampling. Los benchmarks de contexto largo usan entradas de 32K-64K tokens.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | HumanEval | MBPP | LCB | MD-QA | SD-QA | L-ICL | SWE | MMBench(en) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MTP 314 | 2.58 | 2.76 | 3.55 | 3.09 | 3.53 | 3.30 | 2.67 | 3.08 | 3.04 | 3.21 | 3.33 | 2.60 |
| MTP 718 | 3.01 | 3.41 | 5.57 | 4.30 | 5.51 | 4.72 | 3.18 | 4.02 | 4.00 | 4.37 | 4.97 | 3.14 |
| DFlux | 3.61 | 4.04 | 6.71 | 5.45 | 6.35 | 5.66 | 3.91 | 4.20 | 4.18 | 4.62 | 4.94 | 3.81 |

DFlux supera a MTP en la configuracion estandar 3-1-4 en todos los benchmarks y logra longitudes de aceptacion mayores que la configuracion 7-1-8 en la mayoria de ellos con el mismo presupuesto de tokens de draft. No se han publicado resultados de benchmarks de calidad generativa del modelo objetivo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 3.95 GB en bfloat16 (1.976.833.280 parametros x 2 bytes); en fp16 seria similar. El repositorio de 7.9 GB probablemente incluye pesos en otros formatos o checkpoints adicionales.
- El draft debe convivir en memoria con Qwen3.8-27B, que domina los requisitos de VRAM; el draft anade una fraccion pequena.
- GPU recomendadas: el entrenamiento uso 16 NVIDIA H800. Para inferencia, cualquier GPU con capacidad suficiente para el modelo objetivo mas el draft; el draft por si solo cabe en GPU de consumo (RTX 4090, 24 GB) en bfloat16.
- Despliegue: el autor remite al repositorio LEGOSpec para scripts de serving con SGLang y evaluacion. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; la mejora se expresa como longitud de aceptacion (τ), que en GSM8K alcanza 6.71 frente a 5.57 de MTP 718.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceptacion GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlux (este) | Draft especulativo DFlux | 1.976.833.280 | evaluado 32K-64K | 6.71 | no disponible | Hugging Face, 242 descargas |
| MTP 314 | Multi-token prediction, 3-1-4 | no disponible | no disponible | 3.55 | no disponible | Referencia en el paper |
| MTP 718 | Multi-token prediction, 7-1-8 | no disponible | no disponible | 5.57 | no disponible | Referencia en el paper |

No se dispone de datos de otros draft models comparables (EAGLE, Medusa u otros) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen3.8-27B para embeddings compartidos, cabeza de salida y verificacion; no puede usarse de forma independiente.
- Esta version es previa al fine-tuning multimodal; las capacidades de vision no estan confirmadas en este checkpoint pese a incluir datos multimodales en el entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no documentados; el rendimiento multilingue no esta evaluado.
- Longitud de contexto nominal no especificada; solo se documentan evaluaciones con entradas de 32K-64K tokens.
- Los benchmarks reportados miden longitud de aceptacion, no calidad generativa; la calidad final depende del modelo objetivo.
- Riesgo de sesgos y alucinacion heredado del modelo objetivo y de los datasets de entrenamiento (WildChat, Open-PerfectBlend, Nemotron), no caracterizado en la model card.
- Dependencia del framework LEGOSpec y de SGLang para el serving; no hay soporte documentado en otros runtimes.
- El checkpoint esta entrenado con respuestas regeneradas por Qwen3.8-27B a temperatura 1 con esfuerzo medio y alto; puede degradarse con otros ajustes de decoding.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen3.8-27B-DFlux
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Dataset EST-VQA: https://github.com/xinke-wang/EST-VQA
