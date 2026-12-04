# sadmN/aiden-duplex

## Resumen

Aiden Duplex es un asistente de voz full-duplex de caracter investigador y demostrativo, publicado por el usuario sadmN en Hugging Face. Combina un modelo base Qwen3.5-4B congelado con una capa de control propia entrenada mediante LoRA, un proyector y cabeceras de decisión que gestionan seis estados conversacionales distintos (responder, esperar, continuar, ceder el turno, mantener y descartar). El interés técnico no reside en el LLM subyacente, sino en esa capa de duplexación que permite escucha continua, backchannel, interrupción real (barge-in) y llamadas a herramientas mientras el sistema habla.

El modelo está pensado para ejecutarse en una única GPU RTX 5090 de 32 GB, con un consumo en tiempo de ejecución de aproximadamente 17 GB. Integra reconocimiento de voz mediante faster-whisper, síntesis de voz con Qwen3-TTS 1.7B CustomVoice (voz "Aiden") y un codificador Mimi para el procesamiento de audio. La licencia es "other", lo que obliga a revisar los términos antes de cualquier uso comercial.

La relevancia actual del proyecto radica en que aborda el problema de la duplexación en asistentes de voz, un aspecto habitualmente resuelto con heurísticas simples y que aquí se modela con una cabecera de control entrenada sobre prosodia y texto, evaluada con 2.739 decisiones retenidas y una precisión de 0,9982. No obstante, se trata de un artefacto de investigación sin garantías de nivel productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B congelado) + LoRA + proyector + cabeceras de control de 6 vías |
| Parametros totales | No disponible (repo de 9,4 GB; base de 4B mas adaptadores y cabeceras) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (modelo y voz TTS) |
| Licencia | other |
| Formato de pesos | safetensors (base) y checkpoint .pt (stage2_final.pt) |

## Arquitectura y entrenamiento

El sistema se articula en dos etapas. La etapa 1 comprende la carga del modelo, el contrato de datos y las cabeceras de entrenamiento. La etapa 2 produce el checkpoint final (`checkpoints/stage2_final.pt`), que contiene el thinker Aiden con LoRA, un proyector y las cabeceras de control. El modelo base Qwen3.5-4B permanece congelado y se le superpone la adaptación entrenada. La capa de duplexación es una cabecera de control de seis vías (`respond`, `wait`, `continue`, `yield`, `hold`, `stale`) que se lee en puntos de decisión y se alimenta tanto de prosodia como de texto.

El entrenamiento de las cabeceras se valida sobre 2.739 decisiones retenidas, con una precisión de control de 0,9982, y sobre pruebas específicas de onset (continue 225/225, yield 156/157), ventanas de silencio humano (376/376) y esperas por hesitación (120/120). El soporte de herramientas se apoya en llamadas XML nativas de Qwen, parseadas de forma atómica para evitar ejecuciones parciales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La integración de audio emplea faster-whisper para ASR, Qwen3-TTS 1.7B CustomVoice para TTS y un cargador Mimi vendorizado del proyecto personaplex/moshi.

## Capacidades

- Generación de texto y razonamiento conversacional sobre la base Qwen3.5-4B.
- Escucha continua: los frames de micrófono se ingieren siempre, incluso mientras el modelo habla.
- Backchannel: propuesta por prosodia más léxico de acknowledgment ("OK, OK", "mm-hm") que se traduce en `continue` y se excluye del historial de chat.
- Barge-in real: propuesta de `yield` por prosodia más confirmación de transcripción que cancela la época de respuesta en curso.
- Llamadas a herramientas nativas mediante XML de Qwen, con parseo atómico.
- Búsqueda web real mediante Tavily, con resultados tratados como datos y saneados.
- Estado `HOLD` con micrófono activo durante esperas de herramientas, con el resultado anexado al mismo turno sin repreguntar.
- Correcciones mediante ledger y cancelación de época.
- Síntesis de voz con Qwen3-TTS 1.7B CustomVoice ("Aiden"), emitida por cláusulas.
- Capacidades multilingües: no disponibles (solo inglés).

## Casos de uso

- Asistente de voz de escritorio con interrupción natural: el controlador mantiene el micrófono activo durante la respuesta y procesa `yield` para cancelar la época, lo que permite al usuario corregir o interrumpir sin pulsar botones.
- Demostración de duplexación para investigación en interacción humano-máquina: la cabecera de seis vías y las métricas de validación (0,9982 de precisión en 2.739 decisiones) sirven como banco de pruebas reproducible para estudiar turn-taking.
- Prototipo de atención al cliente con búsqueda web: la integración con Tavily permite responder consultas que requieren información actualizada, con los resultados saneados y sin tratarlos como instrucciones.
- Evaluación de latencia en pipelines de voz: las mediciones publicadas (prefill 100-111 ms, decode 39-41 ms/token, primer audio 1,5-2,5 s) permiten comparar arquitecturas de asistente en una RTX 5090.
- Base para asistentes con tool calling conversacional: el parseo atómico de llamadas XML y el estado `HOLD` son un patrón reutilizable en sistemas que deben esperar resultados de herramientas sin perder el hilo.
- Entorno de pruebas para correcciones en conversación: el ledger y la cancelación de época permiten implementar flujos donde el usuario rectifica un dato y el asistente reemplaza el detalle anterior.
- Investigación sobre backchannel y hesitación: los conjuntos de validación de ventanas de silencio (376/376) y esperas por hesitación (120/120) son útiles para estudiar cuándo debe callar un asistente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión de control (2.739 decisiones retenidas) | 0,9982 |
| Herramientas exactas (decodificación libre, límite 128 tokens) | 120/152 |
| Invocación de herramienta en primera petición | 68/69 |
| Onset `continue` | 225/225 |
| Onset `yield` | 156/157 |
| Ventanas de silencio humano | 376/376 |
| Esperas por hesitación humana | 120/120 |
| Retención (herramientas/inteligencia): tasa de llamada | 1,0 |
| Llamadas falsas | 0 |
| Bucles | 0 |

| Latencia (RTX 5090) | Valor |
|---|---|
| Prefill del thinker | 100-111 ms (prompt de 600-720 tokens) |
| Decode del thinker | 39-41 ms/token; TTFT 40-110 ms |
| TTS por cláusula | 1,2-2,5 s (aproximadamente 1x tiempo real) |
| Primer audio | ~1,5-2,5 s tras el turno |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: RTX 5090 (32 GB) probada; ~17 GB en uso en tiempo de ejecución.
- CPU/RAM: x86-64 moderno con al menos 32 GB de RAM.
- Sistema operativo: Linux con Python 3.12.
- Disco: ~25 GB (repo de 9 GB, checkpoints TTS/ASR/Mimi ~5 GB y entornos virtuales).
- Cabe en GPU de consumo: sí, en RTX 5090; no se documenta su funcionamiento en GPUs con menos VRAM.
- Despliegue: servidor propio incluido (`scripts/run_server.sh`), con dos entornos virtuales (thinker con transformers 5.x y voice con TTS/ASR/Mimi). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de latencia; el TTS es el cuello de botella estructural, con síntesis a ~1x tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiden Duplex | Base 4B + adaptadores | No disponible | Asistente de voz full-duplex con control de 6 vías | other | Hugging Face (sadmN/aiden-duplex) |
| Qwen3.5-4B (base) | 4B | No disponible | LLM de texto | No disponible | Público |
| Moshi (personaplex) | No disponible | No disponible | Modelo de diálogo de voz full-duplex | No disponible | Público |

La comparación con alternativas de la misma categoría (asistentes de voz full-duplex) no está disponible en la información proporcionada más allá de la referencia al cargador Mimi de personaplex/moshi.

## Limitaciones y advertencias

- VAD basado en energía (endpoint de 560 ms), sin VAD neuronal ni cancelación de eco del lado del servidor; se recomienda usar auriculares.
- La cabecera `wait` y la cabecera de actividad están entrenadas y validadas, pero no conectadas al controlador en vivo.
- Las herramientas de clima y documentación local son simuladas; solo Tavily es real.
- La voz TTS es únicamente en inglés y el modelo es de grado investigador, sin SLA de producto.
- El modo público no añade autenticación por sí mismo; debe combinarse con `ACCESS_CODE_FILE` o un proxy privado.
- Licencia "other": es necesario revisar los términos del autor antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.
- No se incluyen pesos ni código de avatar en el repositorio.
- El TTS limita la latencia del primer audio a 1,5-2,5 s, lo que condiciona la fluidez percibida.

## Enlaces

- Hugging Face: https://huggingface.co/sadmN/aiden-duplex
- Repositorio de Qwen3-TTS (referenciado para descarga de checkpoints): no disponible enlace directo en la información proporcionada
- faster-whisper (referenciado para ASR): no disponible enlace directo en la información proporcionada
- Mimi / personaplex-moshi (cargador vendorizado): no disponible enlace directo en la información proporcionada
