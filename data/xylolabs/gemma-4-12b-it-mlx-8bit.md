# Xylolabs/gemma-4-12B-it-MLX-8bit

## Resumen

Gemma 4 12B IT MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo google/gemma-4-12B-it, publicada por Xylolabs para su uso con la librería mlx-lm en hardware Apple Silicon. El modelo base es la variante instruction-tuned de 12B parámetros de la familia Gemma 4 de Google DeepMind, una familia multimodal (texto, imagen, audio y vídeo) con ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. La conversión de Xylolabs omite las torres de visión y audio, por lo que el artefacto resultante es exclusivamente de texto.

El interés de esta ficha reside en que permite ejecutar un modelo de 12B con calidad cercana a BF16 en equipos de consumo con memoria unificada, algo relevante para desarrolladores que trabajan en local sobre macOS. La cuantización a 8 bits preserva una divergencia KL baja frente al original (0,261 en WikiText-2, con un 83,9% de coincidencia top-1) y un tamaño de 12,65 GB, lo que lo sitúa en el rango de un Mac mini M4 con 24 GB o superior.

La licencia Apache 2.0 del modelo base se mantiene en esta conversión, lo que facilita su uso comercial. No obstante, la información disponible sobre el modelo base es parcial: la model card original aparece truncada y no se detallan composición del dataset, número de tokens de entrenamiento ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, variante "unified" multimodal en el modelo base; en esta conversión solo texto) |
| Parametros totales | 11.907.350.272 (aproximadamente 11,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens en la guía de hardware de Xylolabs; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | 8 bits (MLX); existe variante 4 bits del mismo autor |
| Idiomas soportados | no disponible en esta ficha (el modelo base declara más de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts según el tamaño (E2B, E4B, 12B, 26B A4B y 31B). La variante de 12B es densa y, en su forma original, es multimodal sin codificadores separados: procesa texto, imagen, audio y vídeo de forma nativa. La conversión de Xylolabs elimina las torres de visión y audio, dejando únicamente los pesos de texto para mlx-lm.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) en la documentación accesible. La model card upstream menciona que toda la familia está diseñada para razonamiento, generación de texto y código, e incluye etiquetas think para modos de razonamiento, pero el texto disponible está truncado y no permite confirmar detalles técnicos adicionales. La cuantización de Xylolabs se realizó con su propio pipeline (repositorio tensix-bfp-gptq) y se evaluó con mlx-lm comparando frente a los pesos BF16 del mismo modelo en WikiText-2.

## Capacidades

- Generación de texto conversacional en modo instruction-tuned, con plantilla de chat.
- Razonamiento multi-paso y resolución de problemas, según las capacidades declaradas de la familia Gemma 4.
- Generación de código y tareas de programación (capacidad heredada del modelo base).
- Soporte multilingüe amplio en el modelo base (más de 140 idiomas), aunque esta conversión no documenta idiomas específicos.
- En esta conversión MLX no hay visión ni audio: las torres correspondientes fueron omitidas.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes ni modo thinking en esta conversión concreta.

## Casos de uso

- Asistente conversacional local en macOS: con 12,65 GB de pesos en 8 bits, el modelo cabe en un Mac mini M4 de 24 GB o en un Mac Studio, permitiendo un chatbot privado sin conexión a servicios en la nube.
- Generación de código en el editor: al ser un modelo instruction-tuned de 12B, puede integrarse en flujos de autocompletado y explicación de código ejecutados localmente mediante mlx-lm, sin enviar el código a terceros.
- Procesamiento de documentos con contexto medio: la guía de Xylolabs indica 32K tokens de contexto en esta conversión, suficiente para resumir informes, contratos o hilos de correo de extensión moderada.
- Prototipado rápido de aplicaciones de IA en Apple Silicon: mlx-lm permite lanzar `mlx_lm.generate` y `mlx_lm.chat` con una sola orden, lo que agiliza la validación de ideas antes de pasar a producción.
- Atención al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse en local, los datos de conversación no salen del dispositivo, lo que encaja en sectores regulados.
- Traducción y redacción multilingüe: el modelo base cubre más de 140 idiomas, por lo que esta conversión puede emplearse para tareas de traducción y reescritura, siempre validando la calidad en los idiomas de interés.
- Educación y experimentación académica: investigadores pueden comparar el comportamiento del modelo en 8 bits frente a BF16 usando las métricas de divergencia KL publicadas por el autor.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de fidelidad de la cuantización frente a los pesos BF16 del mismo modelo, medidas con mlx-lm sobre WikiText-2 en texto sin plantilla de chat:

| Variante | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 12,652 GB | 0,261352 | 83,902% | 0,211011 | 88,284% | 7/7 |
| MLX 4-bit | 6,895771 GB | 1,004519 | 64,735% | 0,677568 | 73,902% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 12,65 GB solo para los pesos en 8 bits; se recomienda al menos 24 GB de memoria unificada para dejar margen a la caché KV y al contexto.
- Hardware recomendado por el autor: Mac mini M4 con 24 GB, Mac Studio M5 Max (36, 48, 64 o 128 GB) y Mac Studio M5 Ultra (96, 256 o 512 GB).
- Para 16 GB de memoria unificada, el autor recomienda la variante de 4 bits (6,9 GB).
- No está pensado para GPU NVIDIA: el formato MLX es específico de Apple Silicon. Para CUDA existen los pesos GGUF del mismo autor.
- Despliegue: mlx-lm 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. Para otros entornos, usar la variante GGUF (llama.cpp, Ollama) o los pesos originales de Google.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it MLX 8-bit | 11,9B | 32K en esta conversión (256K en el base) | MLX safetensors | Apache 2.0 | Solo texto; foco en Apple Silicon |
| Xylolabs gemma-4-12B-it MLX 4-bit | 11,9B | 32K | MLX safetensors | Apache 2.0 | Menor huella (6,9 GB), mayor divergencia KL (1,00) |
| google/gemma-4-12B-it (original) | 11,9B | 256K | safetensors BF16 | Apache 2.0 | Multimodal completo (texto, imagen, audio, vídeo) |
| Xylolabs gemma-4-12B-it GGUF | 11,9B | no disponible | GGUF | Apache 2.0 | Para llama.cpp y Ollama en otras plataformas |

## Limitaciones y advertencias

- Esta conversión elimina visión y audio: no puede procesar imágenes, vídeo ni audio aunque el modelo base sí lo haga.
- El contexto práctico documentado por el autor es de 32K tokens, muy por debajo de los 256K del modelo base; usar contextos mayores puede degradar el rendimiento o fallar.
- Solo funciona con mlx-lm en Apple Silicon; no es portable a CUDA sin recurrir a otra conversión.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos: no documentados en la información proporcionada, pero el modelo base puede reflejar sesgos de sus datos de entrenamiento.
- La model card upstream está truncada en la información disponible, por lo que faltan detalles sobre alineación, datos y evaluaciones.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base de Google antes de un despliegue comercial.
- El número de descargas (95) y de likes (0) es bajo, lo que sugiere poca validación comunitaria de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
