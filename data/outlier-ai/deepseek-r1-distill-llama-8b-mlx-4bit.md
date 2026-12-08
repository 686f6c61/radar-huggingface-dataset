# Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Llama-8B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo DeepSeek-R1-Distill-Llama-8B, publicada por Outlier-Ai para su ejecución nativa en Apple Silicon. El modelo base es un destilado de razonamiento de DeepSeek (familia R1) construido sobre la arquitectura Llama, con 8.030.261.248 parámetros totales, y esta conversión únicamente cambia el formato en disco (safetensors MLX 4-bit, plantilla de chat y tokenizer), preservando los pesos y la licencia originales.

El interés de esta ficha reside en que permite ejecutar un modelo de razonamiento con cadena de pensamiento (chain-of-thought) de 8B en Macs de consumo, sin conexión a la nube y sin claves de API. La cuantización 4-bit con group size 64 y simetría reduce el repositorio a 4,5 GB, lo que lo hace viable en equipos con 16 GB de memoria unificada. Es compatible con `mlx-lm` 0.31.x y con la aplicación Outlier para macOS.

La relevancia actual es doble: por un lado, democratiza el acceso a modelos de razonamiento tipo R1 en hardware local; por otro, sirve como caso práctico de cuantización MLX para desarrolladores que quieran integrar inferencia privada en flujos de trabajo de macOS. No obstante, al ser una conversión de terceros y no un modelo entrenado desde cero, sus capacidades y limitaciones son las del modelo base de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base DeepSeek-R1-Distill-Llama-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX (group size 64, simetrica) |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (MLX 4-bit), con config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Llama, con 8.030 millones de parametros. DeepSeek genero este destilado entrenando el modelo Llama con trazas de razonamiento producidas por el modelo R1 completo; el resultado es un modelo denso (no MoE) que reproduce el estilo de razonamiento paso a paso de R1, incluyendo etiquetas think en la salida. La model card de esta conversión no detalla el numero de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base de DeepSeek.

La contribución de Outlier-Ai se limita al empaquetado: conversión a MLX 4-bit con group size 64 y cuantización simétrica, generación de la plantilla de chat y tokenizer compatibles, y verificación de compatibilidad con `mlx-lm` 0.31.x. No se introducen cambios en los pesos ni en el comportamiento del modelo. La cuantización 4-bit reduce el peso en disco a 4,5 GB, a costa de una pérdida de precisión numerica no cuantificada en la informacion disponible.

## Capacidades

- Generación de texto con razonamiento explícito: el modelo produce cadenas de pensamiento antes de la respuesta final, usando etiquetas think.
- Razonamiento matemático y lógico: problemas de palabras, acertijos de lógica y cálculo multi-paso (los widgets de la model card incluyen ejemplos de este tipo).
- Generación de código y asistencia en programación, heredada del modelo base Llama destilado.
- Conversación multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Multilingüe en 10 idiomas declarados: inglés, chino, francés, español, portugués, alemán, ruso, japonés, coreano y árabe.
- Ejecución local y offline en Apple Silicon, sin API keys ni límites de uso.
- Compatibilidad con `mlx-lm` para scripts y pipelines propios.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matemático local: resolver problemas de palabras y acertijos lógicos directamente en un MacBook, sin enviar datos a la nube, aprovechando la cadena de pensamiento del destilado R1.
- Asistencia de programación privada: generar y explicar fragmentos de código en un entorno de desarrollo local, con la ventaja de que el código nunca sale del equipo.
- Análisis de documentos sensibles: procesar textos confidenciales en un Mac Mini o Mac Studio con la red desconectada, usando la ventana de contexto del modelo base (no confirmada en esta ficha).
- Educación y tutoría: explicar paso a paso la resolución de ejercicios de matemáticas y lógica, mostrando el razonamiento intermedio.
- Prototipado de aplicaciones MLX: servir como modelo de referencia para desarrolladores que quieran validar pipelines con `mlx-lm` antes de pasar a modelos mayores de la familia Outlier.
- Chat multilingüe en local: atender conversaciones en español, inglés, francés, alemán y otros idiomas declarados sin depender de servicios externos.
- Investigación sobre cuantización: comparar la calidad de salida del 4-bit MLX frente al modelo base en tareas de razonamiento, como caso de estudio de pérdida por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la página de benchmarks de Outlier (outlier.host/benchmarks) para cifras de MMLU, HumanEval y tok/s en Macs de la serie M, pero no incluye los números en el repositorio. No se inventan datos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,5 GB para los pesos en 4-bit, más overhead de contexto y KV cache; en la práctica se recomienda un mínimo de 8 GB de memoria unificada y 16 GB para contextos largos.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max, Ultra). No funciona en GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M; también en MacBook Air, Mac Mini y Mac Studio.
- Opciones de despliegue: `mlx-lm` (CLI y API Python), aplicación Outlier para macOS (instalable via `brew install --cask outlier-host/tap/outlier`).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a outlier.host/benchmarks para cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-MLX-4bit (este) | 8,03B | no disponible | MLX 4-bit safetensors | MIT | Hugging Face, 704 descargas |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit (Outlier-Ai) | ~7B | no disponible | MLX 4-bit | MIT (heredada) | Hugging Face, 1.932 descargas |
| DeepSeek-R1-Distill-Qwen-14B-MLX-4bit (Outlier-Ai) | ~14B | no disponible | MLX 4-bit | MIT (heredada) | Hugging Face, 1.087 descargas |
| DeepSeek-R1-Distill-Llama-8B (original) | 8,03B | no disponible | safetensors BF16 | MIT | Hugging Face (DeepSeek) |

La comparativa se limita a la familia R1-Distill porque no se dispone de datos de rendimiento de alternativas no destiladas en la informacion proporcionada. El modelo de 7B basado en Qwen acumula mas descargas que este, lo que sugiere mayor adopción en la comunidad MLX.

## Limitaciones y advertencias

- Alucinaciones: como todo modelo de razonamiento destilado, puede generar cadenas de pensamiento plausibles pero incorrectas; conviene verificar resultados en dominios críticos.
- Pérdida por cuantización: la conversión a 4-bit puede degradar ligeramente la precisión en tareas de razonamiento matemático y de código frente al modelo base en BF16; no se han publicado métricas comparativas.
- Contexto no confirmado: la longitud de contexto no figura en la model card de esta conversión; debe consultarse la del modelo base de DeepSeek antes de usarlo en producción.
- Plataforma restringida: solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU x86.
- Idiomas: aunque declara 10 idiomas, el rendimiento real en cada uno no está cuantificado; el español figura entre los soportados, pero sin benchmarks específicos.
- Licencia: MIT heredada del modelo base, lo que permite uso comercial; aun así, conviene revisar la model card original de DeepSeek por si hubiera restricciones adicionales no reflejadas en el frontmatter.
- Conversión de terceros: no es un modelo oficial de DeepSeek ni de Outlier; la model card indica explícitamente que no se distribuye con la aplicación Outlier y que las cifras citadas provienen de experimentos internos.
- Sin soporte documentado de tool calling ni agentes: no se debe asumir en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Aplicación Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/benchmarks
- Conversión hermana Qwen-7B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversión hermana Qwen-14B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Conversión hermana Qwen-32B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- Outlier-Core-27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
