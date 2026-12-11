# webbrain-one/WebBrain-LingLoop-8B-A1.3B

## Resumen

WebBrain-LingLoop-8B-A1.3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) híbrido desarrollado por webbrain-one, construido a partir del backbone inclusionAI/Ling-3.0-tiny. Su innovación principal es una arquitectura de "looped transformer": las capas centrales del modelo (de la 4 a la 19) se ejecutan dos veces con pesos compartidos, mientras que un adaptador cruzado de 12,63 millones de parámetros transporta el estado entre ambas pasadas. Los pesos base permanecen congelados durante este proceso.

El modelo cuenta con aproximadamente 7.906 millones de parámetros totales y 1.300 millones activos por token, lo que lo sitúa en la categoría de modelos eficientes en cómputo. Su enfoque declarado es el tool calling (llamada a herramientas), donde el autor reporta una mejora de 10,63 puntos sobre el modelo base en su muestra de BFCL, alcanzando un 61,25%.

Es relevante ahora porque demuestra que técnicas de reutilización de capas (looping) con adaptadores ligeros pueden mejorar capacidades específicas como el function calling sin necesidad de reentrenar el backbone completo, manteniendo un tamaño manejable para despliegue local. El autor publica además variantes GGUF, MLX 4-bit y una versión con visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con bucle de capas (24 capas: bloques de 3 capas KDA + 1 capa MLA; núcleo 4-19 ejecutado dos veces) |
| Parametros totales | 7.906.024.864 (~8B) |
| Parametros activos | ~1.3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K, Q4_K_M, builds mixtos IQ (GGUF); MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers, custom_code), GGUF (llama.cpp), MLX 4-bit |

## Arquitectura y entrenamiento

El modelo parte del backbone Ling-3.0-tiny, un transformer híbrido MoE de 24 capas organizadas en seis bloques de tres capas KDA (Kimi Delta Attention) más una capa MLA (Multi-head Latent Attention). LingLoop mantiene el preludio (capas 0 a 3) y la coda (capas 20 a 23) ejecutándose una sola vez, mientras que el núcleo (capas 4 a 19) se ejecuta dos veces con pesos compartidos. La primera pasada registra activaciones; un adaptador de atención de profundidad (depth-attention adapter) de 12,63M de parámetros controla la transferencia de mensajes de la primera pasada a la segunda mediante la fórmula `h' = h - tanh(W_f · r(h, m)) · h + tanh(W_g · r(h, m)) · m`. La segunda pasada reutiliza los mismos pesos del núcleo pero con estado KDA y MLA propio.

Los pesos base permanecen congelados; solo se entrena el adaptador cruzado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es precisamente el bucle de capas con adaptador ligero, que incrementa la profundidad efectiva del modelo sin aumentar el número de parámetros del backbone.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas (verificado: "What is 17 times 23?" devuelve 391).
- Tool calling / function calling, con mejora medida de 10,63 puntos en BFCL sobre el modelo base.
- Razonamiento multi-turno en contextos de llamada a herramientas (mejora de 2/20 a 6/20 en casos multi-turno de BFCL).
- Capacidad de cadena de pensamiento corta antes de la respuesta en la ruta de chat (según la model card).
- Razonamiento aritmético básico.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible como etiqueta separada; la model card menciona un "short chain of thought" opcional en la ruta de chat.
- Visión: no en este modelo; existe una variante separada (WebBrain-LingLoop-VL-8B-A1.3B).

## Casos de uso

- Agentes de automatización de navegador: el modelo está diseñado por el equipo de WebBrain (agente de navegador open source) y su enfoque en tool calling lo hace adecuado para orquestar acciones sobre páginas web y PDFs mediante function calling.
- Integración en pipelines de agentes con herramientas externas: la mejora en BFCL (61,25%) permite manejar llamadas a APIs y funciones con mayor fiabilidad que el modelo base, reduciendo errores de formato en la invocación.
- Asistente conversacional local en Apple Silicon: la build MLX 4-bit permite ejecutar el modelo en hardware de consumo de Apple, adecuado para asistentes de escritorio con privacidad de datos.
- Despliegue en entornos con GPU limitada: con 1,3B parámetros activos y builds Q4_K_M, puede correr en GPUs de consumo para tareas de generación de texto y tool calling en producción ligera.
- Automatización de tareas multi-paso en el navegador: la capacidad de razonamiento multi-turno (aunque limitada, 6/20 en BFCL) permite encadenar acciones como rellenar formularios, extraer datos y navegar entre páginas.
- Evaluación e investigación de arquitecturas looped: útil para investigadores que estudien reutilización de capas y adaptadores cruzados, ya que el modelo es reproducible con pesos base congelados y adaptador de 12,63M.
- Procesamiento de documentos y PDFs con preguntas y respuestas: combinado con el agente WebBrain, el modelo puede responder sobre contenido de páginas y documentos.

## Benchmarks y rendimiento

Resultados reportados por el autor en su muestra de BFCL (80 casos single-turn + 20 multi-turn, ponderados por igual):

| Modelo | BFCL mean |
|---|---|
| Qwen3.8-27B | 67,50% |
| WebBrain-LingLoop-8B-A1.3B | 61,25% |
| Qwen3.6-35B-A3B | 53,13% |
| Ling-3.0-tiny (base) | 50,63% |
| Inkling-2-Mini | 40,63% |
| SenseNova-Loop-9B | 11,88% |

Comparativa de la build GGUF Q4_K_M frente a Ternary Bonsai 2.5 27B PTQ1_0:

| Check | LingLoop Q4_K_M | Bonsai PTQ1_0 |
|---|---|---|
| BFCL single-turn | 75/80 | 72/80 |
| BFCL multi-turn | 5/20 | 5/20 |
| IFEval strict | 77/120 | 73/120 |

Otras comprobaciones reportadas:
- Test de arquitectura `test-llama-archs -a loop`: 3 de 3 variantes de bucle pasaron.
- Perplejidad single-pass en prompt de paridad de 58 tokens: Python looped 4,326; GGUF Q4_K_M 4,290; GGUF BF16 4,424.
- Completado crudo de "What is 17 times 23?" devuelve 391.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: para BF16 (15,9 GB de repo) se necesitan aproximadamente 16 GB de VRAM; para Q4_K_M, en torno a 5-6 GB; para Q6_K, alrededor de 7-8 GB.
- GPU recomendadas: A100 o H100 para BF16 con throughput alto; RTX 4090 (24 GB) para BF16 o Q6_K; GPUs de 8 GB o más para Q4_K_M.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M en GPUs de 8 GB o superiores; en Apple Silicon mediante la build MLX 4-bit.
- Opciones de despliegue: llama.cpp (builds GGUF con soporte `bailingmoe3_loop`), LingLoop Engine (Linux CUDA y Apple Silicon), transformers con `custom_code`, MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles. El modelo activa 1,3B parámetros por token, lo que sugiere un throughput superior al de un modelo denso de 8B, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | BFCL (muestra autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B | ~8B | ~1,3B | no disponible | 61,25% | no disponible | HF (safetensors, GGUF, MLX) |
| Qwen3.8-27B | 27B | no disponible | no disponible | 67,50% | no disponible | no disponible en la información |
| Qwen3.6-35B-A3B | 35B | ~3B (MoE) | no disponible | 53,13% | no disponible | no disponible en la información |
| Ling-3.0-tiny (base) | ~8B | no disponible | no disponible | 50,63% | no disponible | HF (inclusionAI) |
| WebBrain-RingLoop-16B-A1.4B | ~16B | ~1,4B | no disponible | no disponible | no disponible | HF (GGUF) |

El modelo se posiciona entre los modelos MoE de mayor tamaño en tool calling dentro de la muestra del autor, superando a Qwen3.6-35B-A3B pese a tener menos parámetros totales, y quedando a 6,25 puntos de Qwen3.8-27B. Frente a su modelo base, la mejora es de 10,63 puntos.

## Limitaciones y advertencias

- Los benchmarks son una muestra propia del autor (100 casos BFCL) y no una evaluación estándar completa; los resultados pueden no generalizarse.
- El rendimiento multi-turno en BFCL es bajo en términos absolutos (6/20 en safetensors, 5/20 en Q4_K_M), lo que limita su uso en agentes con cadenas largas de herramientas.
- El autor advierte explícitamente que las builds BF16 y cuantizadas deben tratarse como "works in progress" y recomienda ejecutar una evaluación propia antes de desplegarlas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; no hay evidencia de capacidades multilingües.
- Longitud de contexto no disponible; no se puede planificar su uso en contextos largos sin verificación.
- Riesgo de alucinación inherente a modelos de este tamaño; no se reportan mitigaciones específicas.
- Sesgos conocidos: no disponibles.
- Requiere builds con soporte `bailingmoe3_loop` (llama.cpp específico o LingLoop Engine); no funciona con llama.cpp estándar sin ese soporte.
- El adaptador cruzado está entrenado sobre pesos base congelados; cambios en el backbone invalidarían el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Build GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF
- Build MLX 4-bit: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-MLX-4bit
- Variante con visión: https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B
- LingLoop-2: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B
- WebBrain-RingLoop-16B-A1.4B (GGUF): https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-GGUF
- LingLoop Engine (GitHub): https://github.com/esokullu/lingloop-engine
- WebBrain (sitio oficial): https://webbrain.one/
- Modelo base Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
