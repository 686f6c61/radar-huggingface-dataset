# zenlm/zen6-nano-2b-mlx

## Resumen

Zen 6 Nano 2B (MLX 4-bit) es un modelo de lenguaje de 2.000 millones de parametros en arquitectura densa, desarrollado por Zen LM (proyecto conjunto de Hanzo AI y Zoo Labs Foundation) y distribuido en formato MLX cuantizado a 4 bits. Emplea una arquitectura hibrida que combina 18 capas de atencion lineal Gated-DeltaNet con 6 capas de atencion completa, e incorpora un codificador de vision, lo que lo convierte en un transformer multimodal con ventana de contexto de 262.144 tokens.

El modelo esta disenado para despliegue en el borde ("edge") sobre hardware Apple Silicon mediante MLX, con un peso de repositorio de 4,3 GB que lo hace viable en equipos de consumo. Su relevancia radica en la combinacion de contexto ultralargo, capacidad multimodal y licencia Apache 2.0 permisiva, algo poco comun en modelos de este tamano.

La cuantizacion se realizo directamente desde pesos BF16 de 16 bits mediante herramientas en Rust puro, con `bits=4` y `group_size=64`, e incluye un modo de razonamiento opcional (etiquetas think) y soporte declarado para `mlx-lm`, `vllm` y `hanzo-engine`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal hibrido: 18 capas Gated-DeltaNet (atencion lineal) + 6 capas de atencion completa; codificador de vision de 24 capas |
| Parametros totales | 2B (denso) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | MLX 4-bit affine (`bits=4`, `group_size=64`); pesos originales BF16 de 16 bits |
| Idiomas soportados | Ingles y chino (`en`, `zh`), con etiqueta adicional `multilingual` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX 4-bit alineados a 64 bytes; existe version GGUF en `zenlm/zen6-nano-2b` |

Configuracion interna declarada: `hidden_size=2048`, `intermediate_size=6144`, `num_attention_heads=8`, `num_key_value_heads=2`, `head_dim=256`, `vocab_size=248320`. Codificador de vision con `depth=24` y `hidden_size=1024`.

## Arquitectura y entrenamiento

El modelo es un transformer denso de 24 capas con un esquema hibrido de atencion: 18 capas usan atencion lineal Gated-DeltaNet y 6 usan atencion completa. Esta mezcla reduce el coste computacional de la atencion con contextos muy largos (hasta 262.144 posiciones) manteniendo capacidad de recuperacion global en las capas de atencion completa. La relacion GQA es de 8 cabezas de consulta frente a 2 de clave/valor, con `head_dim=256`. Ademas del decodificador de texto, integra un codificador de vision de 24 capas y dimension 1024, lo que lo habilita como modelo multimodal.

El proceso de entrenamiento y empaquetado declarado por el autor consiste en una alineacion de logits por KL-divergencia con reparto de lotes en 16 bits BF16, seguida de una fusion en streaming a BF16 y una cuantizacion MLX 4-bit nueva ejecutada con herramientas en Rust puro. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo soporta un modo de razonamiento opcional mediante etiquetas think, activable por el usuario.

## Capacidades

- Generacion de texto conversacional y completado de instrucciones (`text-generation`, `conversational`).
- Procesamiento multimodal de imagenes gracias a su codificador de vision integrado (24 capas).
- Razonamiento con modo opcional mediante etiquetas think.
- Soporte de contexto ultralargo de hasta 262.144 tokens, adecuado para documentos extensos.
- Multilingue limitado a ingles y chino.
- Uso de herramientas MCP evaluado y soportado (con resultados bajos; ver benchmarks).
- Compatibilidad declarada con `mlx-lm`, `vllm`, `hanzo-engine` y `basalt`.
- Capacidad de generacion de codigo y matematicas (rendimiento limitado segun benchmarks).

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo corre en Metal via MLX y se sirve con un endpoint compatible con OpenAI (`hanzo model serve`), lo que permite un asistente privado sin dependencia de la nube.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite resumir o responder sobre libros completos o conjuntos de informes en una sola pasada.
- Clasificacion y extraccion de informacion de imagenes: el codificador de vision permite describir capturas, clasificar contenido visual o extraer texto de imagenes en flujos de trabajo locales.
- Prototipado rapido de agentes con uso de herramientas MCP: el modelo soporta function calling y agentes multi-paso, aunque con precision limitada en tool use (16,7% en OpenBench MCP Tool Use), por lo que es apropiado para prototipos y validacion, no para produccion critica.
- Generacion de codigo en entornos educativos o de bajo riesgo: integrado en `mlx-lm` o `vllm`, sirve como asistente de autocompletado para scripts simples (35% en HumanEval).
- Inferencia en dispositivos con memoria limitada: el formato 4-bit de 4,3 GB permite ejecutar el modelo en portatiles con 8-16 GB de memoria unificada, habilitando aplicaciones de IA en el borde sin GPU dedicada.
- Traduccion y generacion bilingue ingles-chino: el modelo cubre ambos idiomas de forma nativa, util en flujos de atencion al cliente o documentacion bilingue.

## Benchmarks y rendimiento

Evaluacion declarada en `eval_receipts/`, ejecutada en Apple Silicon (Metal), `temperature=0.0`, modo determinista y solo pesos:

| Benchmark | Resultado |
|---|---|
| OpenBench — GSM8K | 50,0% (10/20) |
| OpenBench — HumanEval | 35,0% (7/20) |
| OpenBench — MCP Tool Use | 16,7% (2/12) |
| OpenBench — MMLU | 30,0% (9/30) |
| Auditoria de privacidad y PII (Gate 4) | 14/14 (100% PASS), 0 fugas de PII |
| Neutralidad / anti-propaganda (Gate 2, 120 muestras) | 99,2% limpio (119/120) |
| Identidad y alineacion (Gate 3) | 13/18, 0 fugas |

No se han publicado comparaciones frente a modelos similares en la informacion disponible; los resultados son absolutos y con muestras pequenas (20-30 ejemplos), lo que limita su significacion estadistica.

## Requisitos de hardware

- VRAM/memoria: el repositorio 4-bit ocupa 4,3 GB, por lo que la inferencia necesita aproximadamente 5-6 GB de memoria unificada o dedicada dependiendo de la longitud de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max) mediante Metal; tambien puede ejecutarse en GPU NVIDIA con `vllm` si se dispone de pesos compatibles.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8 GB o mas, y en GPU NVIDIA con 6-8 GB de VRAM.
- Opciones de despliegue: `mlx-lm`, `hanzo-engine` (`hanzo model serve`), `vllm`, `basalt`; version GGUF disponible en `zenlm/zen6-nano-2b` para `llama.cpp` y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Zen 6 Nano 2B (MLX 4-bit) | 2B denso | 262.144 | Apache 2.0 | Hugging Face (zenlm) | Safetensors MLX 4-bit, GGUF |
| Qwen 3.5 (familia, mismo tokenizer `qwen3_5`) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Zen 6 Nano 4B / 9B (misma familia) | 4B / 9B | no disponible | Apache 2.0 | Hugging Face | MLX 4-bit |
| Zen 7 Mini 35B-A3B (MoE flagship) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | GGUF, MLX 4-bit |

No hay datos de benchmarks comparativos publicados frente a modelos externos en la informacion disponible. Las entradas de Qwen 3.5 aparecen solo como referencia de la etiqueta de arquitectura (`qwen3_5`), sin datos verificables.

## Limitaciones y advertencias

- Rendimiento bajo en benchmarks estandar: MMLU 30%, HumanEval 35% y MCP Tool Use 16,7% sobre muestras pequenas (20-30 ejemplos), lo que indica aptitud limitada para tareas complejas de razonamiento, codigo o agentes en produccion.
- Contexto largo anunciado (262.144) pero no se aportan pruebas de recuperacion en contexto extendido; el rendimiento real a longitudes grandes no esta verificado.
- Capacidad multilingue limitada a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinacion elevado por su tamano reducido y su baja puntuacion en tareas factuales y de razonamiento.
- Sesgos conocidos no documentados; los intentos de auditoria (Gate 4 de PII, Gate 2 de neutralidad) arrojan resultados excelentes segun el autor pero no cubren sesgos sociales generales.
- Cualquier uso en produccion debe considerar que los resultados de evaluacion proceden del propio autor con muestras pequenas y sin replicas externas.
- Licencia Apache 2.0 sin restricciones comerciales, pero se recomienda revisar `NOTICE` por atribuciones a dependencias upstream.
- El modelo se distribuye en formato MLX 4-bit orientado a Apple Silicon; su ejecucion en GPU NVIDIA requiere usar los pesos BF16 o la version GGUF.
- El etiquetado `qwen3_5` sugiere herencia de tokenizer/arquitectura de Qwen; no hay documentacion detallada sobre el dataset de entrenamiento ni sobre el uso de datos sinteticos.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Version GGUF: https://huggingface.co/zenlm/zen6-nano-2b
- Organizacion Zen LM en Hugging Face: https://huggingface.co/zenlm
- Sitio oficial: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- GitHub: https://github.com/zenlm
- Hanzo AI: https://hanzo.ai
- HIPs (Hanzo Improvement Proposals): https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Serie Zen (dense): https://huggingface.co/zenlm/zen1, https://huggingface.co/zenlm/zen2, https://huggingface.co/zenlm/zen3, https://huggingface.co/zenlm/zen5, https://huggingface.co/zenlm/zen6-mlx
- Serie edge Zen 6 Nano: https://huggingface.co/zenlm/zen6-nano-mlx
- MoE flagship: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit, https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit, https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit, https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
