# OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF

## Resumen

OpenInline TypeScript FIM 7B GGUF es la version cuantizada en formato GGUF del modelo OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16, un ajuste fino del conocido Qwen2.5-Coder-7B orientado especificamente a tareas de fill-in-the-middle (FIM) sobre codigo TypeScript y TSX. Lo desarrolla OpenInline, un proyecto centrado en autocompletado de codigo local para editores como VS Code, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema muy concreto: la generacion de sugerencias inline en el cursor dentro de archivos TypeScript/TSX, usando los marcadores nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) para recibir codigo antes y despues de la posicion del cursor. Frente al modelo base, el ajuste mejora la tasa de inserciones naturales, el respeto por hechos disponibles en el contexto y, sobre todo, la capacidad de detenerse cuando falta informacion en lugar de inventarla.

Con 7.615.616.512 parametros y dos cuantizaciones publicadas (Q4_K_M de 4,68 GB y Q8_0 de 8,10 GB), el modelo esta pensado para ejecutarse en local con llama.cpp o llama-server, integrarse en el plugin OpenInline de VS Code y mantener las peticiones de autocompletado en la maquina del usuario sin depender de la nube. Su relevancia actual radica en que demuestra que un modelo de 7B puede ofrecer autocompletado especializado y privado con latencias compatibles con una experiencia de edicion fluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de 7,6B parametros, y se especializa mediante un ajuste fino supervisado sobre un dataset propio denominado OpenInline/OpenInline-FIM. El entrenamiento se centra en tareas de fill-in-the-middle con codigo TypeScript y TSX, empleando los marcadores FIM nativos de la familia Qwen para delimitar prefijo, sufijo y contenido a generar en el medio. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no esta en la arquitectura, sino en el objetivo de optimizacion: el modelo se evalua con una metrica propia, OpenInline Quality Score (OQS), que mide decisiones correctas del editor en una escala de 0 a 100, y con OQS-250, que solo acredita decisiones completadas en menos de 250 ms. El ajuste busca mejorar la insercion natural de codigo, el respeto por identificadores y hechos ya presentes en el archivo, y la capacidad de detener la generacion cuando falta informacion. Los autores reportan que la version TS2 mejora el OQS de 51,9 (base) a 60,0, y el OQS-250 de 46,4 a 53,9 en una comparativa sobre 2.256 casos de desarrollo en TypeScript y TSX.

## Capacidades

- Generacion de codigo TypeScript y TSX mediante fill-in-the-middle con marcadores FIM de Qwen.
- Autocompletado inline en el cursor, disenado para flujos de edicion en VS Code a traves del plugin OpenInline.
- Insercion natural de fragmentos de codigo, con mejoras reportadas en la tasa de inserciones naturales exactas (207 frente a 170 del base en la comparativa de desarrollo).
- Respeto por hechos y simbolos disponibles en el contexto: mejora de 247 a 390 aciertos en "supported facts" sobre 864 casos.
- Capacidad de detenerse cuando falta informacion: 31 paradas correctas sobre 432 casos frente a 0 del modelo base.
- Ejecucion local con llama.cpp y llama-server, con endpoints compatibles con la API `/v1`.
- Soporte de plantilla de chat `qwen` en el servidor local.
- Capacidades conversacionales basicas segun los tags del Hub, aunque el uso principal es FIM.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Autocompletado en VS Code para proyectos TypeScript: el modelo recibe el codigo antes y despues del cursor con marcadores FIM y genera la continuacion, integrándose en el plugin OpenInline con llama-server local y manteniendo las peticiones en la maquina del desarrollador.
- Generacion de funciones a partir de firma y contexto: el modelo completa cuerpos de funciones TypeScript cuando se le da la firma y el codigo circundante, util en refactorizaciones y creacion de helpers repetitivos.
- Completado de componentes TSX: con el ajuste especifico para TSX y la configuracion de "Model for typescriptreact" en OpenInline, el modelo sugiere fragmentos de componentes React con tipado TypeScript.
- Edicion asistida en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, encaja en equipos donde no se permite enviar codigo propietario a servicios en la nube.
- Integracion en pipelines de generacion de codigo offline: mediante `llama-completion` con prompts FIM y temperatura 0, puede usarse en scripts de generacion determinista de fragmentos de codigo en tareas de build o documentacion.
- Evaluacion y experimentacion con modelos FIM: investigadores pueden comparar cuantizaciones Q4_K_M y Q8_0 sobre el mismo prompt y medir el impacto de la cuantizacion en la calidad de las completaciones.
- Despliegue en portatiles y estaciones de trabajo: las cuantizaciones de 4,68 GB y 8,10 GB permiten ejecutar el modelo en GPUs de consumo y en equipos Apple Silicon mediante runtimes compatibles con GGUF.

## Benchmarks y rendimiento

La model card incluye una comprobacion de formato sobre 720 prompts por build, ejecutada con llama.cpp y cuantizaciones equivalentes. Las columnas miden inserciones visibles exactas y paradas correctas:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
|---|---:|---:|---:|---:|---:|
| Base Q8_0 | 76 | 41 | 68 | 38 | 0 |
| Q8_0 | 90 | 67 | 87 | 38 | 5 |
| Base Q4_K_M | 76 | 43 | 72 | 39 | 0 |
| Q4_K_M | 87 | 66 | 87 | 38 | 6 |

Comparativa de desarrollo en MLX 8-bit sobre 2.256 casos TypeScript y TSX:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 51.9 | 46.4 |
| TypeScript v0.1.0 | 60.0 | 53.9 |

Resultados por tarea (base frente a TS2):

| Tarea | Base | TS2 |
|---|---:|---:|
| Functions /160 | 131 | 139 |
| Natural exact /512 | 170 | 207 |
| Supported facts /864 | 247 | 390 |
| Edits /192 | 90 | 101 |
| Missing information stops /432 | 0 | 31 |
| Intact stops /96 | 69 | 85 |

Los autores indican que en un panel fresco separado la ganancia ponderada fue de 2,85 puntos (intervalo de confianza del 95%: 0,09 a 5,71). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (4,68 GB de pesos) y 9-10 GB con Q8_0 (8,10 GB de pesos), incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q4_K_M (RTX 3060 Ti, RTX 4060, RTX 4070); 12 GB o mas para Q8_0 con contexto amplio (RTX 4070 Ti, RTX 4080, RTX 4090); A100/H100 solo si se busca alto throughput concurrente.
- Cabe en GPU de consumo: si, con Q4_K_M en GPUs de 8 GB y con Q8_0 en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), Ollama y cualquier runtime compatible con GGUF. El modelo esta disenado para el endpoint `/v1` de llama-server con plantilla `qwen`.
- Latencia y throughput estimados: la metrica OQS-250 exige decisiones completadas en menos de 250 ms, lo que sugiere latencias objetivo de un digito de centenares de milisegundos en hardware adecuado. Los tiempos exactos dependen del dispositivo y del runtime; la model card no publica cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline TypeScript FIM 7B GGUF | 7,6B | No disponible | FIM TypeScript/TSX | Apache 2.0 | GGUF, BF16, LoRA, MLX 4/8-bit |
| Qwen2.5-Coder-7B (base) | 7,6B | No disponible | Codigo general | Apache 2.0 | Multiples formatos |
| Qwen2.5-Coder-7B-Instruct | 7,6B | No disponible | Chat y codigo | Apache 2.0 | Multiples formatos |

La ventaja del modelo de OpenInline frente al Qwen2.5-Coder base es la especializacion en FIM para TypeScript y TSX, con mejoras medidas en OQS (60,0 frente a 51,9) y en la capacidad de detenerse ante informacion ausente. Frente a Qwen2.5-Coder-Instruct, el modelo de OpenInline no esta orientado a conversacion general sino a autocompletado inline, por lo que su uso en chat seria limitado. No se dispone de datos comparativos con otros modelos FIM especializados en TypeScript en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en contexto incompleto: el modelo tiende a adivinar cuando falta informacion o esta aparece despues del cursor; aunque TS2 mejora las paradas correctas (31/432), la mayoria de casos sin informacion siguen sin detenerse.
- En una prueba de transferencia a JavaScript, el modelo devolvio en ocasiones un objeto en lugar de un literal.
- Puede generar texto extra antes de un identificador ya existente.
- La cuantizacion de 4 bits puede alterar completaciones individuales; los autores recomiendan Q8_0 cuando la memoria lo permite.
- El modelo esta especializado en TypeScript y TSX; su rendimiento en otros lenguajes no esta documentado.
- No se documentan sesgos conocidos ni limitaciones de idioma natural en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen2.5-Coder.
- Para produccion, la model card advierte de revisar las suposiciones del modelo y de quedarse solo con el codigo generado, descartando marcadores de fin de texto u otro ruido.
- Los resultados de evaluacion provienen de paneles de desarrollo que contribuyeron a la seleccion de checkpoints, por lo que pueden estar parcialmente sesgados hacia esos casos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA
- MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit
- MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF/blob/main/SHA256SUMS
- Documentacion de OpenInline: https://docs.openinline.dev/
- Proveedor llama.cpp en OpenInline: https://docs.openinline.dev/providers/llama-cpp/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentacion de evaluacion OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
