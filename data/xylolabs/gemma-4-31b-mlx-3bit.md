# Xylolabs/gemma-4-31B-MLX-3bit

## Resumen
`Xylolabs/gemma-4-31B-MLX-3bit` es una cuantización a 3 bits en formato MLX del modelo multimodal `google/gemma-4-31B`, desarrollada por Xylolabs y publicada en Hugging Face el 8 de diciembre de 2026. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia de modelos abiertos multimodales con arquitecturas densas y MoE, ventana de contexto de hasta 256K tokens en los tamaños medianos y soporte multilingüe de más de 140 idiomas.

El modelo resuelve el problema de desplegar un modelo de 31.000 millones de parámetros con capacidades de visión y lenguaje en entornos donde la memoria es el cuello de botella, como Mac con Apple Silicon, mediante pesos de 15,19 GB que ocupan por debajo de los 4,5 bits por peso. Es relevante ahora porque demuestra una degradación medida y publicada frente al modelo BF16 original, con métricas de divergencia KL y acuerdo top-1, lo que facilita decisiones de despliegue basadas en datos y no en estimaciones.

Es una cuantización de terceros: no es un lanzamiento oficial de Google DeepMind, sino una conversión y cuantización de los pesos de `google/gemma-4-31B`, por lo que la fidelidad depende de las herramientas de cuantización empleadas y de la precisión lost-print que se documenta en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención hibrida: ventana deslizante local intercalada con atención global completa, con la última capa siempre global, según la familia Gemma 4 |
| Parametros totales | 31B en el modelo base (el modelo base se denomina 31B); el recuento no está verificado y no debe inferirse de él |
| Parametros activos | No disponible (el modelo base es de arquitectura densa según el tamaño 31B, sin dato confirmado de MoE) |
| Longitud de contexto | Hasta 256K tokens en los tamaños medianos de Gemma 4 (el 31B pertenece a esta categoría; no se especifica valor exacto en la ficha del cuantizador) |
| Tipos de cuantizacion | 3-bit MLX, por debajo de 4,5 bits por peso; familia de cuantizaciones disponibles 3-bit, 4-bit, 6-bit y 8-bit |
| Idiomas soportados | Más de 140 idiomas según la familia Gemma 4; el campo de idiomas del repo aparece como "no disponibles" |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors, tamaño de repo 15,2 GB |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-31B` emplea una arquitectura híbrida de atención que intercala atención local con ventana deslizante y atención global completa, asegurando que la última capa sea siempre global. Esta combinación reduce el coste de memoria y mejora la velocidad de procesamiento, que es precisamente lo que hace viable una cuantización a 3 bits pensada para entornos con memoria limitada. La familia Gemma 4 incluye variantes densas y MoE; el modelo 31B corresponde a la gama de modelos medianos orientados a GPU de consumo y workstations.

Los pesos publicados por Xylolabs se han convertido y cuantizado desde `google/gemma-4-31B` (hash `5bbc2fb1c1b2`) usando `mlx-lm`. No se documentan en la información disponible detalles sobre tokens de entrenamiento, composición del dataset ni procedimientos de alineación como RLHF o DPO para el modelo base, más allá de que Gemma 4 se distribuye en variantes pre-entrenada e instrucción-tunada. Tampoco se documenta el algoritmo exacto de cuantización (por ejemplo, grupos, metadatos o técnica de redondeo), por lo que no puede confirmarse si se trata de GPTQ, cuantización estándar MLX u otra variante.

## Capacidades
- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think) según la familia Gemma 4.
- Comprensión multimodal de imagen con soporte de relación de aspecto y resolución variable, además de vídeo.
- Procesamiento de audio nativo en variantes concretas de la familia (E2B, E4B y 12B); no disponible para el 31B según la documentación de la familia.
- Generación y asistencia de código con mejoras destacadas en benchmarks de programación de la familia Gemma 4.
- Soporte nativo de function calling y de agentes autónomos con razonamiento multi-paso.
- Soporte nativo del rol de sistema (system prompt).
- Multilingüe en más de 140 idiomas.
- Compatible con el pipeline `image-text-to-text` y con el ecosistema `mlx-lm` para inferencia local en Apple Silicon.
- Capacidad de ejecución en entornos con poca memoria gracias a la cuantización de 3 bits.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: el modelo a 3 bits ocupa 15,19 GB y puede ejecutarse con `mlx-lm` en equipos con 24 GB o 32 GB de memoria unificada, cubriendo casos en los que el modelo BF16 o la cuantización de 8 bits no caben.
- Asistente de programación de escritorio: con soporte de function calling y rol de sistema, puede integrarse en un IDE o cliente local que le envíe el contexto del proyecto y le pida editar archivos o ejecutar comandos.
- Procesamiento de documentos con imágenes en local: al aceptar imagen de relación de aspecto y resolución variable, es adecuado para extraer información de capturas, facturas o diagramas sin enviar datos a la nube.
- Investigación en cuantización: la publicidad de métricas KL y top-1 frente a BF16 en WikiText-2, chat y texto retenido convierte esta ficha en un punto de comparación directo frente a las versiones 4, 6 y 8 bits del mismo cuantizador.
- Prototipado de agentes multimodales: el modelo base incluye soporte de agentes y function calling, y esta variante permite iterar en agentes locales con memoria limitada antes de escalar a infraestructura mayor.
- Evaluación de degradación por cuantización: útil como referencia para medir el impacto de pasar por debajo de 4,5 bits por peso en tareas de chat real, con un acuerdo top-1 del 90,75% frente a BF16 según los datos publicados.
- Clasificación y extracción de información multilingüe: con más de 140 idiomas según la familia, puede procesar lotes de texto en un entorno local sin depender de API externas.

## Benchmarks y rendimiento
Los únicos datos de benchmarks proporcionados son las métricas de cuantización publicadas por Xylolabs, medidas en NVIDIA H200 con `mlx-lm` frente al modelo BF16. No son resultados de benchmarks estándar de la tarea (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (este modelo) | 15,19 GB | 0,104080 | 87,33% | 0,056169 | 90,75% | 0,114637 | 87,53% |
| MLX 4-bit | 17,73 GB | 0,031661 | 93,23% | 0,021049 | 94,20% | 0,032489 | 92,84% |
| MLX 6-bit | 25,88 GB | 0,004053 | 97,15% | 0,002018 | 98,24% | 0,003243 | 97,22% |
| MLX 8-bit | 32,60 GB | 0,002090 | 97,67% | 0,001199 | 98,45% | 0,001777 | 97,94% |

La model card advierte explícitamente que esta versión está por debajo de 4,5 bits por peso y está pensada para uso con memoria limitada.

## Requisitos de hardware
- VRAM/memoria unificada estimada para inferencia: los pesos ocupan 15,19 GB; a ello hay que sumar la caché KV y el overhead de ejecución. La model card indica que es una cuantización "for memory-limited use".
- GPU recomendadas: las pruebas de la model card se realizaron en NVIDIA H200 con `mlx-lm` para la medición, aunque MLX está optimizado para Apple Silicon. Para este formato se recomienda cómputo Apple Silicon (chip M-series) por ser el objetivo primario de mlx-lm.
- GPU de consumo: Apple Silicon con al menos 24 GB de memoria unificada (M2/M3/M4 Pro y superiores) para tener margen de caché KV; con 16 GB no se recomienda. En GPU NVIDIA no es el formato más adecuado y no se publica soporte optimizado.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) es la ruta documentada. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. No se publican mediciones de tokens por segundo en la model card.

## Comparativa con modelos similares
Se compara con las otras cuantizaciones del mismo cuantizador y del mismo modelo base, que son las alternativas reales:

| Modelo | Tamano | WikiText-2 KL | Chat top-1 | Licencia |
|---|---:|---:|---:|---|
| Xylolabs/gemma-4-31B-MLX-3bit (este) | 15,19 GB | 0,104080 | 90,75% | Apache 2.0 |
| Xylolabs/gemma-4-31B-MLX-4bit | 17,73 GB | 0,031661 | 94,20% | Apache 2.0 |
| Xylolabs/gemma-4-31B-MLX-6bit | 25,88 GB | 0,004053 | 98,24% | Apache 2.0 |
| Xylolabs/gemma-4-31B-MLX-8bit | 32,60 GB | 0,002090 | 98,45% | Apache 2.0 |
| google/gemma-4-31B (BF16) | No disponible | Referencia (0) | 100% | Apache 2.0 |

No se dispone de datos sobre otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias
- Es una cuantización de terceros, no una publicación oficial de Google DeepMind, y la fidelidad técnica del proceso no está documentada (no se detalla el algoritmo, el tamaño de grupo ni el protocolo de calibración).
- Degradación cuantificada: frente a BF16, el acuerdo top-1 cae a 87,33% en WikiText-2 y 90,75% en chat, y la divergencia KL aumenta en todos los conjuntos de prueba. No es una réplica fiel del modelo original.
- Advertencia explícita de la model card: se trata de una cuantización por debajo de 4,5 bits por peso pensada para memoria limitada; si hay más memoria disponible, las versiones 4, 6 u 8 bits ofrecen una perdida de precisión mucho menor.
- Los datos de idiomas del repo aparecen como "no disponibles" aunque la familia Gemma 4 declara más de 140 idiomas; no hay verificación independiente específica para esta cuantización.
- El número de parámetros está sin verificar: no debe inferirse el tamaño de los pesos ni la VRAM a partir del recuento publicado.
- Riesgo de alucinación inherente a modelos de lenguaje, no mitigado por la cuantización y probablemente agravado en comparación con BF16 por la degradación medida.
- Licencia Apache 2.0 en esta ficha, pero el uso del modelo base Gemma 4 está sujeto a las condiciones de Google DeepMind; conviene revisar los términos de uso aplicables en producción.
- Solo se documenta ejecución con `mlx-lm`; no se garantiza compatibilidad con otros motores de inferencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-3bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
