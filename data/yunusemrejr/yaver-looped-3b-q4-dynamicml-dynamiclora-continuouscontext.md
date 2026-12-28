# yunusemrejr/YAVER-Looped-3B-Q4-DynamicML-DynamicLoRA-ContinuousContext

## Resumen
YAVER (acrónimo de "Yunus's Agent for Verification, Execution and Research") es una adaptación de HuggingFaceTB/SmolLM3-3B orientada a la ejecución local en CPU x86-64 con soporte para instrucciones AVX2, FMA y F16C. La desarrolla el autor yunusemrejr y se distribuye con un runtime propio en C++20 (repositorio GitHub `yunusemrejr/yaver`). El modelo mantiene el backbone de 36 capas y 3B parámetros de SmolLM3-3B, pero sustituye parte del comportamiento estándar por una serie de extensiones propietarias: un núcleo recurrente con bucle ("looped recurrent core") en las capas 14-19, cuatro adaptadores Dynamic LoRA paralelos, tres motores neurales metacognitivos y una "Continuous KV Ring" inspirada en attention sinks con posición relativa RoPE al evictar entradas.

El objetivo declarado es ofrecer un modelo de generación de texto de 3B parámetros en formato `.yvr` cuantizado (Q4_0 / Q8_0 mixto) que se ejecute de forma offline en CPUs de consumo x86-64 (referencia: AMD Ryzen 5 7530U, limitado a 6 hilos) con uso de RAM constante O(1) independientemente de la longitud total de la conversación. El horizonte de contexto por defecto es 4096 tokens (sinks de 64 + ring de 4096). El modelo base se distribuye bajo Apache 2.0, mientras que el código, el formato binario y las extensiones YAVER se publican bajo licencia MIT.

Su relevancia práctica es limitada por ahora: el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, fue creado el 2026-12-27 y no se han publicado resultados de benchmarks en la información disponible. Resulta relevante como referencia técnica para quien explore decodificación local con memoria acotada y adaptadores dinámicos, pero no se recomienda su uso en producción sin una evaluación independiente y un aprendizaje de la documentación técnica del formato `.yvr` / `.ylora`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo looped transformer, derivado de SmolLM3-3B (36 capas, GQA 4:1, RoPE/NoPE 3:1, núcleo recurrente en capas 14-19) |
| Parámetros totales | 3B (derivados del base SmolLM3-3B) |
| Parámetros activos | No es MoE; todos los parámetros del backbone participan por token. El núcleo recurrente puede ejecutarse 1 o 2 pasos en inferencia (`max_loop_steps=2`) |
| Longitud de contexto | 4096 tokens por defecto (`max_context`), con `sink_tokens=64` fijos + `ring_capacity=4096` en anillo FIFO |
| Tipos de cuantización | F32, F16, Q8_0 (grupo 32, 34 bytes/bloque), Q4_0 (grupo 32, 18 bytes/bloque). Asignación mixta: `embed_tokens.weight`/`lm_head` en Q8_0, proyecciones de las 36 capas en Q4_0 |
| Idiomas soportados | Inglés (en), turco (tr), alemán (de), francés (fr), español (es) |
| Licencia | MIT para código, runtime, formato binario, extensiones del núcleo en bucle, motores neurales y adaptadores Dynamic LoRA; pesos base derivados de SmolLM3-3B bajo Apache 2.0 |
| Formato de pesos | Binario propietario `.yvr` v1 (modelo) y `.ylora` v1 (adaptadores), little-endian, secciones y payloads alineados a 64 bytes, cuantización por fila |
| Tamaño del repositorio | 2.6 GB |
| Vocabulario | 128 256 con `embed_tokens.weight` y `lm_head` atados |
| Configuración de capas | `hidden_size=2048`, `intermediate_size=11008`, 16 cabezas, 4 KV, `head_dim=128`, `rope_theta=5 000 000`, `rms_norm_eps=1e-6` |
| Tokens especiales | `bos=128000`, `im_start=128011`, `im_end=128012`, `think_start=128002`, `think_end=128003`, `tool_resp_start=128013`, `tool_resp_end=128014`, `tool_call_start=128015`, `tool_call_end=128016` |
| Runtime de referencia | C++20 propio, AVX2/FMA/F16C, hasta 6 hilos (benchmark sobre Ryzen 5 7530U) |

## Arquitectura y entrenamiento

El backbone reproduce la topología de SmolLM3-3B: 36 capas decoder-only con atención de cabezas agrupadas 4:1 (16 cabezas de query y 4 KV, `head_dim=128`), un patrón RoPE/NoPE de 3:1 (la capa con `no_rope_layers=1` aplica RoPE y `0` indica NoPE), bloques SwiGLU con `intermediate_size=11008`, normalización RMSNorm con `eps=1e-6` y `rope_theta=5e6` para favorecer ventanas largas. El vocabulario de 128 256 tokens se mantiene idéntico al del modelo base, incluidos todos los tokens especiales de chat, razonamiento y llamada a herramientas.

Sobre esa base se añaden tres bloques propietarios documentados en la model card: (1) un `LoopedRecurrentCore` en las capas 14-19 con `max_loop_steps=2`, que aplica un segundo paso de las mismas capas con embeddings de paso (`loop.step_embed`, forma `[2, 2048]`), un puente de bajada/subida (`bridge_down` 2048→256 y `bridge_up` 256→2048 con activación SiLU y RMSNorm intermedia) y una fusión conmutable `h_out = h_0 + tanh(gate_alpha) · (h_1 - h_0)`; (2) una `ContinuousKvRing` con sinks fijos de 64 tokens no evictables y un anillo FIFO de 4096 entradas que aplica posiciones RoPE relativas al evictar, de modo que las distancias relativas entre claves activas y queries se preservan al desplazar el origen de referencia, con persistencia de metadatos en formato `YKVMETA1`; y (3) cuatro adaptadores Dynamic LoRA paralelos junto a motores neurales metacognitivos (`LoopControllerEngine` con umbral 0.5, `ChaosAnomalyDetector` y control manual mediante `/loop 2`) que deciden en tiempo de inferencia si se activa el segundo paso del bucle.

No se han proporcionado datos del proceso de entrenamiento o ajuste: la model card no indica número de tokens, composición del dataset, si hubo RLHF, DPO u otras técnicas de alineamiento, ni la cantidad de pasos de ajuste sobre el modelo base. Tampoco se detalla cómo se entrenaron los adaptadores Dynamic LoRA ni los motores neurales. Todo lo anterior debe considerarse "no disponible" a efectos de evaluación técnica.

## Capacidades

- Generación de texto en cinco idiomas declarados (inglés, turco, alemán, francés y español).
- Razonamiento con etiquetas `think` integradas en el vocabulario del modelo base (`think_start=128002`, `think_end=128003`).
- Llamada a herramientas (tool calling) con tokens dedicados (`tool_call_start/end`, `tool_resp_start/end`), lo que indica soporte para function calling estructurado.
- Conversaciones multi-turno con contexto acotado de 4096 tokens, manteniendo los 64 primeros tokens (sinks) como anclaje.
- Razonamiento en varios pasos mediante el núcleo recurrente activado dinámicamente por el `LoopControllerEngine` o el `ChaosAnomalyDetector`.
- Adaptación dinámica de comportamiento a través de cuatro adaptadores Dynamic LoRA paralelos.
- Persistencia y reanudación del estado de conversación a través de instantáneas `YKVMETA1`.
- Ejecución local offline en CPU x86-64 con cuantización Q4_0/Q8_0 y hasta 6 hilos.
- No se declaran capacidades de visión, audio u otras modalidades.

## Casos de uso

- Agentes locales offline tipo CLI o asistentes de escritorio: el runtime C++20 con soporte AVX2 permite ejecutar el modelo sin GPU y sin conexión, útil en entornos con restricciones de privacidad o sin acceso a Internet.
- Atención al cliente con historial largo en dispositivos de borde: la KV ring con sinks de 64 tokens mantiene el uso de RAM acotado independientemente de la duración total de la conversación, algo relevante en sesiones que superan la ventana de 4096 tokens.
- Generación de código con verificación iterativa: los tokens dedicados de tool calling (`tool_call_start/end`, `tool_resp_start/end`) facilitan integrar al modelo en pipelines que delegan la ejecución en herramientas externas (linters, tests) y realimentan el resultado.
- Investigación sobre decodificación con estado recurrente: el núcleo en bucle con `max_loop_steps=2` y la fusión conmutable `gate_alpha` permiten estudiar el equilibrio entre calidad y coste computacional en CPUs con AVX2.
- Sistemas de chat multilingües en turco, alemán, francés y español además de inglés: el vocabulario de 128 K compartido con SmolLM3-3B y la cuantización Q8_0 del embedding buscan preservar la calidad de representación de tokens multilingües.
- Evaluación de técnicas de memoria constante en serie: los campos `next_logical_pos`, `evicted_count` y `total_pushed` en las instantáneas `YKVMETA1` permiten instrumentar y analizar la convivencia entre atención con sinks y evicción FIFO.
- Educación e investigación sobre cuantización mixta: el formato `.yvr` con asignación Q8_0 en embeddings y Q4_0 en proyecciones es un caso aislado y reproducible para medir el impacto de la cuantización por grupos de 32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, ni comparativas con otros modelos 3B. El autor tampoco ha documentado throughput ni latencia numérica sobre el Ryzen 5 7530U, más allá de la restricción a 6 hilos y las instrucciones vectoriales soportadas (AVX2/FMA/F16C).

## Requisitos de hardware

- CPU objetivo: x86-64 con AVX2, FMA y F16C; referencia explícita en la model card: AMD Ryzen 5 7530U, limitado a `<= 6` hilos.
- VRAM estimada: no aplica, el runtime de referencia es CPU-only.
- RAM estimada: el repositorio ocupa 2.6 GB; con los pesos cuantizados en Q4_0 (proyecciones) y Q8_0 (embeddings y `lm_head`) debe esperarse un consumo de RAM del mismo orden, aunque el autor no publica una cifra concreta. La KV ring mantiene memoria O(1) respecto a la longitud total de la conversación.
- GPU: no se documenta soporte CUDA ni ROCm; no hay información sobre despliegue en A100, H100, RTX 4090 ni otras consumer GPU.
- Opciones de despliegue: el runtime propio en C++20 del repositorio `yunusemrejr/yaver` con el binario/engine de `src/model/`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers, ya que el formato de pesos es propietario (`.yvr` v1 y `.ylora` v1) y no safetensors/GGUF estándar.
- Latencia y throughput: no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| YAVER-Looped-3B-Q4-DynamicML | 3B | 4096 por defecto (sinks 64 + ring 4096) | `.yvr` propietario (Q4_0/Q8_0) | MIT (código/ext) + Apache 2.0 (pesos base) | Núcleo en bucle 14-19, Dynamic LoRA, KV ring O(1); sin benchmarks públicos |
| HuggingFaceTB/SmolLM3-3B | 3B | 65 536 (modelo base) | safetensors | Apache 2.0 | Modelo base del que deriva; sin extensiones de bucle ni KV ring; disponible estándar en transformers/vLLM |
| Llama 3.2 3B Instruct | 3B | 128 000 | safetensors, GGUF | Llama 3.2 Community License | Ampliamente soportado en llama.cpp y vLLM; requiere aceptación de licencia |
| Qwen2.5 3B Instruct | 3B | 32 768 nativo (hasta 131 072 con RoPE scaling) | safetensors, GGUF | Apache 2.0 | Soporte nativo de tool calling y cuantización GGUF, más ecosistema de despliegue |

Nota: los modelos comparables (SmolLM3-3B, Llama 3.2 3B, Qwen2.5 3B) son opciones estándar con soporte nativo en llama.cpp y vLLM; YAVER no declara compatibilidad con esos runtimes y está ligado a su runtime C++20 propio.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones independientes; cualquier uso en producción debe ir precedido de una evaluación propia sobre las tareas objetivo.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo día de esta ficha; no hay señal de uso o revisión comunitaria.
- El formato de pesos es propietario (`.yvr` v1 y `.ylora` v1) y no compatible de forma declarada con herramientas estándar (safetensors, GGUF, vLLM, llama.cpp), lo que dificulta su despliegue fuera del runtime del autor.
- La longitud de contexto por defecto es 4096 tokens, sensiblemente menor que la del modelo base SmolLM3-3B (65 536) y que la de Llama 3.2 3B (128 000). El comportamiento tras varias decenas de miles de tokens, cuando se han evictado múltiples entradas del anillo, no está evaluado.
- Los adaptadores Dynamic LoRA y los motores metacognitivos (`LoopControllerEngine`, `ChaosAnomalyDetector`) se describen con umbrales (0.5, 2 pasos) pero sin datos que justifiquen su calibración; existe riesgo de sobreactivación o infrautilización del bucle.
- Riesgo de alucinación habitual en un modelo 3B cuantizado a Q4_0; no se ha documentado el impacto de la cuantización mixta sobre la calidad de generación.
- La cobertura multilingüe se declara en cinco idiomas, pero no se aporta evaluación por idioma; el uso en español o turco sin validación previa es arriesgado.
- Licencia: el código, runtime y extensiones YAVER son MIT; los pesos base están bajo Apache 2.0 de SmolLM3-3B. Es obligatorio conservar los avisos (`NOTICE`) y cumplir ambas licencias en redistribuciones.
- La model card, el repositorio y el binario en C++20 están a cargo del autor; conviene auditar el código antes de ejecutarlo en entornos sensibles, ya que no hay revisión externa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/yunusemrejr/YAVER-Looped-3B-Q4-DynamicML-DynamicLoRA-ContinuousContext
- GitHub del runtime: https://github.com/yunusemrejr/yaver
- ModelScope: https://www.modelscope.ai/models/yunusemrejr/YAVER-Looped-3B-Q4-DynamicML-DynamicLoRA-ContinuousContext
- Especificación del formato binario (referenciada en la model card): `YVR_FORMAT.md`, `docs/YVR_FORMAT.md`
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
