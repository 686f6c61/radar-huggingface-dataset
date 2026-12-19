# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit es una cuantizacion a 4 bits en formato MLX de un modelo derivado de Qwen2.5-Coder-1.5B, ajustado especificamente para autocompletado de codigo Rust en modo fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto que publica un modelo base en BF16, un adaptador LoRA, variantes MLX de 8 y 4 bits y una version GGUF, junto con una extension de VS Code para completado inline local.

El modelo resuelve un problema muy concreto: ofrecer sugerencias de codigo Rust dentro del editor sin depender de servicios en la nube. Para ello se entrena sobre el dataset OpenInline/OpenInline-FIM y se distribuye en un unico fichero `model.safetensors` de 868,6 MB, con pesos afin 4-bit agrupados en bloques de 64, pensado para inferencia local en Apple silicon mediante `mlx-lm`.

Su relevancia actual es practica: demuestra un flujo completo de ajuste y cuantizacion para un caso de uso de editor (Rust, FIM, baja latencia), con metricas propias de evaluacion (OpenInline Quality Score) y advertencias explicitas sobre los riesgos de la cuantizacion a 4 bits y sobre fallos observados en las completaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (tag `qwen2`), ajustado para fill-in-the-middle |
| Parametros totales | No disponible de forma verificada; el nombre del modelo indica 1.5B y el recuento de parametros del Hub aparece sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afin con grupos de 64 (MLX); existe tambien variante MLX-8bit y GGUF del mismo proyecto |
| Idiomas soportados | No disponible (el modelo esta especializado en codigo Rust) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico `model.safetensors` de 868,6 MB |

Datos adicionales del repositorio: tamano del repo 0,9 GB, libreria `mlx`, pipeline `text-generation`, modelo base `OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16` con relacion `quantized`, dataset `OpenInline/OpenInline-FIM`, revision `v0.1.0`, creado y actualizado el 2026-12-19.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2, sobre el que OpenInline aplica un ajuste orientado a fill-in-the-middle para Rust. El modelo usa los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`): se le entrega el codigo anterior y posterior al cursor y genera el fragmento intermedio. El adaptador LoRA del proyecto aparece ya fusionado en esta build, segun la model card.

El entrenamiento se realizo sobre el dataset OpenInline/OpenInline-FIM. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion aplicada es afin de 4 bits con grupos de 64, una configuracion que reduce el peso a 868,6 MB pero que, segun el propio autor, puede alterar las completaciones respecto al modelo en BF16 u 8 bits.

El proyecto publica ademas una evaluacion propia, el OpenInline Quality Score (OQS v0.1), que mide decisiones correctas del editor sobre una mezcla ponderada de tareas (0 a 100) y una variante OQS-250 que solo cuenta aciertos dentro de 250 ms.

## Capacidades

- Autocompletado de codigo Rust en modo fill-in-the-middle con marcadores FIM de Qwen.
- Generacion de texto y codigo en formato conversacional segun el pipeline declarado (`text-generation`, tag `conversational`).
- Integracion con el editor mediante la extension OpenInline para VS Code, con servidor local y plantilla `qwen`.
- Deteccion de informacion faltante: en la evaluacion del autor, el modelo pasa de 0 a 17 paradas correctas ante informacion ausente en el conjunto de 432 casos.
- Paradas intactas: 86 de 96 en el conjunto de evaluacion del proyecto, frente a 66 del modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el ajuste esta orientado a Rust.

## Casos de uso

- Autocompletado inline en VS Code para Rust: el modelo recibe el prefijo y el sufijo del fichero con los marcadores FIM y devuelve el fragmento intermedio; encaja porque esta entrenado especificamente para esa tarea y se sirve en local con `mlx-lm` u oMLX.
- Asistencia de edicion parcial: segun la evaluacion del autor, el modelo mejora las tareas de edicion parcial y de sufijo (94 de 192 frente a 79 del base), lo que lo hace util para modificar expresiones existentes en lugar de solo insertar codigo nuevo.
- Entornos con requisitos de privacidad: al ejecutarse en Apple silicon con un servidor local y sin servicio en la nube, las peticiones de completado no salen de la maquina; adecuado para codigo propietario.
- Prototipado y desarrollo sin coste de API: el peso de 868,6 MB permite cargar el modelo en un portatil Mac y trabajar sin suscripciones ni cuotas.
- Sugerencias de cuerpo de funcion a partir de firma y tests: el modelo puede completar el interior de una funcion dado el encabezado y el cierre, util en tareas repetitivas de generacion de codigo Rust.
- Filtrado previo de sugerencias en pipelines de revision: el modelo puede actuar como generador de candidatos que luego se validan con `cargo test`, dado que el autor advierte de que conviene verificar las ediciones con pruebas independientes.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de 4 bits frente a 8 bits y BF16 en una tarea concreta de autocompletado Rust.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados propios. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Comprobaciones de esta descarga (720 prompts por build, filtros del editor OpenInline con MLX y la misma precision):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 27 | 54 | 104 | 0 |
| MLX-4bit | 42 | 113 | 155 | 0 |

El autor senala que el decodificador en streaming de MLX omitio en ocasiones un espacio inicial; al repetir la evaluacion conservando ese espacio sobre los mismos tokens generados, los aciertos exactos naturales pasaron de 42 a 79 de 240.

Comparativa de desarrollo (build MLX 8-bit fusionada, 2.256 casos Rust puntuados):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| Rust v0.1.0 | 54,3 | 54,3 |

Desglose de tareas de esa comparativa:

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 111 | 132 |
| Natural exact /512 | 135 | 194 |
| Supported facts /864 | 138 | 225 |
| Edits /192 | 79 | 94 |
| Missing information stops /432 | 0 | 17 |
| Intact stops /96 | 66 | 86 |

Pesos del OQS: pruebas funcionales 35 %, coincidencia exacta natural 25 %, hechos soportados 15 %, ediciones parciales y de sufijo 15 %, silencio apropiado 10 %. Entorno de medida: OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una peticion a la vez y cache desactivada. El autor advierte de que la seleccion de checkpoints se hizo sobre este panel de desarrollo y que una sola semilla de entrenamiento limita la generalizacion.

## Requisitos de hardware

- Peso del fichero: 868,6 MB en 4 bits. La VRAM o memoria unificada necesaria para inferencia no esta cuantificada en la informacion disponible; como referencia de orden de magnitud, el peso mas el overhead de ejecucion suele situarse en torno a 1-2 GB, pero no es un dato publicado.
- Plataforma objetivo: Apple silicon, mediante `mlx-lm` u oMLX. No hay builds para CUDA documentadas en esta ficha.
- GPU consumer: al estar orientado a MLX, el caso natural es un Mac con memoria unificada; no se indica compatibilidad con RTX 4090 ni con GPU NVIDIA.
- Despliegue: `mlx-lm` (ejemplo oficial con `snapshot_download`, `load` y `stream_generate`), servidor oMLX con endpoint `/v1` y plantilla `qwen`, y extension OpenInline para VS Code. Existe variante GGUF del mismo proyecto para otros runtimes, aunque no se detallan en esta model card.
- Latencia y throughput: el OQS-250 del build MLX 8-bit es identico al OQS (54,3), lo que indica que las decisiones correctas se completan dentro de 250 ms en el entorno de medida del autor (Mac Studio, una peticion a la vez). No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM 1.5B MLX-4bit | 1.5B (segun nombre) | No disponible | OQS 54,3 en el build 8-bit (panel propio de 2.256 casos) | Apache-2.0 | Hugging Face, MLX |
| Qwen2.5-Coder-1.5B (base) | 1.5B | No disponible en la informacion proporcionada | OQS 42,9 en el mismo panel | Apache-2.0 (familia Qwen2.5-Coder) | Hugging Face |
| OpenInline Rust FIM 1.5B MLX-8bit | 1.5B (segun nombre) | No disponible | OQS 54,3; el autor recomienda 8 bits frente a 4 bits | Apache-2.0 | Hugging Face, MLX |
| OpenInline Rust FIM 1.5B GGUF | 1.5B (segun nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face, GGUF |

La comparativa se limita al ecosistema del propio proyecto y a su modelo base; no hay datos de otros modelos de autocompletado Rust en la informacion disponible.

## Limitaciones y advertencias

- El modelo ofrece codigo cuando falta un valor requerido; el autor recomienda contrastar las expectativas de los tests con evidencia independiente.
- Una expresion repetida puede hacer que una asercion pase sin que el codigo sea correcto.
- En pruebas adicionales, algunas sugerencias sustituyeron una rotacion de bits por un desplazamiento o absorbieron errores en lugar de propagarlos.
- La cuantizacion a 4 bits puede cambiar las completaciones; el autor recomienda preferir 8 bits cuando la memoria lo permita.
- Un ejemplo intacto reprodujo un patron de estilizado de terminal de 49 unidades presente en un proyecto de entrenamiento con licencia MIT, lo que plantea riesgo de reproduccion literal de codigo de entrenamiento.
- El decodificador en streaming de MLX puede omitir un espacio inicial; conviene decodificar los IDs generados en conjunto y revisar la indentacion en el runtime propio.
- La evaluacion se hizo con una sola semilla de entrenamiento y seleccionando checkpoints sobre el mismo panel, lo que limita la generalizacion de las cifras.
- El recuento de parametros del Hub aparece sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de ese campo.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; el uso fuera de Rust no esta evaluado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit
- Checksums (SHA256SUMS): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16/tree/v0.1.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA/tree/v0.1.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit/tree/v0.1.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF/tree/v0.1.0
- Documentacion: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/
- Inicio rapido de VS Code: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Especificacion del OpenInline Quality Score: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
