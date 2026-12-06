# netprojects/Arete-27B-MTP-MLX-3bit

## Resumen

Arete-27B-MTP-MLX-3bit es una conversión a MLX del modelo NousResearch/Arete-27B, un ajuste fino supervisado (SFT) completo de Qwen3.8-27B desarrollado por Nous Research para ofrecer respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, manteniendo las capacidades generales y agénticas del modelo base. Esta build, publicada por el usuario netprojects, cuantiza el modelo de lenguaje a 3 bits (afín, grupo 64) con capas sensibles en 4 bits, dejando la torre de visión en bfloat16, y añade una cabeza MTP (multi-token prediction) para acelerar la decodificación.

El modelo tiene 28.489.216.752 parámetros reales según los safetensors y ocupa 13,8 GB en disco, lo que lo hace viable en Macs con 24 GB de memoria unificada o más. La arquitectura es un transformer multimodal (image-text-to-text) derivado de Qwen3.8-27B, con torre de visión congelada durante el ajuste fino de Nous Research. La cabeza MTP procede del modelo base Qwen3.8-27B y se usa como modelo borrador integrado para decodificación especulativa.

Es relevante para desarrolladores que trabajan en Apple Silicon y necesitan un modelo de 27B con capacidades de visión, tool calling y razonamiento en un espacio de 13,8 GB. La model card advierte de que esta build ha sido superada por Arete-27B-LayerFit-MLX-3bit, que elige los bits por capa, aunque esta versión sigue disponible para configuraciones existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen3.8-27B, con cabeza MTP |
| Parámetros totales | 28.489.216.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | 3-bit afín grupo 64 (capas sensibles en 4-bit), ~3,91 bits por peso; torre de visión en bfloat16; cabeza MTP en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un ajuste fino supervisado completo de Qwen3.8-27B, entrenado por Nous Research sobre datos de solo texto para mejorar la factualidad y reducir la propaganda en respuestas sobre temas políticamente sensibles en siete áreas, manteniendo las habilidades generales y agénticas. Durante el entrenamiento, el codificador de visión se mantuvo congelado, por lo que las capacidades visuales provienen íntegramente de Qwen3.8-27B. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

Esta build concreta aplica cuantización MLX afín con grupo de 64 a 3 bits, excepto el token embedding, la capa de salida y las capas más sensibles v_proj y down_proj (las primeras y últimas ocho capas y cada tercera capa intermedia), que se mantienen a 4 bits, resultando en ~3,91 bits por peso. La cabeza MTP incluida es la de Qwen/Qwen3.8-27B (revisión 37561816) cuantizada a 8 bits; fue entrenada contra el modelo base, no contra Arete-27B, por lo que actúa como modelo borrador de base sobre un fine-tune. El config.json de esta build fija mtp_num_hidden_layers a 1 para que los cargadores detecten la cabeza incluida.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo thinking desactivable mediante la plantilla de chat (enable_thinking=False).
- Capacidades de visión: pipeline image-text-to-text, con torre de visión en bfloat16 y soporte de mlx-vlm para entrada de imágenes.
- Tool calling / function calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que el servidor de mlx-lm devuelve como tool_calls de OpenAI.
- Capacidades agénticas y de razonamiento multi-paso, heredadas de Qwen3.8-27B y preservadas por el ajuste fino de Nous Research.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación acelerada mediante cabeza MTP como modelo borrador integrado (draft-model) en mlx-vlm.
- Respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, con menor tasa de propaganda según las métricas de Nous Research.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con plantilla de chat de Qwen y thinking desactivado, adecuado para despliegues privados en Apple Silicon con 24 GB o más de memoria unificada.
- Análisis de capturas de pantalla y documentos visuales: mediante mlx-vlm, el modelo puede responder preguntas sobre imágenes, como identificar errores en una terminal o interpretar interfaces, usando la torre de visión en bfloat16.
- Generación de código en local: soporta tool calling en formato XML de Qwen y puede integrarse en flujos de trabajo de edición de código con mlx-lm, con decodificación acelerada por MTP (hasta 1,94x en código según la model card).
- Automatización agéntica con tool calling: el servidor de mlx-lm expone las llamadas de herramienta como tool_calls de OpenAI, lo que permite integrar el modelo en pipelines que requieran invocación de funciones y razonamiento multi-paso.
- Respuestas sobre temas sensibles con menor sesgo de propaganda: adecuado para aplicaciones editoriales o de divulgación que requieran respuestas factuales y directas en áreas políticamente sensibles, con una tasa de propaganda del 0,9% frente al 22% del modelo base según Nous Research.
- Prototipado rápido en LM Studio: el modelo está etiquetado para lm-studio y mlx-lm, lo que facilita su carga y prueba en entornos de escritorio en Apple Silicon sin infraestructura adicional.
- Evaluación de fidelidad de cuantización: útil para investigadores que quieran comparar el impacto de 3 bits frente a 4, 6 y 8 bits en la misma familia de builds, con métricas de KL y coincidencia de siguiente token publicadas.

## Benchmarks y rendimiento

Datos de la model card para esta build y comparación con otras cuantizaciones de la misma familia:

| Build | Tamaño | Bits por peso | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt 8K | Mac recomendado | Tool call / coding / thinking / vision |
|---|---|---|---|---|---|---|---|---|
| 6-bit (recomendado) | 23,1 GB | 6,66 | 98,7% | 0,0018 | 46/50 | – | – | pass / 3/3 / 2/2 / pass |
| 8-bit | 29,9 GB | 8,63 | 99,1% | 0,0005 | – | – | – | pass / 3/3 / 2/2 / pass |
| 4-bit | 16,3 GB | 4,70 | 95,5% | 0,0232 | 47/50 | – | – | pass / 3/3 / 2/2 / pass |
| 3-bit (esta build) | 13,8 GB | 3,91 | 90,1% | 0,0986 | 49/50 | 14,6 GB | 24 GB+ | pass / 3/3 / 2/2 / pass |
| 2,5-bit | 11,8 GB | 3,65 | 84,6% | 0,2417 | 46/50 | 13,8 GB | 24 GB+ | pass / 2/3 / 2/2 / text-only |
| bf16 | 55,6 GB | 16 | referencia | – | – | – | – | – / – / – / – |

Métricas de Nous Research para los pesos originales (no de estas builds):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---|---|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9% | 22% |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Rendimiento de decodificación con MTP (build de 4 bits, Mac en silencio, 20 de noviembre de 2026, 8 prompts de código y 8 de prosa, 384 tokens cada uno, greedy, thinking off):

| Tipo | tok/s sin MTP | tok/s con MTP | Aceleración | Tokens borrador aceptados |
|---|---|---|---|---|
| Código | 32,1 | 62,2 | 1,94x | 84% |
| Prosa | 32,6 | 47,7 | 1,47x | 55% |

La model card indica que el MTP ofrece aproximadamente 1,9x en código y 1,5x en prosa (4-bit, Mac en silencio, greedy, mlx-vlm).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,8 GB de pesos; memoria pico de 14,6 GB con prompt de 8K tokens (medido con mlx-lm, texto).
- Mac recomendado: 24 GB o más de memoria unificada, según el criterio de la model card (el límite por defecto de memoria GPU es aproximadamente dos tercios de la RAM hasta 36 GB, y tres cuartos por encima). Contextos más largos requieren más memoria.
- GPU: el formato es MLX, por lo que está diseñado para Apple Silicon; no se especifican GPUs NVIDIA en la información disponible.
- ¿Cabe en GPU de consumo? Está orientado a Macs con memoria unificada de 24 GB o más; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-lm (>=0.32.2) para texto, mlx-vlm (>=0.7.11) para imágenes, LM Studio (etiqueta lm-studio), y servidor de mlx-lm con salida de tool_calls en formato OpenAI.
- Latencia y throughput: en la build de 4 bits, 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP; con MTP, 62,2 tok/s y 47,7 tok/s respectivamente. No se publican cifras equivalentes para la build de 3 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-3bit (esta build) | 28,49B | no disponible | 3-bit MLX (~3,91 bpw) | apache-2.0 | Hugging Face, MLX |
| Arete-27B-MTP-MLX-4bit | no disponible | no disponible | 4-bit MLX (4,70 bpw) | apache-2.0 | Hugging Face, MLX |
| Arete-27B-MTP-MLX-6bit | no disponible | no disponible | 6-bit MLX (6,66 bpw) | apache-2.0 | Hugging Face, MLX |
| NousResearch/Arete-27B (bf16) | no disponible | no disponible | bf16 | apache-2.0 | Hugging Face |

La model card no proporciona comparaciones con modelos de otros desarrolladores. Las alternativas más directas son las otras builds de la misma familia, con distintos compromisos de tamaño y fidelidad: la de 6 bits es la recomendada por equilibrio, la de 8 bits es la más cercana a bf16 y la de 4 bits es más pequeña. La build de 3 bits aquí descrita está marcada como superada por Arete-27B-LayerFit-MLX-3bit.

## Limitaciones y advertencias

- Esta build está marcada como superada (superseded) por Arete-27B-LayerFit-MLX-3bit, que elige los bits por capa; se mantiene en línea solo para configuraciones existentes.
- La cuantización a 3 bits reduce la fidelidad: solo el 90,1% de coincidencia de siguiente token con bf16 y KL de 0,0986, frente al 98,7% y 0,0018 de la build de 6 bits.
- La cabeza MTP procede del modelo base Qwen3.8-27B, no de Arete-27B, por lo que es una cabeza de base sobre un fine-tune; sus borradores coinciden con Arete con menor frecuencia en algunos dominios.
- El ajuste fino de Nous Research se entrenó solo con texto y con el codificador de visión congelado; las capacidades visuales no fueron adaptadas al fine-tune.
- Las métricas de fact score, propaganda, Hermes Bench y Terminal-Bench-2.1 son cifras de Nous Research para los pesos originales, no mediciones de esta build cuantizada.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos específicos en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no publica tasas de alucinación para esta build.
- Licencia apache-2.0, que permite uso comercial, pero se recomienda verificar los términos del modelo base y de los archivos del tokenizer y plantilla de chat de Nous Research.
- El formato MLX limita el despliegue a Apple Silicon; no se indica compatibilidad con CUDA ni con otras plataformas.
- El rendimiento con MTP se midió en la build de 4 bits, no en la de 3 bits; no se publican cifras de throughput para esta build.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Build superadora: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-3bit
- Build de 6 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-bf16
- Modelo Qwen3.8-27B (origen de la cabeza MTP): https://huggingface.co/Qwen/Qwen3.8-27B
