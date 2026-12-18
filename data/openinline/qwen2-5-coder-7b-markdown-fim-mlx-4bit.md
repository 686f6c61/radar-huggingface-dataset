# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit es un ajuste fino (LoRA fusionado y cuantizado) de Qwen/Qwen2.5-Coder-7B, desarrollado por OpenInline, especializado en rellenar huecos (fill-in-the-middle) en documentación Markdown en inglés. El modelo recibe el texto anterior y posterior al cursor mediante el formato FIM de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) y sugiere una inserción corta, pensada para editores de texto y flujos de documentación asistida.

Se distribuye como checkpoint MLX de 4 bits con cuantización afín en grupos de 64, con un tamaño de repositorio de 8,6 GB y un peso indicado de 4,30 GB en la model card. La versión v0.2.0 prioriza la redacción cotidiana y el formato Markdown frente a una abstención más estricta, y está pensada para ejecutarse en Apple Silicon mediante la librería `mlx_lm`. Su relevancia radica en que ofrece una alternativa ligera y local para autocompletado de documentación, con licencia Apache 2.0 y métricas de evaluación publicadas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B, 28 capas) |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-Coder-7B; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín en grupos de 64 (MLX); existen variantes BF16, MLX-8bit y GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (con licencia original de Qwen incluida) |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B, un transformer decoder-only de 28 capas. Sobre él, OpenInline entrenó un LoRA de rango 16 con alpha 32 aplicado a todas las proyecciones de atención y MLP. Tras una etapa inicial centrada en recuperación de información (lookup), se reinició el optimizador y se continuó el entrenamiento con escritura natural, decisiones estructuradas y 8 ejemplos de repaso (rehearsal) por actualización. En el paso 104 de la segunda etapa el modelo había visto 27.496 presentaciones de ejemplo, incluidas 27.080 filas de entrenamiento distintas; el checkpoint seleccionado es B104 del estudio R8.

Los datos de entrenamiento provienen de los conjuntos OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. El checkpoint publicado es el resultado de fusionar el LoRA y aplicar cuantización afín de 4 bits en grupos de 64, lo que reduce el uso de memoria a costa de precisión. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa. La model card indica que la evaluación se realizó con decodificación greedy y un tope de 24 tokens por inserción.

## Capacidades

- Generación de texto en inglés orientada a documentación, notas y reportes.
- Relleno de huecos (fill-in-the-middle) en Markdown usando el formato FIM de Qwen.
- Sugerencia de inserciones cortas a partir del contexto anterior y posterior al cursor.
- Completado de estructuras Markdown: tablas, vallas de código, listas e indentación (con limitaciones documentadas).
- Decisión de abstenerse (primer token de parada EOS) cuando no hay una inserción fiable, aunque la versión 4-bit favorece la generación sobre la abstención.
- Soporte de conversación básica según los tags del repositorio (`conversational`), aunque la evaluación publicada se centró en inserciones cortas y no en chat.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Autocompletado en editores de Markdown: integrar el modelo en un editor compatible con prompts FIM de Qwen para sugerir texto en documentación técnica mientras el usuario escribe, con revisión humana activada.
- Generación de fragmentos de documentación en repositorios: completar descripciones, notas de versión o guías de uso a partir del contexto existente en el archivo.
- Relleno de tablas Markdown: sugerir celdas o separadores en tablas de documentación, verificando después separadores y alineación, ya que la model card advierte de huecos de formato.
- Asistencia en notas y reportes internos: proponer frases cortas entre dos párrafos ya redactados, aprovechando el contexto a ambos lados del cursor.
- Prototipado local en Apple Silicon: ejecutar el modelo con `mlx_lm` en equipos Mac para tareas de autocompletado sin depender de servicios en la nube.
- Evaluación de pipelines FIM: servir como checkpoint de referencia para comparar estrategias de abstención y formato frente a las variantes BF16, MLX-8bit y GGUF del mismo proyecto.
- Generación de ejemplos de relleno para conjuntos de datos: producir inserciones candidatas en tareas de anotación, siempre con revisión posterior de números, enlaces, comandos, nombres y fechas.

## Benchmarks y rendimiento

La model card publica una evaluación de desarrollo local con 600 prompts (72 huecos de escritura natural valorados por un revisor de IA, 144 tareas de formato autoradas y 384 peticiones de 24 escenarios ficticios), con tope de 24 tokens y decodificación greedy:

| Build | Useful writing /72 | Format exact /132 | Intact stops /12 | Field exact /192 | Unsupported offers /192 (menor mejor) | Corrections after cursor /24 | Partial stops /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit anterior (v0.1.0-rc1) | 43 | 94 | 10 | 147 | 188 | 19 | 2 |
| MLX-4bit actual (v0.2.0) | 46 | 85 | 11 | 181 | 76 | 22 | 19 |

La model card señala que, en 192 preguntas sin resolver, la variante 8-bit ofreció 57 conjeturas frente a 76 de esta versión 4-bit. Estas cifras son controles de desarrollo, no tasas de aceptación de usuarios, y pueden variar entre CUDA BF16, MLX y llama.cpp.

## Requisitos de hardware

- VRAM/RAM estimada: el peso indicado es de 4,30 GB en 4-bit; el repositorio ocupa 8,6 GB. No se publica una estimación de memoria de inferencia con KV cache.
- GPU recomendadas: no disponible. El checkpoint está en formato MLX y está orientado a Apple Silicon; no se documentan GPU NVIDIA concretas.
- GPU de consumo: no hay datos específicos; el tamaño de 4,30 GB sugiere que podría caber en GPUs de consumo con suficiente memoria, pero no está verificado en la información disponible.
- Opciones de despliegue: `mlx_lm` (librería declarada). Existen variantes GGUF, BF16 y MLX-8bit del mismo proyecto para otros entornos.
- Latencia y throughput: no disponible. La model card advierte de que los clientes en streaming pueden eliminar un espacio inicial generado por el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit | 7B | no disponible | FIM en Markdown, 4-bit MLX | Apache 2.0 | Hugging Face (72 descargas) |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit | 7B | no disponible | FIM en Markdown, 8-bit MLX | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16 | 7B | no disponible | FIM en Markdown, BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B | 7B | no disponible en la información proporcionada | Modelo base de código | Licencia Qwen | Hugging Face |

La model card recomienda la variante 8-bit cuando la memoria lo permite, porque ofrece menos conjeturas no soportadas (57 frente a 76 en 192 preguntas sin resolver). No se dispone de comparativas con modelos externos al proyecto.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el modelo solo se evaluó en inglés.
- Alucinación: la model card advierte de que el modelo puede completar valores inciertos, ignorar una corrección, repetir texto cercano o detenerse demasiado pronto; nunca debe usarse una sugerencia para establecer un hecho.
- Formato: esta versión deja más huecos de formato vacíos que v0.1.0-rc1; conviene revisar separadores de tabla, vallas de código e indentación.
- Abstención: el checkpoint 4-bit favorece la escritura y el formato sobre la abstención; la variante 8-bit es preferible si la memoria lo permite.
- Streaming: los clientes en streaming pueden descartar un espacio inicial generado por el modelo.
- Alcance de la evaluación: los resultados corresponden a inserciones cortas en inglés con tope de 24 tokens; la generación más larga, otros idiomas y el chat quedaron fuera.
- Licencia: Apache 2.0 con la licencia original de Qwen incluida; deben respetarse los términos del modelo base.
- Producción: mantener siempre la revisión humana activada y verificar números, enlaces, comandos, nombres y fechas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/tree/v0.2.0
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16/tree/v0.2.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF/tree/v0.2.0
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice/tree/849b9c6a11ad66fa0118664ff63d9aac7551fe97
- Guía de reproducción R8: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Contacto de atribución: models@openinline.dev
