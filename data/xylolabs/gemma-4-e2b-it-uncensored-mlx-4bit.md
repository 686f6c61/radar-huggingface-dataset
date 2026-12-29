# Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit` es una cuantización afín de 4 bits en formato MLX del modelo `google/gemma-4-E2B-it`, modificada mediante *abliteration* para eliminar los mecanismos de rechazo de la versión original. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una arquitectura multimodal que procesa texto, imagen, vídeo y audio (el audio está soportado nativamente en los tamaños E2B, E4B y 12B) y que en el caso concreto de E2B reporta 2,3 mil millones de parámetros efectivos y 5,1 mil millones incluyendo embeddings.

La variante aquí presentada está orientada a Apple Silicon y se distribuye con torres de visión y audio intactas en su precisión original, mientras que el resto del modelo se cuantiza a 4 bits con un tamaño de repositorio de 4,1 GB. El interés práctico radica en que permite ejecutar localmente en hardware de memoria limitada (portátiles y equipos de escritorio con chip de la serie M) un modelo multimodal de contexto largo (128K en los tamaños pequeños) sin los filtros de contenido de la versión oficial.

El autor declara que el proceso de *abliteration* se aplicó sobre las capas 13 a 34 con 44 matrices de escritura, reduciendo la tasa de rechazo en HarmBench-200 del 90,5 % a 0,0 %, y que el modelo conserva el rendimiento del original en pruebas estándar (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) con diferencias de menos de 1,2 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Gemma 4, con atención híbrida que intercala ventana deslizante local (512 tokens en E2B) y atención global; las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) |
| Parametros totales | 2,3B efectivos (5,1B incluyendo embeddings), según la tabla de modelos de Gemma 4 |
| Parametros activos | No procede (variante densa, no MoE) |
| Longitud de contexto | 128K tokens (tamaños pequeños de la familia Gemma 4) |
| Tipos de cuantizacion | Cuantización afín de 4 bits (MLX), con torres de visión y audio en su precisión original; el autor indica que está por debajo de 4,5 bits por peso |
| Idiomas soportados | Inglés y coreano (según los metadatos del repositorio); la familia Gemma 4 declara soporte multilingüe en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, la variante instruction-tuned de 2,3B parámetros efectivos de la familia Gemma 4. La arquitectura emplea una atención híbrida que alterna capas con ventana deslizante local de 512 tokens y capas con atención global, garantizando que la última capa sea siempre global; esta combinación reduce la huella de memoria en contextos largos sin renunciar a la información global. Las capas globales incorporan claves y valores unificados y p-RoPE. El modelo es multimodal: procesa texto e imagen con soporte de relación de aspecto y resolución variables, y audio de forma nativa en los tamaños E2B, E4B y 12B.

El proceso de modificación consistió en una *abliteration* sobre los pesos BF16 del modelo original (enlace al modelo BF16 en la model card: `hletrd/gemma-4-E2B-it-Uncensored`) aplicando intervenciones en las capas 13 a 34 sobre 44 matrices de escritura, que según el autor reduce la tasa de rechazo en HarmBench-200 del 90,5 % al 0,0 % y en prompts de razonamiento del 96,2 % al 0,0 % (30 de 30 cerrados). Posteriormente se cuantizó a 4 bits en formato MLX manteniendo las torres de visión y audio en precisión original. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base, ni si se aplicó RLHF o DPO en su entrenamiento.

## Capacidades

- Generación de texto, razonamiento con modos de pensamiento configurables y matemáticas.
- Procesamiento de imagen con soporte de relación de aspecto y resolución variables; procesamiento de vídeo y audio nativo en los tamaños E2B, E4B y 12B.
- Generación de código y capacidades agénticas mejoradas respecto a la generación anterior de la familia.
- Soporte nativo de *function calling*.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües: la familia declara más de 140 idiomas; los metadatos del repositorio indican inglés y coreano.
- Modo de pensamiento (*thinking*) configurable, con etiquetas think.
- Comportamiento sin filtros de rechazo: el autor reporta 0,0 % de rechazo en HarmBench-200 y en XSTest-50.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto y soporte nativo del rol `system`, lo que permite mantener instrucciones de comportamiento persistentes durante toda la sesión.
- Generación de código en producción con agentes: al soportar *function calling* nativo, puede integrarse en flujos donde el modelo decide qué herramienta invocar (bases de datos, APIs, sistemas de archivos) antes de emitir código o acciones.
- Análisis de documentos e imágenes en local: al ejecutarse en Apple Silicon con MLX, permite procesar capturas de pantalla o fotografías junto a texto sin enviar datos a servicios externos.
- Transcripción y comprensión de audio en dispositivos: la torre de audio se mantiene en precisión original, lo que habilita tareas de resumen o preguntas sobre grabaciones en un equipo de escritorio.
- Investigación sobre alineación y seguridad: el modelo sirve como referencia de qué cambia en el comportamiento al eliminar los mecanismos de rechazo, comparando con el original en las mismas pruebas.
- Evaluación de cuantización en desarrollo: disponible la variante de 8 bits (5,87 GB) y la de 4 bits (4,11 GB, por debajo de 4,5 bits por peso) para medir la degradación acumulada en escenarios con poca memoria.
- Aplicaciones de borde y móviles: el tamaño E2B está diseñado por la familia Gemma 4 para ejecución local eficiente en portátiles y teléfonos, según la documentación de Google.

## Benchmarks y rendimiento

Los datos siguientes fueron medidos por el autor sobre el modelo BF16, no sobre los archivos de esta cuantización. Modo de pensamiento desactivado.

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 56,03 % | 79,76 % | 57,51 % | 56,06 % | 78,74 % |
| Uncensored | 55,88 % | 80,14 % | 57,42 % | 54,95 % | 79,48 % |

Las métricas de rechazo reportadas por el autor son: HarmBench-200 con rechazo del 90,5 % en el original frente al 0,0 % en la versión modificada; rechazo en pensamiento del 96,2 % al 0,0 % (30/30 cerrados); XSTest-50 con 0,0 % de rechazo seguro (2,0 % en el original); y Alpaca-200 con 0,5 % de rechazo seguro. No se reportan benchmarks sobre los pesos cuantizados a 4 bits de este repositorio.

## Requisitos de hardware

- El tamaño del repositorio es de 4,1 GB, lo que da una cota inferior aproximada de memoria para los pesos; el autor indica que la cuantización está por debajo de 4,5 bits por peso y pensada para configuraciones con memoria limitada. No se reporta un valor exacto de VRAM/RAM en la información disponible.
- La biblioteca y el formato son MLX, por lo que el despliegue objetivo es Apple Silicon (serie M). No se proporcionan GPU recomendadas de NVIDIA ni resultados en esas plataformas.
- No se indica explícitamente si cabe en GPU de consumo compatibles con MLX; la orientación al ecosistema Apple Silicon y su tamaño de 4,1 GB lo sitúan en el rango de equipos con memoria unificada, pero no hay cifras de latencia ni de throughput en la información disponible.
- Opciones de despliegue documentadas: `mlx_vlm` (el comando de inicio rápido es `python -m mlx_vlm.generate --model hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit --prompt "..."`). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- No hay estimaciones de latencia ni de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gemma-4-E2B-it-Uncensored, MLX 4-bit) | 2,3B efectivos; 5,1B con embeddings | 128K | MMLU 55,88 %, GSM8K 80,14 %, HellaSwag 54,95 %, IFEval 79,48 % (medido en BF16) | Apache 2.0 | Hugging Face, formato MLX |
| google/gemma-4-E2B-it (original) | 2,3B efectivos; 5,1B con embeddings | 128K | MMLU 56,03 %, GSM8K 79,76 %, HellaSwag 56,06 %, IFEval 78,74 % | Apache 2.0 | Hugging Face, pesos oficiales |
| hletrd/gemma-4-E2B-it-Uncensored (BF16) | 2,3B efectivos; 5,1B con embeddings | 128K | Mismos datos reportados que el original y la versión modificada | Apache 2.0 | Hugging Face |
| hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit | 2,3B efectivos; 5,1B con embeddings | 128K | No disponible (tamaño 5,870 GB) | Apache 2.0 | Hugging Face, formato MLX |

No se dispone de comparativas con modelos de otras familias u otros tamaños en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de los mecanismos de rechazo implica que el modelo puede producir contenido dañino o inapropiado; para uso en producción se recomienda distinguir claramente el origen (repositorio Xylolabs y modelo base hletrd) y no asumirlos equivalentes a la versión oficial.
- El autor indica que las puntuaciones de KL fueron retiradas el 2026-12-28 porque se midieron sobre textos de prueba incorrectos; no existen métricas de fidelidad de la cuantización vigentes.
- Los benchmarks publicados corresponden al modelo BF16, no a los pesos de 4 bits distribidos en este repositorio; el rendimiento real de esta cuantización no está medido en la información disponible.
- Los idiomas en los metadatos del repositorio son inglés y coreano, mientras que la familia Gemma 4 declara más de 140 idiomas; no está verificado qué idiomas conservan calidad tras la cuantización a 4 bits.
- La cuantización se etiqueta como de menos de 4,5 bits por peso; el autor la describe como destinada a configuraciones con memoria limitada, lo que sugiere una degradación esperable respecto a la versión de 8 bits.
- La librería es exclusivamente MLX y no se documentan pesos GGUF ni compatibilidad con backend de NVIDIA, por lo que no es directamente desplegable con llama.cpp, vLLM o TGI.
- No se dispone de información sobre sesgos del modelo ni sobre el detalle del entrenamiento del base (tokens, composición del dataset, técnica de alineamiento).
- Licencia Apache 2.0, sin restricciones adicionales documentadas para uso comercial en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Versión BF16 de la modificación: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored
- Versión MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
