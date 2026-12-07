# wchai/swe-pretrain-baseline-103m

## Resumen

SWE-PreTrain Baseline 103M es un checkpoint de la escalera de modelos baseline del proyecto SWE-PreTrain, desarrollado por wchai. Se trata de un transformer causal denso de estilo Qwen3, entrenado desde cero (sin inicializacion a partir de pesos preentrenados) sobre una mezcla de datos orientada a ingenieria de software y agentes de codigo. El modelo cuenta con 102,7 millones de parametros no de embedding y 299,7 millones totales, incluyendo embeddings y cabeza LM no atada.

El modelo resuelve un problema concreto: proporcionar un punto de referencia reproducible y de bajo coste para estudiar el preentrenamiento especifico de agentes de codigo (tool calling, razonamiento multi-paso sobre repositorios) sin depender de modelos propietarios. Su relevancia radica en que forma parte de una escalera de cuatro tamanos (22,8M, 103M, 340M y 906M) que permite analizar leyes de escala en tareas de SWE (software engineering) con una metodologia abierta.

Arquitectonicamente es un transformer denso con ventana de contexto de 32.768 tokens, vocabulario BPE de 128.256 tokens heredado del tokenizador de Llama 3 y entrenamiento de una sola epoca sobre 64.650 millones de tokens. Es un modelo de investigacion, no un asistente de produccion: sus resultados en SWE-bench Verified son muy bajos (1,25% en el conjunto completo de 484 tareas), lo que refleja su papel como baseline de referencia y no como modelo finalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso estilo Qwen3 (bloques con 4 RMSNorm, QK-RMSNorm por cabeza, RoPE theta 500.000, SwiGLU, cabeza LM no atada) |
| Parametros totales | 299.669.760 (299,7M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (checkpoint publicado en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles |
| Licencia | MIT para pesos y codigo de inferencia; tokenizador bajo Meta Llama 3 Community License (licencia compuesta "mit-and-llama3-tokenizer") |
| Formato de pesos | `model.pt` (state_dict PyTorch float32, cargable con `weights_only=True`) + `config.json`; existe variante en `safetensors` en el repo `wchai/swe-pretrain-baseline-103m-hf` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal densa con detalles propios de Qwen3: 12 capas, dimension oculta de 768, MLP intermedio de 2688, 12 cabezas de atencion y 12 cabezas KV con dimension de cabeza 64. Cada bloque incorpora cuatro RMSNorm (pre y post atencion, pre y post MLP) y QK-RMSNorm por cabeza, una eleccion que estabiliza el entrenamiento en regimenes de learning rate altos. Usa RoPE con theta de 500.000, MLP SwiGLU y una cabeza LM no atada (untied), lo que explica que los parametros de embedding y de salida se cuenten por separado (98,5M cada uno).

El entrenamiento consistio en una sola epoca sobre la mezcla SWE-PreTrain, con 123.311 pasos y 64.650 millones de tokens procesados. No se documenta en la informacion disponible el uso de RLHF, DPO ni fine-tuning posterior; es un checkpoint puramente preentrenado. La ventana de contexto de 32.768 tokens se gestiona con aislamiento de documentos mediante el token `<eos>`, y la tokenizacion emplea el vocabulario BPE de 128.256 tokens de Llama 3. El paquete `swe_pretrain.models` habilita kernels FlashAttention-3 y Triton en GPUs CUDA Hopper compatibles, con fallback a PyTorch puro en CPU o GPU.

## Capacidades

- Generacion de texto en ingles con formato de chat basado en cabeceras estilo Llama 3 (`<|start_header_id|>`, `<|end_header_id|>`, `<|eot_id|>`).
- Razonamiento orientado a agentes de codigo: el modelo fue preentrenado sobre sesiones de agente con llamadas a herramientas, por lo que reconoce el formato `<tool_call>...</tool_call>` y bloques de razonamiento delimitados por etiquetas think.
- Tool calling / function calling en formato JSON dentro de las sesiones de entrenamiento.
- Razonamiento multi-paso sobre repositorios: inspeccion de tests, lectura de errores y propuesta de parches, siempre dentro de las limitaciones de su tamano.
- Capacidad multilingue limitada: solo se declara ingles.
- No dispone de vision, audio ni modalidades adicionales.

## Casos de uso

- Baseline de investigacion en leyes de escala: sirve como punto de comparacion de 103M en la escalera SWE-PreTrain para medir como evoluciona AgenticBPB y el pass@1 en SWE-bench Verified al crecer el modelo.
- Estudio de preentrenamiento especifico de dominio: permite aislar el efecto de entrenar desde cero sobre una mezcla de ingenieria de software frente a modelos generalistas del mismo tamano.
- Prototipado de harness de agentes: al cargarse con el paquete `swe_pretrain`, se puede integrar en pipelines de evaluacion offline de agentes de codigo sin coste de API.
- Generacion de esqueletos de parches en entornos controlados: util para validar la infraestructura de un agente (formato de tool calls, parsing de respuestas) antes de escalar a modelos mayores.
- Docencia y divulgacion: su tamano reducido y su licencia MIT permiten desplegarlo en laboratorios con recursos limitados para explicar el ciclo completo de un agente de codigo.
- Investigacion sobre tokenizacion y contexto: su ventana de 32.768 tokens y su vocabulario de 128.256 permiten estudiar el impacto del aislamiento de documentos con `<eos>` en tareas de recuperacion de contexto largo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de desarrollo publico de SWE-PreTrain (495 sesiones) y SWE-bench Verified (temperatura 0,7):

| Modelo | No embedding | Total | Dev AgenticBPB (menor es mejor) | SWE-bench Verified subset91 | SWE-bench Verified (484 tareas) |
|---|---:|---:|---|---|---|
| baseline-22.8m | 22,8M | 154,2M | 0,17298 | 0,00% (0/91) | 0,00% (0/484) |
| **baseline-103m** | **102,7M** | **299,7M** | **0,12733** | **5,49% (5/91)** | **1,25% (6/481)** |
| baseline-340m | 339,8M | 602,5M | 0,10264 | 16,48% (15/91) | 3,31% (16/484) |
| baseline-906m | 906,1M | 1.431,4M | 0,09321 | 27,47% (25/91) | 6,20% (30/484) |

Desglose del split de desarrollo para el checkpoint de 103M:

| Metrica | Valor | Descripcion |
|---|---:|---|
| `bpb_tool_args` (AgenticBPB) | 0,12733 | Bits por byte UTF-8 en argumentos JSON de tool calls |
| `bpb_tool_call` | 0,11228 | Spans completos `<tool_call>...</tool_call>` |
| `bpb` | 0,12589 | Tokens de salida del asistente excluyendo el bloque think inicial |
| `bpb_reply` | 0,22503 | Texto de respuesta sin tool calls y `<|eot_id|>` de cierre |
| `bpb_all` | 0,25363 | Todos los tokens de la sesion (sistema, usuario, razonamiento, tool calls y respuestas de herramientas) |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,2 GB solo para pesos (299,7M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto.
- Cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, e incluso en GPUs con 4-6 GB si se reduce la longitud de contexto.
- GPU recomendadas para evaluacion a escala: A100 o H100 para aprovechar los kernels FlashAttention-3 y Triton que el paquete activa en Linux CUDA Hopper.
- Despliegue: el paquete oficial `swe_pretrain.models` (PyTorch puro, CPU o GPU, con `use_fast_kernels=False` o `SWE_PRETRAIN_NO_FAST_KERNELS=1` para desactivar kernels). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros no embedding | Contexto | SWE-bench Verified (484) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| SWE-PreTrain baseline 103M | 102,7M | 32.768 | 1,25% | MIT + Llama 3 (tokenizador) | Hugging Face |
| SWE-PreTrain baseline 340M | 339,8M | 32.768 | 3,31% | MIT + Llama 3 (tokenizador) | Hugging Face |
| SWE-PreTrain baseline 906M | 906,1M | 32.768 | 6,20% | MIT + Llama 3 (tokenizador) | Hugging Face |

No se dispone de datos de benchmarks de modelos externos de tamano comparable (por ejemplo, variantes pequenas de Qwen o Llama) medidos con el mismo harness SWE-PreTrain, por lo que la comparacion directa con alternativas fuera de la escalera no esta disponible.

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas reales de resolucion de issues: 1,25% de pass@1 en SWE-bench Verified (484 tareas), insuficiente para uso en produccion como agente autonomo.
- Entrenado solo en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion en generacion de parches y llamadas a herramientas, dado su tamano y su regimen de preentrenamiento de una sola epoca.
- No se documentan sesgos especificos, pero al ser un modelo de 103M entrenado sobre datos de codigo, puede reproducir sesgos presentes en repositorios publicos y en las sesiones de agente utilizadas.
- Licencia compuesta: los pesos son MIT, pero el tokenizador esta sujeto a la Meta Llama 3 Community License, con las obligaciones de atribucion y las restricciones de uso que esta impone; conviene revisar `Llama-3-LICENSE.txt` antes de un uso comercial.
- No hay variantes cuantizadas publicadas ni soporte documentado en frameworks de inferencia estandar (vLLM, llama.cpp, Ollama), lo que limita su despliegue fuera del ecosistema `swe_pretrain`.
- El checkpoint se distribuye en float32 (`model.pt`), con un repositorio de 2,4 GB; para produccion convendria convertirlo a `safetensors` y evaluar cuantizacion, aunque no se ofrecen recetas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wchai/swe-pretrain-baseline-103m
- Variante en formato transformers: https://huggingface.co/wchai/swe-pretrain-baseline-103m-hf
- Repositorio del proyecto SWE-PreTrain: https://github.com/wenhaochai/swe-pretrain
- Licencia del tokenizador Llama 3: https://huggingface.co/wchai/swe-pretrain-baseline-103m/blob/main/Llama-3-LICENSE.txt
