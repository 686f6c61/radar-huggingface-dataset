# rwb-ai/BerryLM-OS

## Resumen

BerryLM-OS es un modelo de lenguaje de tipo transformer híbrido con mezcla de expertos (MoE) desarrollado por rwb-ai, orientado a generación de texto en ruso e inglés. Combina 40 capas decodificadoras en las que tres de cada cuatro utilizan atención lineal KDA (con compuertas de olvido) y la cuarta atención completa, más una FFN MoE dispersa con 128 expertos enrutados (top-8) y un experto compartido. Cuenta con unos 18.300 millones de parámetros totales y aproximadamente 3.200 millones activos por token, lo que lo sitúa en la categoría de MoE de tamaño medio con coste de inferencia contenido.

El modelo incorpora un modo de razonamiento (thinking) activado por defecto, con etiquetas think que separan el razonamiento de la respuesta final, y soporta tool calling y agentes multi-paso a través de parsers específicos en vLLM y SGLang. Su ventana de contexto alcanza los 256.000 tokens, con un vocabulario BPE byte-level de 180.224 entradas, y se distribuye bajo licencia Apache 2.0 en formato safetensors (bf16, 36,6 GB de pesos), con variantes FP8 y GGUF publicadas por el autor.

Es relevante ahora porque propone una arquitectura híbrida de atención lineal y completa con mezcla de profundidad (Gated Block AttnRes) que reduce el coste del KV cache en contextos largos, y porque su enfoque bilingüe ruso-inglés cubre un nicho poco atendido por los modelos generalistas. No obstante, el ecosistema de despliegue aún requiere parches no fusionados en vLLM, SGLang y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas (3 de atención lineal KDA + 1 de atención completa, repetido), MoE dispersa con 128 expertos enrutados (top-8) + experto compartido, Gated Block AttnRes con bloques de 8 capas |
| Parametros totales | 18.286.907.072 (~18,3B) |
| Parametros activos | ~3,2B por token |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | bf16 (original), FP8 block-wise (variante oficial), GGUF Q6_K y Q4_K_M (variante oficial) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); variantes FP8 y GGUF publicadas aparte |

## Arquitectura y entrenamiento

La pila consta de 40 capas organizadas en 5 bloques de 8. Cada capa mezcla primero los flujos residuales comprometidos en fronteras de bloque anteriores (AttnRes), después aplica su mezclador de tokens —atención lineal KDA con compuertas de olvido en tres de cada cuatro capas, atención completa en la cuarta— y finalmente una FFN MoE dispersa con 128 expertos enrutados, de los que se activan 8 por token, más un experto compartido. El vocabulario es un BPE byte-level de 180.224 tokens. El KV cache de las capas de atención completa consume unos 20 KB por token (5 GiB para los 256k completos), mientras que el estado de atención lineal ocupa 60 MiB por secuencia en ejecución.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí documenta el modo thinking con etiquetas think y parámetros de muestreo diferenciados: temperatura 0,8 (rango 0,6–0,8), top_p 0,95 y top_k 20 para razonamiento; temperatura 0,7, top_p 0,8 y top_k 20 para respuestas directas. El soporte de kernels fusionados es opcional mediante flash-linear-attention (Triton) y causal-conv1d; sin ellos se usa la ruta de referencia en torch, correcta pero más lenta en prompts largos.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Razonamiento con modo thinking activado por defecto, separable mediante las etiquetas think y desactivable con `enable_thinking=False`.
- Tool calling y function calling, con parser dedicado `berrylm` en vLLM y SGLang y soporte de auto-tool-choice.
- Razonamiento agéntico multi-paso, con separación del razonamiento en los campos `reasoning` / `reasoning_content` de la API compatible con OpenAI.
- Manejo de contextos largos de hasta 256.000 tokens, evaluado con RULER a 32k, 64k y 128k.
- Capacidades matemáticas y de razonamiento evaluadas con GSM8K, MATH-500 y MGSM en ruso.
- Traducción inglés→ruso (evaluada en WMT24++).
- Conocimiento factual y QA multilingüe (WikiWebFacts, HardMultiQA, LIBRA, MMLU-ProX).
- No se mencionan capacidades de visión ni de audio.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256.000 tokens de ventana, manteniendo el hilo de incidencias extensas sin truncar el historial.
- Generación de código y automatización de pipelines: el soporte de tool calling y el parser `berrylm` permiten integrarlo en flujos de CI/CD donde el modelo invoque herramientas externas (ejecución de tests, consultas a repositorios) y razone sobre los resultados.
- Agentes multi-paso: la separación entre razonamiento y respuesta final facilita la orquestación de agentes que necesitan planificar, ejecutar acciones y sintetizar resultados, con el modo thinking activado por petición.
- Traducción y localización inglés-ruso: adecuado para pipelines de traducción técnica o de documentación, dado su entrenamiento bilingüe y su evaluación en WMT24++.
- Procesamiento de documentos largos: análisis de contratos, informes o expedientes de decenas de miles de tokens aprovechando el contexto extendido y el bajo coste del KV cache en las capas de atención lineal.
- Asistentes de razonamiento matemático: resolución de problemas paso a paso con el modo thinking, útil en entornos educativos o de verificación de cálculos.
- Despliegue en hardware de gama alta con FP8: la variante FP8 (17,8 GiB) permite servir el modelo en tarjetas de 24-48 GB con vLLM o SGLang, reduciendo coste por token en producción.

## Benchmarks y rendimiento

La model card menciona una evaluación con media no ponderada de 25 puntuaciones, divididas en 12 de modo no-think (MMLU-ProX, AA-LCR, WMT24++ en→ru, LIBRA, RULER 32k, RULER 64k, RULER 128k, GSM8K, MATH-500, MGSM ru, WikiWebFacts, HardMultiQA) y 13 de modo think (la lista aparece truncada en la información disponible). No se proporcionan los valores numéricos de cada benchmark en el texto accesible, solo gráficos (Pareto de media frente a parámetros activos). Por tanto:

No se han publicado resultados numéricos de benchmarks en la información disponible; únicamente se referencia una comparativa gráfica de media agregada frente a parámetros activos.

## Requisitos de hardware

- Pesos bf16: 34 GiB (36,6 GB de repo). La variante FP8 ocupa 17,8 GiB.
- KV cache de atención completa: ~20 KB por token, 5 GiB para 256k tokens; estado de atención lineal: 60 MiB por secuencia en ejecución.
- GPU de 80 GB (A100, H100): los comandos de vLLM y SGLang de la model card funcionan tal cual.
- GPU de 48 GB: medido con `--max-model-len 32768 --max-num-seqs 64` bajo un límite de memoria de 46 GiB, arranca y sirve.
- GPU de consumo: no cabe en bf16 en tarjetas de 24 GB; la variante GGUF Q4_K_M podría caber en 24 GB, pero requiere una build de llama.cpp con soporte BerryLM (PR no fusionado).
- Despliegue: vLLM (requiere el PR #57384 hasta su fusión), SGLang (requiere el PR #55435), llama.cpp (PR #30234 pendiente) y transformers 5.16.1 con `trust_remote_code=True`. Ollama y TGI no se mencionan.
- Throughput y latencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks ni de comparaciones directas con modelos concretos en la información proporcionada. La model card incluye un gráfico Pareto de media agregada frente a parámetros activos, pero sin valores legibles. Por categoría (MoE de ~18B totales y ~3B activos, contexto 256k, licencia Apache 2.0), los comparables habituales serían modelos MoE de tamaño similar, pero no se aportan cifras que permitan una comparación rigurosa.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| BerryLM-OS | ~18,3B | ~3,2B | 256k | Apache 2.0 | Referencia |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés; el rendimiento fuera de esos idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas ni tasas de error factual.
- No se detalla la composición del dataset de entrenamiento ni si hubo alineación con RLHF/DPO, lo que dificulta evaluar sesgos.
- El modo thinking está activado por defecto y consume tokens de razonamiento; en producción conviene desactivarlo por petición cuando no sea necesario para controlar coste y latencia.
- El ecosistema de serving requiere parches no fusionados (vLLM #57384, SGLang #55435, llama.cpp #30234); esto implica builds desde fuente y riesgo de divergencia con versiones upstream.
- La variante GGUF no es utilizable con llama.cpp estándar hasta que se fusione el PR correspondiente.
- El estado de atención lineal reserva 60 MiB por secuencia; con `--max-num-seqs` alto en vLLM el consumo de memoria crece de forma apreciable (un bloque por slot, 1024 por defecto).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documenta evaluaciones de seguridad.
- El número de descargas (7) y likes (2) es muy bajo, lo que sugiere poca validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rwb-ai/BerryLM-OS
- Variante FP8: https://huggingface.co/rwb-ai/BerryLM-OS-FP8
- Variante GGUF: https://huggingface.co/rwb-ai/BerryLM-OS-GGUF
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/57384
- PR de soporte en SGLang: https://github.com/sgl-project/sglang/pull/55435
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30234
