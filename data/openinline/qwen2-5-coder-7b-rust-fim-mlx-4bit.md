# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit es un modelo de generacion de codigo especializado en Rust para tareas de fill-in-the-middle (FIM), es decir, completar codigo en el cursor a partir de un prefijo y un sufijo. Lo desarrolla OpenInline y deriva de Qwen2.5-Coder-7B mediante un ajuste fino con LoRA sobre el dataset OpenInline-FIM, con el adaptador ya fusionado en los pesos. Esta distribuido en formato MLX cuantizado a 4 bits con cuantizacion afin por grupos de 64, pensado para inferencia local en Apple silicon.

El modelo resuelve el caso de uso de autocompletado inline en el editor (la extension de VS Code OpenInline lo integra contra un servidor local con endpoint /v1). Su relevancia practica esta en que ofrece completados Rust de forma local, sin servicio en la nube ni suscripcion, con un peso de 4,28 GB en un unico fichero `model.safetensors`. La arquitectura subyacente es Qwen2 (transformer decoder-only) de 7B parametros, con los marcadores FIM propios de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), cuantizacion MLX affine 4-bit en grupos de 64 |
| Parametros totales | 7B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX affine, grupo 64); existen builds MLX-8bit, BF16 y GGUF del mismo modelo |
| Idiomas soportados | no disponible (orientado a codigo Rust; el modelo base Qwen2.5-Coder es multilingue en codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1 fichero de 4,28 GB; repo de 4,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de 7B parametros, y se ajusta con LoRA sobre el dataset OpenInline/OpenInline-FIM para especializarlo en completado de codigo Rust con formato fill-in-the-middle. El adaptador LoRA esta fusionado en los pesos finales, de modo que el modelo se usa como un checkpoint standalone. Sobre el checkpoint BF16 se aplica cuantizacion MLX affine de 4 bits con grupos de 64, produciendo el fichero de 4,28 GB.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el conjunto de evaluacion incluye propietarios de codigo fuente tambien representados en el entrenamiento, lo que supone un caveat de generalizacion. El entrenamiento se realizo con una unica semilla y un conjunto fijo de tareas, lo que limita la extrapolacion de las metricas publicadas.

## Capacidades

- Generacion de codigo Rust con completado fill-in-the-middle usando los marcadores FIM nativos de Qwen.
- Inserccion de codigo en el cursor a partir de prefijo y sufijo, orientada a autocompletado en editor.
- Ediciones parciales y de sufijo sobre codigo existente (la evaluacion mide tareas de edicion).
- Detencion controlada: el modelo puede abstenerse cuando falta informacion (stops por informacion faltante), aunque con tasa baja.
- Generacion de texto y modo conversacional segun el pipeline declarado (text-generation).
- Integracion con tooling local mediante servidor compatible con endpoint /v1 y plantilla `qwen`.
- Capacidades multilingues: no disponible para este ajuste; el foco declarado es Rust.

## Casos de uso

- Autocompletado inline en VS Code: con la extension OpenInline y un servidor local oMLX, el modelo completa lineas y bloques Rust mientras se escribe, manteniendo el codigo en la maquina del desarrollador sin nube.
- Relleno de funciones a partir de firma y cuerpo parcial: dado un prefijo como `fn add(a: i32, b: i32) -> i32 {\n    a +` y un sufijo de cierre, el modelo genera la expresion intermedia; util para esqueletos de funciones y tests.
- Ediciones acotadas en codigo existente: cambiar una expresion, ajustar un retorno o completar un sufijo en archivos Rust ya escritos, con verificacion posterior mediante tests.
- Asistencia en refactorizacion local: completar patrones repetitivos (impl de traits, match arms, constructores) sin enviar codigo a servicios externos, relevante por confidencialidad.
- Generacion de tests unitarios Rust: el modelo puede completar bloques de test a partir de firmas y aserciones parciales, aunque la model card advierte de revisar expectativas de test contra evidencia independiente.
- Prototipado de utilidades Rust en portatiles Apple silicon: con 4,28 GB de pesos y MLX, es viable ejecutar inferencia local en un Mac sin GPU dedicada, para tareas de completado de baja latencia.
- Pipelines internos de revision de codigo: como generador de candidatos de completado en herramientas propias conectadas al endpoint /v1, con filtros de editor para decidir si se muestra la insercion.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados propios.

Checks de este build (720 prompts por build, filtros de editor OpenInline con MLX y precision equivalente):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 40 | 109 | 133 | 0 |
| MLX-4bit | 50 | 129 | 207 | 0 |

La model card senala que el decodificador streaming de MLX omitio a veces un espacio inicial; una repeticion preservando ese espacio sobre los mismos tokens generados elevo los aciertos exactos naturales de 50 a 94 de 240. La tabla reporta el stream original.

Comparativa de desarrollo (7B MLX 8-bit, 2.256 casos Rust puntuados, OpenInline Quality Score v0.1):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 57.6 | 51.7 |
| Rust v0.1.0 | 65.7 | 59.5 |

Desglose por tarea (Qwen Base vs v0.1.0): Functional 131 vs 148 de 160; Natural exact 194 vs 240 de 512; Supported facts 432 vs 438 de 864; Edits 102 vs 118 de 192; Missing information stops 0 vs 23 de 432; Intact stops 77 vs 87 de 96. Mejora de OQS de +8,11 puntos (IC 95% +5,41 a +10,91) y de OQS-250 de +7,78 puntos (IC 95% +5,17 a +10,46). Estas cifras corresponden al build MLX 8-bit fusionado, no al 4-bit; la model card remite a la tabla de checks para el 4-bit. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 4,28 GB de pesos en 4-bit; el repo ocupa 4,3 GB. El consumo real de memoria depende del runtime MLX y de la longitud de contexto, no disponible en la informacion.
- Plataforma: MLX requiere Apple silicon (Mac con chip M). No es un formato para GPU NVIDIA/AMD sin conversion.
- GPU recomendadas: no aplica GPU dedicada; el entorno objetivo es Mac con Apple silicon. Existen builds GGUF y BF16 para otros entornos.
- Cabe en hardware consumer: si, en equipos Apple silicon; la model card recomienda 8 bits cuando la memoria lo permita por la perdida de calidad del 4-bit.
- Despliegue: `mlx-lm` con `snapshot_download` y `stream_generate`, o servidor oMLX exponiendo `/v1` para la extension OpenInline. Existen alternativas GGUF (llama.cpp/Ollama) y BF16 en el mismo repositorio del autor.
- Latencia y throughput: OQS-250 mide decisiones correctas dentro de 250 ms en un Mac Studio con OpenInline 0.11.0 y oMLX 0.8.5, una peticion a la vez y cache desactivada. No se publican tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM MLX-4bit | 7B (no verificado) | no disponible | FIM Rust, cuantizado 4-bit MLX | Apache 2.0 | Hugging Face, MLX |
| OpenInline Rust FIM MLX-8bit | 7B (no verificado) | no disponible | FIM Rust, 8-bit MLX | Apache 2.0 | Hugging Face, MLX |
| OpenInline Rust FIM BF16 | 7B (no verificado) | no disponible | FIM Rust, precision completa | Apache 2.0 | Hugging Face |
| OpenInline Rust FIM GGUF | 7B (no verificado) | no disponible | FIM Rust, GGUF | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B (base) | 7B | no disponible en esta ficha | Codigo general multilingue | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de codigo de 7B ajenos a la familia Qwen no esta disponible en la informacion proporcionada. Las cifras OQS indican que el ajuste Rust supera al Qwen2.5-Coder Base en el panel de desarrollo del autor, pero con una sola semilla y tareas fijas.

## Limitaciones y advertencias

- El modelo a menudo propone codigo cuando falta un valor requerido; conviene contrastar las expectativas de test contra evidencia independiente.
- Una expresion repetida puede hacer pasar una asercion independientemente de la correccion; revisar comparaciones booleanas y overrides explicitos, sobre todo si hay un valor por defecto a la vista.
- La cuantizacion 4-bit puede alterar los completados; la model card recomienda 8 bits cuando la memoria lo permita.
- El decodificador streaming de MLX usado en las comprobaciones omitio a veces un espacio inicial; decodificar los IDs generados juntos y verificar la indentacion en el runtime propio.
- Tasa de abstenccion muy baja: 0 stops por informacion faltante en el build 4-bit (23 de 432 en el 8-bit), lo que implica riesgo de completar codigo incorrecto en lugar de callar.
- El conjunto de evaluacion incluye propietarios de codigo fuente presentes en entrenamiento, por lo que las metricas pueden estar optimistas.
- Entrenamiento con una unica semilla y panel fijo de tareas: generalizacion limitada.
- No hay datos publicados de sesgos, idiomas soportados ni longitud de contexto; el foco declarado es Rust.
- Licencia Apache 2.0: permite uso comercial con atribucion; revisar obligaciones de la licencia del modelo base Qwen2.5-Coder.
- Dependencia de Apple silicon para el formato MLX; para otros entornos hay que usar los builds GGUF o BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA/tree/v0.1.0
- Build MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit/tree/v0.1.0
- Build GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF/tree/v0.1.0
- Documentacion: https://docs.openinline.dev/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Definicion de OpenInline Quality Score: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
