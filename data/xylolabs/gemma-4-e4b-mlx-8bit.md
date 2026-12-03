# Xylolabs/gemma-4-E4B-MLX-8bit

## Resumen

Gemma 4 E4B MLX 8-bit es una conversión cuantizada a 8 bits del modelo google/gemma-4-E4B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer multimodal de Google DeepMind que procesa texto e imagen (con soporte de audio nativo en la variante E4B) y genera texto, con una ventana de contexto de hasta 128K tokens en los modelos pequeños de la familia Gemma 4 y soporte multilingüe en más de 140 idiomas.

Esta conversión concreta elimina las torres de visión y audio del modelo original y conserva únicamente los pesos de texto, cuantizados a 8 bits en formato MLX. El resultado ocupa 7,93 GB en disco, frente a los aproximadamente 15 GB que requeriría una versión en BF16, lo que permite ejecutarlo en equipos con 16 GB de memoria unificada como un Mac mini M4.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar localmente un modelo de la familia Gemma 4 en Macs, con una degradación de calidad medida y documentada por el autor (KL de 0,007654 frente a BF16 en WikiText-2, con un 96,1% de coincidencia top-1). Es una opción orientada a inferencia local en Apple Silicon, no a servidores con GPU NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4; variante E4B de la familia, densa o MoE según el modelo base) |
| Parámetros totales | 7.463.013.376 (7,46 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 128K tokens en el modelo base; 32K recomendado en la guía de hardware del autor para esta conversión |
| Tipos de cuantización | 8 bits (esta versión); existe también versión MLX 4-bit y GGUF del mismo autor |
| Idiomas soportados | no disponible en la model card de la conversión; el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos (MoE) en cinco tamaños: E2B, E4B, 12B, 26B A4B y 31B. La variante E4B está diseñada para ejecución en dispositivo y, según la model card upstream, soporta de forma nativa texto, imagen, vídeo y audio, con una ventana de contexto de 128K tokens en los modelos pequeños. La familia incorpora modos de razonamiento configurables, soporte nativo del rol `system` y capacidades de function calling.

Esta conversión de Xylolabs no entrena ni ajusta el modelo: parte de los pesos oficiales, los convierte al formato MLX y los cuantiza a 8 bits. Las torres de visión y audio se omiten deliberadamente, de modo que la conversión es solo de texto. El autor documenta la fidelidad de la cuantización mediante divergencia KL y coincidencia top-1 frente a los pesos BF16 del propio modelo en MLX, usando WikiText-2 y un conjunto held-out. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) más allá de lo que declara la model card upstream.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, según la model card upstream.
- Soporte nativo de function calling y tool calling en el modelo base.
- Soporte del rol `system` para conversaciones estructuradas.
- Capacidades multilingües del modelo base (más de 140 idiomas), aunque la conversión no documenta idiomas específicos.
- En esta conversión concreta, no hay soporte de visión ni de audio: las torres correspondientes se han eliminado.
- No se documentan capacidades de audio o vídeo en esta conversión.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx-lm` en un Mac mini M4 con 16 GB de memoria unificada para tareas de generación de texto y razonamiento sin conexión, aprovechando que los 7,93 GB de pesos caben holgadamente en memoria unificada.
- Prototipado rápido de aplicaciones de texto en Apple Silicon: usar la CLI `mlx_lm.generate` o la API de `mlx-lm` para validar prompts y flujos antes de pasar a un despliegue en servidor.
- Generación de código en local: integrar el modelo en editores o scripts de desarrollo en Mac para autocompletado y explicación de código, con la ventaja de no enviar código a servicios externos.
- Procesamiento por lotes de documentos de texto: gracias a la ventana de contexto de hasta 32K recomendada en esta conversión, se pueden resumir o extraer información de documentos largos en un equipo de sobremesa.
- Evaluación de cuantizaciones: comparar esta versión 8-bit con la 4-bit del mismo autor (5,28 GB) para decidir el equilibrio entre calidad y memoria en un despliegue concreto, usando las métricas KL y top-1 publicadas.
- Chat multi-turno con rol de sistema: construir asistentes conversacionales con instrucciones de sistema estructuradas, aprovechando el soporte nativo del rol `system` del modelo base.
- Investigación en eficiencia de inferencia: usar la conversión como referencia para estudiar la degradación de calidad de la cuantización 8-bit frente a BF16 en tareas de lenguaje.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del modelo, no benchmarks de tareas estándar:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 7,930 GB | 0,007654 | 96,127% | 0,007133 | 96,196% | 6/7 |
| MLX 4-bit | 5,282 GB | 0,026612 | 93,049% | 0,022053 | 93,833% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta conversión.

## Requisitos de hardware

- Memoria: 7,93 GB de pesos en 8 bits; el autor recomienda esta versión para equipos con 16 GB o más de memoria unificada.
- Hardware Apple Silicon recomendado por el autor: Mac mini M4 (16 GB y 24 GB), Mac Studio M5 Max (36, 48, 64 y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB), todos con contexto de 32K.
- Cabe en GPU de consumo Apple Silicon; no está pensado para GPU NVIDIA, ya que el formato es MLX.
- Despliegue: `mlx-lm` versión 0.32.2 (versión fijada por el autor); también existe versión GGUF del mismo autor para otros entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-8bit | 7,46 mil millones | 32K recomendado (128K en el base) | MLX safetensors 8-bit | Apache 2.0 | Solo texto; torres de visión y audio eliminadas |
| Xylolabs/gemma-4-E4B-MLX-4bit | 7,46 mil millones | 32K recomendado | MLX safetensors 4-bit | Apache 2.0 | 5,28 GB; mayor degradación (KL 0,0266) |
| google/gemma-4-E4B | 7,46 mil millones | 128K | safetensors BF16 | Apache 2.0 | Modelo base multimodal completo (texto, imagen, audio) |
| Xylolabs/gemma-4-E4B-GGUF | 7,46 mil millones | no disponible | GGUF | Apache 2.0 | Misma conversión en formato GGUF para otros entornos |

## Limitaciones y advertencias

- Esta conversión elimina las torres de visión y audio: no puede procesar imágenes, vídeo ni audio aunque el modelo base sí pueda.
- La model card de la conversión no declara idiomas soportados; la cobertura multilingüe se hereda del modelo base pero no está verificada en esta versión.
- La cuantización a 8 bits introduce una degradación medible (KL 0,007654 en WikiText-2, top-1 del 96,1% frente a BF16); para tareas sensibles a la precisión conviene validar con datos propios.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta conversión.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- El contexto recomendado por el autor para esta conversión es de 32K, inferior a los 128K del modelo base.
- Requiere hardware Apple Silicon y `mlx-lm` 0.32.2; no es directamente usable en GPU NVIDIA sin recurrir a la versión GGUF.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el aviso NOTICE del autor y la licencia del modelo base.
- El repositorio tiene muy pocas descargas (40) y ningún like en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Versión GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Repositorio del conversor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
