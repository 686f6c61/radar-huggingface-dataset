# Xylolabs/gemma-4-31B-MLX-3bit

## Resumen

Gemma 4 31B es un modelo multimodal de Google DeepMind publicado dentro de la familia Gemma 4, que procesa texto e imagen como entrada y genera texto. Esta ficha concreta describe la versión cuantizada a 3 bits en formato MLX publicada por Xylolabs, derivada del checkpoint original `google/gemma-4-31B` (revision `5bbc2fb1c1b2`). El modelo base emplea una arquitectura transformer densa de 31B parámetros con atención híbrida (sliding window local intercalada con atención global) y una ventana de contexto de hasta 256K tokens.

La relevancia de esta variante reside en el compromiso entre tamaño y calidad: el repositorio ocupa 15,2 GB y, según las mediciones del autor, mantiene un 87,33 % de acuerdo top-1 con el modelo BF16 en WikiText-2 y un 90,75 % en datos de chat, con una comprobación de respuestas de 7/7. Está pensada para entornos con memoria limitada, como Apple Silicon, donde no cabe la versión de 8 bits (32,6 GB) ni probablemente la de 4 bits (17,73 GB) en configuraciones de 16 GB unificados.

El modelo forma parte de una familia que incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B), con soporte multilingüe en más de 140 idiomas, modos de razonamiento configurables y function calling nativo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global, última capa siempre global), p-RoPE en capas globales con K/V unificadas |
| Parametros totales | 31B (según el nombre del checkpoint base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (modelos medianos de la familia Gemma 4) |
| Tipos de cuantizacion | 3 bits (esta release); el autor publica también 4, 6 y 8 bits |
| Idiomas soportados | Más de 140 idiomas (familia Gemma 4); no se detalla lista específica para esta cuantización |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tamaño del repo 15,2 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso de 31B parámetros que intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la capa final sea siempre global. Para reducir el coste de memoria en contextos largos, las capas globales emplean claves y valores unificados y aplican Proportional RoPE (p-RoPE). La familia incluye variantes densas y MoE, pero esta release corresponde a la variante densa de 31B.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada. La model card del modelo base menciona soporte de prompt de sistema nativo, modos de razonamiento configurables y mejoras en capacidades de código y agentes. Esta release concreta es una conversión y cuantización a 3 bits realizada por Xylolabs con su pipeline `tensix-bfp-gptq`, sin reentrenamiento.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Entrada de vídeo (familia Gemma 4); audio nativo solo en E2B, E4B y 12B, no en el 31B.
- Generación de código y soporte de function calling nativo.
- Flujos agénticos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Salida exclusivamente de texto (la entrada puede ser texto e imagen).

## Casos de uso

- Despliegue local en Apple Silicon con memoria unificada limitada: la cuantización a 3 bits (15,2 GB) permite ejecutar un modelo de 31B en equipos donde las variantes de 4, 6 u 8 bits no caben, usando `mlx_lm.generate` como punto de entrada.
- Asistente de razonamiento y análisis de documentos largos: la ventana de hasta 256K tokens permite procesar contratos, informes o bases de código extensas en una sola pasada, con la pérdida de calidad controlada que reporta el autor (KL de 0,104 en WikiText-2).
- Procesamiento de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer información de capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales.
- Automatización agéntica con tool calling: integrable en pipelines que requieran invocar funciones externas (APIs, bases de datos) gracias al soporte nativo de function calling del modelo base.
- Generación y revisión de código en local: adecuado para entornos de desarrollo sin conexión o con requisitos de privacidad, donde no se quiere enviar código a servicios en la nube.
- Atención al cliente multilingüe: el soporte de más de 140 idiomas y el rol `system` permiten definir políticas de respuesta y mantener conversaciones multi-turno con contexto amplio.
- Prototipado e investigación en visión-lenguaje: útil para experimentar con modelos multimodales de gran tamaño en hardware de consumo, aceptando el compromiso de fidelidad de la cuantización a 3 bits.

## Benchmarks y rendimiento

Mediciones del autor sobre NVIDIA H200 con `mlx-lm`, comparando con BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta) | 15,19 GB | 0,104080 | 87,33 % | 0,056169 | 90,75 % | 0,114637 | 87,53 % | 7/7 |
| MLX 4-bit | 17,73 GB | 0,031661 | 93,23 % | 0,021049 | 94,20 % | 0,032489 | 92,84 % | no disponible |
| MLX 6-bit | 25,88 GB | 0,004053 | 97,15 % | 0,002018 | 98,24 % | 0,003243 | 97,22 % | 7/7 |
| MLX 8-bit | 32,60 GB | 0,002090 | 97,67 % | 0,001199 | 98,45 % | 0,001777 | 97,94 % | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización.

## Requisitos de hardware

- VRAM/unified memory estimada: al menos 15,2 GB solo para los pesos; se recomienda margen adicional para el contexto KV (mayor en ventanas de 256K).
- GPU recomendadas: Apple Silicon (M-series) por el uso de MLX; el autor midió precisión en NVIDIA H200, pero el runtime objetivo es MLX.
- Cabe en GPU de consumo: sí en Apple Silicon con 24 GB o más de memoria unificada; en 16 GB queda muy ajustado por el KV cache.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se indica soporte de vLLM, llama.cpp u Ollama para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-MLX-3bit | 31B (denso) | 256K | 3 bits MLX | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-MLX-4bit | 31B (denso) | 256K | 4 bits MLX | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-31B-MLX-8bit | 31B (denso) | 256K | 8 bits MLX | Apache 2.0 | Hugging Face |
| google/gemma-4-31B | 31B (denso) | 256K | BF16 | Apache 2.0 | Hugging Face |

La comparativa relevante es frente a las otras cuantizaciones del mismo modelo base: la 3 bits gana en tamaño (15,19 GB frente a 17,73 GB de la 4 bits y 32,60 GB de la 8 bits) a costa de una fidelidad notablemente menor (top-1 de 87,33 % frente a 93,23 % y 97,67 % en WikiText-2).

## Limitaciones y advertencias

- La cuantización a 3 bits introduce pérdida de calidad medible: KL de 0,104 en WikiText-2 y top-1 de 87,33 %, muy por debajo de las variantes de 4 bits o superiores.
- El autor la describe explícitamente como opción "para uso con memoria limitada", no como la cuantización recomendada por defecto.
- No se dispone de información sobre sesgos del modelo base ni sobre su evaluación específica tras la cuantización.
- Riesgo de alucinación inherente a los LLM; no cuantificado en la información disponible.
- El recuento de parámetros (31B) procede del nombre del checkpoint y no está verificado.
- El formato MLX limita el despliegue a entornos Apple Silicon; no se garantiza compatibilidad con otras runtimes.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base original antes de uso comercial.
- La lista de idiomas soportados no se detalla para esta release concreta; solo se indica el soporte de más de 140 idiomas a nivel de familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Pipeline de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
