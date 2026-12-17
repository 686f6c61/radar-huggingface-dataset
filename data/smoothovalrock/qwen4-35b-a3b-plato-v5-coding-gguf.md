# smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5-Coding-GGUF es una cuantización GGUF publicada por el usuario smoothovalrock a partir de un fine-tune del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parámetros totales (etiquetado comercialmente como 35B-A3B, es decir, aproximadamente 3B parámetros activos por token). El fine-tune, denominado Plato v5, destila capacidades de coding y tool calling paralelo desde DeepSeek-V4.1-Flash-1214 sobre el modelo base, con el objetivo declarado de reducir el exceso de tokens dentro de las etiquetas think y acelerar las respuestas entre 1,4× y 2,1×.

El modelo está orientado a agentes locales de programación (OpenCode, Cline, Roo Code, LM Studio) y prioriza la eficiencia en tokens: según el autor, reduce entre un 28 % y un 53 % el gasto de tokens en tareas de razonamiento y tool calling respecto al modelo base. El repositorio contiene múltiples niveles de cuantización (UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS) con shards raíz pensados para carga directa en llama.cpp y LM Studio, más un segundo shard de 10,73 GiB correspondiente a una tabla PLE (n-gram) en IQ4_NL que se delega a RAM del sistema.

La relevancia práctica reside en que permite ejecutar un MoE de ~56B parámetros totales con ~3B activos en GPUs de consumo (desde 24 GB hasta configuraciones híbridas GPU/CPU de 8 GB de VRAM) manteniendo tool calling paralelo y formato estricto, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tabla PLE (per-layer token embedding) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B (denominación 35B-A3B) |
| Longitud de contexto | 65.536 tokens (configuración de ejemplo con `-c 65536`; no se especifica el máximo nativo) |
| Tipos de cuantizacion | UD-Q4_K_M, UD-IQ4_XS, GSQ-RCO-Q3_K, UD-IQ2_XXS, IQ4_NL (shard PLE); matrices troncales en Q8_0/Q6_K y routers MoE en FP32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (shards `00001-of-00002` + `00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Qwen/Qwen4-35B-A3B mediante fine-tune. La cuantización GGUF modifica únicamente 410 matrices densas del tronco (en Q8_0/Q6_K) y 40 routers MoE (en FP32), sin tocar los expertos enrutados cuantizados, lo que según el autor evita pérdida por re-cuantización de expertos. Incluye una tabla PLE (per-layer token embedding) de 10,73 GiB en IQ4_NL que se carga en RAM del sistema mediante `-ot per_layer_token_embd=CPU`.

El entrenamiento del fine-tune Plato v5 se describe como una destilación de capacidades de coding y tool calling paralelo desde DeepSeek-V4.1-Flash-1214 hacia el modelo base. El autor reporta una reducción del 28 %–53 % en tokens de razonamiento (etiquetas think) y una mejora de 1,4×–2,1× en velocidad de respuesta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización GSQ-RCO-Q3_K se atribuye a ISTA-DASLab como esquema de precisión mixta.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think), optimizado para reducir el gasto de tokens en dicho modo.
- Generación de código en múltiples lenguajes, incluyendo Python y Verilog (evaluado en VerilogEval para spec-to-RTL).
- Tool calling y function calling, con soporte específico de tool calling paralelo (evaluado en BFCL).
- Cumplimiento estricto de formato e instrucciones (evaluado en IFEval).
- Flujos agénticos multi-paso orientados a entornos de programación (OpenCode, Cline, Roo Code).
- Razonamiento eficiente en tokens ("efficient-thinking", "token-efficient").
- Capacidades multilingües limitadas al inglés según la model card.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente de programación local en IDE: el modelo se integra en OpenCode, Cline o Roo Code mediante `llama-server` con `--jinja`, gestionando tool calling paralelo y cumplimiento de formato para editar ficheros y ejecutar comandos.
- Generación de código Python con tests unitarios: en tareas tipo BigCodeBench-Hard, el modelo completa soluciones verificadas con menos tokens que el base (329 frente a 1.636 en el ejemplo del autor), lo que reduce el tiempo de espera en bucles de iteración.
- Diseño de hardware (spec-to-RTL): generación de Verilog a partir de especificaciones, evaluada en VerilogEval con 85,9 % de éxito y un 39 % menos de tokens que el base.
- Agentes autónomos de múltiples pasos: el soporte de tool calling paralelo (89,1 % en BFCL) permite orquestar varias llamadas a herramientas por turno en pipelines de automatización.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: usando UD-Q4_K_M (22,0 GiB) en RTX 3090/4090/5090 o RX 7900 XTX, con contexto de 64K y KV cache en q8_0.
- Despliegue híbrido en portátiles de 8 GB de VRAM: con GSQ-RCO-Q3_K y `--n-cpu-moe 99`, la atención reside en GPU y los expertos en RAM del sistema, permitiendo uso en equipos con 32–48 GB de RAM.
- Evaluación comparativa de eficiencia de razonamiento: el conjunto de 384 tareas held-out del autor permite medir el impacto de la destilación en tokens y precisión.

## Benchmarks y rendimiento

| Benchmark | Modelo base (stock) | Plato v5 | Variación |
|---|---:|---:|---|
| BFCL Parallel Tool Calling | 76,6 % | 89,1 % | -16 % tokens |
| IFEval Strict Formatting | 95,3 % | 100,0 % | -47 % tokens (1,9× más rápido) |
| BigCodeBench-Hard | 20,3 % | 21,9 % | -53 % tokens en solves emparejados (2,1× más rápido, 0 truncamientos) |
| VerilogEval Spec-to-RTL | 82,8 % | 85,9 % | -39 % tokens (1,6× más rápido) |
| LiveCodeBench v6 | 10,9 % | 18,8 % | +71 % relativo |
| Overall (384 tareas held-out) | 62,24 % | 67,19 % | +19 solves netos, McNemar p = 0,00794, -27,5 % tokens |

Ejemplo de latencia del autor (BigCodeBench-Hard #53, mismo hardware a 30 tok/s): el modelo base consume 1.636 tokens (54,5 s) y Plato v5 consume 329 tokens (11,0 s), una mejora de 5,0× en tiempo de finalización. No se especifica la GPU utilizada en dichas mediciones.

## Requisitos de hardware

- VRAM por cuantización (shard principal, según la tabla del autor): UD-Q4_K_M 22,0 GiB; UD-IQ4_XS 19,1 GiB; GSQ-RCO-Q3_K 15,5 GiB; UD-IQ2_XXS 11,1 GiB.
- Shard adicional obligatorio: 10,73 GiB de tabla PLE en IQ4_NL, que puede cargarse en RAM del sistema con `-ot per_layer_token_embd=CPU` o reutilizarse de otra cuantización Unsloth con `--ple`.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, RX 7900 XTX para UD-Q4_K_M; RTX 4080, 4070 Ti Super, 5070 Ti para GSQ-RCO-Q3_K; Mac con 36 GB o más para UD-Q4_K_M.
- Configuración híbrida: GSQ-RCO-Q3_K con `--n-cpu-moe 99` ocupa ~3,5 GiB de VRAM y requiere 32–48 GB de RAM del sistema, apta para portátiles con 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio (detección automática de los GGUF en raíz), endpoints compatibles con la API de OpenAI.
- Ejemplo de servidor: `llama-server -m <shard 00001> -ot per_layer_token_embd=CPU -c 65536 -ngl 999 --jinja --cache-type-k q8_0 --cache-type-v q8_0`.
- Throughput de referencia: 30 tok/s en el hardware del autor para la comparativa de latencia; el bundle `.q4iq` del repositorio canónico se anuncia a 525 tok/s (no se detalla hardware ni cuantización).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, stock) | 56,4B | ~3B | no disponible | apache-2.0 | Referencia de comparación; 62,24 % overall en las 384 tareas del autor |
| Qwen4-35B-A3B-Plato-v5 (este) | 56,4B | ~3B | 65.536 (config. ejemplo) | apache-2.0 | 67,19 % overall, -27,5 % tokens |
| Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored | 56,4B | ~3B | no disponible | apache-2.0 | Variante sin censura del mismo autor |
| Cuantizaciones Unsloth (Q8_0, UD-Q6_K, UD-Q4_K_XL) | 56,4B | ~3B | no disponible | apache-2.0 | Compatibles con el parche de 1,61 GiB del autor |

No se dispone de comparaciones con modelos de terceros (por ejemplo, otras familias MoE de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: no se reportan tasas de alucinación ni evaluaciones de factualidad; el modelo es un fine-tune para código y agentes, no un modelo de conocimiento general validado.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- El fine-tune se basa en destilación de un modelo de terceros (DeepSeek-V4.1-Flash-1214); las condiciones de uso de los datos destilados no se detallan, aunque la licencia publicada es Apache 2.0.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo en punto flotante; el autor afirma que los expertos enrutados no se re-cuantizan, pero no se publican evaluaciones por nivel de cuantización.
- La tabla PLE de 10,73 GiB debe residir en RAM o GPU; ignorarla o no pasar `--ple`/`-ot` puede impedir la carga o degradar el rendimiento.
- El contexto máximo nativo no está documentado; el valor de 65.536 tokens corresponde a la configuración de ejemplo, no a un límite verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados reportados por el autor.
- Las métricas de benchmarks provienen exclusivamente del autor del modelo y no han sido replicadas por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Repositorio canónico (deltas y reportes): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Variante sin censura: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Colección Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Código en GitHub: https://github.com/Clifford-Swartz/platos-key
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
