# UnimeType/Transliteration-3.5-zh-9B-Safetensors

## Resumen

UnimeType Transliteration 3.5 `zh-en` 9B es un modelo especializado en transliteración para métodos de entrada (IME) de chino simplificado con inglés intercalado, desarrollado por UnimeType. Se obtiene mediante ajuste fino completo (SFT) del modelo base Qwen/Qwen3.5-9B en precisión BF16, y dedica la totalidad de sus 9B parámetros a convertir borradores en pinyin a texto chino conservando intactos términos en inglés, identificadores de código, números y URLs.

El modelo resuelve el problema de la conmutación de teclados en flujos de trabajo bilingües: permite escribir en ASCII limpio y convertir el pinyin en el sitio sin salir de la aplicación. Emplea el protocolo propietario `unimetype-convert-short-v3`, con soporte de segmentación silábica, red de palabras de bigramas chinos (`v4`), reconversión de salidas rechazadas y léxico personalizado.

Su relevancia radica en que usa entrenamiento con conciencia de cuantización (QAT) de 6 bits sobre las 248 capas lineales, de modo que las versiones MLX de 6 bits y GGUF de 4/8 bits mantienen la fidelidad del BF16. El autor reporta un 87,2% (231/265) en `product-v2/chinese` frente al 84,5% de un modelo en la nube, y un 89,2%/89,9% en un conjunto ciego de 268 frases. La arquitectura es la del transformer de Qwen3.5; la longitud de contexto no se especifica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo), QAT 6-bit (MLX), GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | chino (simplificado) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), MLX, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en BF16 sin cuantizar y se somete a ajuste fino completo (full-parameter SFT) para la tarea específica de transliteración pinyin-chino con inglés intercalado. Emplea el protocolo `unimetype-convert-short-v3`, con 0 tokens de prompt de sistema, segmentación de sílabas e integración de red de palabras de bigramas chinos y `reconvert` y `lexicon`. Fue entrenado con un 31-34% de dropout de retícula (no-lattice) para funcionar tanto con clientes que aportan sugerencias de lattice como sin ellas.

La innovación técnica más destacable es el entrenamiento con conciencia de cuantización (QAT) de 6 bits con grupo `g=64` y destilación KL aplicado a las 248 capas lineales, de modo que las variantes cuantizadas preservan la fidelidad del BF16 (delta de NLL ≤ 0,0007). El modelo también protege estructuras (URLs, `@handles`, rutas y fragmentos marcados `[[UNIMETYPE_PROTECTED_*]]`) y aplica espaciado CJK-ASCII limpio. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO.

## Capacidades

- Transliteración de pinyin a chino simplificado con inglés intercalado preservado en el sitio.
- Manejo de pinyin difuso (nasales `n/ng`, retroflexión `z/zh`, transposiciones por tecleo rápido).
- Protección de estructura: espaciado CJK-ASCII y números, listas ordenadas de Markdown, URLs, `@handles`, rutas y fragmentos marcados.
- Reconversión de salidas rechazadas (`rejected_outputs`), devolviendo `UNIMETYPE_NO_ALTERNATIVE` cuando se agotan las alternativas.
- Personalización mediante léxico por usuario (`lexicon`).
- Funcionamiento con o sin sugerencias de lattice del cliente (compatible con clientes móviles sin pistas).
- Determinismo: evaluación con `temperature = 0`.
- Generación de texto conversacional propia de la tarea IME; no se documentan capacidades de visión ni audio.

## Casos de uso

- Escritura bilingüe en aplicaciones de productividad: redactar en chino con términos técnicos en inglés, identificadores de código y números sin cambiar de teclado ni activar y desactivar el modo chino.
- Atajos de teclado limpios en herramientas creativas y técnicas: mantener ASCII puro para shortcuts en Figma, Blender o Photoshop y comandos LaTeX en Overleaf, y convertir el pinyin aparte.
- Chat de mensajería multi-aplicación: conversar en Slack, Mail, WhatsApp o WeChat conservando `@handles` y URLs intactos.
- Terminal e IDE: protege rutas y comandos mientras se redacta documentación o comentarios en chino.
- Gaming con control WASD: permite escribir texto en ASCII y convertir pinyin sin interferir con las teclas de control.
- Escritorio y móvil sin pistas de lattice: el dropout de no-lattice durante entrenamiento permite conversión en clientes personalizados que no envían sugerencias de segmentación.
- Corrección de borradores rechazados: el flujo `reconvert` permite rechazar una salida previa y obtener una alternativa.

## Benchmarks y rendimiento

La tabla detallada del autor contrasta Kimi K3.1 Pro y DeepSeek V4.1 Flash con el modelo; en la información disponible los datos completos por columna solo aparecen parcialmente. Resultados reportados para este modelo (`product-v2/chinese` 231/265, 87,2%; conjunto ciego `blind_268` exacto 89,2%/laxo 89,9%; `reconvert` 93,2%; `lexicon` 92,3%; `keep` 0 dañados; y 0 variantes dañadas) se comparan con DeepSeek V4.1 Flash (84,5% en `product-v2/chinese`). El modelo base Qwen3.5-9B sin ajuste no se incluye en la tabla de la información disponible.

| Modelo | `product-v2/zh` | `blind_268` exacto/laxo | `reconvert` | `lexicon` |
|---|---:|---:|---:|---:|
| UnimeType 3.5-zh 9B | 87,2% (231/265) | 89,2% / 89,9% | 93,2% | 92,3% |
| DeepSeek V4.1 Flash (nube) | 84,5% | no disponible | no disponible | no disponible |
| Kimi K3.1 Pro (nube) | no disponible | no disponible | no disponible | no disponible |

Medidas de latencia: P50 de 401 ms en Apple M5 Pro (MLX 6-bit) para el 9B; anteriormente se menciona P50 de 197 ms para el 4B.

## Requisitos de hardware

- VRAM estimada: ~5,7-7,3 GB en cuantización 6-bit/Q4_K_M; el repo BF16 ocupa 17,9 GB.
- GPU recomendadas: Apple Silicon (M5 Pro medido con MLX 6-bit); GPUs con al menos ~16 GB para BF16 en vLLM/PyTorch.
- Cabe en GPU de consumo: sí, en tarjetas con ~8 GB o más usando cuantización (6-bit/GGUF Q4_K_M).
- Opciones de despliegue: vLLM/PyTorch (BF16 safetensors), llama.cpp, LM Studio, Ollama (GGUF), MLX (Apple Silicon), y `endpoints_compatible`.
- Latencia estimada: P50 de 401 ms en M5 Pro (9B, MLX 6-bit). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Lenguajes | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| UnimeType 3.5-zh 9B | ~9B | no disponible | zh, en | Apache 2.0 | Hugging Face (safetensors, MLX, GGUF) |
| UnimeType 3.5-zh 4B | ~4B | no disponible | zh, en | Apache 2.0 | Hugging Face (MLX, safetensors, GGUF) |
| UnimeType 3.0-9B | ~9B | no disponible | 12 lenguajes | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | múltiples | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos no documentados en la información disponible.
- Riesgo de alucinación en tareas fuera de la transliteración IME; el modelo está altamente especializado y no es un asistente general.
- Limitado a chino simplificado e inglés; sin cobertura de caracteres tradicionales ni otros idiomas (para eso existe la familia 3.0).
- Licencia Apache 2.0: uso comercial permitido, sujeto a las condiciones de la licencia y del modelo base Qwen3.5-9B.
- Caveats de producción: el protocolo `unimetype-convert-short-v3` es específico del ecosistema UnimeType; clientes sin soporte de hints deben usar el modo sin lattice.
- Los benchmarks son del autor y en un dominio muy especializado; no equivalen a evaluaciones generales (MMLU, HumanEval, GSM8K) no reportadas.

## Enlaces

- https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B (MLX 6-bit)
- https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- https://huggingface.co/UnimeType/Transliteration-3.0-9B
- https://huggingface.co/Qwen/Qwen3.5-9B
- https://github.com/UnimeType/transliteration
- https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- https://unimetype.com/download
