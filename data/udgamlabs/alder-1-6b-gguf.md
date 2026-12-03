# udgamlabs/alder-1.6b-GGUF

## Resumen

Alder-1.6B es un modelo de lenguaje de 1.590.731.520 parámetros (1,59B) entrenado desde cero por Udgam Labs, laboratorio fundado por Jitesh K Prasad. Se distribuye bajo licencia Apache-2.0 y está diseñado como un modelo pequeño, autocontenido y ejecutable en hardware modesto, incluyendo navegador mediante WebAssembly. Esta ficha cubre la variante GGUF cuantizada, pensada para su uso directo en llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y wllama.

El modelo emplea la arquitectura `qwen3` en formato GGUF (es decir, reutiliza la implementación de Qwen3 dentro del ecosistema llama.cpp) con una plantilla de chat embebida y una longitud de contexto nativa de 32.768 tokens, con `rope.freq_base = 2.000.000,0` verificado. El modelo base subyacente fue entrenado con 25.400 millones de tokens y dispone de checkpoints intermedios publicados (33 de preentrenamiento y 8 de postentrenamiento), lo que lo convierte en un caso interesante para estudiar el entrenamiento abierto de un LLM pequeño.

Su relevancia actual radica en tres factores: licencia permisiva sin restricciones de uso comercial, un conjunto completo de cuantizaciones (de F16 a Q3_K_M) con velocidades medidas en Apple Silicon, y soporte de tool calling y modo de razonamiento mediante etiquetas think. La información disponible sobre benchmarks es limitada y se remite al informe técnico del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, arquitectura `qwen3` en formato GGUF (basada en Qwen3ForCausalLM) |
| Parametros totales | 1.590.731.520 (1,59B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; `rope.freq_base = 2.000.000,0` |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (GGUF); MLX 8-bit y 4-bit en repos separados; bf16 en el modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors bf16 en el modelo base; MLX en repos aparte |

## Arquitectura y entrenamiento

Alder-1.6B es un transformer decoder-only denso que sigue la arquitectura Qwen3, empaquetado como GGUF con la implementación estándar de `qwen3` en llama.cpp. Incluye una plantilla de chat embebida con tokens especiales propios (`<|im_end|>`, `<|endoftext|>`, `<|think|>`, ``, `<|tool_call|>`, `</tool_call>`, `<|tool_response|>`, `</tool_response|>`). El modelo fue entrenado desde cero por Udgam Labs, no es un fine-tuning de un modelo existente, y el proceso completo está documentado públicamente.

El preentrenamiento consumió 25.400 millones de tokens y el checkpoint base final (`step_012100`) reporta `0,6720 bpb` en el panel de evaluación del autor. El postentrenamiento se organizó en 8 etapas cuyos checkpoints están publicados. La model card menciona el informe técnico con la arquitectura completa, las ablaciones y los fallos encontrados, pero no detalla en el texto disponible la composición exacta del dataset ni si se aplicaron RLHF o DPO. El modelo soporta un modo de razonamiento opcional activado con `enable_thinking=True` o terminando el prompt con la etiqueta think, que produce trazas de razonamiento delimitadas por etiquetas think.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens.
- Modo de razonamiento (thinking mode) activable por parámetro o por etiqueta en el prompt, que genera trazas internas antes de la respuesta.
- Tool calling nativo: el modelo lee las herramientas desde el mensaje de sistema (línea `Tools:` seguida de objetos JSON con `name`, `description` y `parameters` en JSON Schema) y emite llamadas con el formato `<|tool_call|>{"name": ..., "arguments": {...}}</tool_call>`.
- Devolución de resultados de herramientas mediante mensajes de tipo `tool`, que la plantilla envuelve en `<|tool_response|>...</tool_response>`.
- Declaración explícita en texto plano cuando ninguna herramienta disponible encaja con la petición.
- Ejecución en navegador mediante WebAssembly (wllama) y en dispositivos de borde con la cuantización Q3_K_M (764 MB).
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Asistente conversacional local en el navegador: con la cuantización Q4_K_M (931 MB) el modelo se ejecuta vía WebAssembly en la página del autor, lo que permite ofrecer un chat sin backend ni coste de inferencia en servidor.
- Automatización de atención al cliente en inglés: su ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial largo e instrucciones de sistema extensas, y el modo greedy (`temperature = 0.0`) reduce la variabilidad en respuestas de consulta de pasajes exactos.
- Agente con herramientas en pipelines internos: integrado en un servidor compatible con OpenAI (`llama-server`), el modelo puede invocar funciones como consultas meteorológicas o APIs internas siguiendo el formato de tool calling documentado, con la advertencia de ofrecer las herramientas en el mensaje de sistema y no en el campo `tools`.
- Prototipado y docencia sobre entrenamiento de LLM: la publicación de los 41 checkpoints (33 de preentrenamiento y 8 de postentrenamiento), el código de entrenamiento y el registro de gasto permiten reproducir curvas de aprendizaje y estudiar el efecto de cada etapa.
- Inferencia en dispositivos de borde y sistemas embebidos: la cuantización Q3_K_M (764 MB) y la MLX 4-bit (854 MB) permiten desplegar el modelo en portátiles sin GPU dedicada o en equipos Apple Silicon con un consumo de RAM inferior a 2 GB.
- Clasificación y extracción de información en inglés: con `temperature = 0.0` y contexto largo, el modelo es adecuado para tareas deterministas de búsqueda de pasajes y extracción estructurada dentro de documentos de hasta decenas de miles de tokens.
- Generación de código asistida en local: aunque no se publican resultados de HumanEval en la información disponible, el modelo puede integrarse en asistentes de edición ligeros para autocompletado y explicación de fragmentos en inglés.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K). El autor remite al informe técnico en `udgamlabs.com/research/alder` para las evaluaciones completas y solo publica en la model card el dato de `0,6720 bpb` del checkpoint base final en su panel interno, además de velocidades de inferencia medidas en Apple Silicon.

| Metrica | Valor |
|---|---|
| bpb del checkpoint base final (`step_012100`) | 0,6720 |
| Throughput Q8_0 en Apple Silicon | 79,0 tok/s |
| Throughput Q4_K_M en Apple Silicon | 121,6 tok/s |
| Throughput MLX 8-bit en Apple Silicon | 85,8 tok/s |
| MMLU, HumanEval, GSM8K | No disponible en la información proporcionada |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: F16 3,0 GB; Q8_0 1,6 GB; Q6_K 1,2 GB; Q5_K_M 1,1 GB; Q4_K_M 931 MB; Q3_K_M 764 MB. La MLX 8-bit ocupa 1,6 GB con un pico de 1,79 GB de RAM; la MLX 4-bit, 854 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre para Q8_0 y 1 GB para Q4_K_M; A100 y H100 no son necesarias para este tamaño y quedarían infrautilizadas.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y equivalentes, así como en Apple Silicon mediante MLX.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/udgamlabs/alder-1.6b-GGUF:Q8_0`), LM Studio, Jan, KoboldCpp y wllama para navegador.
- Latencia y throughput: 79,0 tok/s con Q8_0 y 121,6 tok/s con Q4_K_M en Apple Silicon; 85,8 tok/s con MLX 8-bit. No se publican cifras para GPU NVIDIA ni para CPU x86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Alder-1.6B (esta ficha) | 1,59B | 32.768 | Apache-2.0 | GGUF, safetensors, MLX | Entrenado desde cero, tool calling y thinking mode |
| Qwen3-1.7B | 1,7B | 32.768 (nativo) | Apache-2.0 | safetensors, GGUF | Arquitectura de referencia que Alder reutiliza en GGUF; no disponible en la información proporcionada para comparar rendimiento |
| Modelos comparables de 1-2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de benchmarks que permitan una comparación rigurosa |

No se han publicado en la información disponible resultados de benchmarks que permitan comparar Alder-1.6B con alternativas de su categoría. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación relevante: la model card advierte que, si se envían herramientas por el campo `tools` de una API compatible con OpenAI, la plantilla no las renderiza y el modelo puede responder con conjeturas propias en lugar de invocar una función.
- El tool calling requiere conservar los tokens especiales al decodificar (`skip_special_tokens=False` en transformers); de lo contrario, los marcadores `<|tool_call|>` y `<|tool_response|>` se eliminan y la llamada se pierde.
- El modelo es de tamaño reducido (1,59B), por lo que su capacidad de razonamiento complejo, matemáticas y código es limitada en comparación con modelos de mayor escala; no se publican benchmarks que cuantifiquen esta brecha.
- La información sobre sesgos conocidos no está disponible en la documentación proporcionada.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones adicionales, el autor no ofrece garantías sobre el comportamiento en producción ni sobre la exactitud de las respuestas.
- El contexto nativo es de 32.768 tokens, pero el modelo base se entrenó con contexto de 2.048 tokens según la model card; el rendimiento en ventanas muy largas puede degradarse y no se documenta en la información disponible.
- El repositorio ocupa 9,1 GB porque incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/udgamlabs/alder-1.6b-GGUF
- Modelo base bf16: https://huggingface.co/udgamlabs/alder-1.6b
- Modelo base preentrenamiento: https://huggingface.co/udgamlabs/alder-1.6b-base
- Checkpoints (41 en total): https://huggingface.co/udgamlabs/alder-1.6b-checkpoints
- MLX 8-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-8bit
- MLX 4-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-4bit
- Página del modelo y demo en navegador: https://udgamlabs.com/models/alder
- Informe técnico: https://udgamlabs.com/research/alder
- Blog en lenguaje llano: https://udgamlabs.com/blog/alder
- Registro de entrenamiento en vivo: https://udgamlabs.com/live/alder
- Código, evaluaciones y registro de gasto: https://github.com/udgamlabs/alder
- Web del autor: https://udgamlabs.com
- Web del fundador: https://jiteshkprasad.com
