# SCUBALABS/Apodex-1.0-4B-SFT-mlx-8Bit

## Resumen

Apodex-1.0-4B-SFT-mlx-8Bit es una conversión al formato MLX de la familia Apple Silicon del modelo base apodex/Apodex-1.0-4B-SFT, realizada por SCUBALABS empleando mlx-lm 0.31.2. El modelo original es un transformer de tipo Qwen3.5 (tag `qwen3_5` en transformers), orientado a tareas de agente, investigación profunda (deep-research) y verificación, con una ventana de pesos de 4B parámetros y pipeline de image-text-to-text según los tags del repositorio, aunque la model card describe únicamente generación de texto.

La relevancia de esta variante MLX es que permite ejecutar el modelo cuantizado a 8 bits directamente sobre armónicos de Apple Silicon usando el framework MLX de Apple, sin necesidad de GPUs NVIDIA, algo útil para desarrolladores que trabajan en Mac y quieren probar agentes locales con pesos de 4B. El repo ocupa 4,5 GB y se distribuye bajo licencia Apache 2.0.

El modelo solo declara soporte para inglés y chino, con 13 descargas y 1 like en el momento de la consulta, lo que indica un modelo de nicho o reciente. No hay información pública del autor original sobre datos de entrenamiento, benchmarks ni arquitectura interna más allá de los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (tag `qwen3_5`), sin detalle adicional en la model card |
| Parametros totales | 4B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX), según el sufijo `-mlx-8Bit` |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (librería transformers + mlx-lm); safetensors en el repo según tags |

## Arquitectura y entrenamiento

La model card disponible es únicamente una tarjeta de conversión generada automáticamente: no describe la arquitectura interna, los datos de entrenamiento, el número de tokens, la composición del dataset ni si se emplearon técnicas como RLHF, DPO o SFT (el sufijo SFT del nombre sugiere supervisión fina, pero no hay detalle). El tag `qwen3_5` indica que el modelo base apodex/Apodex-1.0-4B-SFT deriva de la familia Qwen, que en sus versiones recientes emplea transformers con atención agrupada y rope.

La conversión MLX se realizó con mlx-lm 0.31.2 y cuantiza los pesos a 8 bits para su ejecución en Apple Silicon. No se documentan innovaciones técnicas propias del modelo (decodificación especulativa, atención lineal, etc.). El pipeline declarado en los metadatos es `text-generation`, pero el tag `image-text-to-text` también está presente, lo que sugiere capacidad multimodal no documentada en la tarjeta.

## Capacidades

- Generación de texto conversacional, según el pipeline `text-generation` y la etiqueta `conversational`.
- Orientado a agentes: los tags incluyen `agent`, `deep-research` y `verification`, lo que indica entrenamiento o ajuste para tareas de razonamiento multi-paso y verificación de respuestas.
- Capacidad multimodal potencial (tag `image-text-to-text`), no documentada en la model card.
- Soporte multilingüe limitado a inglés y chino.
- Ejecución local en Apple Silicon mediante MLX.
- No se documentan tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Agentes de investigación local en Mac: el modelo está etiquetado como `deep-research` y `agent`, por lo que puede usarse en flujos que descomponen una pregunta en subconsultas, verifican respuestas intermedias y sintetizan un resultado final, todo ejecutado en local con MLX sobre Apple Silicon.
- Verificación de hechos y comprobación de consistencia: el tag `verification` apunta a un ajuste para revisar afirmaciones generadas por otros modelos o por el propio modelo, útil como capa de control en pipelines RAG.
- Asistente conversacional en inglés y chino: al soportar ambos idiomas, puede desplegarse para atención al usuario bilingüe en entornos con usuarios chinos e ingleses, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de IA en portátiles Mac: la cuantización 8-bit con MLX permite iterar en desarrollo sobre un MacBook con memoria unificada sin depender de servicios en la nube.
- Generación de resúmenes y síntesis de documentos largos dentro de flujos de trabajo de investigación, siempre que el contexto real (no documentado) sea suficiente para el caso; se recomienda validar antes en producción.
- Evaluación comparativa de estrategias de cuantización: al existir el modelo base apodex/Apodex-1.0-4B-SFT en safetensors, esta variante MLX 8-bit sirve para medir la degradación de calidad frente al original en plataformas Apple.
- Pruebas de pipelines multimodales (si se confirma el tag `image-text-to-text`) como entrada de imagen y salida de texto en entornos MLX, con validación previa de la capacidad real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos MLX 8-bit de un modelo de 4B ocupan aproximadamente 4 GB en disco (el repo pesa 4,5 GB); en ejecución, se recomienda disponer de al menos 8-16 GB de memoria unificada para KV cache y overhead de inferencia, aunque el valor exacto depende del contexto, que no está documentado.
- GPU recomendadas: cualquier SoC de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es un formato optimizado para GPUs NVIDIA; para esas plataformas convendría usar el modelo base en safetensors original.
- Cabe en consumer GPU/equipos personales: sí, en Macs con memoria unificada de 16 GB o superior; en GPUs NVIDIA consumer (RTX 4090, 4070) sería necesario convertir a otro formato (GGUF/llama.cpp) o usar el modelo base original.
- Opciones de despliegue: mlx-lm (el recomendado por la model card), posiblemente otros runtimes MLX compatibles (no documentados). No aplica llama.cpp, vLLM ni TGI directamente sin conversión desde el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SCUBALABS/Apodex-1.0-4B-SFT-mlx-8Bit (este) | 4B | no disponible | en, zh | Apache 2.0 | MLX 8-bit | Enfoque agente/deep-research/verificación |
| apodex/Apodex-1.0-4B-SFT (base) | 4B | no disponible | en, zh | no disponible en esta ficha | safetensors | Modelo original sin cuantizar |
| Qwen3.5-4B (familia referenciada por el tag) | ~4B | no disponible | multilingüe (no confirmado aquí) | variable por versión | safetensors/GGUF | Familiar cercano; datos no verificados en esta búsqueda |
| Otros 4B locales (p. ej. Llama-3.2-3B, Gemma-2-2B) | 2-3B | 8K-128K según versión | multilingüe | Llama/Gemma | safetensors/GGUF | No equivalentes en etiqueta agente/verificación |

No hay datos de rendimiento comparado ni contexto declarado, por lo que la comparativa debe tratarse como orientativa; no disponible para benchmark cuantitativo.

## Limitaciones y advertencias

- Información muy limitada: la model card es sólo una tarjeta de conversión MLX, sin detalles de entrenamiento, contexto, seguridad ni evaluación.
- Sesgos desconocidos: no se documentan análisis de sesgo ni filtrado de datos; no debe confiarse en la neutralidad de las respuestas en producción.
- Riesgo de alucinación: inherente a un modelo de 4B sin benchmarks publicados; en tareas de verificación (`verification`) conviene supervisión humana o un segundo modelo validador.
- Contexto e idioma: solo inglés y chino; no hay datos de rendimiento en español ni de longitud de contexto máxima.
- Capacidad multimodal incierta: el tag `image-text-to-text` no se detalla en la tarjeta; no asumir funcionamiento con imágenes sin probarlo.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero la documentación del modelo base apodex/Apodex-1.0-4B-SFT no está verificada en esta ficha; revisar la licencia del modelo base antes de redistribuir.
- Formato MLX: no es directamente portable a GPUs NVIDIA ni servidores Linux con CUDA; requiere Mac con Apple Silicon o conversión de vuelta al formato original.
- Reputación y madurez: 13 descargas y 1 like, sin publicación asociada; tratar como modelo experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SCUBALABS/Apodex-1.0-4B-SFT-mlx-8Bit
- Modelo base: https://huggingface.co/apodex/Apodex-1.0-4B-SFT
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
