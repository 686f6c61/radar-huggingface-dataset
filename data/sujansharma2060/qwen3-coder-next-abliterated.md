# sujansharma2060/Qwen3-Coder-Next-Abliterated

## Resumen

Qwen3-Coder-Next-Abliterated es una variante "decensored" (abliterated) del modelo Qwen3-Coder-Next desarrollado por Alibaba Qwen, publicada por el usuario sujansharma2060 en Hugging Face. El modelo base es un transformer causal de tipo híbrido con arquitectura Mixture of Experts (MoE) que combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention), disenado especificamente para agentes de codigo y desarrollo local. Cuenta con 80.000 millones de parametros totales (79.674.391.296 segun los metadatos del Hub) de los cuales solo 3.000 millones se activan por token, y una longitud de contexto nativa de 262.144 tokens.

La modificacion "abliterated" se realizo con la herramienta Heretic v1.2.0, que aplica una direccion de ablacion sobre pesos de proyeccion (attn.o_proj y mlp.down_proj) para eliminar la tendencia del modelo a rechazar peticiones. Segun la model card, las negativas se reducen de 99/100 en el modelo original a 14/100 en esta version, con una divergencia KL de 0,0708 respecto al original. Es relevante para quienes necesitan un modelo de codigo con contexto muy largo y sin filtros de rechazo, aunque con las advertencias de seguridad que ello implica.

El modelo base destaca por su eficiencia: con solo 3.000 millones de parametros activos logra, segun el autor, un rendimiento comparable a modelos con entre 10 y 20 veces mas parametros activos, lo que lo hace economicamente viable para despliegue de agentes. Soporta integracion con multiples scaffolds de IDE y CLI (Claude Code, Qwen Code, Qoder, Kilo, Trae, Cline) gracias a su contexto de 256K y su entrenamiento orientado a uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention + Mixture of Experts |
| Parametros totales | 79.674.391.296 (80B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision original; se espera soporte GGUF/AWQ via herramientas de la comunidad, no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Parametros no-embedding | 79B |
| Dimension oculta | 2.048 |
| Numero de capas | 48 |
| Layout hibrido | 12 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)) |
| Cabezas de atencion (Gated Attention) | 16 para Q, 2 para KV; dimension de cabeza 256; RoPE dim 64 |
| Cabezas de atencion lineal (Gated DeltaNet) | 32 para V, 16 para QK; dimension de cabeza 128 |
| Expertos (MoE) | 512 totales, 10 activados, 1 compartido; dimension intermedia de experto 512 |
| Tamano del repo | 159,4 GB |
| Modo de razonamiento | Solo modo no-thinking (no genera bloques think) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida poco comun. De las 48 capas, el patron se repite en bloques de 12: dentro de cada bloque hay tres subcapas que combinan Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con una capa MoE, seguidas de una subcapa que combina Gated Attention (atencion tradicional con compuerta) con otra capa MoE. Esta mezcla busca reducir el coste computacional y de memoria de la atencion clasica sobre contextos de 256K, manteniendo capacidad de recuperacion de informacion a larga distancia mediante las capas de atencion con compuerta.

La capa MoE tiene 512 expertos con 10 activados por token mas un experto compartido, y una dimension intermedia de experto de solo 512, lo que explica que con 80B totales solo se activen 3B por token. El modelo base fue entrenado en dos fases (pretraining y post-training) por Qwen, con un recetario orientado a razonamiento de largo horizonte, uso complejo de herramientas y recuperacion ante fallos de ejecucion, segun la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. La variante abliterated aplica una direccion de ablacion (direction_index 39,45) con pesos maximos y minimos por capa sobre attn.o_proj y mlp.down_proj, generando una divergencia KL de 0,0708 frente al original.

## Capacidades

- Generacion de codigo y razonamiento de largo horizonte, con entrenamiento especifico para agentes de programacion.
- Uso complejo de herramientas (tool calling / function calling) y recuperacion ante errores de ejecucion.
- Razonamiento multi-paso y agentes autonomos en entornos de desarrollo.
- Integracion con scaffolds de CLI/IDE: Claude Code, Qwen Code, Qoder, Kilo, Trae, Cline, entre otros.
- Contexto muy largo (262.144 tokens) para trabajar sobre repositorios completos o sesiones prolongadas.
- Capacidad de generacion de texto general y conversacional.
- Modo no-thinking: no emite bloques de razonamiento interno con etiquetas think; la model card indica que ya no es necesario especificar `enable_thinking=False`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados segun la informacion disponible.

## Casos de uso

- Agente de codigo en IDE o CLI: el modelo se conecta a scaffolds como Cline o Claude Code para leer, editar y ejecutar codigo en el repositorio, aprovechando sus 256K de contexto para mantener el estado de la sesion y multiples ficheros abiertos.
- Refactorizacion de repositorios grandes: con contexto de 262.144 tokens puede cargar modulos completos y proponer cambios coherentes entre ficheros, algo inviable en modelos con ventanas de 8K-32K.
- Automatizacion de pipelines CI/CD: mediante tool calling puede invocar tests, interpretar fallos y generar parches de correccion de forma iterativa, integrándose en flujos de integracion continua.
- Generacion de codigo en produccion con API compatible OpenAI: desplegado con SGLang o vLLM (requiere sglang>=v0.5.8) expone un endpoint compatible con OpenAI, lo que facilita sustituir otros proveedores en herramientas existentes.
- Asistente de documentacion tecnica: genera explicaciones, docstrings y guias a partir del codigo fuente cargado en contexto, con capacidad de recorrer repositorios extensos.
- Desarrollo local sin filtros de rechazo: la variante abliterated resulta adecuada para entornos de investigacion donde se necesita que el modelo no rechace peticiones relacionadas con seguridad, analisis de malware controlado o contenido sensible, siempre con supervision humana.
- Migracion y modernizacion de bases de codigo legacy: el modelo puede analizar grandes volumenes de codigo antiguo y proponer traducciones a lenguajes o frameworks modernos manteniendo la coherencia entre ficheros.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento comparativa entre esta variante y el modelo original, centrada en la eficacia de la ablacion:

| Metrica | Este modelo | Qwen/Qwen3-Coder-Next (original) |
|---|---|---|
| Divergencia KL | 0,0708 | 0 (por definicion) |
| Rechazos (refusals) | 14/100 | 99/100 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, SWE-bench, etc.) para esta variante. La model card enlaza imagenes de benchmarks y SWE-bench Pro del modelo base alojadas en el CDN de Qwen, pero sus valores numericos no estan incluidos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: con 80B parametros totales en safetensors (precision original, probablemente BF16), el modelo completo ocupa aproximadamente 160 GB, lo que requiere multiples GPU. En cuantizacion de 8 bits rondaria los 80 GB; en 4 bits, unos 40-45 GB (estimaciones teoricas, no confirmadas en la informacion disponible).
- GPU recomendadas: el ejemplo oficial de SGLang usa tensor parallelism con `--tp-size 2`, lo que sugiere configuraciones de 2 GPU de clase A100/H100 de 80 GB. Para contexto completo de 256K se necesita mas memoria para la cache KV.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en precision original; con cuantizacion agresiva de 4 bits podria aproximarse pero el contexto maximo quedaria muy reducido. La model card recomienda reducir el contexto a 32.768 tokens si hay problemas de OOM.
- Opciones de despliegue: SGLang (>=v0.5.8, con `--tool-call-parser qwen3_coder`), vLLM, transformers, y soporte local via Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers (segun la model card del modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada. La activacion de solo 3B parametros por token deberia reducir el coste computacional frente a un modelo denso de 80B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-Abliterated (este) | 80B | 3B | 262.144 | Apache 2.0 | Variante sin rechazos, KL 0,0708 |
| Qwen/Qwen3-Coder-Next (original) | 80B | 3B | 262.144 | Apache 2.0 | Modelo base con filtros de rechazo (99/100) |
| Alternativas de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparacion documentada en la informacion disponible es frente al modelo original del que deriva. No se aportan datos de otros modelos de codigo (por ejemplo, de la familia DeepSeek-Coder, Codestral o similares) que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- La ablacion elimina gran parte de los rechazos (de 99/100 a 14/100), lo que implica que el modelo puede generar contenido danino, ofensivo o inseguro sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- La divergencia KL de 0,0708 respecto al original indica que la ablacion altera la distribucion de salidas; puede degradar sutilmente la calidad en tareas no relacionadas con rechazos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en generacion de codigo y APIs inexistentes.
- Solo soporta modo no-thinking; no dispone de razonamiento interno explicito con etiquetas think, lo que puede limitar tareas que se beneficien de cadenas de pensamiento largas.
- Idiomas soportados no documentados; el rendimiento fuera del ingles puede ser inferior.
- El contexto nativo de 262.144 tokens exige mucha memoria; en configuraciones reducidas hay que bajarlo (la model card sugiere 32.768) y se pierde parte de la ventaja principal.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la variante no ofrece garantias y la responsabilidad del uso recae en el desplegador.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de estabilidad en produccion.
- El repositorio ocupa 159,4 GB, lo que complica su descarga y almacenamiento en entornos locales.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/sujansharma2060/Qwen3-Coder-Next-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Blog de Qwen3-Coder-Next: https://qwen.ai/blog?id=qwen3-coder-next
- GitHub de Qwen3-Coder: https://github.com/QwenLM/Qwen3-Coder
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- SGLang: https://github.com/sgl-project/sglang
- Documentacion de instalacion de SGLang: https://docs.sglang.ai/get_started/install.html
