# orz99/realtime1-mini-thinker

## Resumen
Fish Audio Realtime1-Mini-Thinker es un modelo de razonamiento de voz a texto de tipo speech-in/text-out, de pesos abiertos, con 35B de parámetros totales y 3B activos por token (MoE híbrido). Lo desarrolla Fish Audio y es el componente de razonamiento que hay detrás de su agente de voz full-duplex en tiempo real Realtime1-Mini. El modelo escucha audio crudo del interlocutor mediante un codificador de audio causal en streaming, sin transcripción ASR intermedia, razona en un bloque explícito de etiquetas think y emite una respuesta hablable o una llamada a herramienta estructurada.

Su relevancia actual radica en que combina tres piezas poco habituales en modelos abiertos de esta categoría: un codificador de audio causal con ventana deslizante solo hacia el pasado (255 tokens, unos 20 s), un backbone híbrido de 40 capas con 30 capas de atención lineal Gated DeltaNet y 10 de atención completa con GQA, y una cabeza de predicción multi-token (MTP) para decodificación especulativa. El contexto alcanza 262.144 tokens, lo que permite mantener llamadas largas compactando los bloques de razonamiento de turnos anteriores.

La licencia es la Fish Audio Community License 1.1, con soporte declarado de inglés y chino. El modelo se publica en formato safetensors en `bfloat16` y su repo ocupa 72,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE: 40 capas (30 Gated DeltaNet de atención lineal + 10 de atención completa con GQA), clase `fish_omni` / `FishOmniModel` |
| Parametros totales | 36.169.431.552 (35B-A3B según la model card) |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Fish Audio Community License 1.1 (`other`) |
| Formato de pesos | safetensors (`bfloat16`) |
| Codificador de audio | Transformer causal de 32 capas, `d_model=1280`, 20 cabezas, FFN 5.120, GELU, RoPE (`rope_base=10000`, hasta 32.000 posiciones), ventana deslizante `[255, 0]` |
| Frontend de audio | 16 kHz, log-mel de 128 bins (`n_fft=400`, `win_length=400`, `hop_length=160`, `pad_multiple=640`, `mel_center=false`) |
| Stem convolucional | Tres convoluciones 2D con stride 2 (`downsample_hidden_size=480`) por bloque de 1 s; ~13 tokens/s (~780 tokens/min) |
| Proyector | MLP de dos capas (1280 -> 2048) hacia el espacio de embeddings del modelo de lenguaje |
| Backbone de lenguaje | `fish_omni_text`, inicializado desde Qwen3.5-35B-A3B; `hidden_size=2048`, `vocab_size=252.288` |
| Detalle de atención completa | 16 cabezas Q, 2 cabezas KV (GQA), `head_dim=256`, output gate, QK-norm, RoPE parcial (0,25, `rope_theta=1e7`) |
| Detalle de Gated DeltaNet | 16 cabezas key / 32 cabezas value (`dim=128`), convolución corta con kernel 4 |
| FFN MoE | 256 expertos enrutados (top-8, `moe_intermediate_size=512`) + 1 experto compartido con gate (512) en cada capa |
| Decodificacion especulativa | 1 capa MTP (`mtp_num_hidden_layers=1`) con borrador de 3 tokens |
| Decodificador de audio | Ninguno (`audio_decoder_config: null`); entrada de voz, salida de texto o llamada a herramienta |
| Modelos base | Qwen/Qwen3.5-35B-A3B, Qwen/Qwen3-Omni-30B-A3B-Captioner |
| Tamano del repo | 72,4 GB |

## Arquitectura y entrenamiento
El modelo es un híbrido de atención lineal y atención completa. De las 40 capas, 30 son Gated DeltaNet (atención lineal con convolución corta de kernel 4) y 10 son de atención completa con GQA (16 cabezas Q, 2 KV, `head_dim=256`) con RoPE parcial, QK-norm y output gate. La consecuencia práctica es que la caché KV solo crece en 10 de las 40 capas, lo que reduce el coste de memoria en contextos largos de hasta 262.144 tokens. El bloque feed-forward es MoE con 256 expertos enrutados top-8 más un experto compartido con gate, y un total de 3B parámetros activos por token sobre 35B totales.

El codificador de audio es un Transformer causal de 32 capas convertido desde el codificador de Qwen3-Omni-30B-A3B-Captioner: se pasa de bidireccional a causal con RoPE y ventana deslizante solo hacia el pasado de 255 tokens (unos 20 s). Cada bloque de 1 s se codifica una sola vez al llegar y no se revisa, lo que da unos 13 tokens de audio por segundo y unos 780 tokens por minuto. Un proyector MLP de dos capas (1280 -> 2048) inserta esos tokens en el espacio de embeddings del modelo de lenguaje. Además, incorpora una capa MTP para decodificación especulativa con borrador de 3 tokens.

El entrenamiento se organiza en cuatro fases: (1) conversión y alineación del codificador causal frente al Thinker congelado, primero solo el proyector y después codificador más proyector, quedando el cuerpo del codificador congelado en fases posteriores; (2) mid-training audio-texto sobre secuencias mixtas de audio y texto para aprender comprensión de audio sin perder razonamiento textual; (3) SFT en dos etapas, primero reanclando el razonamiento en etiquetas think sobre prompts de audio y después entrenando comportamiento multi-turno de agente telefónico (llamadas a herramientas, confirmación de identificadores, recuperación de errores y respuestas concisas tras interrupciones); y (4) RL con GRPO sin penalización KL en tres etapas (comprensión de audio, diálogo y agente) en llamadas telefónicas simuladas de 8 kHz con ruido e interrupciones, optimizando conjuntamente el resultado de la tarea, las restricciones de estilo hablado y el presupuesto de razonamiento por turno.

## Capacidades
- Razonamiento directo sobre audio crudo: consume audio sin transcripción ASR intermedia y razona en un bloque explícito de etiquetas think antes de responder.
- Generación de texto hablable y de llamadas a herramienta estructuradas (`<tool_call>`) en el mismo modelo.
- Soporte de tool calling / function calling orientado a agentes telefónicos.
- Razonamiento multi-paso y agentes: la SFT y el RL incluyen comportamiento multi-turno, confirmación de identificadores y recuperación de errores.
- Comprensión de audio en streaming causal: cada bloque de 1 s se codifica una vez y no se revisa.
- Contexto largo de 262.144 tokens con compactación de bloques de razonamiento de turnos previos.
- Decodificación especulativa integrada mediante cabeza MTP de 1 capa y borrador de 3 tokens.
- Capacidades multilingües limitadas a inglés y chino.
- Comprensión y razonamiento de audio evaluados en MMSU (84,3) y MMAR (72,0).
- No incluye decodificador de audio: no genera voz por sí mismo, requiere un motor TTS externo.

## Casos de uso
- Atención al cliente telefónica automatizada: el modelo gestiona llamadas multi-turno con audio ruidoso de 8 kHz e interrupciones del interlocutor, gracias a su entrenamiento específico en llamadas simuladas y a un contexto de 262.144 tokens que permite mantener el histórico de la llamada.
- Agentes de voz full-duplex en tiempo real: combinado con un detector de turno en streaming (Fish Audio ATD, 320 ms) y un motor TTS en streaming, forma un agente compatible con la API OpenAI Realtime; el modelo aporta el razonamiento y la decisión de responder o llamar a una herramienta.
- Verificación de identidad y recogida de datos en llamadas: la SFT incluye confirmación de identificadores y recuperación de errores, de modo que el modelo puede pedir y reconfirmar datos antes de ejecutar una acción.
- Enrutado a herramientas en centralitas y CRMs: el modelo emite bloques `<tool_call>` estructurados que un orquestador puede ejecutar para consultar pedidos, agendar citas o escalar a un humano.
- Análisis de audio con razonamiento: tareas de comprensión y razonamiento sobre audio evaluadas en MMSU y MMAR, útiles para clasificación y resumen de contenido sonoro con justificación explícita en el bloque de razonamiento.
- Respuestas concisas tras interrupción: el entrenamiento incluye respuestas breves posteriores a interrupciones, adecuado para asistentes donde el usuario corta al sistema a mitad de frase.
- Transcripción y resumen de llamadas con razonamiento posterior: aunque no es un ASR puro, el modelo puede razonar sobre el audio recibido y producir texto estructurado para registro o análisis posterior.

## Benchmarks y rendimiento
Los resultados publicados corresponden a la evaluación oficial de Artificial Analysis Speech-to-Speech v2.1 sobre el endpoint de producción completo de Fish Audio, que combina Realtime1-Mini-Thinker, Fish Audio ATD y TTS en streaming. No son medidas aisladas del modelo.

| Benchmark | Resultado | Notas |
|---|---|---|
| Artificial Analysis Speech-to-Speech v2.1 (S2S Index) | 84,9 | Endpoint de producción completo |
| Big Bench Audio | 99,7 | Endpoint de producción completo |
| τ-Voice 2.0 | 80,7 | Incluye 95,3 en telecom |
| MMSU | 84,3 | Lidera modelos abiertos de tamaño similar o menor |
| MMAR | 72,0 | Lidera modelos abiertos de tamaño similar o menor |

No se han publicado en la información disponible resultados aislados del modelo en benchmarks estándar de texto como MMLU, HumanEval o GSM8K, ni comparativas numéricas con modelos concretos en esas pruebas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con 36.169.431.552 parámetros en `bfloat16`, los pesos ocupan aproximadamente 72 GB, por lo que la inferencia en precisión nativa requiere del orden de 80 GB de VRAM más la caché KV y el estado del codificador de audio.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, el despliegue en `bfloat16` encaja en GPU de 80 GB (A100 80GB, H100 80GB) o en configuraciones multi-GPU; no se indica soporte ni rendimiento en GPU de consumo.
- Cabe en GPU de consumo: no disponible. No se documentan cuantizaciones (GGUF, AWQ, GPTQ) en la información proporcionada, por lo que no se puede confirmar el encaje en RTX 4090 u otras.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). La arquitectura requiere el runtime `fish_omni` / `FishOmniModel` y un codificador de audio causal propio.
- Latencia y throughput estimados: no disponibles. Como referencia de diseño, el codificador produce ~13 tokens de audio por segundo (~780 tokens/min) y el detector de turno asociado opera con 320 ms de streaming; la decodificación especulativa con MTP de 3 tokens está pensada para reducir latencia de generación.
- Nota de memoria: la caché KV solo crece en 10 de las 40 capas (las de atención completa), lo que reduce el coste de contexto largo frente a un transformer denso equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish Audio Realtime1-Mini-Thinker | 35B totales / 3B activos (MoE) | 262.144 tokens | S2S Index 84,9; MMSU 84,3; MMAR 72,0 | Fish Audio Community License 1.1 | Pesos abiertos en Hugging Face (safetensors) |
| Qwen/Qwen3.5-35B-A3B | 35B totales / 3B activos (MoE) | No disponible | No disponible | No disponible | Base del backbone de lenguaje |
| Qwen/Qwen3-Omni-30B-A3B-Captioner | 30B totales / 3B activos (MoE) | No disponible | No disponible | No disponible | Origen del codificador de audio |
| Fish Audio realtime1-mini-atd | No disponible | No disponible | No disponible | Fish Audio Community License 1.1 | Componente complementario de detección de turno (320 ms) |

No se dispone en la información proporcionada de resultados comparativos numéricos frente a otros modelos de voz abiertos de tamaño similar; la model card solo afirma que lidera modelos abiertos de tamaño similar o menor en MMSU y MMAR.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; como modelo de razonamiento con bloque de pensamiento explícito, el contenido del bloque no debe tratarse como verificado.
- Idiomas: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Licencia: Fish Audio Community License 1.1, no es una licencia permisiva estándar; hay que revisar sus términos antes de uso comercial.
- No genera audio: `audio_decoder_config` es nulo, por lo que requiere un motor TTS externo para producir voz.
- Dependencia del stack: el despliegue exige el runtime `fish_omni` y el codificador de audio causal; no se documentan formatos cuantizados ni integraciones con servidores de inferencia habituales.
- Ventana de audio limitada: el codificador causal usa una ventana deslizante solo hacia el pasado de 255 tokens (unos 20 s), de modo que la información de audio más antigua deja de estar disponible para el codificador.
- Entrenamiento orientado a llamadas telefónicas de 8 kHz con ruido e interrupciones; el comportamiento fuera de ese dominio (audio de alta fidelidad, música, otros idiomas) no está documentado.
- Los benchmarks de voz publicados corresponden al endpoint de producción completo, no al modelo aislado, por lo que no deben atribuirse íntegramente a este modelo.
- Compactación de razonamiento: los bloques de pensamiento de turnos anteriores del asistente se descartan para mantener las llamadas compactas, lo que puede perder trazabilidad en conversaciones muy largas.
- Repo de 72,4 GB y pesos en `bfloat16`: el coste de almacenamiento y de VRAM es alto para un modelo de 3B activos.

## Enlaces
- Hugging Face: https://huggingface.co/orz99/realtime1-mini-thinker
- Fish Audio: https://fish.audio
- Live Agents: https://fish.audio/agents
- Companion Turn Detector (ATD): https://huggingface.co/fishaudio/realtime1-mini-atd
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- Fish Audio Drama 3 (TTS): https://huggingface.co/fishaudio/drama-3
- Fish Audio S2-Pro (TTS): https://huggingface.co/fishaudio/s2-pro
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Modelo base Qwen3-Omni-30B-A3B-Captioner: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Captioner
