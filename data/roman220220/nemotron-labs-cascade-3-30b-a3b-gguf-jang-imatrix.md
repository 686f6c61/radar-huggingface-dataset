# roman220220/Nemotron-Labs-Cascade-3-30B-A3B-GGUF-jang-imatrix

## Resumen

Repositorio de cuantizaciones GGUF del modelo NVIDIA Nemotron-Labs Cascade-3 30B-A3B, un mixture-of-experts (MoE) de 30 000 millones de parametros totales con unos 3 000 millones activos por token, orientado a programacion agentica: ingenieria de software, uso de terminal y llamadas a herramientas. La conversion la publica el usuario roman220220 (IPSupport LLC) a partir del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B.

La arquitectura combina capas Mamba, capas de atencion y capas de expertos, con una ventana de contexto de hasta 1 000 000 de tokens y soporte exclusivamente de texto. Las cuantizaciones se han construido con una matriz de importancia (imatrix) calculada sobre texto general y codigo Python, y con una eleccion deliberada de tipos que evita los K-quants por la forma de las filas de los tensores (2688 y 1856 valores).

Es relevante porque permite ejecutar un modelo MoE de 30B con contexto muy largo en equipos de consumo y estaciones de trabajo: la variante IQ4_NL ocupa 19,7 GB y cabe en tarjetas de 24 GB, mientras que la Q5_0 ocupa 23,4 GB. El modelo base esta bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: capas Mamba, atencion y expertos (tag `nemotron_h`) |
| Parametros totales | 31 577 940 288 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3B por token (30B-A3B) |
| Longitud de contexto | Hasta 1 000 000 de tokens |
| Tipos de cuantizacion | Q8_0-jang, Q5_1-jang, Q5_0-jang, IQ4_NL-jang (expertos enrutados); capas Mamba en BF16; atencion, expertos compartidos, embeddings y salida en Q8_0 |
| Idiomas soportados | No disponible (modelo solo de texto; la model card no detalla idiomas) |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | GGUF (llama.cpp); tambien existen builds MLX de 22 GB y 17 GB en otros repositorios del mismo autor |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con mezcla de capas Mamba (state space models), capas de atencion y capas de expertos con enrutamiento disperso. De los aproximadamente 31 600 millones de parametros, solo unos 3000 millones se activan por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano. La ventana de contexto alcanza 1 000 000 de tokens y el modelo es solo de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO: esos datos corresponden a la model card de NVIDIA y no se incluyen en la informacion proporcionada. La model card si indica que el modelo piensa antes de responder (etiquetas think) y que ese comportamiento se puede desactivar pasando `enable_thinking: false` en `chat_template_kwargs`. Los ajustes recomendados de muestreo son temperatura 1.0 y top-p 0.95.

Las cuantizaciones de este repositorio presentan dos decisiones tecnicas destacables: (1) no usan K-quants (Q4_K, Q5_K, Q6_K) ni tipos IQ pequenos, porque las filas de los tensores miden 2688 y 1856 valores y esos formatos requieren multiplos de 256, de modo que `llama-quantize` los sustituye silenciosamente por otro tipo; los tipos empleados trabajan en bloques de 32; (2) las capas Mamba se mantienen en BF16 porque son sensibles a la cuantizacion: en Q8_0 elevan la KL en texto de 0,013 a 0,038, mas que pasar los expertos de Q8_0 a IQ4_NL, y mantenerlas en BF16 cuesta solo 0,8 GB. La imatrix se calculo sobre 262 x 512 tokens de texto general y codigo Python en fragmentos alternos de 4 KB, a partir del modelo Q8_0, cubriendo todos los expertos.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), desactivable mediante `chat_template_kwargs`.
- Programacion agentica: ingenieria de software, uso de terminal y llamadas a herramientas (tags `agentic-coding` y `tool-use`).
- Soporte de tool calling / function calling y razonamiento multi-paso para agentes.
- Contexto muy largo de hasta 1 000 000 de tokens, adecuado para repositorios completos y sesiones de agente prolongadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Solo texto: sin vision, audio ni modalidades adicionales.
- Verificacion manual del autor: todas las variantes resuelven una peticion aritmetica, corrigen un error off-by-one y realizan una llamada a herramienta correcta.

## Casos de uso

- Agente de programacion sobre repositorios reales: con hasta 1M de tokens de contexto, el modelo puede cargar varios ficheros y el historial de una tarea de varios pasos, proponer parches, ejecutar pruebas mediante tool calling y reportar resultados, que es el escenario para el que se diseno (tag `agentic-coding`).
- Automatizacion de terminal y DevOps: el modelo emite llamadas a herramientas estructuradas para ejecutar comandos, leer salidas y corregir errores de forma iterativa, encajando en pipelines de CI/CD como agente de diagnostico de fallos.
- Asistente de refactorizacion en IDE: la variante Q5_0 (23,4 GB) o IQ4_NL (19,7 GB) cabe en una estacion de trabajo con GPU de 24 GB y responde con el prompt de chat de llama.cpp, sirviendo de backend local compatible con OpenAI (`llama-server`).
- Revision de codigo y correccion de bugs en lote: el autor verifico que las variantes detectan y corrigen errores off-by-one; con contexto largo se pueden revisar ficheros completos sin trocear.
- Razonamiento aritmetico y matematico con verificacion: el modelo piensa antes de responder y resuelve problemas aritmeticos; conviene fijar un limite de tokens y reintentar si se alcanza, por el bucle ocasional al final del razonamiento.
- Despliegue local en macOS con MLX: existen builds de 22 GB y 17 GB del mismo autor para ejecutar el modelo en Apple Silicon sin GPU dedicada.
- Servicio de chat local con API compatible con OpenAI: LLMTray (del mismo autor) permite servir el modelo en macOS y Windows; la etiqueta `endpoints_compatible` del Hub indica compatibilidad con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo base en la informacion disponible (la model card indica que las puntuaciones de NVIDIA corresponden a BF16 y no se ejecutaron benchmarks sobre estos ficheros GGUF). Si se publican metricas de fidelidad de la cuantizacion frente al GGUF BF16, medidas con `llama-perplexity --kl-divergence` sobre 20 x 1024 tokens de wikitext-2 y de la libreria estandar de Python:

| Fichero | Tamano | Expertos enrutados | Cambio de PPL, texto / codigo | KL, texto / codigo | Mismo token top, texto / codigo |
|---|---|---|---|---|---|
| Q8_0-jang | 34,4 GB | Q8_0 | -0,1 % / 0,0 % | 0,013 / 0,010 | 94,8 % / 97,4 % |
| Q5_1-jang | 25,2 GB | Q5_1 | -0,2 % / +0,3 % | 0,020 / 0,013 | 93,6 % / 96,8 % |
| Q5_0-jang | 23,4 GB | Q5_0 | +0,4 % / +0,5 % | 0,022 / 0,014 | 93,3 % / 96,6 % |
| IQ4_NL-jang | 19,7 GB | IQ4_NL | +1,3 % / +0,5 % | 0,037 / 0,023 | 91,3 % / 95,8 % |

Prueba de bucle al final del razonamiento (pregunta "How many primes are there below 60? End with just the number.", 16 semillas, temperatura 1.0, limite de 12 000 tokens):

| | BF16 | Q8_0-jang | Q5_1-jang | Q5_0-jang |
|---|---|---|---|---|
| Correctas | 15 | 16 | 13 | 15 |
| En bucle hasta el limite | 1 | 0 | 3 | 1 |

IQ4_NL-jang no participo en esta prueba. El autor senala que 16 intentos son pocos para ordenar los ficheros y que el modelo original tambien presenta el bucle.

Velocidad medida en una NVIDIA DGX Spark, una peticion, en tokens por segundo: Q8_0-jang 49, Q5_1-jang 53, Q5_0-jang 54, IQ4_NL-jang 56.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los ficheros): 34,4 GB (Q8_0-jang), 25,2 GB (Q5_1-jang), 23,4 GB (Q5_0-jang) y 19,7 GB (IQ4_NL-jang), mas el espacio de la cache KV para el contexto elegido.
- GPU recomendadas: el autor sugiere IQ4_NL-jang para tarjetas de 24 GB (por ejemplo RTX 4090 o RTX 3090) y Q5_0-jang si el espacio lo permite; Q8_0-jang requiere mas de 34 GB, lo que apunta a A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo en las variantes IQ4_NL (19,7 GB) y, con margen ajustado, Q5_0 (23,4 GB) en tarjetas de 24 GB.
- Despliegue: llama.cpp (el autor indica que funciona en versiones publicadas de llama.cpp); comando de ejemplo: `llama-server -m Nemotron-Labs-Cascade-3-30B-A3B-Q5_0-jang.gguf -ngl 99 -c 131072 -fa on --jinja --temp 1.0 --top-p 0.95`. Existen tambien builds MLX de 22 GB y 17 GB para Mac. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Rendimiento: 49-56 tokens por segundo en una NVIDIA DGX Spark con una sola peticion (Q8_0-jang 49, Q5_1-jang 53, Q5_0-jang 54, IQ4_NL-jang 56). No se proporcionan datos de latencia ni de throughput con batching.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales frente a las variantes del propio repositorio y a los builds MLX del mismo autor:

| Modelo / variante | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Cascade-3 30B-A3B (BF16) | ~31,6B totales, ~3B activos | Hasta 1M tokens | Safetensors (modelo base) | OpenMDW 1.1 | Hugging Face (nvidia) |
| Q8_0-jang (este repo) | ~31,6B totales, ~3B activos | Hasta 1M tokens | GGUF, 34,4 GB | OpenMDW 1.1 | Hugging Face (roman220220) |
| Q5_0-jang (este repo) | ~31,6B totales, ~3B activos | Hasta 1M tokens | GGUF, 23,4 GB | OpenMDW 1.1 | Hugging Face (roman220220) |
| IQ4_NL-jang (este repo) | ~31,6B totales, ~3B activos | Hasta 1M tokens | GGUF, 19,7 GB | OpenMDW 1.1 | Hugging Face (roman220220) |
| Builds MLX jang (22 GB y 17 GB) | ~31,6B totales, ~3B activos | Hasta 1M tokens | MLX | OpenMDW 1.1 | Hugging Face (roman220220) |

No se han proporcionado modelos comparables de otros desarrolladores con datos verificables; no disponible.

## Limitaciones y advertencias

- El modelo a veces entra en bucle al final de su razonamiento, repitiendo como redactar una respuesta que ya tiene; ocurre tambien en BF16. Conviene fijar un limite de tokens y reintentar si se alcanza (en la prueba del autor, 1 de 16 intentos en BF16 y 3 de 16 en Q5_1-jang).
- Las metricas de fidelidad de cuantizacion son del autor del repositorio y se basan en muestras pequenas (20 x 1024 tokens por dominio); no sustituyen a una evaluacion propia.
- La prueba de bucle usa solo 16 semillas, insuficiente para ordenar las variantes entre si.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos en la informacion disponible; el modelo es de texto y no se documentan sesgos conocidos.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingue sin evaluarlo.
- Licencia OpenMDW 1.1: es una licencia "other" con nombre propio; hay que revisar el fichero LICENSE antes de uso comercial y cumplir tambien los terminos del modelo base de NVIDIA.
- El repositorio es una conversion de terceros distribuida "as is", sin garantia; el autor declina responsabilidad sobre salidas, comportamiento o danos derivados del uso.
- No se ejecutaron benchmarks sobre los ficheros GGUF; las puntuaciones de NVIDIA corresponden a BF16 y no son extrapolables directamente.
- La cuantizacion IQ4_NL-jang no se incluyo en la prueba de bucle, por lo que su comportamiento en razonamiento largo es menos conocido.
- Al usar llama.cpp hay que evitar K-quants en este modelo: `llama-quantize` los sustituye silenciosamente por otro tipo y los ficheros resultantes no tienen el tamano esperado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build MLX de 22 GB: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang
- Build MLX de 17 GB: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary/tree/main/nemotron-extreme-quant
- LLMTray (stack local de IA del autor): https://www.ipsupport.us/llmtray/
- IPSupport Code (agente de programacion): https://ipsupport-llc.github.io/ipsupport-code/
