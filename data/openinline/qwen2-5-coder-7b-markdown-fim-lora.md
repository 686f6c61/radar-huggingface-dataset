# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA es un adaptador LoRA de rango 16 (alpha 32) entrenado sobre el modelo base Qwen/Qwen2.5-Coder-7B, un transformer decoder-only de 7.000 millones de parametros. Lo desarrolla OpenInline y su proposito es especializar al modelo en tareas de fill-in-the-middle (FIM) sobre documentos Markdown en ingles: dado el texto anterior y posterior al cursor, sugiere una insercion corta (hasta 24 tokens en la evaluacion del autor).

El adaptador se aplica sobre los pesos sin modificar de Qwen2.5-Coder-7B y pesa 161,5 MB en formato safetensors/PEFT. La motivacion practica es permitir activar y desactivar la asistencia Markdown de forma opcional en editores compatibles con prompts FIM de Qwen, como la propia extension OpenInline. La version publicada es v0.2.0 y prioriza escritura cotidiana y formato Markdown sobre la abstencion, con un compromiso explicito en la model card: deja mas huecos vacios que la version anterior, pero reduce las sugerencias no soportadas.

Es relevante porque muestra un caso de especializacion ligera y desplegable (un LoRA de 0,3 GB de repo) sobre un modelo de codigo consolidado, con artefactos derivados en BF16, MLX-8bit, MLX-4bit y GGUF, y una evaluacion de desarrollo publicada con 600 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B) con adaptador LoRA rank 16, alpha 32, sobre todas las proyecciones de atencion y MLP de las 28 capas |
| Parametros totales | 7B en el modelo base; adaptador LoRA de 161,5 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, MLX-8bit, MLX-4bit, GGUF (artefactos derivados publicados por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con licencia original de Qwen referenciada) |
| Formato de pesos | PEFT/safetensors para el adaptador; BF16, MLX y GGUF para los derivados |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen2.5-Coder-7B (revision 0396a76181e127dfc13e5c5ec48a8cee09938b02), un transformer decoder-only de 28 capas. El LoRA tiene rango 16 y alpha 32, aplicado a todas las proyecciones de atencion y MLP. El entrenamiento consta de dos etapas: primero una etapa focalizada de lookup y despues, tras reiniciar el optimizador, una etapa sobre escritura natural, decisiones estructuradas y 8 ejemplos de rehearsal por actualizacion. En el paso 104 de la segunda etapa el modelo habia visto 27.496 presentaciones de ejemplo, incluidas 27.080 filas de entrenamiento distintas. El checkpoint seleccionado es B104 del estudio R8.

Los datos provienen de los datasets OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. La model card indica que la reconstruccion exacta depende tambien de la inicializacion, el optimizador y el entorno de ejecucion, y publica una guia de reproduccion (REPRODUCE.md) con las entradas ordenadas de ambas etapas. No se menciona RLHF ni DPO; el ajuste es supervisado mediante LoRA.

## Capacidades

- Generacion de texto y completado de huecos en Markdown en ingles mediante el formato FIM nativo de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`).
- Sugerencia de inserciones cortas (evaluadas con un limite de 24 tokens) en documentacion, notas e informes.
- Completado de campos estructurados y decisiones de formato: tablas, separadores, bloques de codigo e indentacion.
- Capacidad de abstenerse cuando no hay una insercion clara: un EOS en el primer token se interpreta como ausencia de sugerencia.
- Integracion con editores compatibles con prompts FIM de Qwen, incluida la extension OpenInline.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; la evaluacion cubrio solo inserciones cortas en ingles y no chat ni generacion larga.

## Casos de uso

- Autocompletado en editores de Markdown: el adaptador sugiere el fragmento que falta entre el texto anterior y posterior al cursor, por ejemplo un nombre de directorio o una ruta, y se puede activar o desactivar segun el contexto del usuario.
- Relleno de campos en documentacion tecnica: completar valores en tablas, listas de parametros o bloques de configuracion cuando el autor ha dejado un hueco entre el prefijo y el sufijo.
- Asistencia en notas e informes en ingles: proponer frases o valores concretos en documentos internos, con revision humana obligatoria antes de aceptar la sugerencia.
- Correccion de formato Markdown: el modelo completa separadores de tabla, cierres de bloques de codigo e indentacion, aunque la model card advierte de que v0.2.0 deja mas huecos de formato vacios que la version anterior.
- Integracion en pipelines de edicion con streaming: el adaptador funciona con clientes que generan token a token, teniendo en cuenta que los clientes de streaming pueden descartar un espacio inicial aunque el modelo lo haya generado.
- Despliegue en portatiles Apple Silicon o entornos con poca VRAM: los artefactos MLX-8bit y MLX-4bit permiten ejecutar el modelo en hardware Apple, y la variante GGUF en llama.cpp.
- Evaluacion comparativa de tecnicas de ajuste: el adaptador y su guia de reproduccion sirven como referencia para estudiar LoRA de rango bajo sobre modelos de codigo con tareas FIM.

## Benchmarks y rendimiento

La model card publica una evaluacion de desarrollo con 600 prompts (72 huecos de escritura natural valorados por un revisor de IA, 144 tareas de formato autoradas y 384 peticiones de 24 escenarios ficticios con evidencia a ambos lados del cursor). Las cifras son comprobaciones de desarrollo, no tasas de aceptacion de usuarios.

| Build | Useful writing /72 | Format exact /132 | Intact stops /12 | Field exact /192 | Unsupported offers /192 (menos es mejor) | Corrections after cursor /24 | Partial stops /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 base | 39 | 84 | 0 | 76 | 188 | 10 | 0 |
| Previous LoRA (v0.1.0-rc1) | 46 | 90 | 10 | 144 | 187 | 19 | 2 |
| This LoRA (v0.2.0) | 51 | 79 | 11 | 183 | 55 | 22 | 22 |
| This LoRA on MLX Q8 | 50 | 80 | 11 | 184 | 54 | 22 | 23 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-Coder-7B en BF16 requiere aproximadamente 14-16 GB de VRAM; el adaptador anade 161,5 MB. Con cuantizacion de 8 bits el requisito baja a unos 8-9 GB y con 4 bits a unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 o cuantizacion 8 bits; GPUs consumer de 8-12 GB para cuantizaciones 4 bits.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizacion 4 bits; en Apple Silicon mediante los artefactos MLX-8bit y MLX-4bit.
- Opciones de despliegue: transformers + PEFT (ejemplo oficial en la model card), llama.cpp con la variante GGUF, MLX en Apple Silicon. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA | 7B (base) + LoRA 161,5 MB | No disponible | FIM en Markdown, ingles | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen/Qwen2.5-Coder-7B (base) | 7B | No disponible | Generacion de codigo y texto | Licencia Qwen (referenciada) | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16 | 7B fusionado | No disponible | Misma tarea, pesos fusionados | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF | 7B cuantizado | No disponible | Misma tarea, llama.cpp | Apache 2.0 | Hugging Face |

La comparativa con modelos FIM de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en ingles, el comportamiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: la model card advierte de que el modelo puede completar un valor incierto, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto; nunca debe usarse una sugerencia para establecer un hecho.
- La evaluacion cubre solo inserciones cortas en ingles con un limite de 24 tokens; la generacion larga, otros idiomas y el chat quedan fuera.
- Problemas de formato: v0.2.0 deja mas huecos de formato vacios que v0.1.0-rc1; hay que revisar separadores de tabla, cierres de bloques de codigo e indentacion.
- Los clientes de streaming pueden descartar un espacio inicial aunque el modelo lo haya generado.
- Requiere revision humana activada; la model card lo indica explicitamente.
- Restricciones de licencia: el adaptador usa Apache 2.0, pero el modelo base Qwen2.5-Coder-7B tiene su propia licencia, referenciada en el repositorio.
- Las cifras de evaluacion son comprobaciones de desarrollo con 600 prompts; diferencias pequenas pueden ser ruido y no equivalen a tasas de aceptacion de usuarios.
- El modelo base debe cargarse por separado; el adaptador no es autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16/tree/v0.2.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit/tree/v0.2.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF/tree/v0.2.0
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown-Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice/tree/849b9c6a11ad66fa0118664ff63d9aac7551fe97
- Guia de reproduccion R8: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
