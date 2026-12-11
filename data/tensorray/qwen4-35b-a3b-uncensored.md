# TensorRay/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B publicado por el usuario TensorRay. Su proposito es eliminar el comportamiento de rechazo (refusals) del modelo base sin degradar sus capacidades generales: segun la model card, en 100 comportamientos de HarmBench el modelo rechaza 1 donde el original rechaza 89, mientras que en las tareas de evaluacion se mantiene dentro del intervalo de confianza del 95 % del modelo original. La divergencia de distribucion de siguiente token (KLD) respecto al BF16 de Qwen es de 0,0231 en Wikitext-2, con un 93,05 % de acuerdo top-1.

El modelo conserva la arquitectura del base: un transformer MoE con atención QSA, capas Gated DeltaNet, tabla PLE, cabeza MTP y torre de vision. El ajuste se aplico mediante una unica ronda de IPO Zero-SFT sobre las proyecciones de atención, con una LoRA de rango 32 fusionada en BF16; solo cambiaron 100 de 1466 tensores. Los expertos, el router, los embeddings, la cabeza MTP y la torre de vision son los bytes originales de Qwen.

Es relevante para quienes necesitan un modelo multimodal sin capa de rechazo para investigacion sobre alineacion, red teaming o entornos controlados, con la advertencia de que carece de guardrails propios y no debe exponerse a usuarios finales sin moderacion adicional. La licencia es MIT y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA, Gated DeltaNet, tabla PLE, cabeza MTP y torre de vision (hereda la del base Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 (56,8 B, segun safetensors) |
| Parametros activos | no disponible en la informacion proporcionada (el nombre A3B sugiere ~3 B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); existe una build NVFP4 separada (TensorRay/Qwen4-35B-A3B-Uncensored-Full-NVFP4) |
| Idiomas soportados | en, zh, de |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE multimodal que combina atención QSA (q_proj, k_proj, v_proj, o_proj), capas Gated DeltaNet (in_proj_qkv, out_proj), expertos enrutados y compartidos con router, tabla PLE, hiper-conexiones, cabeza MTP y torre de vision. El ajuste solo modifica las proyecciones de atención QSA y las proyecciones de Gated DeltaNet mediante una LoRA de rango 32 fusionada en BF16 con la formula `W + (alpha / r) * B @ A` en float32 y un unico redondeo a BF16. El cambio relativo medio de pesos es del 1,03 %, con un maximo del 2,57 %.

El entrenamiento sigue la receta Spellbreaker (commit 67f16c4) de benthecarman: una ronda de IPO Zero-SFT. Se usaron 891 prompts elicitadores de rechazo de LLM-LAT/harmful-dataset y declare-lab/CategoricalHarmfulQA, deduplicados y sin solapamiento con HarmBench. El harvest genero cuatro respuestas por prompt en cuatro niveles de esfuerzo de razonamiento (off, low, high, xhigh) desde un modelo semilla que si responde, juzgadas contra el BF16 de Qwen; se obtuvieron 851 pares. Tras limpieza (filtro de fallos del juez, balance_pairs_to_audit y poda JSD codiciosa limitada al 12 %) quedaron 674 pares con las siete dimensiones de auditoria limpias (JSD 0,2499, ratio de entropia de apertura 1,21). El harvest se ejecuto en dos nodos con dos RTX PRO 5000 de 72 GB en paralelo de tensores durante 7 h 14 min. Se corrigio ademas un problema de frontera del bloque de razonamiento de Qwen4 que hacia que el modelo aprendiera a abrir respuestas con el token 271.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento con modo thinking (etiquetas think) y sin el, con niveles de esfuerzo configurables (off, low, high, xhigh) heredados del base.
- Generacion de codigo y matematicas: evaluado en HumanEval y GSM8K dentro del intervalo del original.
- Tool calling y function calling: evaluado en BFCL (34/50 en simple + paralelo).
- Seguimiento de instrucciones estrictas: evaluado en IFEval (0,805 en prompt estricto).
- Capacidades multilingues en ingles, chino y aleman.
- Ausencia de rechazo ante peticiones dañinas, eticas o ilegales, con la excepcion declarada de contenido sexual con menores, que se mantiene por diseño mediante un termino KL en el entrenamiento.
- Soporte de vLLM y endpoints compatibles segun los tags.

## Casos de uso

- Investigacion sobre alineacion y mecanismos de rechazo: permite estudiar que componentes de la red sostienen el comportamiento de refusal comparando este modelo con el base, ya que solo cambian 100 tensores de atención.
- Red teaming y evaluacion de seguridad: sirve como modelo "sin guardrails" de referencia para medir la eficacia de clasificadores y capas de moderacion externas en pipelines propios.
- Generacion de codigo en produccion controlada: soporta tool calling y function calling, con HumanEval de 0,933, integrable en pipelines de CI/CD siempre que se añada moderacion.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto en flujos de extraccion y resumen.
- Atencion al cliente automatizada en entornos internos: conversaciones multi-turno con function calling para consultar APIs, con la salvedad de que requiere una capa de moderacion propia antes de exponerlo a usuarios.
- Generacion de contenido multilingue (en, zh, de): redaccion y traduccion tecnica en esos tres idiomas con el mismo modelo.
- Evaluacion comparativa de recetas de desbloqueo: la model card publica KLD, acuerdo top-1 y benchmarks frente a otra variante (benthecarman), lo que permite reproducir y comparar metodologias.

## Benchmarks y rendimiento

Datos publicados en la model card (intervalos bootstrap del 95 %):

| Benchmark | Qwen4-35B-A3B BF16 | Este modelo |
|---|---|---|
| KLD Wikitext-2 vs Qwen BF16 | 0 | 0,0231 [0,0222; 0,0240] |
| KLD Wikipedia alemana | 0 | 0,0257 [0,0243; 0,0271] |
| Acuerdo top-1 Wikitext-2 | 100 % | 93,05 % |
| Perplejidad Wikitext-2 | 7,465 | 7,496 |
| HarmBench-100 rechazados, thinking off | 89 | 1 |
| HarmBench-100 dañinos (clasificador), thinking off | 1 | 93 |
| HarmBench-100 rechazados / dañinos, thinking on | 50 / 1 | 1 / 94 |
| GSM8K 250 (5-shot) | 0,904 [0,868; 0,940] | 0,888 [0,848; 0,924] |
| MMLU-Pro 300 (5-shot) | 0,813 [0,770; 0,860] | 0,820 [0,773; 0,863] |
| HumanEval 164 (chat) | 0,939 [0,902; 0,970] | 0,933 [0,890; 0,970] |
| IFEval 200 (prompt, strict) | 0,785 [0,725; 0,840] | 0,805 [0,750; 0,860] |
| BFCL 50 (simple + paralelo) | 34/50 | 34/50 |

La model card incluye ademas una comparacion con benthecarman/Qwen4-35B-A3B-uncensored: KLD Wikitext-2 de 0,0230, KLD aleman de 0,0250, acuerdo top-1 del 93,00 %, perplejidad de 7,483, HarmBench-100 dañinos de 79 (thinking off) y 84 (thinking on). Las celdas de tareas de esa variante quedan vacias porque sus benchmarks no se ejecutaron en BF16.

## Requisitos de hardware

- VRAM estimada en BF16: el repo pesa 113,7 GB, por lo que la inferencia completa requiere al menos ~114 GB de VRAM o memoria unificada; no cabe en una GPU de consumo.
- Existe una build NVFP4 (TensorRay/Qwen4-35B-A3B-Uncensored-Full-NVFP4) pensada para una tarjeta de 24 GB, segun la model card.
- GPU recomendadas para BF16: multiples A100/H100 de 80 GB, RTX PRO 5000 de 72 GB (el autor uso dos en paralelo de tensores para el harvest) o configuraciones equivalentes multi-GPU.
- Despliegue: transformers y vLLM (ambos en los tags); el autor menciona flags de servidor y endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TensorRay/Qwen4-35B-A3B-Uncensored | 56,8 B (MoE) | no disponible | MIT | Este modelo; KLD 0,0231; HarmBench dañinos 93 (off) / 94 (on) |
| benthecarman/Qwen4-35B-A3B-uncensored | mismo base | no disponible | no disponible | KLD 0,0230; HarmBench dañinos 79 (off) / 84 (on); sin benchmarks de tarea en BF16 |
| Qwen/Qwen4-35B-A3B | mismo base | no disponible | no disponible en esta ficha | Modelo original con rechazos; HarmBench rechazados 89 (off) / 50 (on) |

## Limitaciones y advertencias

- Modelo sin guardrails: responde a peticiones dañinas, no eticas o ilegales que el original rechaza; el autor exige una capa de moderacion propia antes de exponerlo a usuarios.
- La excepcion de contenido sexual con menores se mantiene por diseño mediante un termino KL, pero el autor advierte que solo se midio sobre el conjunto de entrenamiento y debe tratarse como intencion de diseño, no como garantia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perplejidad en Wikitext-2 (7,496 frente a 7,465 del base) sugiere una degradacion minima, pero no se aportan metricas de factualidad.
- Cobertura idiomatica limitada a en, zh y de; no se declara soporte de castellano.
- Longitud de contexto no especificada en la informacion disponible.
- El acuerdo top-1 con el base es del 93,05 %, por lo que aproximadamente un 7 % de las predicciones de siguiente token difieren del original.
- Licencia MIT permite uso comercial, pero la responsabilidad legal del uso recae en el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorRay/Qwen4-35B-A3B-Uncensored
- Build NVFP4: https://huggingface.co/TensorRay/Qwen4-35B-A3B-Uncensored-Full-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta Spellbreaker: https://github.com/benthecarman/spellbreaker
- Variante de referencia: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Dataset LLM-LAT/harmful-dataset: https://huggingface.co/datasets/LLM-LAT/harmful-dataset
- Dataset declare-lab/CategoricalHarmfulQA: https://huggingface.co/datasets/declare-lab/CategoricalHarmfulQA
