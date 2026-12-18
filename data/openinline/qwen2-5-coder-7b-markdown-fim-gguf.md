# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF

## Resumen

OpenInline Markdown FIM 7B es un ajuste fino (LoRA fusionado) del modelo Qwen2.5-Coder-7B orientado a una tarea muy concreta: la generacion de inserciones cortas de texto en ingles dentro de documentos Markdown, usando el formato fill-in-the-middle (FIM). El modelo recibe el texto anterior y posterior al cursor y propone el fragmento que falta, lo que lo hace util en editores con autocompletado contextual. Lo desarrolla OpenInline y se distribuye en formato GGUF para su uso con llama.cpp.

La version publicada aqui es la cuantizacion GGUF (v0.2.0) del checkpoint BF16, con dos builds principales: Q4_K_M (4,68 GB) y Q8_0 (8,10 GB). El modelo base tiene 7.615.616.512 parametros y una ventana de contexto heredada de Qwen2.5-Coder-7B. Su relevancia radica en que aborda un nicho poco cubierto por los modelos generalistas: sugerencias de escritura tecnica y documentacion Markdown con capacidad de abstenerse cuando no hay una insercion clara.

El modelo esta disenado para inserciones cortas (evaluado con un limite de 24 tokens), con decodificacion greedy y en ingles. No es un modelo conversacional ni un asistente general: es un componente especializado para integraciones de autocompletado en editores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B), 28 capas, ajuste LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-7B) |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB) y Q8_0 (8,10 GB); tambien BF16, MLX-8bit y MLX-4bit en repos separados |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (con terminos heredados de Qwen) |
| Formato de pesos | GGUF (safetensors en el repo BF16 base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B (28 capas) y aplica un LoRA de rango 16 con alpha 32 sobre todas las proyecciones de atencion y MLP. El entrenamiento se estructuro en dos fases: una fase inicial de "lookup" focalizada y, tras reiniciar el optimizador, una segunda fase sobre escritura natural, decisiones estructuradas y 8 ejemplos de "rehearsal" por actualizacion. El checkpoint seleccionado es B104 del estudio R8, tras 27.496 presentaciones de ejemplo (27.080 filas de entrenamiento distintas).

Los datos provienen de los datasets OpenInline-FIM, Markdown-Decisions y Markdown-Practice. El modelo utiliza el formato FIM nativo de Qwen con las etiquetas fim_prefix, fim_suffix y fim_middle. No se menciona RLHF ni DPO; el ajuste es supervisado sobre tareas de insercion. La cuantizacion GGUF se genero a partir de los pesos BF16 fusionados e incluye el tokenizer.

## Capacidades

- Generacion de inserciones cortas de texto en Markdown a partir del contexto anterior y posterior al cursor (fill-in-the-middle).
- Sugerencias de escritura tecnica en ingles: documentacion, notas, informes y fragmentos de codigo embebidos en Markdown.
- Capacidad de abstenerse cuando no hay una insercion clara (parada en el primer token), aunque el checkpoint prioriza la escritura cotidiana sobre la abstencion.
- Completado de estructuras Markdown: tablas, bloques de codigo, listas y separadores.
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.
- No es un modelo conversacional: la model card indica que el chat queda fuera de la evaluacion.

## Casos de uso

- Autocompletado en editores Markdown: integrado en editores compatibles con prompts FIM de Qwen, el modelo sugiere inserciones de hasta 24 tokens a partir del texto circundante. Es adecuado porque esta entrenado especificamente para esa tarea y responde con decodificacion greedy.
- Asistencia en documentacion tecnica en ingles: sugiere frases, valores o fragmentos de configuracion en informes y notas, manteniendo el formato Markdown.
- Completado de tablas y bloques de codigo: el modelo puede cerrar separadores de tabla y fences de codigo, aunque la model card advierte de que deja mas huecos de formato vacios que la version anterior.
- Edicion asistida en pipelines de documentacion: como componente de un flujo que propone inserciones y deja la revision humana activada, por ejemplo en generacion de changelogs o notas de version.
- Prototipado de funciones de autocompletado en IDE: sirve como referencia para evaluar el comportamiento FIM antes de integrar un modelo mayor, gracias a su tamano manejable en GGUF.
- Generacion de fragmentos en escenarios con evidencia a ambos lados del cursor: la evaluacion interna incluye 384 peticiones de 24 escenarios ficticios con evidencia antes y despues del cursor, lo que refleja su uso en campos estructurados.
- Despliegue local en portatiles o estaciones de trabajo: con Q4_K_M (4,68 GB) cabe en GPUs consumer y permite inferencia offline con llama.cpp.

## Benchmarks y rendimiento

La model card incluye una evaluacion interna de desarrollo sobre 600 prompts (no son tasas de aceptacion de usuarios). Los resultados comparan la version actual con la anterior (v0.1.0-rc1):

| Build | Useful writing /72 | Format exact /132 | Intact stops /12 | Field exact /192 | Unsupported offers /192 (menor mejor) | Corrections after cursor /24 | Partial stops /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Previous Q8_0 | 46 | 107 | 10 | 147 | 188 | 19 | 2 |
| This Q8_0 | 49 | 99 | 11 | 183 | 57 | 22 | 22 |
| Previous Q4_K_M | 47 | 109 | 10 | 151 | 188 | 18 | 1 |
| This Q4_K_M | 49 | 99 | 11 | 180 | 52 | 22 | 22 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (4,68 GB de pesos) y 9-10 GB con Q8_0 (8,10 GB), incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M (RTX 3060 8 GB, RTX 4060, RTX 4070); para Q8_0 se recomienda 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). En A100/H100 sobra capacidad y se puede usar BF16.
- Cabe en GPU consumer: si, con Q4_K_M en GPUs de 8 GB y con Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-completion, con --no-conversation y --temp 0 segun la model card), Ollama y otros clientes compatibles con GGUF. Existen variantes MLX-8bit y MLX-4bit para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La evaluacion se realizo con un limite de 24 tokens por insercion y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 7B (GGUF) | 7,6 B | no disponible | FIM en Markdown (ingles) | Apache 2.0 | GGUF, BF16, MLX, LoRA |
| Qwen2.5-Coder-7B (base) | 7,6 B | no disponible | Generacion de codigo general | Apache 2.0 (terminos Qwen) | safetensors, GGUF |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | no disponible | Chat y codigo | Apache 2.0 (terminos Qwen) | safetensors, GGUF |

La comparativa se limita al modelo base y su variante instruct porque la informacion proporcionada no incluye otros modelos FIM especializados en Markdown. Frente a Qwen2.5-Coder-7B, este checkpoint sacrifica generalidad conversacional para especializarse en inserciones cortas de Markdown con formato FIM.

## Limitaciones y advertencias

- El modelo prioriza la escritura cotidiana sobre la abstencion: puede ofrecer valores no respaldados por el contexto. En la evaluacion interna, Q4_K_M registro 52 ofertas no soportadas frente a 57 de Q8_0 sobre 192 casos.
- Mayor tasa de huecos de formato vacios que la version anterior: 99 de 132 en formato exacto frente a 107-109 de la version previa. Hay que revisar separadores de tabla, fences de codigo e indentacion.
- Puede completar valores inciertos, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto (22 paradas parciales sobre 48 en la version actual).
- Los clientes de streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Solo ingles: la evaluacion cubre inserciones cortas en ingles con limite de 24 tokens; otros idiomas y el chat quedan fuera.
- Nunca debe usarse una sugerencia para establecer un hecho: hay que revisar numeros, enlaces, comandos, nombres y fechas, y mantener la revision humana activada.
- Las diferencias pequenas entre builds pueden ser ruido; CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.
- Licencia Apache 2.0 con terminos heredados de Qwen; conviene revisar QWEN-LICENSE y las notas de atribucion antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16/tree/v0.2.0
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/tree/v0.2.0
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit/tree/v0.2.0
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit/tree/v0.2.0
- Modelo upstream Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown-Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice/tree/849b9c6a11ad66fa0118664ff63d9aac7551fe97
- Guia de reproduccion R8: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
