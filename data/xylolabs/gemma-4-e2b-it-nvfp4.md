# Xylolabs/gemma-4-E2B-it-NVFP4

## Resumen
`Xylolabs/gemma-4-E2B-it-NVFP4` es una cuantizacion en formato NVFP4 (4 bits de punto flotante nativo de NVIDIA) del modelo multimodal `google/gemma-4-E2B-it`, publicada por Xylolabs. El modelo base, desarrollado por Google DeepMind, pertenece a la familia Gemma 4 y es un modelo any-to-any (entrada de texto, imagen, video y audio; salida de texto) con 2.3B de parametros efectivos (5.1B contando embeddings), disenado para ejecucion en dispositivos locales.

La relevancia de esta variante concreta radica en la reduccion del peso en disco y en memoria: el repo ocupa 8.0 GB en safetensors con configuracion de cuantizacion NVFP4, lo que permite desplegar el modelo en GPU de consumo con soporte para FP4. No obstante, la model card advierte de un problema conocido: la configuracion de cuantizacion no coincide con los nombres de capa de vLLM y algunas capas se guardaron con escalas separadas que vLLM fusiona, por lo que el repo no arranca en versiones actuales de vLLM.

Se trata de un modelo de 128K tokens de contexto (en los modelos pequenos de la familia), con soporte nativo de system prompt, function calling y modos de razonamiento configurables, orientado a despliegue en portatiles, moviles y estaciones de trabajo con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante intercalada con atencion global; capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 2.3B efectivos (5.1B con embeddings) |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); el repo base ofrece tambien GGUF |
| Idiomas soportados | mas de 140 idiomas (segun la familia Gemma 4); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), cuantizacion NVFP4 via modelopt |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-E2B-it` emplea un transformer hibrido que intercala atencion local de ventana deslizante con atencion global, garantizando que la ultima capa sea siempre global. Esta combinacion busca el bajo coste de memoria de un modelo ligero sin renunciar a la capacidad de manejar contextos largos. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos extensos.

La variante NVFP4 ha sido cuantizada por Xylolabs a partir del checkpoint `4adf15748d` del modelo base, empleando `modelopt` de NVIDIA. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La cuantizacion se evalua en dos configuraciones: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). No se describen innovaciones tecnicas adicionales especificas de la cuantizacion mas alla del formato NVFP4.

## Capacidades
- Generacion de texto, razonamiento y codigo; la familia Gemma 4 se presenta como orientada a tareas de razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal any-to-any: texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (audio nativo en E2B, E4B y 12B).
- Soporte nativo de function calling / tool calling para agentes autonomos.
- Razonamiento multi-paso y flujos agenticos.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidad de ejecucion en dispositivo (on-device) por su tamano reducido.

## Casos de uso
- Asistentes locales en portatiles y moviles: el modelo, con 2.3B efectivos y cuantizacion NVFP4, cabe en memoria de GPU de consumo y permite ejecutar un asistente multimodal sin conexion a la nube.
- Atencion al cliente automatizada: con 128K tokens de contexto y soporte nativo de system prompt, puede gestionar conversaciones multi-turno largas manteniendo instrucciones persistentes.
- Procesamiento de documentos con imagenes: la entrada de imagen con relacion de aspecto variable permite extraer informacion de capturas, formularios y diagramas en pipelines de digitalizacion.
- Transcripcion y analisis de audio: el soporte nativo de audio en E2B permite construir asistentes de voz o resumenes de reuniones en local.
- Agentes autonomos con tool calling: su soporte nativo de function calling lo hace adecuado para agentes que invocan APIs y herramientas en flujos multi-paso.
- Generacion de codigo asistida en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y explicacion de codigo, ejecutandose en la propia maquina del desarrollador.
- Clasificacion y extraccion de informacion multilingue: con mas de 140 idiomas, sirve para enrutamiento de tickets o extraccion de entidades en entornos internacionales.

## Benchmarks y rendimiento
La model card publica una evaluacion de fidelidad de la cuantizacion frente al modelo BF16 de referencia, medida en una GPU NVIDIA H200 sobre 80 fragmentos de WikiText-2, 39 fragmentos sinteticos de chat y 40 fragmentos de prosa reservados, a 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8.01 GB | 0.25034 | 0.16465 | 0.26611 | 0.22703 | 86.95% | 5/7 |
| Xylolabs NVFP4 (W4A4) | 8.01 GB | 0.82874 | 0.39421 | 0.69221 | 0.63839 | 78.25% | 5/7 |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo pesa 8.0 GB en safetensors; la model card no detalla VRAM de ejecucion, pero el tamano del checkpoint indica que se necesita al menos ese orden de memoria mas overhead de activaciones y KV cache.
- GPU recomendadas: la evaluacion se realizo en una NVIDIA H200; al ser NVFP4, requiere GPU con soporte para ese formato (arquitecturas recientes de NVIDIA).
- GPU de consumo: no se especifica compatibilidad con tarjetas concretas; la model card no confirma ejecucion en RTX 4090 u otras consumer.
- Opciones de despliegue: la model card advierte que el repo no arranca en vLLM actual por desajuste de nombres de capa y escalas; recomienda usar el modelo original o los GGUF de Xylolabs. No se mencionan otras opciones de despliegue.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-NVFP4 | 2.3B efectivos (5.1B con embeddings) | 128K | NVFP4, safetensors | Apache-2.0 | Cuantizacion NVFP4; no arranca en vLLM actual |
| google/gemma-4-E2B-it | 2.3B efectivos (5.1B con embeddings) | 128K | BF16, safetensors | Apache-2.0 | Modelo base original, referencia BF16 |
| Xylolabs/gemma-4-E2B-it-GGUF | 2.3B efectivos (5.1B con embeddings) | 128K | GGUF | Apache-2.0 | Alternativa recomendada por el autor para despliegue |

## Limitaciones y advertencias
- La model card advierte explicitamente de un problema conocido (2026-12-23): el repo no arranca en vLLM actual porque la configuracion de cuantizacion no coincide con los nombres de capa de vLLM y algunas capas se guardaron con escalas separadas que vLLM fusiona. Hasta que exista una build corregida, se recomienda usar el modelo original o los GGUF.
- La cuantizacion W4A4 presenta mayor degradacion que W4A16 (Mean KL 0.63839 frente a 0.22703; Top-1 78.25% frente a 86.95%), lo que debe tenerse en cuenta en produccion.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, sin restricciones documentadas para uso comercial.
- Idiomas: se indica soporte en mas de 140 idiomas, pero no se detalla la lista concreta ni el rendimiento por idioma.
- Compatibilidad de despliegue limitada por el problema con vLLM; no se confirman otras opciones de servido.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- GGUF de Xylolabs: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4/blob/main/accuracy-by-size.csv
