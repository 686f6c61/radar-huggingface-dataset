# takenokoda/QwengramMini-0.2B-JA

## Resumen

QwengramMini-0.2B-JA es un modelo de lenguaje de 195,87 millones de parámetros desarrollado por el usuario takenokoda, entrenado desde cero (full-scratch) para conversación cotidiana en japonés. Utiliza una arquitectura compatible con `Qwen3ForCausalLM` (28 capas, `d_model=768`, `ffn=2048`, GQA 12Q/2KV, QK-Norm, RoPE con theta 100.000) y un tokenizador SentencePiece Unigram propio de 32.768 tokens especializado en japonés.

Su rasgo diferencial es el módulo XMemTransfer Engram, un reader dual-layer (capas 2 y 13) con 4 ramas con compuerta y una short-conv causal (`k=4`) de 7,48 millones de parámetros adicionales, que descarga parte del conocimiento del modelo a una tabla PLE congelada (procedente según el autor de un Qwen4-35B-A3B) almacenada en un sidecar (`engram_reader.safetensors`). El modelo puede cargarse directamente con `transformers`, pero la calidad conversacional completa requiere un motor de inferencia que soporte Engram y la tabla PLE asociada.

Es relevante por su enfoque poco habitual: un modelo japonés de bolsillo entrenado íntegramente desde cero con 18,89B tokens acumulados, pensado para despliegue ligero en CPU o GPU de consumo, y por experimentar con la separación entre parámetros del backbone y conocimiento externo (Engram). Su licencia no está declarada y el modelo es muy reciente (publicado el 25 de diciembre de 2026, con cero descargas), por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con `Qwen3ForCausalLM` + XMemTransfer Engram sidecar (dual-layer, capas 2 y 13) |
| Parametros totales | 195.868.928 (backbone) + 7,48 M (Engram reader); ~203 M en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (`max_pos=8192`); entrenamiento hasta `seq_len=2048` |
| Tipos de cuantizacion | No disponible (pesos exportados en BF16; no se documentan cuantizaciones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, `engram_reader.safetensors`), configuraciones JSON y tokenizador SentencePiece |

Detalles adicionales del backbone: 28 capas, `d_model=768`, `ffn=2048`, GQA con 12 cabezas de consulta y 2 de clave/valor, QK-Norm y RoPE con `theta=100.000`. Tokenizador propio SentencePiece Unigram de 32.768 tokens con plantilla de chat incluida. Precisión BF16 exportada desde los pesos EMA de `best.pt`, con verificación de paridad de logits en FP32.

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only estándar de tipo Qwen3, sin capas recurrentes ni híbridas. Sobre él se añade el XMemTransfer Engram: dos capas reader (2 y 13) con cuatro ramas con compuerta y una convolución causal corta (`k=4`) que consultan una tabla PLE congelada. Según la model card, parte del conocimiento del modelo se descarga a esa tabla, de modo que el backbone de 195,87 M parámetros no contiene toda la información por sí solo: el reader y la tabla PLE actúan como memoria externa. No se documenta el mecanismo exacto de recuperación ni el tamaño completo de la tabla PLE (se menciona un "Hot Subset" de 4,5 GB).

El entrenamiento se dividió en cuatro fases acumulando 18,89B tokens: Stage 1a de preentrenamiento con 10,50B tokens a `seq_len=1024`; Stage 1b con Engram con 6,50B tokens a `seq_len=2048` (17,00B acumulados, PPL de validación `val_main` de 15,21); Stage 2 de anillamiento conversacional con 1,89B tokens (94,6% web japonés cotidiano y 5,4% conversación, máximo 4 épocas, con `--doc-mask`, WSD Linear Decay, EMA y Tail Soup; PPL `val_anneal` de 14,60); y SFT con Engram sobre 50.290 ejemplos durante 2,0 épocas, con estilo de cortesía cercana y suave, excluyendo Markdown, emojis y muletillas típicas de IA (CE en `holdout` de 2,3552, PPL de 10,54). No se menciona RLHF ni DPO. La plantilla de chat es `<s><|user|>{user_message}</s><|assistant|>{assistant_message}</s>`.

## Capacidades

- Generación de texto conversacional en japonés cotidiano, con registro cercano y cortés.
- Diálogo multiturno mediante la plantilla de chat `<|user|>` / `<|assistant|>`.
- El estilo SFT excluye deliberadamente Markdown, emojis y frases hechas de asistente, por lo que la salida es prosa limpia.
- Memoria externa vía Engram: recuperación de conocimiento desde la tabla PLE cuando se usa un motor compatible.
- No se documentan capacidades de razonamiento extendido, modo thinking, tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.
- Capacidad multilingüe limitada al japonés (`ja`); no se declaran otros idiomas.
- No se documenta soporte de decodificación especulativa ni atención lineal.

## Casos de uso

- Chatbot de acompañamiento en japonés para apps móviles o webs de bajo tráfico: el modelo de ~200 M parámetros puede ejecutarse en CPU o en una GPU de consumo, gestionando conversaciones multiturno dentro de su ventana de 8.192 tokens y con un registro natural y sin Markdown.
- Prototipado de asistentes conversacionales japoneses en entornos de investigación: permite experimentar con la arquitectura Engram (backbone + tabla PLE + reader) con un coste de cómputo mínimo frente a modelos de miles de millones de parámetros.
- Generación de respuestas cortas en foros o comentarios: por su entrenamiento en japonés cotidiano y su estilo sin emojis ni Markdown, encaja en respuestas de texto plano de 1 a 3 frases.
- Evaluación comparativa de técnicas de memoria externa: sirve como banco de pruebas para medir la contribución del reader Engram frente al backbone aislado, ya que el modelo puede cargarse tanto con `AutoModelForCausalLM` como con el motor Engram.
- Despliegue en dispositivos con recursos limitados: con ~0,4 GB de repositorio en BF16, el modelo cabe en un Raspberry Pi o en una Jetson para demos offline de conversación en japonés (sin la tabla PLE completa, la calidad será reducida).
- Fine-tuning ligero para dominios concretos: su tamaño permite LoRA o ajuste completo en una única RTX 4090, por ejemplo para atención al cliente en japonés o asistentes de una temática específica, partiendo de la plantilla de chat y el tokenizador japonés ya preparados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de validación internas del entrenamiento:

| Metrica | Valor |
|---|---|
| `val_main` PPL (Stage 1b) | 15,21 |
| `val_anneal` PPL (Stage 2) | 14,60 |
| `holdout` CE (SFT) | 2,3552 |
| `holdout` PPL (SFT) | 10,54 |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,4 GB en BF16 para el backbone (195,87 M parámetros × 2 bytes) más el reader de 7,48 M parámetros; en FP32, ~0,8 GB. El repositorio completo ocupa 0,4 GB.
- Si se usa el motor Engram con la tabla PLE completa o el "Hot Subset" de 4,5 GB, el requisito de memoria sube a varios GB adicionales (al menos ~5 GB de RAM/VRAM para el subset).
- GPU recomendadas: cualquier GPU con >= 8 GB es sobrada; modelos como RTX 4090, A100 o H100 son innecesarios para el backbone, pero pueden usarse para el motor Engram con la tabla PLE.
- Cabe en GPU de consumo: sí, en cualquier GPU desde 4 GB (GTX 1650, RTX 3050, RTX 4060, etc.) y también en CPU.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM` + `AutoTokenizer`), además de text-generation-inference y endpoints compatibles según los tags del Hub; para Engram se requiere un motor de inferencia específico no detallado en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Precisión recomendada en carga: `torch_dtype=torch.bfloat16`, con `temperature=0.7`, `top_p=0.9` y `repetition_penalty=1.12` en el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| QwengramMini-0.2B-JA | ~203 M (incl. Engram) | 8.192 | 18,89B tokens, japonés, full-scratch | No disponible | Hugging Face (0 descargas) | Arquitectura Qwen3 + Engram sidecar, solo japonés |
| Qwen3-0.6B | 0,6B | 32.768 | Preentrenamiento multilingüe | Apache 2.0 | Hugging Face | Arquitectura Qwen3 de referencia; multilingüe y con datos de benchmarks |
| Qwen3-0.6B-base / instruct | 0,6B | 32.768 | SFT y RL | Apache 2.0 | Hugging Face | ~3× más parámetros, contexto 4× mayor, soporte de tool calling |
| Modelos japoneses pequeños (p. ej. familia Sarashina o similares) | 0,1–0,5B | No disponible | Japonés | Variables | Hugging Face | No se dispone de datos verificados en esta información para una comparación numérica |

La comparación cuantitativa de rendimiento no está disponible porque el modelo no publica benchmarks y no hay evaluación frente a Qwen3 o modelos japoneses equivalentes.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no se garantiza el uso comercial; debe contactarse con el autor antes de desplegarlo en producción.
- El modelo es un artefacto experimental con 0 descargas y 0 likes en el momento del análisis; no hay validación independiente de su calidad.
- Dependencia crítica del Engram: cargado solo con `transformers`, el backbone no contiene parte del conocimiento descargado a la tabla PLE, por lo que la calidad conversacional será inferior a la reportada; la tabla PLE o el "Hot Subset" de 4,5 GB no se distribuyen en el repositorio.
- Solo japonés: no se espera un rendimiento aceptable en castellano, inglés ni otros idiomas.
- Ventana de contexto nominal de 8.192 tokens, pero el entrenamiento no superó `seq_len=2048`; el comportamiento más allá de 2.048 tokens no está verificado.
- Riesgo de alucinación propio de un modelo de ~200 M parámetros: no debe usarse para consultas factuales o tareas de razonamiento complejo.
- No se documentan seguridad, moderación ni filtrado de contenido; el modelo puede generar respuestas inapropiadas.
- El estilo SFT excluye Markdown y emojis a propósito, lo que limita su uso en escenarios que requieran formato enriquecido.
- Sin cuantizaciones publicadas (GGUF/AWQ), el despliegue en `llama.cpp` u Ollama no está soportado de forma directa en la información disponible.
- No hay sesgos documentados ni evaluación de robustez publicada.

## Enlaces

- Hugging Face: https://huggingface.co/takenokoda/QwengramMini-0.2B-JA
- Referencia de la arquitectura base: Qwen3 (documentación y pesos en el ecosistema Hugging Face/Qwen)
- Paper del mecanismo Engram/PLE referenciado indirectamente por la model card: no disponible
- Repositorio de código del autor o motor de inferencia Engram: no disponible
- Demo o blog del autor: no disponible
