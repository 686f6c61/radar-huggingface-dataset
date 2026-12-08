# Xylolabs/gemma-4-31B-MLX-3bit

## Resumen

Gemma 4 31B MLX 3-bit es una cuantización de 3 bits del modelo multimodal google/gemma-4-31B, publicada por Xylolabs mediante su pipeline tensix-bfp-gptq y empaquetada en formato MLX para su ejecución en hardware Apple Silicon. El modelo base, desarrollado por Google DeepMind, procesa entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 256K tokens y soporte multilingüe en más de 140 idiomas. Esta versión cuantizada reduce el peso de los pesos a 15,19 GB, lo que permite ejecutar un modelo de 30.697 millones de parámetros en equipos con memoria unificada limitada.

La relevancia de esta ficha reside en que ofrece una alternativa de despliegue local para un modelo de gran tamaño en Macs con memoria unificada, a costa de una degradación medible en la fidelidad de la distribución de salida. El autor publica métricas de divergencia KL frente a la referencia BF16 en GPU completa, lo que permite evaluar el compromiso entre tamaño y calidad de forma cuantitativa antes de adoptarlo en producción.

La licencia declarada es Apache 2.0, heredada del modelo base, y el repositorio tiene 15,2 GB. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; las únicas métricas son de fidelidad de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (sliding window local + atención global), según el modelo base Gemma 4 |
| Parámetros totales | 30.697.345.280 (30,7B) |
| Parámetros activos | no disponible (el modelo base 31B es denso; el MoE de la familia es 26B A4B) |
| Longitud de contexto | hasta 256K tokens (modelo base) |
| Tipos de cuantización | 3 bits (esta versión); el autor publica también 4, 6 y 8 bits |
| Idiomas soportados | más de 140 (modelo base); no se detalla lista en esta ficha |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamaño del repo | 15,2 GB (pesos 3-bit: 15,19 GB) |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-31B (commit 5bbc2fb1c1b2) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B emplea un transformer con mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales unifican claves y valores y aplican Proportional RoPE (p-RoPE). La familia Gemma 4 incluye variantes densas y Mixture-of-Experts; el 31B es la variante densa de mayor tamaño. El modelo es multimodal: acepta texto e imagen con soporte de relación de aspecto y resolución variables, y en las variantes E2B, E4B y 12B también audio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el modelo base, más allá de que existen variantes preentrenada e instruction-tuned. Esta versión concreta no reentrena el modelo: Xylolabs convierte y cuantiza los pesos del base con su pipeline tensix-bfp-gptq. La innovación técnica destacable es la cuantización a 3 bits (por debajo de 4,5 bits por peso) con métricas de fidelidad publicadas frente a la referencia BF16 en GPU completa, incluyendo un control de auto-KL de 0,000000.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think), según el modelo base.
- Comprensión de imagen: entrada image-text-to-text con soporte de relación de aspecto y resolución variables.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores, según la model card del base.
- Soporte nativo de function calling para agentes autónomos.
- Soporte nativo del rol system en el prompt, lo que permite conversaciones estructuradas y controlables.
- Multilingüismo en más de 140 idiomas.
- Procesamiento de vídeo (modelo base); audio solo en las variantes E2B, E4B y 12B, no en el 31B.
- Contexto largo de hasta 256K tokens en los modelos medianos.

## Casos de uso

- Asistente local en Mac con memoria unificada: un equipo con 32 GB o más puede cargar los 15,19 GB de pesos 3-bit y mantener conversaciones multimodales sin conexión, aprovechando el contexto largo para documentos extensos.
- Análisis de documentos con imágenes: extracción y razonamiento sobre capturas, diagramas o páginas escaneadas combinadas con texto, usando la entrada image-text-to-text y la ventana de 256K para lotes de páginas.
- Generación de código en estación de trabajo: integración en editores o scripts locales mediante function calling para tareas de refactorización y generación de tests, con la ventaja de no enviar código a la nube.
- Agentes multi-paso en local: el soporte nativo de system prompt y function calling permite orquestar flujos con varias herramientas en un entorno controlado por el usuario.
- Prototipado rápido de aplicaciones multimodales: el formato MLX y la librería mlx facilitan iterar en Apple Silicon antes de migrar a despliegues mayores con las versiones 4, 6 u 8 bits.
- Atención al cliente multilingüe en despliegue privado: los más de 140 idiomas del base permiten cubrir conversaciones multi-turno con contexto largo sin depender de APIs externas.
- Investigación sobre cuantización: las métricas KL publicadas y el código de referencia permiten estudiar el compromiso calidad/memoria de 3 bits frente a 4, 6 y 8 bits en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16 en GPU completa:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 15,19 GB | 0,104080 | 87,33% | 0,056169 | 90,75% | 0,114637 | 87,53% | 7/7 |
| MLX 4-bit | 17,73 GB | 0,031661 | 93,23% | 0,021049 | 94,20% | 0,032489 | 92,84% | no disponible |
| MLX 6-bit | 25,88 GB | 0,004053 | 97,15% | 0,002018 | 98,24% | 0,003243 | 97,22% | 7/7 |
| MLX 8-bit | 32,60 GB | 0,002090 | 97,67% | 0,001199 | 98,45% | 0,001777 | 97,94% | no disponible |

La divergencia KL del 3-bit es aproximadamente 3,3 veces la del 4-bit en WikiText-2 y la tasa de coincidencia top-1 cae al 87,33% frente al 93,23% del 4-bit. El autor posiciona el 3-bit como opción para entornos con memoria limitada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos 3-bit ocupan 15,19 GB; con overhead de contexto y KV cache conviene disponer de al menos 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con MLX (librería mlx); no está pensado para GPUs NVIDIA en este formato.
- Cabe en equipos consumer Apple con 32 GB o más (M-series Pro/Max); en 16 GB es inviable por el tamaño de pesos más el contexto.
- Despliegue: runtime MLX que soporte google/gemma-4-31B; para GPUs NVIDIA habría que usar otras cuantizaciones del base (GGUF, etc.), no disponibles en esta información.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de menor memoria del mismo autor: 4-bit (17,73 GB), 6-bit (25,88 GB) y 8-bit (32,60 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-MLX-3bit | 30,7B | 256K (base) | MLX safetensors 3-bit | apache-2.0 | Hugging Face, 0 descargas |
| Xylolabs gemma-4-31B-MLX-4bit | 30,7B | 256K (base) | MLX safetensors 4-bit | apache-2.0 | Hugging Face |
| Xylolabs gemma-4-31B-MLX-8bit | 30,7B | 256K (base) | MLX safetensors 8-bit | apache-2.0 | Hugging Face |
| google/gemma-4-31B (base) | 30,7B | 256K | safetensors BF16 | apache-2.0 | Hugging Face (Google) |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes; la comparación disponible se limita a tamaño y fidelidad KL. Modelos de otros proveedores con parámetros y contexto comparables: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad: KL de 0,104 en WikiText-2 y coincidencia top-1 del 87,33%, frente al 93,23% del 4-bit; para tareas sensibles a la precisión conviene usar 4 bits o superior.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas para esta cuantización.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 convencionales.
- La model card no detalla los idiomas concretos ni evalúa el rendimiento multilingüe tras la cuantización.
- Aunque la licencia declarada es apache-2.0, conviene verificar los términos de la licencia del modelo base de Google antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- El autor advierte que el 3-bit está pensado para uso con memoria limitada, no como opción por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Cuantización 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Cuantización 6-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Cuantización 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
