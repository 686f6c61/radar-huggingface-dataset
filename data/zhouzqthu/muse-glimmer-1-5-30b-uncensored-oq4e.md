# zhouzqthu/Muse-Glimmer-1.5-30B-Uncensored-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-oQ4e es una cuantización de 4 bits en formato oQ (oMLX) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario zhouzqthu. El modelo original es una variante "abliterated" (sin rechazos) de meta-models/Muse-Glimmer-1.5-30B, un transformer denso de 29,6B parámetros con ventana de contexto de 1M tokens y entrada multimodal de texto, imagen y vídeo, atribuido a Meta Superintelligence Labs.

La relevancia de este checkpoint es práctica: reduce el peso de 59,6 GB (BF16) a 20,6 GB (19,1 GiB), manteniendo la torre de visión, el adaptador y la proyección en BF16, para ejecutarlo en Apple Silicon mediante oMLX. No incluye fine-tuning: solo cuantización con calibración imatrix sobre un corpus interno de código y multilingüe (128 muestras × 512 tokens).

El modelo conserva el pipeline image-text-to-text, el tokenizador, la plantilla de chat y la configuración de generación del modelo base, e incluye un parámetro de esfuerzo de razonamiento por petición (low, medium, high, xhigh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto/imagen/vídeo), con torre de visión, adaptador y proyección |
| Parametros totales | 29,6B (modelo base denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ 4-bit (afín, group size 64) con calibración imatrix; embeddings en 5-bit, LM head en 6-bit, proyecciones sensibles q/k/v/o_proj y down_proj en 5–6-bit; visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con Muse Glimmer Usage Policy aplicable a las salidas) |
| Formato de pesos | safetensors en layout oQ de oMLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros con capacidad multimodal (entrada de texto, imagen y vídeo) y una ventana de contexto de 1M tokens. Incorpora un mecanismo de esfuerzo de razonamiento configurable por petición mediante el argumento de plantilla de chat `reasoning_effort`, con cuatro niveles: low, medium, high y xhigh. La variante Uncensored se obtuvo mediante ablación direccional ("abliteration") para eliminar los rechazos del modelo original; la model card del base reporta 5/100 rechazos y MMLU del 87,7%.

Este checkpoint concreto no añade entrenamiento: es únicamente una cuantización. La cuantización se calibró con el corpus interno de código y multilingüe de oMLX (128 muestras × 512 tokens) y estadísticas de importancia por tensor (imatrix) que determinan qué proyecciones mantienen mayor precisión. El informe de calibración se distribuye como `oq_imatrix_report.json`. El modelo de lenguaje promedia 4,80 bits por peso (16,7 GB) y la pila de visión en BF16 añade 3,8 GB, para un total de 20,6 GB (19,1 GiB).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento configurable por petición mediante `reasoning_effort` (low, medium, high, xhigh).
- Comprensión multimodal de imagen y vídeo (pipeline image-text-to-text).
- Capacidades de código y matemáticas inferidas del modelo base (no se detallan evaluaciones específicas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (la calibración usó un corpus multilingüe, pero no se listan idiomas soportados).
- Modo "uncensored": el modelo base eliminó los rechazos mediante ablación direccional.

## Casos de uso

- Asistente local en Apple Silicon: el checkpoint de 20,6 GB cabe en equipos con memoria unificada de 32 GB o más y se sirve con oMLX mediante API compatible con OpenAI, lo que permite ejecutar un modelo de 30B sin GPU dedicada.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar libros completos, expedientes o bases de código extensas en una sola pasada sin troceado manual.
- Procesamiento de imagen y vídeo: al conservar la torre de visión en BF16, es adecuado para descripción de imágenes, extracción de información de capturas o análisis de fotogramas de vídeo.
- Razonamiento con coste ajustable: el parámetro `reasoning_effort` permite usar niveles bajos para tareas simples y altos para problemas complejos, controlando latencia y consumo de tokens.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos y comparar con el modelo original.
- Desarrollo de prototipos offline: la ejecución local con oMLX permite trabajar sin conexión y sin enviar datos a servicios externos, útil en entornos con requisitos de privacidad.
- Evaluación de cuantización: el informe imatrix y la comparación BF16 frente a oQ4e permiten medir el impacto de la cuantización en tareas concretas antes de desplegar.

## Benchmarks y rendimiento

La model card del modelo base reporta los siguientes datos (medidos sobre pesos BF16, no sobre este checkpoint cuantizado):

| Metrica | Valor |
|---|---|
| MMLU | 87,7% |
| Tasa de rechazos | 5/100 |

No se han publicado resultados de benchmarks específicos para el checkpoint oQ4e en la información disponible. La model card advierte de que la cuantización puede desplazar ligeramente el comportamiento respecto al base BF16.

## Requisitos de hardware

- VRAM/memoria estimada: 20,6 GB (19,1 GiB) de pesos totales; en Apple Silicon se recomienda al menos 32 GB de memoria unificada para dejar margen al contexto KV, que con 1M tokens puede ser muy elevado.
- GPU recomendadas: Apple Silicon (macOS 26+) con oMLX; no se indica soporte para GPU NVIDIA en esta información.
- Cabe en consumer GPU: no aplica directamente, ya que el layout oQ está orientado a Apple Silicon; el tamaño de 20,6 GB excede la VRAM de GPUs consumer habituales (por ejemplo, RTX 4090 de 24 GB) si se intentara portar.
- Opciones de despliegue: oMLX (app o servidor headless con API compatible con OpenAI, descubrimiento de modelos en `~/.omlx/models`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e (este) | 29,6B denso | 1M | oQ 4-bit (oMLX) | Apache-2.0 | 20,6 GB, multimodal, abliterated, solo Apple Silicon |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 29,6B denso | 1M | BF16 | Apache-2.0 | 59,6 GB, modelo base sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B | 29,6B denso | 1M | BF16 | Apache-2.0 + Usage Policy | Modelo original con rechazos; MMLU 87,7% |

No se dispone de datos en la información proporcionada para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La ablación direccional elimina los rechazos del modelo base, lo que implica un mayor riesgo de generar contenido inapropiado o peligroso; requiere controles adicionales en producción.
- La cuantización a 4 bits puede degradar la calidad respecto al BF16; los benchmarks reportados (MMLU 87,7%) corresponden al modelo base sin cuantizar.
- La ventana de 1M tokens exige una gestión cuidadosa de la memoria KV; en equipos de 32 GB puede no ser viable usar el contexto completo.
- La Muse Glimmer Usage Policy de Meta se aplica a las salidas del modelo, además de la licencia Apache-2.0.
- El formato oQ solo es compatible con oMLX en Apple Silicon (macOS 26+), lo que limita su despliegue en otros entornos.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/zhouzqthu/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso de Muse Glimmer: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Cuantizador oQ (oMLX): https://github.com/jundot/omlx
- Informe de calibración imatrix: https://huggingface.co/zhouzqthu/Muse-Glimmer-1.5-30B-Uncensored-oQ4e/blob/main/oq_imatrix_report.json
