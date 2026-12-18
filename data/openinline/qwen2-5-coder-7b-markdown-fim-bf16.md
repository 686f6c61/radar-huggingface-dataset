# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16

## Resumen

OpenInline Markdown FIM 7B es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B de Qwen, desarrollado por OpenInline. Su proposito especifico es la generacion de inserciones cortas de texto en ingles dentro de documentos Markdown, notas o informes, utilizando el formato fill-in-the-middle (FIM) con las etiquetas especiales de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`). El modelo recibe el texto anterior y posterior al cursor y sugiere la insercion mas probable.

El checkpoint publicado es la version BF16 obtenida tras fusionar un LoRA de rango 16 (alpha 32) aplicado sobre todas las proyecciones de atencion y MLP de las 28 capas del modelo base, en FP32, y redondear el resultado a BF16. Con 7.615.616.512 parametros y una licencia Apache 2.0, esta pensado como modelo padre para builds cuantizados (GGUF, MLX-8bit, MLX-4bit) y para integracion en editores compatibles con prompts FIM de Qwen.

Es relevante porque aborda un caso de uso muy concreto y poco cubierto por los modelos generalistas: autocompletado de documentacion tecnica en Markdown con control sobre la abstencion (no sugerir cuando no hay evidencia suficiente). El autor publica metricas de desarrollo propias que muestran una mejora sustancial en "ofertas no soportadas" respecto a versiones anteriores del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 28 capas |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (checkpoint publicado); builds derivados: GGUF, MLX-8bit, MLX-4bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B, un transformer decoder-only denso de 28 capas. Sobre el se entreno un LoRA de rango 16 con alpha 32 aplicado a todas las proyecciones de atencion y MLP. El proceso tuvo dos etapas: una primera etapa centrada en "lookup" (recuperacion de informacion del contexto), tras la cual se reinicio el optimizador, y una segunda etapa sobre escritura natural, decisiones estructuradas y 8 ejemplos de "rehearsal" por actualizacion. En el paso 104 de la segunda etapa el modelo habia visto 27.496 presentaciones de ejemplo, incluyendo 27.080 filas de entrenamiento distintas. El checkpoint seleccionado es el denominado B104 en el estudio R8.

Los datos de entrenamiento provienen de los datasets OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. El autor documenta una guia de reproduccion (REPRODUCE.md) con las entradas ordenadas de ambas etapas. La fusion del adaptador se realizo en FP32 y el resultado se redondeo a BF16. No se documenta uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles orientada a inserciones cortas en Markdown (documentacion, notas, informes).
- Fill-in-the-middle (FIM) nativo mediante las etiquetas especiales de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`).
- Autocompletado contextual: sugiere el contenido del hueco a partir del texto anterior y posterior al cursor.
- Abstencion: puede emitir EOS inmediato cuando no hay evidencia suficiente para sugerir (comportamiento medido en las metricas del autor).
- Formateo Markdown: tablas, bloques de codigo, separadores e indentacion (con caveats documentados).
- Compatibilidad con editores que soportan prompts FIM de Qwen, incluido el propio proyecto OpenInline.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido. El autor indica explicitamente que el chat y la generacion larga quedaron fuera de la evaluacion.

## Casos de uso

- Autocompletado en editores de Markdown: integrado en un editor mediante el prompt FIM, el modelo sugiere inserciones de hasta 24 tokens (limite evaluado) a partir del texto a ambos lados del cursor. Es adecuado porque el ajuste se diseno especificamente para este formato y para insertar texto breve sin reescribir el resto del documento.
- Documentacion tecnica en repositorios: completar frases, rutas de ficheros, comandos o fragmentos de configuracion en README y guias. El autor muestra ejemplos de insercion de rutas como `var/snapshots/`.
- Generacion asistida de notas e informes: el modelo puede proponer continuaciones de parrafos o celdas de tabla en documentos en ingles, con revision humana obligatoria.
- Relleno de campos estructurados en Markdown: tablas, listas y secciones con valores derivados del contexto (el autor evalua "field exact /192" con 183 aciertos en el build BF16).
- Sugerencias con absteccion controlada: en escenarios donde el modelo no tiene evidencia suficiente, puede abstenerse emitiendo EOS, lo que reduce sugerencias inventadas en produccion (60 ofertas no soportadas frente a 188 del base BF16 en la evaluacion del autor).
- Base para despliegues cuantizados en local: al ser el checkpoint padre de builds GGUF y MLX, sirve como referencia para generar versiones 4-bit/8-bit ejecutables en portatiles o Apple Silicon.
- Evaluacion comparativa de tecnicas FIM: util como punto de partida para investigar estrategias de abstencion y formateo en tareas de insercion.

## Benchmarks y rendimiento

El autor publica una tabla de evaluacion de desarrollo con 600 prompts (72 huecos de escritura natural evaluados por un revisor IA, 144 tareas de formateo y 384 peticiones de 24 escenarios ficticios con evidencia a ambos lados del cursor). Los resultados son para inserciones cortas en ingles con limite de 24 tokens:

| Build | Useful writing /72 | Format exact /132 | Intact stops /12 | Field exact /192 | Unsupported offers /192 (menos es mejor) | Corrections after cursor /24 | Partial stops /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 base | 39 | 84 | 0 | 76 | 188 | 10 | 0 |
| Previous LoRA (v0.1.0-rc1) | 46 | 90 | 10 | 144 | 187 | 19 | 2 |
| This BF16 build (v0.2.0) | 50 | 81 | 11 | 183 | 60 | 22 | 22 |

El autor advierte que son comprobaciones de desarrollo, no tasas de aceptacion de usuarios, y que diferencias pequenas pueden ser ruido. CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,24 GB de pesos (el autor indica ese tamano para el checkpoint), mas overhead de activaciones y KV cache; en la practica se recomienda una GPU con al menos 16-24 GB.
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para BF16. En GPUs consumer de 8-12 GB es necesario usar los builds cuantizados (GGUF o MLX-4bit/8bit).
- Cabe en consumer GPU: si, mediante GGUF o MLX cuantizado; en BF16 cabe en RTX 3090/4090 y GPUs de 24 GB o superiores.
- Opciones de despliegue: transformers con safetensors (BF16), llama.cpp y Ollama mediante el build GGUF, MLX en Apple Silicon (8bit/4bit), y text-generation-inference (el repo incluye el tag correspondiente).
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso previsto es generacion de hasta 24 tokens por sugerencia, por lo que la latencia por peticion es baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 7B BF16 | 7.615.616.512 | No disponible | FIM en Markdown, inserciones cortas en ingles | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen/Qwen2.5-Coder-7B (base) | 7.615.616.512 | No disponible en la informacion | Generacion de codigo y texto general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7.615.616.512 | No disponible en la informacion | Chat e instrucciones generales | Apache 2.0 | Hugging Face |

El modelo ajustado hereda la arquitectura y el tamano del base, pero especializa el comportamiento en inserciones FIM de Markdown en ingles. Frente al base, el autor reporta mejoras en escritura util (50/72 frente a 39/72), campos exactos (183/192 frente a 76/192) y reduccion de ofertas no soportadas (60/192 frente a 188/192), a costa de un ligero descenso en formateo exacto (81/132 frente a 84/132). No hay datos publicados que comparen directamente con otros modelos FIM de terceros.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero el modelo solo se entreno y evaluo en ingles; su comportamiento en otros idiomas es desconocido.
- Riesgo de alucinacion: el autor advierte explicitamente que el modelo puede completar valores inciertos, ignorar correcciones, repetir texto cercano o detenerse demasiado pronto. Nunca debe usarse una sugerencia para establecer un hecho.
- Formateo: esta version dejo mas huecos de formateo vacios que v0.1.0-rc1; conviene revisar separadores de tabla, bloques de codigo e indentacion. Un mayor "rehearsal" reducia suposiciones no soportadas pero dejaba bloques de codigo abiertos.
- Streaming: los clientes de streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Alcance limitado: la evaluacion cubre inserciones cortas en ingles con limite de 24 tokens; generacion larga, otros idiomas y chat quedaron fuera.
- Licencia: Apache 2.0 permite uso comercial, pero se deben respetar los terminos originales de Qwen incluidos en QWEN-LICENSE y en los creditos del repositorio.
- Revision humana: el autor recomienda mantener la revision humana activada en todo momento.
- Diferencias entre backends: CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- Build MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- Build MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Build GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Proyecto OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice
- Guia de reproduccion: https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
