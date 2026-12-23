# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit es un modelo de generacion de codigo especializado en Rust con soporte de fill-in-the-middle (FIM), derivado de Qwen2.5-Coder-7B y ajustado por OpenInline sobre un dataset propio de tareas FIM en Rust (OpenInline/OpenInline-FIM). La version aqui descrita es un build cuantizado en 8 bits con cuantizacion afin por grupos de 64, empaquetado en formato MLX para inferencia local en Apple silicon. El modelo base del que parte es el checkpoint BF16 OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16, sobre el que se ha fusionado el adaptador LoRA correspondiente.

El objetivo practico es la autocompletado inline en editores (el proyecto incluye una extension de VS Code llamada OpenInline) con latencia baja y sin depender de servicios en la nube. El prompt se construye con los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), de modo que el modelo recibe codigo antes y despues del cursor y genera el fragmento intermedio. Con 7B parametros y pesos de 8,09 GB, es un modelo pensado para ejecutarse en un Mac con Apple silicon, no en GPUs de datacenter.

Su relevancia actual es acotada pero clara: demuestra un flujo completo de especializacion (LoRA sobre un coder generalista, fusion, cuantizacion MLX 8-bit y 4-bit, exportacion a GGUF) orientado a un lenguaje concreto y a una tarea concreta, con una evaluacion propia publicada (OpenInline Quality Score) que mide decisiones correctas del editor y latencia por debajo de 250 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 7B (heredados del checkpoint base Qwen2.5-Coder-7B; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit afin (affine) en grupos de 64; existe tambien build MLX-4bit y GGUF del mismo proyecto |
| Idiomas soportados | No disponible (el modelo esta orientado a codigo Rust; la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards: 5,32 GB + 2,78 GB; 8,09 GB totales |
| Libreria | mlx (`mlx-lm`) |
| Pipeline | text-generation |
| Modelo base | OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16 |
| Dataset de ajuste | OpenInline/OpenInline-FIM |
| Version | v0.1.0 |
| Descargas / likes | 70 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B, un transformer decoder-only denso de 7B parametros con atencion causal estandar. Sobre ese checkpoint se aplico un ajuste LoRA (publicado por separado como OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA) entrenado con el dataset OpenInline/OpenInline-FIM, orientado a tareas de fill-in-the-middle en Rust: el modelo recibe prefijo y sufijo y debe generar el codigo intermedio. En esta build el adaptador ya esta fusionado en los pesos, y los pesos resultantes se cuantizaron a 8 bits con cuantizacion afin por grupos de 64 para MLX.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; la informacion proporcionada no los detalla. La innovacion tecnica destacable no es arquitectonica sino de producto y evaluacion: el proyecto define una metrica propia, OpenInline Quality Score (OQS v0.1), que pondera decisiones correctas del editor (inserciones exactas, paradas correctas, hechos soportados, ediciones) y una variante OQS-250 que solo cuenta aciertos si la completacion llega en menos de 250 ms. La model card advierte ademas de un detalle de implementacion relevante: el decodificador en streaming de MLX usado en sus pruebas a veces omitia un espacio inicial, lo que afecta a la coincidencia exacta en indentacion.

## Capacidades

- Generacion de codigo Rust con completado inline en modo fill-in-the-middle mediante los marcadores FIM nativos de Qwen.
- Generacion de codigo condicionada por contexto bidireccional (prefijo y sufijo), no solo continuacion autoregresiva.
- Deteccion de informacion faltante: el modelo puede detenerse en lugar de inventar un valor (23 paradas por informacion ausente de 432 casos en la evaluacion del autor, frente a 0 del modelo base).
- Edicion de codigo existente: 118 aciertos sobre 192 casos de edicion en la evaluacion del autor, frente a 102 del base.
- Razonamiento sobre codigo y hechos tecnicos soportados: 438 de 864 en la metrica de hechos soportados.
- Integracion con editor: pensado para la extension OpenInline de VS Code, con servidor local (oMLX) y endpoint `/v1` compatible con plantilla `qwen`.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el ajuste esta orientado a Rust.
- Tool calling, function calling y modo agente: no disponibles en la informacion proporcionada.
- Vision, audio, modo thinking: no disponibles; es un modelo puramente de texto/codigo.

## Casos de uso

- Autocompletado inline en VS Code para proyectos Rust: el modelo se conecta a un servidor local oMLX en el endpoint `/v1` con plantilla `qwen` y la extension envia prefijo y sufijo del fichero; el modelo devuelve la insercion intermedia que el usuario acepta con Tab. Encaja por su entrenamiento especifico en FIM y su latencia medida (OQS-250 de 59,5 frente a 51,7 del base).
- Relleno de cuerpos de funcion a partir de firma y tests: dado un `fn add(a: i32, b: i32) -> i32 {` con el cursor tras el `+` y un sufijo de cierre, el modelo completa la expresion; es el ejemplo canonico de la model card.
- Asistente de edicion local sin nube: al ejecutarse en Apple silicon con MLX, las peticiones de completado no salen de la maquina, lo que sirve para entornos con requisitos de confidencialidad del codigo.
- Generacion de fragmentos en pipelines de documentacion o ejemplos: el modelo puede producir snippets Rust para guias y ejemplos, con revision humana posterior dado el riesgo de alucinacion en valores faltantes.
- Evaluacion comparativa de estrategias de cuantizacion: al existir builds BF16, MLX-8bit, MLX-4bit y GGUF del mismo ajuste, sirve como banco de pruebas para medir el impacto de la cuantizacion en exactitud de codigo y latencia.
- Prototipado de extensiones de editor: el proyecto OpenInline y su documentacion permiten reutilizar el modelo como backend de un plugin propio con endpoint compatible con OpenAI.
- Completado de expresiones repetitivas en refactors acotados: con la cautela de revisar comparaciones booleanas y overrides explicitos que la propia model card senala como areas de error frecuente.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias. La primera es una comprobacion de 720 prompts por build a traves de los filtros del editor con MLX y la misma precision, contando inserciones visibles exactas o paradas correctas:

| Run | Natural /240 | Hechos soportados /160 | Paradas intactas /240 | Paradas ausentes /80 |
| --- | ---: | ---: | ---: | ---: |
| Base | 41 | 111 | 149 | 0 |
| MLX-8bit | 50 | 129 | 220 | 0 |

Nota del autor: el decodificador en streaming de MLX omitio un espacio inicial en algunas pruebas; al preservar ese espacio sobre los mismos tokens generados, las coincidencias exactas naturales pasaron de 50 a 100 sobre 240. La tabla recoge el stream original.

La segunda es la comparativa de desarrollo con 2.256 casos Rust puntuados, usando OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una peticion a la vez y con cache desactivada:

| Modelo | OQS | OQS-250 |
| --- | ---: | ---: |
| Qwen2.5-Coder Base | 57,6 | 51,7 |
| Rust v0.1.0 | 65,7 | 59,5 |

Desglose por tarea del panel de desarrollo:

| Medida | Qwen Base | v0.1.0 |
| --- | ---: | ---: |
| Funcional /160 | 131 | 148 |
| Exacto natural /512 | 194 | 240 |
| Hechos soportados /864 | 432 | 438 |
| Ediciones /192 | 102 | 118 |
| Paradas por informacion ausente /432 | 0 | 23 |
| Paradas intactas /96 | 77 | 87 |

El propio autor advierte de que la seleccion de checkpoints se hizo sobre este mismo panel, que hay una sola semilla de entrenamiento y un conjunto fijo de tareas, lo que limita la generalizacion de las cifras. No hay resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia disenada para Apple silicon mediante MLX; la model card no declara requisitos minimos de memoria unificada.
- Peso del repo: 8,1 GB; pesos del modelo: 8,09 GB en dos shards safetensors (5,32 GB y 2,78 GB). Como referencia practica, el conjunto de pesos exige al menos ese espacio en memoria unificada, mas overhead de runtime y cache KV, que no se detalla.
- Existe build MLX-4bit del mismo ajuste para equipos con menos memoria; no se publican cifras de VRAM ni de memoria unificada para ninguna de las dos.
- GPU recomendadas: no disponibles. El proyecto no documenta despliegue en A100, H100 ni RTX 4090; el entorno de pruebas declarado es un Mac Studio.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA; para Apple silicon, si, en funcion de la memoria unificada del equipo, sin cifras publicadas.
- Opciones de despliegue: `mlx-lm` (load + stream_generate), servidor oMLX con endpoint `/v1` y plantilla `qwen`, y build GGUF del mismo proyecto para runtimes compatibles con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: la unica referencia es OQS-250, que cuenta aciertos solo si la completacion llega en menos de 250 ms; el modelo obtiene 59,5 frente a 51,7 del base en ese umbral. No se publican tokens por segundo ni latencias medias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit | 7B | No disponible | FIM en Rust, cuantizado 8-bit MLX | Apache 2.0 | Hugging Face (70 descargas) |
| Qwen2.5-Coder Base (referencia del autor) | 7B | No disponible | Coder generalista | Apache 2.0 (heredada) | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16 | 7B | No disponible | Mismo ajuste en BF16 | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit | 7B | No disponible | Mismo ajuste en 4-bit MLX | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF | 7B | No disponible | Mismo ajuste en GGUF | Apache 2.0 | Hugging Face |

En la comparativa de desarrollo del autor, el ajuste Rust v0.1.0 obtiene OQS 65,7 frente a 57,6 del Qwen2.5-Coder Base, y OQS-250 de 59,5 frente a 51,7. No se han proporcionado comparaciones con otros modelos de codigo de 7B (por ejemplo, de otras familias) ni resultados en benchmarks publicos.

## Limitaciones y advertencias

- El modelo tiende a ofrecer codigo cuando falta un valor requerido; la model card recomienda comprobar las expectativas de los tests contra evidencia independiente.
- Una expresion repetida puede hacer que una asercion pase independientemente de la correccion del codigo generado; conviene revisar los tests generados.
- La model card senala errores frecuentes en comparaciones booleanas y overrides explicitos, especialmente cuando un valor por defecto esta a la vista.
- El decodificador en streaming de MLX usado en las pruebas del autor omitia a veces un espacio inicial, lo que afecta a la indentacion y a la coincidencia exacta; hay que verificar la indentacion con el runtime propio.
- Las cifras de evaluacion provienen de un unico panel de desarrollo con una semilla de entrenamiento y un conjunto fijo de tareas, y la seleccion de checkpoints se hizo sobre ese mismo panel; la generalizacion es limitada.
- El ajuste esta orientado a Rust; no hay informacion sobre calidad en otros lenguajes ni sobre capacidades multilingues.
- No se documentan tool calling, function calling ni comportamiento agente; no debe asumirse su disponibilidad.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; no se indican restricciones adicionales en la informacion disponible.
- El recuento de parametros figura como no verificado en los metadatos del repo; el tamano de 7B se infiere del checkpoint base y no debe usarse para estimar VRAM.
- Version v0.1.0 con 70 descargas y 0 likes: proyecto muy reciente y poco validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit
- Checksums SHA256: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit/blob/main/SHA256SUMS
- Checkpoint BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA
- Build MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit
- Build GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Documentacion: https://docs.openinline.dev/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Definicion de OpenInline Quality Score: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
