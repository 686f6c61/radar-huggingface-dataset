# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. El modelo base lo desarrolla NVIDIA dentro de la familia Nemotron y emplea una arquitectura híbrida de tipo nemotron_h (Mamba-Transformer), con 31.577.935.872 parámetros totales (aproximadamente 31,6 mil millones) y un esquema de mezcla de expertos con 3 mil millones de parámetros activos, como indica el sufijo A3B. Esta versión está pensada específicamente para ejecutarse en Apple Silicon mediante la librería MLX.

El problema que resuelve esta ficha concreta es el de llevar un modelo de 30B con activación dispersa a equipos de memoria unificada moderada. El repo ocupa 18,9 GB, lo que permite su ejecución en MacBook Pro de 36 GB o superiores, con una ventana de contexto de 32K tokens según la model card. La cuantización utiliza calibración Hessian OBS con precisión mixta (4, 6 y 8 bits) y mantiene normas, escalas y sesgos en BF16, lo que preserva buena parte de la fidelidad respecto al modelo de referencia.

Es relevante ahora porque el ecosistema MLX permite inferencia local de modelos de gran tamaño en hardware de consumo de Apple, sin GPU dedicada. La evaluación publicada por el autor reporta una divergencia KL media de 0,019470 y una concordancia top-1 del 94,25 % en WikiText-2 frente a la referencia BF16, datos que permiten valorar el coste de la cuantización antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (híbrida Mamba-Transformer, mezcla de expertos) |
| Parametros totales | 31.577.935.872 (aprox. 31,6B) |
| Parametros activos | 3B (según sufijo A3B del modelo base) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit OBS con precisión mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base NVIDIA) |
| Formato de pesos | safetensors (MLX), repo de 18,9 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura nemotron_h, una propuesta híbrida que combina capas de atención con capas de espacio de estados (SSM, estilo Mamba) y un diseño de mezcla de expertos con 3 mil millones de parámetros activos sobre un total de 31,6 mil millones. Esta combinación busca reducir el coste computacional por token manteniendo la capacidad de un modelo denso de mayor tamaño. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la documentación del modelo base de NVIDIA, no incluida en la información proporcionada.

La innovación técnica de esta publicación concreta es el proceso de cuantización: Xylolabs aplica calibración Hessian OBS (Optimal Brain Surgeon) con asignación de precisión mixta entre 4, 6 y 8 bits y grupo affine de tamaño 64, manteniendo normas, escalas y sesgos en BF16. El autor publica además una evaluación de divergencia KL y concordancia top-1 frente a la referencia BF16 sobre WikiText-2 y texto reservado, lo que permite cuantificar la degradación introducida por la compresión.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Razonamiento y matemáticas: capacidades propias de la familia Nemotron, aunque no se documentan resultados específicos en esta model card.
- Generación de código: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el autor no declara lista de idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en MacBook Pro: el modelo cabe en 36 GB de memoria unificada con contexto de 32K, lo que permite ejecutar un modelo de 30B en un portátil Apple Silicon sin GPU dedicada, usando `mlx_lm.generate`.
- Prototipado y evaluación de agentes conversacionales en local: gracias a la ventana de 32K tokens se pueden mantener conversaciones multi-turno con historial extenso antes de escalar a producción.
- Desarrollo y pruebas offline: al ejecutarse sin conexión ni coste de API, es adecuado para iterar sobre prompts y flujos conversacionales en entornos de desarrollo.
- Investigación sobre cuantización: el par 4-bit/8-bit publicado por Xylolabs, con métricas KL y top-1, sirve como caso de estudio para medir el impacto de la compresión en modelos híbridos MoE.
- Procesamiento de documentos largos en local: con 32K de contexto se pueden resumir o analizar documentos extensos en un Mac Studio de 64 GB o más.
- Estación de trabajo de investigación en Apple Silicon: para equipos que ya trabajan con MLX y necesitan un modelo de referencia de 30B con activación dispersa sin salir del ecosistema Apple.
- Despliegue en Mac mini o Mac Studio como servicio interno: la model card confirma compatibilidad desde 48 GB en Mac mini y hasta 256 GB en Mac Studio Ultra, útil para demos internas o entornos de laboratorio.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 33,56 GB | 0,004752 | 97,17 % | 0,005568 | 97,06 % |
| MLX 4-bit OBS (mixto 4/6/8 bits, g=64, BF16) | 18,87 GB | 0,019470 | 94,25 % | 0,019010 | 94,65 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo de 4 bits ocupa 18,9 GB; la model card indica que cabe en 36 GB de memoria unificada con contexto de 32K.
- Equipos compatibles según el autor: MacBook Pro (36 GB), MacBook Pro / Mac mini (48 GB), MacBook Pro / Mac Studio (64 GB), Mac Studio (128 GB) y Mac Studio Ultra (256 GB), todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está orientado a Apple Silicon. No se documenta compatibilidad con CUDA.
- Cabe en hardware de consumo: sí, en Apple Silicon desde 36 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit | 31,6B (3B activos) | 32K | MLX safetensors 4-bit | other | Hugging Face |
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit | 31,6B (3B activos) | 32K | MLX safetensors 8-bit | other | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,6B (3B activos) | no disponible | safetensors BF16 | other | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoría. No disponible para comparaciones con otros modelos de 30B MoE.

## Limitaciones y advertencias

- La cuantización introduce degradación: la concordancia top-1 baja del 97,17 % (8-bit) al 94,25 % (4-bit) en WikiText-2, y la divergencia KL se multiplica por cuatro aproximadamente. Para tareas sensibles a la fidelidad token a token conviene valorar la versión 8-bit.
- Licencia "other": no se detallan los términos exactos en la información disponible; es imprescindible revisar la licencia del modelo base NVIDIA antes de cualquier uso comercial.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingüe sin evaluación propia.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan medidas específicas de mitigación en esta model card.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Dependencia de hardware Apple Silicon: el formato MLX no es portable a CUDA ni a otras plataformas sin reconversión.
- Contexto limitado a 32K según la tabla de hardware, aunque el modelo base podría soportar más; la model card no confirma la longitud máxima nativa.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
