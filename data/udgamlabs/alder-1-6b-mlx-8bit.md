# udgamlabs/alder-1.6b-mlx-8bit

## Resumen

Alder-1.6B (MLX 8-bit) es una cuantización nativa de 8 bits en formato MLX del modelo Alder-1.6B, un modelo de lenguaje de 1.590.731.520 parámetros entrenado desde cero por Udgam Labs (fundada por Jitesh K Prasad). El modelo base emplea la arquitectura estándar `qwen3` (`Qwen3ForCausalLM`) con una longitud de contexto nativa de 32.768 tokens y `rope_theta = 2.000.000`, y está publicado bajo licencia Apache-2.0. Esta variante concreta está optimizada para Apple Silicon y ocupa 1,6 GB en disco, con un consumo máximo de RAM medido de 1,79 GB y un rendimiento verificado de 85,8 tokens por segundo.

El interés de este lanzamiento reside en dos factores. Primero, es un modelo entrenado íntegramente desde cero y de forma abierta, con un ecosistema completo de artefactos publicados: checkpoints intermedios (33 de preentrenamiento y 8 de postentrenamiento), informe técnico, registro de gasto, código de entrenamiento y convertidores. Segundo, la cuantización MLX 8-bit (`8,50 bpw`) permite ejecutar inferencia conversacional con tool calling en hardware de consumo Apple, algo poco habitual en modelos de este tamaño con contexto de 32K.

El modelo está afinado para conversación y soporta tool calling mediante un formato propio basado en el mensaje de sistema, además de un modo de razonamiento ("thinking") que puede activarse o desactivarse mediante la plantilla de chat. Su orientación es claramente hacia inglés y hacia tareas verificables (llamadas a herramientas, QA anclado en pasajes, aritmética con calculadora y rechazo honesto ante preguntas sin respuesta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `Qwen3ForCausalLM` (arquitectura `qwen3` estándar) |
| Parametros totales | 1.590.731.520 (1,59B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (`rope_theta = 2.000.000`) |
| Tipos de cuantizacion | MLX 8-bit (8,50 bpw) en este repo; el ecosistema incluye MLX 4-bit (854 MB), GGUF `F16`/`Q8_0`/`Q6_K`/`Q5_K_M`/`Q4_K_M`/`Q3_K_M` y bf16 nativo (3,0 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`; GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura `qwen3` sin modificaciones ("stock"), es decir, un transformer decoder-only con atención causal estándar, sin mecanismos híbridos SSM ni atención lineal. La longitud de contexto nativa es de 32.768 tokens, soportada por un `rope_theta` elevado de 2.000.000. El tokenizador y la plantilla de chat (`chat_template.jinja`) van embebidos en el repositorio, e incluyen el soporte para el modo de razonamiento mediante el parámetro `enable_thinking`.

El entrenamiento se realizó desde cero en dos fases documentadas públicamente: una fase de preentrenamiento sobre 25.400 millones de tokens (el checkpoint base final es `step_012100`, con contexto de 2K y una métrica de `0,6720 bpb` en su panel de evaluación) y una fase de postentrenamiento que combina SFT con contexto de 32K y RL (400 pasos) sobre tareas verificables. El informe técnico del autor documenta ablaciones, la prueba de exportación matemática y los fallos encontrados. No se dispone en la información proporcionada de detalles sobre la composición exacta del dataset de preentrenamiento ni sobre el uso de DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla de chat embebida.
- Modo de razonamiento ("thinking") activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Tool calling con formato propio: las herramientas se declaran en el mensaje de sistema (bloque `Tools:` con un objeto JSON por línea) y el modelo responde con `<|tool_call|>{"name": ..., "arguments": {...}}</tool_call>`. Requiere conservar los tokens especiales al decodificar.
- Rechazo honesto ante preguntas sin respuesta o herramientas inexistentes (capacidad entrenada explícitamente vía RL).
- QA anclado en pasajes, con capacidad de declinar cuando el dato no está en el pasaje.
- Aritmética asistida por herramienta de calculadora (`calc`).
- Recuperación de información en contexto largo (hasta 32K) en modo chat, con rendimiento variable según profundidad.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx-lm` ocupando 1,79 GB de RAM pico y generando 85,8 tok/s, lo que permite un chatbot interactivo en un portátil Apple Silicon sin conexión a la nube.
- Servidor compatible con OpenAI en local: `python -m mlx_lm server` expone una API compatible con OpenAI en el puerto indicado, útil para prototipar aplicaciones que luego migrarán a un backend mayor sin cambiar el cliente.
- Agente con herramientas en pipelines ligeros: con un 95,7% de llamadas a herramienta en JSON exacto y 0% malformadas en el conjunto de evaluación del autor, es adecuado para orquestar funciones acotadas (consultas, cálculos, recuperación) en entornos de recursos limitados.
- QA sobre documentos con contexto medio: la ventana de 32K y la capacidad de declinar cuando falta el dato (93% en declive con pasaje incompleto) lo hacen apto para responder preguntas sobre contratos, manuales o informes de hasta decenas de miles de tokens.
- Filtrado y clasificación con rechazo: la precisión de declive honesto (59,1% en ítems sin respuesta) permite usarlo como primera línea de triaje que deriva a un humano o a un modelo mayor cuando no está seguro.
- Educación y demostraciones de entrenamiento desde cero: al publicarse todos los checkpoints, el código y el registro de gasto, sirve como caso de estudio reproducible para cursos y experimentos de ajuste fino.
- Evaluación comparativa de cuantizaciones: al existir variantes MLX 4-bit/8-bit, GGUF y bf16 del mismo modelo, es útil para medir el impacto de la cuantización en calidad y latencia sobre una base idéntica.

## Benchmarks y rendimiento

Resultados publicados por el autor (modelo final frente al base):

| Benchmark | Métrica | Base | Alder-1.6B final | Delta |
|---|---|---:|---:|---:|
| ARC-Easy (0-shot, n=2.376) | acc / acc_norm | 65,15% / 58,16% | 65,15% / 60,40% | +2,24 pp (norm) |
| ARC-Challenge (0-shot, n=1.172) | acc_norm | 33,28% | 35,58% | +2,30 pp |
| HellaSwag (0-shot, n=10.042) | acc_norm | 51,46% | 51,53% | +0,07 pp |
| WinoGrande (0-shot xl, n=1.267) | acc | 56,75% | 56,99% | +0,24 pp |
| MMLU (5-shot, n=14.042) | acc | 24,34% | 26,38% | +2,04 pp |
| BoolQ (0-shot, n=3.270) | acc | 62,63% | 59,02% | -3,61 pp |
| GSM8K test (0-shot think, sin herramienta, n=1.319) | exact numeric | — | 3,34% (96,5% cierres de think) | — |

Habilidades verificables (suite retenida de 904 ítems):

| Capacidad | Tras SFT 32K | Tras RL (400 pasos) | Final |
|---|---:|---:|---:|
| Recompensa media RL | +0,085 | +0,389 | +0,389 |
| Declive honesto (ítems sin respuesta) | 30,2% | 48,1% | 59,1% |
| Tool calling (JSON exacto) | 93,5% | 96,8% | 95,7% (0% malformadas) |
| Declive de herramienta (sin herramienta adecuada) | 78,4% | 87,6% | 86,6% |
| QA anclado en pasaje | 53,0% | 97,0% | 86,0% |
| Declive con pasaje (hecho ausente) | 42,0% | 96,0% | 93,0% |
| Aritmética con calculadora (`calc`) | 59,0% | 87,0% | 73,0% |
| Declive aritmético (`calc_missing`) | 0,0% | 7,0% | 50,0% |

Recuperación de aguja única en contexto largo (modo chat, 5 profundidades): 4K: 80%, 8K: 100%, 16K: 60%, 24K: 100%, 32K: 80% (media del 84,0% entre 4K y 32K).

Rendimiento de inferencia medido en Apple Silicon: 85,8 tok/s con 1,79 GB de RAM pico y 1,6 GB en disco para esta cuantización de 8 bits.

## Requisitos de hardware

- VRAM/RAM: la variante MLX 8-bit requiere 1,6 GB en disco y alcanza 1,79 GB de RAM pico en Apple Silicon. La variante MLX 4-bit ocupa 854 MB; el bf16 nativo, 3,0 GB.
- GPU recomendadas: Apple Silicon (M-series) para esta variante MLX. Para las variantes GGUF, cualquier GPU compatible con llama.cpp; para bf16, GPU con al menos 4-6 GB de VRAM efectiva.
- Consumer GPU: sí, cabe holgadamente en cualquier Mac con Apple Silicon y en GPUs de consumo con 4 GB o más de VRAM usando las cuantizaciones GGUF o MLX.
- Opciones de despliegue: `mlx-lm` (CLI, servidor compatible con OpenAI y API Python) para esta variante; llama.cpp y Ollama para los GGUF; el repo base ofrece pesos bf16 para otros runtimes.
- Latencia y throughput: 85,8 tok/s verificados en Apple Silicon para la variante 8-bit.

## Comparativa con modelos similares

La información proporcionada menciona una comparación del autor frente a modelos abiertos de 1,1B a 1,9B, pero la tabla está truncada y no incluye los datos de los pares, por lo que no es posible reproducirla. A continuación se comparan únicamente las variantes del propio modelo, que sí están documentadas:

| Modelo | Parámetros | Contexto | Cuantización | Tamaño | Licencia |
|---|---|---:|---|---:|---|
| alder-1.6b-mlx-8bit | 1,59B | 32.768 | MLX 8-bit (8,50 bpw) | 1,6 GB | Apache-2.0 |
| alder-1.6b-mlx-4bit | 1,59B | 32.768 | MLX 4-bit | 854 MB | Apache-2.0 |
| alder-1.6b (bf16) | 1,59B | 32.768 | bf16 | 3,0 GB | Apache-2.0 |
| alder-1.6b-GGUF | 1,59B | 32.768 | F16 a Q3_K_M | no disponible | Apache-2.0 |

Comparativa con modelos de terceros: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano no está documentado y previsiblemente será deficiente.
- Razonamiento matemático débil: GSM8K en modo thinking sin herramienta alcanza solo el 3,34% de exactitud numérica; requiere la calculadora para tareas aritméticas.
- MMLU bajo (26,38% en 5-shot): no es adecuado como modelo de conocimiento general ni para preguntas factuales sin contexto.
- Regresión en BoolQ (-3,61 pp respecto al base): el postentrenamiento degradó ligeramente la comprensión booleana.
- Recuperación en contexto largo irregular: la aguja única cae al 60% a 16K pese al 100% a 8K y 24K, lo que indica fragilidad en la atención a larga distancia.
- Tool calling con formato propietario: las herramientas van en el mensaje de sistema, no en el campo `tools` de la API, y es imprescindible conservar los tokens especiales al decodificar; un pipeline que los elimine romperá el parseo.
- Alucinación: aunque el declive honesto se entrenó explícitamente (59,1%), sigue siendo moderado; en producción conviene validar las respuestas y no confiar en el rechazo automático.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero no hay garantías del autor sobre el comportamiento en dominios sensibles.
- Ecosistema joven: 77 descargas y 1 like en el momento de la consulta; el soporte comunitario y la validación independiente son escasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/alder-1.6b-mlx-8bit
- Modelo base (bf16): https://huggingface.co/udgamlabs/alder-1.6b
- Modelo base preentrenado: https://huggingface.co/udgamlabs/alder-1.6b-base
- Suite GGUF: https://huggingface.co/udgamlabs/alder-1.6b-GGUF
- Variante MLX 4-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-4bit
- Checkpoints: https://huggingface.co/udgamlabs/alder-1.6b-checkpoints
- Página del modelo y demo en navegador: https://udgamlabs.com/models/alder
- Informe técnico: https://udgamlabs.com/research/alder
- Blog: https://udgamlabs.com/blog/alder
- Registro de entrenamiento en vivo: https://udgamlabs.com/live/alder
- Repositorio de código: https://github.com/udgamlabs/alder
- Web de Udgam Labs: https://udgamlabs.com
- Autor: https://jiteshkprasad.com
