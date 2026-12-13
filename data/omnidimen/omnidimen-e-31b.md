# OmniDimen/OmniDimen-e-31B

## Resumen

OmniDimen-e 31B es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-31b-it, desarrollado por el equipo OmniDimen. Está especializado en reconocimiento de emociones y generación de texto con conciencia emocional, es decir, en producir respuestas literarias y afectivamente moduladas en lugar de respuestas puramente informativas. El sufijo "e" hace referencia a la palabra "emotion" y a la constante de Euler, según explica el autor en la model card.

El modelo conserva la arquitectura y las capacidades del Gemma 4 base: 31.273.086.512 parámetros (unos 31B), ventana de contexto nativa de 262.144 tokens y soporte multimodal con módulo de visión. Los pesos se distribuyen en formato safetensors en BF16 (aproximadamente 58 GB en 13 shards), y existen conversiones GGUF en F16 y Q4_K_M, incluido el proyector de visión, para su uso con LM Studio, Ollama y PocketPal.

Es relevante para quienes necesitan un modelo de conversación con matiz emocional y capacidad creativa en chino e inglés, aunque su especialización implica un rendimiento más estrecho que el del modelo base en tareas generales. La licencia es MIT, lo que facilita su uso comercial, pero el modelo hereda las limitaciones del Gemma 4 subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 (detalles internos no disponibles) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | BF16 (safetensors); GGUF en F16 y Q4_K_M |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 13 shards, ~58 GB) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31b-it, un transformer multimodal con módulo de visión que procesa imágenes y texto. OmniDimen-e 31B es un ajuste fino sobre esa base orientado a la emoción, pero la model card no detalla la composición del dataset de ajuste, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas propias: el modelo hereda la arquitectura del Gemma 4 original.

La información disponible indica únicamente que el ajuste busca especializar al modelo en reconocimiento emocional y generación de texto afectivamente consciente, con ejemplos de salida de tono literario y poético en chino. No se documentan detalles sobre el proceso de entrenamiento, la mezcla de datos ni posibles etapas de alineación adicionales.

## Capacidades

- Generación de texto conversacional con matiz emocional y tono literario.
- Reconocimiento de emociones en el texto de entrada y modulación de la respuesta en consecuencia.
- Capacidades multimodales heredadas del Gemma 4 base, incluido el procesamiento de imágenes mediante el proyector de visión.
- Generación de texto en chino e inglés.
- Contexto largo de hasta 262.144 tokens para conversaciones multi-turno o documentos extensos.
- Capacidades generales del modelo base (razonamiento, código, matemáticas) presentes pero potencialmente degradadas por la especialización, según advierte el propio autor.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Modo de razonamiento extendido (thinking): no documentado en la información disponible.

## Casos de uso

- Atención al cliente con sensibilidad emocional: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 262.144 tokens) y adaptar el tono según el estado emocional detectado en el usuario, útil en sectores como salud, banca o telecomunicaciones.
- Escritura creativa y poesía: su ajuste hacia la generación literaria afectiva lo hace adecuado para asistir en relatos, guiones o composición poética en chino e inglés.
- Análisis de sentimiento y emoción en reseñas: puede clasificar y describir matices emocionales en textos de usuarios, aprovechando su especialización en reconocimiento emocional.
- Acompañamiento conversacional: aplicaciones de bienestar o journaling que requieren respuestas empáticas y no meramente informativas.
- Procesamiento de documentos largos con carga emocional: análisis de transcripciones, testimonios o correspondencia extensa gracias a la ventana de 262.144 tokens.
- Moderación de contenido sensible: detección de tono y emoción en comunidades online, con revisión humana dado el riesgo de alucinación.
- Prototipado multimodal: al conservar el módulo de visión, puede describir imágenes con matiz emocional en aplicaciones de accesibilidad o marketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto moderado.
- VRAM estimada en GGUF Q4_K_M: en torno a 18-20 GB para pesos, más el proyector de visión y la caché KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples RTX 4090 (24 GB) para BF16; una única RTX 4090 o RTX 3090 puede ejecutar la cuantización Q4_K_M.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) únicamente con cuantización GGUF Q4_K_M o inferior y contextos reducidos.
- Opciones de despliegue: Transformers (versión main con soporte Gemma 4), vLLM y TGI si soportan Gemma 4, llama.cpp, LM Studio, Ollama y PocketPal para GGUF.
- Latencia y throughput: no disponibles; el autor advierte que varían significativamente entre frameworks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OmniDimen-e 31B | 31,3B | 262.144 | MIT | Hugging Face (safetensors y GGUF) |
| google/gemma-4-31b-it | 31B (no confirmado en detalle) | 262.144 (heredado) | Términos de Gemma | Hugging Face |
| Gemma 3 27B IT | 27B | 128K | Términos de Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia; el rendimiento en benchmarks no está disponible.

## Limitaciones y advertencias

- El autor advierte que el modelo está centrado en emociones y puede no rendir tan ampliamente como el modelo base en tareas generales.
- Riesgo de alucinación: la model card recomienda informar al modelo de la identidad del usuario antes de iniciar interacciones emocionales para reducir las alucinaciones.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contenido sensible: el modelo puede generar respuestas de tono intenso o dramático; se recomienda uso responsable y revisión humana en producción.
- Licencia MIT para los pesos, pero conviene verificar las obligaciones derivadas del modelo base Gemma 4 de Google, que pueden afectar al uso comercial.
- No se documentan sesgos específicos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios de alto riesgo.
- El contexto de 262.144 tokens puede provocar errores de memoria (OOM); el autor sugiere reducir la ventana si ocurre.
- El ajuste fino puede haber degradado capacidades de razonamiento, código o matemáticas del modelo base; no hay datos que lo cuantifiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniDimen/OmniDimen-e-31B
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Documentación de Transformers para serving: https://huggingface.co/docs/transformers/main/serving
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
