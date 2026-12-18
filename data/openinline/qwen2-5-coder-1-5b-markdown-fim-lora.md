# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B, desarrollado por OpenInline. Su proposito es asistir en la escritura de documentacion en Markdown en ingles mediante tecnicas de fill-in-the-middle (FIM): dado un texto con un hueco delimitado por las etiquetas FIM de Qwen, el adaptador sugiere una insercion corta (hasta 24 tokens en la evaluacion del autor).

El adaptador esta pensado para integrarse en editores compatibles con prompts FIM de Qwen, como OpenInline, y permite activar o desactivar la asistencia Markdown sin sustituir los pesos base. Es un modelo pequeno (1.5B parametros en el base) y de bajo coste computacional, orientado a autocompletado de documentacion tecnica, notas e informes.

La version actual es v0.2.0 (73.9 MB de adapter) y se distribuye bajo licencia Apache 2.0. El autor publica tambien variantes BF16, MLX-8bit, MLX-4bit y GGUF del mismo adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B) con adaptador LoRA rank 16, alpha 32 |
| Parametros totales | 1.5B (modelo base Qwen2.5-Coder-1.5B); adaptador LoRA de 73.9 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, MLX-8bit, MLX-4bit, GGUF (variantes publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-Coder-1.5B, un transformer decoder-only de 28 capas. La LoRA tiene rango 16 y alpha 32, y se aplica a todas las proyecciones de atencion y MLP de las 28 capas. El entrenamiento se realizo en dos fases: primero una etapa de lookup focalizada, tras la cual se reinicio el optimizador, y despues una etapa sobre escritura natural, decisiones estructuradas y 16 ejemplos de rehearsal por actualizacion. En el paso 78 de la segunda etapa el modelo habia visto 25.854 presentaciones de ejemplos, incluyendo 25.230 filas de entrenamiento distintas. El checkpoint seleccionado es T78 del estudio R8.

Los datos de entrenamiento provienen de los datasets OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. El autor publica una guia de reconstruccion (REPRODUCE.md) con las entradas ordenadas de ambas etapas. El entrenamiento depende tambien de la inicializacion, el optimizador y el entorno de ejecucion. No se menciona uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de inserciones cortas de texto Markdown en ingles mediante formato FIM nativo de Qwen (etiquetas fim_prefix, fim_suffix y fim_middle).
- Autocompletado de documentacion tecnica, notas e informes con contexto a ambos lados del cursor.
- Generacion de tablas Markdown, bloques de codigo, separadores y estructura de listas.
- Capacidad de suprimir sugerencias (stop inmediato con EOS) cuando el valor es incierto.
- Capacidad de corregir texto situado despues del cursor en algunos casos (22 de 24 en la evaluacion del autor).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Autocompletado en editores de Markdown: el adaptador se carga sobre el base Qwen2.5-Coder-1.5B en editores compatibles con prompts FIM (como OpenInline) para sugerir inserciones de hasta 24 tokens en documentacion en ingles, con revision humana activada.
- Documentacion tecnica de proyectos: completar referencias a rutas, comandos o nombres de fichero dentro de guias y README, usando el contexto previo y posterior al cursor para mantener coherencia.
- Generacion asistida de tablas y bloques de codigo en Markdown: el modelo puede proponer separadores de tabla, fences de codigo e indentacion, aunque el autor advierte de que v0.2.0 deja mas huecos de formato vacios que v0.1.0-rc1.
- Notas y actas de reunion: completar frases cortas en informes y notas en ingles donde el contexto a ambos lados del cursor restringe la sugerencia.
- Integracion en pipelines de edicion con interruptor on/off: al ser un adaptador LoRA separado, permite activar o desactivar la asistencia Markdown sin cambiar los pesos base del modelo en produccion.
- Evaluacion comparativa de versiones de adaptador: el autor documenta una comparativa entre BF16 base, LoRA anterior y LoRA actual sobre 600 prompts, util para equipos que quieran validar cambios de version antes de desplegar.
- Despliegue en entornos con recursos limitados: las variantes MLX-8bit, MLX-4bit y GGUF permiten ejecutar el adaptador en equipos Apple Silicon o en CPU mediante llama.cpp.

## Benchmarks y rendimiento

El autor publica una evaluacion de desarrollo sobre 600 prompts (72 huecos naturales de escritura, 144 tareas de formato y 384 peticiones de 24 escenarios ficticios), con un limite de 24 tokens por insercion:

| Build | Useful writing /72 | Format exact /132 | Intact stops /12 | Field exact /192 | Unsupported offers /192 (menor es mejor) | Corrections after cursor /24 | Partial stops /48 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 base | 27 | 77 | 1 | 66 | 190 | 7 | 0 |
| Previous LoRA | 37 | 73 | 10 | 133 | 192 | 17 | 0 |
| This LoRA | 36 | 69 | 12 | 185 | 118 | 22 | 12 |
| This LoRA on MLX Q8 | 36 | 68 | 12 | 185 | 119 | 22 | 12 |

El autor advierte de que son comprobaciones de desarrollo, no tasas de aceptacion de usuarios, y que las diferencias pequenas pueden ser ruido. CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un base de 1.5B en BF16 el modelo ocupa aproximadamente 3 GB de pesos, mas el adaptador LoRA (73.9 MB) y overhead de ejecucion.
- GPU recomendadas: no se especifican en la informacion proporcionada; el modelo base de 1.5B es compatible con GPU consumer.
- Cabe en GPU consumer: si, al tratarse de un modelo de 1.5B; el autor publica variantes MLX-8bit y MLX-4bit para Apple Silicon y GGUF para llama.cpp.
- Opciones de despliegue: transformers con PEFT (ejemplo oficial en la model card), MLX (variantes 8bit y 4bit), llama.cpp (variante GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico punto de comparacion documentado por el autor es frente a su propia version anterior (v0.1.0-rc1) y frente al modelo base sin adaptador, segun la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El modelo puede suprimir una sugerencia util, especialmente cuando un valor parece incierto; en la comparativa de desarrollo hizo menos ofertas soportadas que la version anterior.
- v0.2.0 deja mas huecos de formato vacios que v0.1.0-rc1; conviene revisar separadores de tabla, fences de codigo e indentacion.
- Los clientes con streaming pueden perder un espacio inicial aunque el modelo lo haya generado.
- Riesgo de completar valores inciertos, ignorar correcciones, repetir texto cercano o detenerse demasiado pronto; nunca debe usarse una sugerencia para establecer un hecho.
- La evaluacion cubre solo inserciones cortas en ingles con limite de 24 tokens; generacion mas larga, otros idiomas y chat quedaron fuera de la evaluacion.
- El modelo esta entrenado solo para ingles; no se documenta soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las notas y creditos del autor (TRAINING-CREDITS.txt, NOTICE) por las dependencias de entrenamiento.
- Las diferencias entre backends (CUDA BF16, MLX, llama.cpp) pueden producir respuestas distintas; conviene validar en el entorno de destino.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16/tree/v0.2.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit/tree/v0.2.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF/tree/v0.2.0
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Recursos de entrenamiento: https://github.com/OpenInline/training
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown-Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice/tree/849b9c6a11ad66fa0118664ff63d9aac7551fe97
- Guia de reconstruccion (REPRODUCE.md): https://huggingface.co/datasets/OpenInline/Markdown-Practice/blob/849b9c6a11ad66fa0118664ff63d9aac7551fe97/REPRODUCE.md
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/blob/main/SHA256SUMS
- Creditos de entrenamiento: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/blob/main/TRAINING-CREDITS.txt
- Notices: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/blob/main/NOTICE
- Licencia: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/blob/main/LICENSE
