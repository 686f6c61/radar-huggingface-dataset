# Xylolabs/gemma-4-E4B-MLX-8bit

## Resumen

Gemma 4 E4B MLX 8-bit es una conversión cuantizada a 8 bits del modelo google/gemma-4-E4B, publicada por Xylolabs para su uso con la librería mlx-lm de Apple. El modelo base es un transformer multimodal de Google DeepMind, cuarto miembro de la familia Gemma, que procesa texto e imagen (con audio nativo en las variantes E2B, E4B y 12B) y genera texto. Esta versión concreta omite las torres de visión y audio, por lo que se distribuye únicamente como modelo de texto.

El modelo base E4B forma parte de la gama pequeña de Gemma 4, pensada para ejecución local en portátiles y dispositivos de gama alta. Según la model card de Google, los modelos pequeños de la familia disponen de una ventana de contexto de 128K tokens y soporte para más de 140 idiomas, con modos de razonamiento configurables y capacidades mejoradas de código y function calling.

La relevancia de esta ficha radica en que ofrece pesos en formato MLX cuantizados a 8 bits con una pérdida de fidelidad muy baja respecto a BF16 (KL de 0,007654 en WikiText-2 y 96,127% de acuerdo top-1), lo que permite ejecutar el modelo en equipos Apple Silicon con memoria unificada de 16 GB en adelante. El repositorio tiene 95 descargas y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; variante E4B) |
| Parametros totales | 7.463.013.376 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelo base); la model card del cuantizador indica 32K en las recomendaciones de hardware |
| Tipos de cuantizacion | 8-bit (MLX); existe variante 4-bit del mismo autor |
| Idiomas soportados | más de 140 según la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); también disponible GGUF en otro repositorio |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer multimodal de Google DeepMind que procesa texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio, este último de forma nativa en las variantes E2B, E4B y 12B. La familia Gemma 4 combina arquitecturas densas y Mixture-of-Experts; la variante E4B pertenece a la gama pequeña orientada a ejecución en dispositivo. El modelo base se distribuye en variantes preentrenada e instruida (instruction-tuned), con modos de razonamiento configurables.

La conversión de Xylolabs aplica cuantización a 8 bits sobre los pesos MLX BF16 y elimina las torres de visión y audio, de modo que el resultado es un modelo exclusivamente de texto. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card del cuantizador incluye métricas de fidelidad frente a BF16 medidas sobre WikiText-2 con mlx-lm: KL de 0,007654 y 96,127% de acuerdo top-1 en el conjunto principal, y KL de 0,007133 y 96,196% en el conjunto held-out.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Capacidades de código y matemáticas mejoradas respecto a generaciones anteriores de Gemma, según la model card de Google.
- Soporte nativo de function calling y capacidades agénticas.
- Multilingüismo en más de 140 idiomas según el modelo base; la lista concreta no está disponible en esta ficha.
- En esta conversión MLX 8-bit, las capacidades de visión y audio están ausentes porque las torres correspondientes se han omitido.
- No se documentan capacidades adicionales específicas de esta cuantización más allá de las del modelo base de texto.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con mlx-lm en un Mac mini M4 con 16 GB de memoria unificada para tareas de generación de texto y razonamiento sin conexión, aprovechando los 7,9 GB del archivo 8-bit.
- Generación de código en el editor: integrar el modelo en flujos de autocompletado o revisión de código gracias a las mejoras de coding del modelo base y al soporte de function calling.
- Automatización de tareas agénticas: usar el soporte nativo de function calling para encadenar llamadas a herramientas en pipelines locales.
- Procesamiento de documentos largos: aprovechar la ventana de contexto del modelo base (hasta 128K tokens) para resumir o extraer información de textos extensos, teniendo en cuenta que la guía de hardware del cuantizador indica 32K.
- Razonamiento multi-paso con modo thinking: activar el modo de razonamiento configurable para problemas de lógica o matemáticas donde se requiera una cadena de pensamiento explícita.
- Prototipado e investigación en Apple Silicon: servir el modelo con mlx-lm para experimentos que requieran pesos cuantizados con alta fidelidad (96,127% top-1 frente a BF16) y bajo consumo de memoria.
- Despliegue en entornos con restricciones de memoria: usar la variante 4-bit (5,28 GB) cuando el hardware no permita los 7,9 GB de la 8-bit.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente a los pesos MLX BF16, medidas sobre WikiText-2 con mlx-lm:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,930 GB | 0,007654 | 96,127% | 0,007133 | 96,196% | 6/7 |
| Xylolabs MLX 4-bit | 5,282 GB | 0,026612 | 93,049% | 0,022053 | 93,833% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 7,9 GB para los pesos 8-bit; 5,28 GB para la variante 4-bit.
- Equipos Apple Silicon recomendados en la model card: Mac mini M4 con 16 GB o 24 GB de memoria unificada, Mac Studio M5 Max (32, 36, 48, 64 o 128 GB), Mac Studio M5 Ultra (96, 256 o 512 GB).
- Cabe en GPU de consumo Apple Silicon con 16 GB de memoria unificada; no se documenta soporte para GPU NVIDIA en esta conversión MLX.
- Despliegue: mlx-lm (versión 0.32.2 indicada en la model card); para GGUF existe el repositorio Xylolabs/gemma-4-E4B-GGUF, compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-8bit | 7.463.013.376 | 128K (base); 32K en guía de hardware | MLX safetensors 8-bit | Apache 2.0 | Solo texto; fidelidad 96,127% top-1 frente a BF16 |
| Xylolabs/gemma-4-E4B-MLX-4bit | no disponible | 128K (base) | MLX safetensors 4-bit | Apache 2.0 | 5,28 GB; fidelidad 93,049% top-1 |
| google/gemma-4-E4B | no disponible | 128K | safetensors (BF16) | Apache 2.0 | Modelo base multimodal completo (texto, imagen, audio) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Esta conversión omite las torres de visión y audio: no puede procesar imágenes, vídeo ni audio aunque el modelo base sí pueda.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- La model card del cuantizador indica 32K de contexto en las recomendaciones de hardware, mientras que el modelo base anuncia 128K; conviene verificar el comportamiento real en contextos largos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial; deben respetarse los términos del modelo base de Google y el archivo NOTICE del repositorio.
- Solo compatible con mlx-lm en Apple Silicon; para otros entornos debe usarse la versión GGUF o los pesos originales.
- El repositorio tiene muy pocas descargas (95) y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
