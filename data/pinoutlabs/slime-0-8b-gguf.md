# pinoutlabs/slime-0.8B-GGUF

## Resumen

slime-0.8B es un modelo de lenguaje de pesos abiertos desarrollado por Pinout Labs, obtenido mediante post-entrenamiento de Qwen/Qwen3.5-0.8B con foco en programación, matemáticas y razonamiento. El repositorio documentado aquí contiene las versiones cuantizadas en formato GGUF (BF16, Q8_0 y Q4_K_M) destinadas a llama.cpp, Ollama y otros runtimes compatibles, mientras que los pesos originales en safetensors BF16 viven en pinoutlabs/slime-0.8B. La release corresponde al checkpoint J4-B, publicado el 29 de diciembre de 2026 bajo licencia Apache 2.0.

Con 752.393.024 parámetros (unos 752M) y una arquitectura Qwen3_5ForCausalLM de 24 capas y dimensión oculta 1024, el modelo hereda del base una ventana de contexto nativa de 262.144 tokens, una cifra fuera de lo común para su tamaño. Sus 535 MB en Q4_K_M permiten ejecutarlo en portátiles y dispositivos de poca memoria, lo que encaja en el creciente interés por modelos pequeños capaces de razonar en local sin depender de API externas.

La relevancia del modelo reside en dos factores: su doble modo de funcionamiento (thinking, activado por defecto, y non-thinking) y el foco declarado en tareas de código y matemáticas, evaluadas por el autor en HumanEval(+), MBPP(+), LiveCodeBench v6, MATH-500, GSM8K, MMLU, MMLU-Pro, GPQA-Diamond e IFEval. Aun así, los datos concretos de esas evaluaciones no están recogidos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (GGUF: qwen35), 24 capas, hidden size 1024 |
| Parametros totales | 752.393.024 (unos 752M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativa |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (estos dos últimos cuantizados desde el BF16 GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M); el modelo base ofrece safetensors BF16; MLX próximo |
| Precisión de referencia | BF16 |
| Modos de inferencia | Thinking (por defecto) y non-thinking |
| Checkpoint | J4-B |
| Fecha de lanzamiento | 29 de diciembre de 2026 |
| Tamaño del repo | 2,9 GB |
| Sampling recomendado | temperature 0.7, top_p 0.8, top_k 20 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura denominada Qwen3_5ForCausalLM, que en los ficheros GGUF se identifica como tipo qwen35. Consta de 24 capas con una dimensión oculta de 1024 y un total de 752.393.024 parámetros en BF16, lo que ocupa aproximadamente 1,5 GB en ese formato. No es un modelo de mezcla de expertos: no hay parámetros activos condicionales. El contexto nativo de 262.144 tokens se hereda del modelo base Qwen/Qwen3.5-0.8B.

Pinout Labs realizó un post-entrenamiento sobre el base Qwen3.5-0.8B orientado a código, matemáticas y razonamiento, pero la información disponible no detalla el corpus, el volumen de tokens, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Tampoco se describe ninguna innovación arquitectónica más allá de la ya presente en el base. La única peculiaridad operativa destacable es el modo de razonamiento: cuando está activado, el modelo escribe una traza dentro de etiquetas think antes de dar la respuesta; el modo non-thinking responde de forma directa. El modo thinking está activado por defecto y el cambio se hace pasando `--chat-template-kwargs '{"enable_thinking":false}'` en llama.cpp o `--think=false` en Ollama.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Programación y matemáticas: el modelo fue post-entrenado con foco explícito en código, matemáticas y razonamiento.
- Modo thinking con traza de razonamiento intermedia, útil para depuración o para tareas de varios pasos; también puede desactivarse para respuestas directas y menor consumo de tokens.
- Razonamiento multi-paso, según la evaluación que el autor declara sobre GPQA-Diamond, MATH-500 y LiveCodeBench v6.
- Seguimiento de instrucciones, evaluado por el autor con IFEval.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos.
- Compatibilidad con runtimes OpenAI y planteamiento `endpoints_compatible` en las etiquetas del repositorio.
- Multilingüismo: no disponible; el repositorio no lista idiomas soportados.
- Tool calling, function calling y capacidades agenticas: no se declaran de forma explícita en la información proporcionada.
- Visión o audio: no soportados según lo disponible.

## Casos de uso

- **Asistentes de programación en local**: lanzado con `ollama run imisbahk/slime` o `llama-server`, el modelo puede recibir fragmentos de código y explicaciones en un endpoint OpenAI-compatible sin salir de la máquina; su contexto de 262.144 tokens permite pegar ficheros largos o varios módulos a la vez.
- **Tutoría de matemáticas y resolución paso a paso**: con el modo thinking activado, el modelo emite la traza de razonamiento y la respuesta; el usuario puede revisar el proceso intermedio en problemas tipo MATH-500 o GSM8K, un formato útil para material educativo y para validación de problemas.
- **Automatización de documentación y tests en CI/CD**: con los pesos Q4_K_M (535 MB) puede empotrarse en contenedores o runners autohospedados para generar tests unitarios, resúmenes de cambios o documentación técnica sin coste marginal por inferencia.
- **Chat local en portátiles y dispositivos de poca memoria**: la cuantización Q4_K_M cabe en sistemas con 2-4 GB de RAM disponible; combinado con Ollama, sirve para atender consultas conversacionales sobre documentación extensa usando el contexto largo.
- **Procesado de documentos extensos fuera de línea**: el contexto de 262.144 tokens y el tamaño reducido permiten resumir o extraer información de documentos muy largos en un entorno aislado, útil para organizaciones con políticas de soberanía de datos.
- **Prototipado rápido de aplicaciones agénticas**: la condición `endpoints_compatible` y la API compatible con OpenAI permiten sustituir un endpoint comercial por este servidor local durante el desarrollo, y decidir después si se pasa a producción.

## Benchmarks y rendimiento

En la model card se citan los conjuntos de evaluación usados por el autor: HumanEval(+), MBPP(+), LiveCodeBench v6, MATH-500, GSM8K, MMLU, MMLU-Pro, GPQA-Diamond e IFEval, además de una imagen `assets/benchmarks.png`. Sin embargo, las puntuaciones numéricas no aparecen en la información proporcionada, y se indica que cada resultado corresponde al mejor entre los modos thinking y non-thinking, con greedy decoding en lugar de muestreo. Ante la ausencia de cifras verificables:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: con pesos Q4_K_M (535 MB) el modelo requiere en torno a 1 GB de memoria de GPU o incluso menos si se usa CPU; con Q8_0 (812 MB), alrededor de 1,5 GB; con BF16 (1,52 GB), en torno a 2 GB. Estas cifras no figuran en la información, se estiman a partir del tamaño de los ficheros.
- **GPU recomendadas**: cualquier GPU consumer moderna sirve; modelos como RTX 4090, RTX 3060 o incluso GPUs integradas permiten ejecutar las cuantizaciones Q4_K_M y Q8_0. Las A100 y H100 no son necesarias para este tamaño.
- **Cabida en consumer GPU**: sí, en todas las cuantizaciones; también en Apple Silicon a través de llama.cpp (MLX está anunciado como próximo).
- **Despliegue**: llama.cpp (`llama-cli`, `llama-server`), Ollama (`imisbahk/slime`, o directo sobre el repo con `hf.co/pinoutlabs/slime-0.8B-GGUF:Q4_K_M`), y Transformers para los safetensors del modelo base. llama.cpp y Ollama deben tener soporte reciente para `qwen35`.
- **Latencia y throughput**: no disponible; el autor no publica cifras.
- **Nota de contexto en producción**: el ejemplo oficial arranca con `-c 8192`, y los Modelfiles de Ollama fijan `num_ctx 8192`, muy por debajo del nativo de 262.144 tokens. Ampliar el contexto incrementa el consumo de memoria KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pinoutlabs/slime-0.8B | 752M | 262.144 tokens | Apache 2.0 | Post-entrenado desde Qwen3.5-0.8B; modo thinking y non-thinking; GGUF, safetensors |
| Qwen/Qwen3.5-0.8B | no detallado en la información (base de slime) | no detallado | no detallado | Modelo base sin el post-entrenamiento de Pinout Labs |
| Otras alternativas de ~0,5-1B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información suministrada |

No hay en la información proporcionada datos de rendimiento comparativos con otros modelos de rango similar, por lo que la comparativa se limita a la coexistencia de slime con su propio base Qwen3.5-0.8B y a la falta de alternativas verificables.

## Limitaciones y advertencias

- **Riesgo de alucinación**: inherente a un modelo de 752M parámetros; su ventana de contexto amplia no implica mayor fiabilidad factual.
- **Sesgos**: no se documentan análisis de sesgo en la información disponible.
- **Multilingüismo no declarado**: el repositorio no lista idiomas; el rendimiento fuera de los idiomas principales del base no está garantizado. El material está redactado en inglés.
- **Licencia**: Apache 2.0 permite uso comercial, redistribución y modificación; se recomienda conservar los avisos de licencia y citar al autor.
- **Modo thinking por defecto**: genera trazas largas antes de responder, lo que aumenta el consumo de tokens y latencia; para producción conviene decidir explícitamente entre thinking y non-thinking según la tarea.
- **Compatibilidad de runtime**: requiere versiones recientes de llama.cpp u Ollama con soporte para `qwen35`; versiones antiguas no cargarán los ficheros.
- **Contexto práctico vs. nativo**: los ejemplos y Modelfiles recomiendan 8.192 tokens; usar los 262.144 nativos puede agotar memoria por la caché KV y ralentizar la inferencia. El modelo no está validado oficialmente con ese contexto completo.
- **Verificación de integridad**: los ficheros deben comprobarse con los SHA-256 publicados en la card (`sha256sum -c SHA256SUMS.txt`).
- **Evaluación no reproducida**: las puntuaciones de los benchmarks no están en la información proporcionada, por lo que no se pueden verificar de forma independiente.
- **Dependencia del base**: el comportamiento del modelo puede reflejar sesgos y limitaciones heredados de Qwen3.5-0.8B, no documentados aquí.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/pinoutlabs/slime-0.8B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/pinoutlabs/slime-0.8B
- Base upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ollama: https://ollama.com/imisbahk/slime
- GitHub (código, Modelfiles, scripts de evaluación): https://github.com/pinoutlabs/slime-0.8B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
