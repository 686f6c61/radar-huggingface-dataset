# rwb-ai/BerryLM-OS

## Resumen

BerryLM-OS es un modelo de lenguaje de tipo híbrido MoE desarrollado por rwb-ai, disenado especificamente para ruso e ingles. Combina 40 capas de decodificador con un patron de tres capas de atencion lineal (KDA, con compuertas de olvido) seguidas de una capa de atencion completa, ademas de una FFN MoE dispersa con 128 expertos enrutados (top-8) mas un experto compartido. Con aproximadamente 3.2B parametros activos sobre 18.3B totales, ofrece una ventana de contexto de 256k tokens y un vocabulario byte-level BPE de 180 224 entradas.

El modelo incorpora dos innovaciones tecnicas destacables: Gated Block AttnRes, un mecanismo de mezcla de profundidad que inyecta en cada capa las representaciones residuales comprometidas en fronteras de bloque (cada bloque agrupa 8 capas), y KDA forget gates sobre las capas de atencion lineal, que permiten al modelo olvidar selectivamente informacion en el estado recurrente. Dispone de modo de razonamiento (thinking) activado por defecto, con etiquetas think que separan el razonamiento de la respuesta final.

Su relevancia actual radica en la combinacion de contexto ultralargo (256k), eficiencia computacional gracias a la atencion lineal mayoritaria y un modo thinking integrado, todo bajo licencia Apache 2.0. Esta orientado a cargas de trabajo en ruso e ingles que requieren razonamiento multi-paso, tool calling y conversaciones de contexto extenso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal KDA (3 de cada 4 capas) y atencion completa (1 de cada 4), MoE dispersa, Gated Block AttnRes |
| Parametros totales | 18 286 907 072 (~18.3B) |
| Parametros activos | ~3.2B |
| Longitud de contexto | 256 000 tokens |
| Tipos de cuantizacion | bf16 (original), FP8 block-wise (variante oficial), GGUF Q6_K y Q4_K_M (variante oficial) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), FP8, GGUF |
| Vocabulario | 180 224 tokens, byte-level BPE |
| Capas | 40 (5 bloques de 8) |
| Expertos MoE | 128 enrutados (top-8) + 1 compartido |
| Tamano del repo | 36.6 GB |

## Arquitectura y entrenamiento

La pila consta de 40 capas organizadas en 5 bloques de 8. Cada capa aplica primero Gated Block AttnRes, que mezcla en el flujo residual las representaciones comprometidas en las fronteras de bloque anteriores; despues ejecuta su mezclador de tokens y una FFN MoE dispersa. El mezclador de tokens alterna tres capas de atencion lineal KDA (con compuertas de olvido) por cada capa de atencion completa. La FFN MoE cuenta con 128 expertos enrutados, de los cuales se activan 8 por token, mas un experto compartido siempre activo. El vocabulario byte-level BPE de 180 224 entradas esta optimizado para ruso e ingles.

El modelo soporta modo thinking con etiquetas think que separan el razonamiento de la respuesta. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles. La implementacion requiere transformers 5.16.1 y `trust_remote_code=True`; los kernels Triton de las capas de atencion lineal se activan instalando `flash-linear-attention`, y `causal-conv1d` se detecta si esta presente.

## Capacidades

- Generacion de texto conversacional en ruso e ingles con contexto de hasta 256k tokens.
- Razonamiento multi-paso mediante modo thinking activado por defecto (etiquetas think), desactivable con `enable_thinking=False`.
- Tool calling y function calling nativos, con parsers dedicados (`--tool-call-parser berrylm`) en vLLM y SGLang.
- Soporte de agentes y razonamiento multi-paso con eleccion automatica de herramientas (`--enable-auto-tool-choice`).
- Capacidades matematicas y de razonamiento evaluadas en GSM8K, MATH-500 y MGSM ru.
- Comprension de contexto largo evaluada en RULER 32k, 64k y 128k, y AA-LCR.
- Traduccion en→ru evaluada en WMT24++.
- Capacidades multilingues limitadas a ruso e ingles.
- Separacion del razonamiento en los campos `reasoning` / `reasoning_content` de la respuesta compatible con OpenAI.

## Casos de uso

- Atencion al cliente automatizada en ruso: el modelo gestiona conversaciones multi-turno con contexto de hasta 256k tokens, adecuado para historiales largos de incidencias y bases de conocimiento extensas.
- Generacion de codigo en produccion: el soporte nativo de tool calling y el parser dedicado permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de parches y llamadas a herramientas externas.
- Agentes autonomos multi-paso: la combinacion de modo thinking y auto tool choice lo hace apto para orquestar tareas que requieren planificacion y ejecucion de acciones encadenadas.
- Analisis de documentos largos en ruso: con 256k de contexto y atencion lineal mayoritaria, procesa contratos, informes o expedientes completos con coste de KV cache reducido (unos 20 KB por token solo en las capas de atencion completa).
- Traduccion y localizacion en→ru: evaluado en WMT24++, util para pipelines de traduccion tecnica con control de terminologia.
- Razonamiento matematico asistido: modo thinking para resolver problemas de GSM8K y MATH-500, con temperatura recomendada de 0.8 y top_p 0.95.
- Despliegue en hardware de 48 GB: medido con `--max-model-len 32768 --max-num-seqs 64` bajo un limite de 46 GiB, viable para servicios de inferencia en tarjetas de gama profesional.

## Benchmarks y rendimiento

La model card reporta una evaluacion agregada sobre 25 puntuaciones (media no ponderada) dividida en dos grupos: 12 benchmarks sin thinking (MMLU-ProX, AA-LCR, WMT24++ en→ru, LIBRA, RULER 32k, RULER 64k, RULER 128k, GSM8K, MATH-500, MGSM ru, WikiWebFacts, HardMultiQA) y 13 con thinking. Los valores numericos concretos no se incluyen en la informacion disponible; solo se presenta un grafico Pareto de puntuacion media frente a parametros activos. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos bf16: 34 GiB.
- KV cache de las capas de atencion completa: ~20 KB por token (5 GiB para los 256k completos).
- Estado de atencion lineal: 60 MiB por secuencia en ejecucion.
- GPU de 80 GB (A100, H100): los comandos de servicio de la model card funcionan tal cual.
- GPU de 48 GB: medido con `--max-model-len 32768 --max-num-seqs 64` bajo un limite de 46 GiB, arranca y sirve.
- GPU consumer: no se confirma soporte en tarjetas de 24 GB o menos con contexto completo; requeriria reducir `--max-num-seqs` y `--max-model-len`, o usar las variantes FP8 (17.8 GiB) o GGUF Q4_K_M.
- Despliegue: vLLM (requiere el PR #57384 hasta su merge), SGLang (requiere el PR #55435), llama.cpp (soporte propuesto en el PR #30234, no mergeado), transformers 5.16.1.
- vLLM reserva un bloque de estado por slot de `--max-num-seqs` (1024 por defecto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| BerryLM-OS | 18.3B | ~3.2B | 256k | Apache 2.0 | ru, en |
| Alternativas de ~18B densas | ~18B | ~18B | variable | variable | variable |
| Alternativas MoE ~20B | ~20B | variable | variable | variable | variable |

No se dispone de datos de benchmarks comparativos con modelos concretos en la informacion proporcionada; la comparativa cuantitativa con alternativas figura como no disponible.

## Limitaciones y advertencias

- Idiomas limitados a ruso e ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos generativos; no se reportan tasas especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El modo thinking esta activado por defecto y consume tokens adicionales; para respuestas directas debe pasarse `enable_thinking=False`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo.
- vLLM y SGLang requieren compilar desde PRs no mergeados; llama.cpp requiere un PR no mergeado, lo que complica el despliegue en produccion.
- Al renderizar prompts manualmente con `apply_chat_template`, los argumentos de tool calls previos deben pasarse como mapping, no como string JSON.
- El contexto completo de 256k exige hardware de 80 GB; en tarjetas menores hay que recortar contexto o usar FP8/GGUF.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks numericos publicados dificulta la validacion previa a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rwb-ai/BerryLM-OS
- Variante FP8: https://huggingface.co/rwb-ai/BerryLM-OS-FP8
- Variante GGUF: https://huggingface.co/rwb-ai/BerryLM-OS-GGUF
- PR de vLLM: https://github.com/vllm-project/vllm/pull/57384
- PR de SGLang: https://github.com/sgl-project/sglang/pull/55435
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30234
