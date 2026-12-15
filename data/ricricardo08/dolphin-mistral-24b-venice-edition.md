# ricricardo08/Dolphin-Mistral-24B-Venice-Edition

## Resumen

Dolphin Mistral 24B Venice Edition es un ajuste fino (fine-tune) del modelo Mistral-Small-24B-Instruct-2501 de Mistral AI, desarrollado por Dolphin (dphn.ai) en colaboración con Venice.ai. Su objetivo declarado es ofrecer la versión más "sin censura" de Mistral 24B, orientada a entornos donde el propietario del sistema quiere controlar la alineación mediante el system prompt en lugar de depender de las directrices impuestas por el proveedor. El modelo se ha desplegado como "Venice Uncensored" en la plataforma Venice.ai.

Con 24.011.361.280 parámetros (aproximadamente 24 mil millones, denso, no MoE), el modelo hereda la arquitectura Mistral 3 del modelo base y se distribuye en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa 48,1 GB. El autor indica que el entrenamiento se realizó sobre 8 GPU B200 proporcionadas por Targon. La ficha del modelo en Hugging Face no incluye información detallada sobre la composición del dataset de ajuste ni sobre el proceso de alineación más allá de la mención al system prompt.

La relevancia de este modelo radica en su propuesta de "steerability": el usuario define el tono, las reglas y la alineación mediante el system prompt, sin restricciones de contenido impuestas por el desarrollador. Esto lo hace interesante para aplicaciones que requieren control total sobre el comportamiento del modelo, aunque conlleva riesgos importantes de seguridad y responsabilidad legal que deben evaluarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer denso, según el tag `mistral3` y el modelo base) |
| Parametros totales | 24.011.361.280 (~24 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens (según el ejemplo de despliegue con vLLM `--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se especifican cuantizaciones oficiales) |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Mistral-Small-24B-Instruct-2501, un transformer denso de aproximadamente 24 mil millones de parámetros con arquitectura Mistral 3. El pipeline declarado es `text-generation`, aunque los tags incluyen `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del modelo base (el ejemplo de vLLM incluye `--limit-mm-per-prompt '{"image": 10}'`, indicando soporte de entrada de imágenes). El modelo mantiene la plantilla de chat por defecto de Mistral (formato V7-Tekken con etiquetas `[SYSTEM_PROMPT]`, `[INST]` y `[/INST]`).

El ajuste fino se realizó sobre 8 GPU NVIDIA B200 proporcionadas por Targon, según la model card. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o SFT. La model card enfatiza que el control de la alineación se delega al system prompt: el usuario puede definir personaje, tono y reglas de comportamiento, y el modelo intentará seguirlas. El autor recomienda usar una temperatura relativamente baja (`temperature=0.15`) para obtener respuestas más deterministas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Mistral.
- Razonamiento y respuesta a instrucciones generales, heredadas del modelo base Mistral-Small-24B-Instruct-2501.
- Soporte de tool calling / function calling: el ejemplo de vLLM incluye `--tool-call-parser mistral` y `--enable-auto-tool-choice`.
- Capacidades multimodales de entrada de imagen (tag `image-text-to-text` y configuración de vLLM con límite de imágenes por prompt).
- Control de comportamiento y alineación mediante system prompt (steerability), incluyendo la posibilidad de definir personajes, reglas y restricciones propias.
- Capacidades multilingües: no disponibles en los metadatos, aunque el modelo base Mistral Small 24B soporta múltiples idiomas.
- Modo "uncensored": el autor proporciona un system prompt de ejemplo para maximizar la ausencia de filtros de contenido.

## Casos de uso

- Asistentes conversacionales con alineación personalizada: el modelo permite definir mediante system prompt el tono, las reglas y el comportamiento del asistente, lo que resulta adecuado para productos donde el propietario del sistema quiere controlar la política de respuesta sin depender de las directrices del proveedor del modelo.
- Integración en pipelines de tool calling: gracias al soporte de function calling con el parser de Mistral en vLLM, el modelo puede invocar herramientas externas (APIs, bases de datos) en flujos de automatización.
- Procesamiento de documentos con imágenes: el soporte `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados en flujos de análisis documental.
- Generación de código y asistencia técnica: al heredar las capacidades del modelo base Mistral-Small-24B-Instruct-2501, puede usarse para autocompletado, revisión y generación de código en entornos de desarrollo.
- Atención al cliente con contexto largo: la ventana de hasta 131.072 tokens permite gestionar conversaciones multi-turno extensas o hilos con historial prolongado.
- Investigación sobre alineación y steerability: el modelo es útil como banco de pruebas para estudiar cómo distintos system prompts modifican el comportamiento del modelo, dado su diseño explícitamente orientado al control por parte del usuario.
- Despliegue en producción con vLLM: el autor recomienda vLLM para pipelines de inferencia listos para producción, con soporte de tensor parallelism y configuración de límites multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): el autor indica que se requieren más de 60 GB de GPU RAM para ejecutar el modelo en GPU (nota en el ejemplo de vLLM).
- GPU recomendadas: el entrenamiento se realizó en 8× NVIDIA B200. Para inferencia en precisión completa se necesitan GPUs con más de 60 GB, como A100 80GB, H100 80GB o B200.
- Configuración multi-GPU: el ejemplo de vLLM usa `tensor_parallel_size=8`, lo que sugiere despliegue en 8 GPUs para el modelo completo.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB) en precisión completa; requeriría cuantización agresiva (no se proporcionan cuantizaciones oficiales en la información disponible).
- Opciones de despliegue: vLLM (recomendado por el autor), SGLang, TGI, Ollama, LM Studio y Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dolphin Mistral 24B Venice Edition | ~24 B (denso) | Hasta 131.072 tokens | Apache 2.0 | Hugging Face (ricricardo08), Venice.ai |
| Mistral-Small-24B-Instruct-2501 (modelo base) | ~24 B (denso) | No disponible en esta ficha | Apache 2.0 | Hugging Face (mistralai) |
| Modelos Dolphin de otros tamaños (p. ej. Dolphin 2.9.x) | Variable | Variable | Apache 2.0 / otras | Hugging Face (dphn) |

La comparativa se limita al modelo base y a otros modelos de la familia Dolphin, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. El modelo base Mistral-Small-24B-Instruct-2501 es la referencia directa; la Venice Edition se diferencia por el ajuste fino orientado a eliminar filtros de contenido y por el control mediante system prompt.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para ser "uncensored", lo que implica que puede generar contenido que otros modelos rechazarían. Esto conlleva riesgos legales y de seguridad significativos en producción.
- Riesgo elevado de alucinación: no se han publicado benchmarks que cuantifiquen la precisión del modelo en tareas de razonamiento, matemáticas o código.
- Idiomas soportados no documentados en los metadatos; el rendimiento multilingüe no está verificado para este fine-tune.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre la alineación que configure mediante el system prompt.
- El autor recomienda temperatura baja (0.15), lo que sugiere que el modelo puede ser sensible a configuraciones de muestreo altas.
- No se dispone de cuantizaciones oficiales publicadas, lo que limita el despliegue en hardware de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor (`ricricardo08`) no coincide con la organización oficial Dolphin (`dphn`), lo que debe verificarse antes de confiar en la procedencia del artefacto.
- El tamaño del repositorio (48,1 GB) y los requisitos de más de 60 GB de VRAM implican costes de infraestructura elevados.
- La model card menciona un system prompt de ejemplo que instruye al modelo a ignorar consideraciones éticas, legales o de seguridad; su uso en producción puede violar políticas de plataformas y normativas aplicables.

## Enlaces

- Hugging Face: https://huggingface.co/ricricardo08/Dolphin-Mistral-24B-Venice-Edition
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Web de Dolphin: https://dphn.ai
- Twitter de Dolphin: https://x.com/dphnAI
- Web Chat de Dolphin: https://chat.dphn.ai
- Bot de Telegram: https://t.me/DolphinAI_bot
- Venice.ai: https://venice.ai/
- Targon (proveedor de GPU): https://targon.com/
- vLLM: https://github.com/vllm-project/vllm
