# SurjoLabs/indic-translate-FP8

## Resumen

`SurjoLabs/indic-translate-FP8` es una cuantización en FP8 (W8A8, pesos per-channel y activaciones dinámicas per-token) del modelo `bodhan-ai/indic-translate`, un modelo de traducción basado en Gemma 4 E4B con 7,94B parámetros. Lo publica SurjoLabs y está orientado a traducción entre inglés y lenguas índicas, con soporte declarado para inglés (`en`) y bengalí (`bn`).

La relevancia de esta ficha está en que ofrece una versión cuantizada a 8 bits con el formato de NVIDIA ModelOpt, pensada para servirse con vLLM y reducir el coste de inferencia frente al modelo base en bf16. La cuantización se realizó sin datos de calibración (activaciones dinámicas per-token y pesos per-channel), de modo que no hay sesgo de calibración, y se mantienen `lm_head` y las torres de visión y audio en bf16.

El modelo base es multimodal (`image-text-to-text`) y tiene una ventana de contexto de 32.768 tokens según el ejemplo de servicio de la model card. La licencia no está declarada en la información disponible, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B), con torres de visión y audio; cuantización FP8 W8A8 |
| Parametros totales | 7,94B (según la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (según `--max-model-len 32768` en el ejemplo de vLLM) |
| Tipos de cuantizacion | FP8 W8A8 (pesos per-channel, activaciones dinámicas per-token); también se menciona NVFP4 W4A4 como comparativa de rendimiento |
| Idiomas soportados | en, bn |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato ModelOpt FP8) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B, un transformer multimodal con 7,94B parámetros que incluye torres de visión y audio además del tronco de lenguaje. La versión publicada por SurjoLabs es una cuantización FP8 generada con NVIDIA ModelOpt 0.49 usando la configuración `FP8_PER_CHANNEL_PER_TOKEN_CFG`: los pesos se cuantizan a 8 bits por canal y las activaciones se cuantizan dinámicamente por token. Al no emplear datos de calibración, se evita el sesgo de calibración típico de los esquemas estáticos. `lm_head` y las torres de visión y audio permanecen en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La model card tampoco documenta innovaciones técnicas adicionales del modelo base más allá de la propia cuantización.

## Capacidades

- Traducción de texto entre inglés y bengalí, con contrato de prompt de un solo turno de usuario y decodificación greedy.
- Generación de texto y razonamiento heredados del modelo base Gemma 4 E4B.
- Capacidades multimodales de entrada (image-text-to-text) según los tags del repositorio, aunque la tarea declarada es traducción.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a los idiomas declarados (`en`, `bn`).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Servido optimizado con vLLM mediante `--quantization modelopt`, con soporte de `--async-scheduling` y hasta 2048 secuencias concurrentes.

## Casos de uso

- Traducción automática inglés-bengalí en producción: el modelo se sirve con vLLM y un contrato de prompt sencillo (`Translate the following text into Bengali:\n\n{text}`), con decodificación greedy y parada en el token `<turn|>`, lo que facilita integrarlo en pipelines de traducción por lotes.
- Localización de documentación técnica: con 32.768 tokens de contexto puede traducir documentos largos o fragmentos con tablas y código en una sola pasada, manteniendo coherencia terminológica dentro de la ventana.
- Atención al cliente multilingüe en bengalí: el modelo puede gestionar conversaciones de un solo turno por petición; para multi-turno habría que orquestar el historial desde la aplicación, ya que el contrato de prompt documentado es de un único turno de usuario.
- Traducción de contenido generado por usuarios en plataformas: el rendimiento medido de 35,3 filas/s en FP8 sobre RTX PRO 6000 Blackwell permite procesar volúmenes altos de textos cortos en tiempo casi real.
- Procesamiento de entradas multimodales con traducción: al conservar las torres de visión y audio en bf16, el modelo puede recibir entradas de imagen o audio además de texto, útil para traducir contenido de capturas o transcripciones.
- Evaluación e investigación en cuantización: el repositorio incluye mediciones comparativas FP8 frente a NVFP4 y bf16, lo que lo convierte en un caso de estudio para analizar el impacto de la cuantización W8A8 en tareas de traducción.
- Despliegue en entornos con restricciones de memoria: la cuantización FP8 reduce el peso del modelo respecto a bf16 (repo de 11,6 GB), lo que permite servir el modelo en GPUs con menos VRAM que el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, BLEU, etc.) en la información disponible. La model card solo incluye mediciones de rendimiento de inferencia sobre 512 filas de TinyStories en una RTX PRO 6000 Blackwell (sm_120):

| Configuracion | Filas/s | Tokens generados/s | Secuencias en vuelo |
|---|---|---|---|
| FP8 (esta version) | 35,3 | 7,9k | 4096 |
| FP8 (esta version) | 29,9 | no disponible | 2048 |
| NVFP4 W4A4 | 50,3 | 11,2k | 2048 |
| bf16 (base) | 25,1 | 5,6k | 512 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 11,6 GB en FP8; con overhead de activaciones y KV cache para 32.768 tokens de contexto se recomienda al menos 24 GB de VRAM, aunque no hay una cifra oficial publicada.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm_120) es la GPU donde se midió el rendimiento; también son adecuadas GPUs con soporte FP8 como H100, H200, L40S o RTX 4090 (esta última con soporte FP8 limitado y menor VRAM).
- Cabe en consumer GPU: sí, en GPUs con 24 GB o más (RTX 4090, RTX 5090) si se limita la longitud de contexto y el número de secuencias concurrentes.
- Opciones de despliegue: vLLM con `--quantization modelopt --dtype bfloat16 --trust-remote-code`; no se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 35,3 filas/s y 7,9k tokens generados/s en FP8 con 4096 secuencias en vuelo sobre RTX PRO 6000 Blackwell; 29,9 filas/s con 2048 secuencias en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurjoLabs/indic-translate-FP8 | 7,94B (FP8) | 32.768 tokens | 35,3 filas/s (FP8, RTX PRO 6000) | no disponible | Hugging Face |
| bodhan-ai/indic-translate (base, bf16) | 7,94B | 32.768 tokens | 25,1 filas/s (bf16, RTX PRO 6000) | no disponible | Hugging Face |
| Version NVFP4 W4A4 del mismo modelo | 7,94B (4 bits) | 32.768 tokens | 50,3 filas/s (NVFP4, RTX PRO 6000) | no disponible | Mencionada en la model card, sin enlace |

No se dispone de información sobre otros modelos de traducción índica comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4 E4B hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no evaluado; la decodificación greedy y el contrato de prompt reducen la variabilidad, pero no eliminan el riesgo en textos ambiguos o fuera de dominio.
- Limitaciones de contexto o idioma: solo se declaran inglés y bengalí; el contexto máximo documentado es de 32.768 tokens y el contrato de prompt es de un único turno de usuario, sin soporte documentado para conversaciones multi-turno nativas.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Caveat para producción: el modelo requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio; además, la cuantización FP8 exige GPUs con soporte FP8 para aprovechar el rendimiento medido.
- El recuento de parámetros no está verificado según la propia plataforma, y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- No hay datos de calidad de traducción (BLEU, COMET, evaluaciones humanas) publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SurjoLabs/indic-translate-FP8
- Modelo base: https://huggingface.co/bodhan-ai/indic-translate
