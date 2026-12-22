# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF es un modelo de generacion de codigo especializado en Rust con capacidad de fill-in-the-middle (FIM), publicado por OpenInline como cuantizacion GGUF de su checkpoint BF16. Deriva de Qwen2.5-Coder-7B, un transformer decoder de 7.615.616.512 parametros, ajustado mediante un LoRA de rango 16 aplicado sobre las siete proyecciones de sus 28 capas y entrenado sobre el dataset OpenInline/OpenInline-FIM.

El modelo resuelve un problema muy concreto: la completacion de codigo en linea (inline completion) en el editor, insertando codigo Rust en el hueco marcado entre un prefijo y un sufijo mediante los marcadores FIM nativos de Qwen. Incluye una extension de VS Code (OpenInline) que consume el modelo a traves de un servidor llama.cpp local, de modo que las peticiones de completado no salen de la maquina del desarrollador.

Su relevancia actual es que ofrece una alternativa autoalojada y con licencia Apache 2.0 para autocompletado de Rust, un lenguaje con menos soporte de calidad en asistentes de codigo generalistas. Se distribuye en dos cuantizaciones GGUF (Q4_K_M de 4,68 GB y Q8_0 de 8,10 GB) para ejecucion en llama.cpp, y el autor publica tambien variantes LoRA, BF16 y MLX (8-bit y 4-bit).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen2.5-Coder-7B) con LoRA de rango 16 en las siete proyecciones de 28 capas |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,68 GB) y Q8_0 (8,10 GB) en GGUF; BF16 y MLX 8-bit / 4-bit en otros repos del autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 y MLX en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B y se especializa mediante un LoRA de rango 16 entrenado sobre las siete proyecciones de las 28 capas del transformer. El ajuste se realizo con el dataset OpenInline/OpenInline-FIM y el objetivo es la tarea de fill-in-the-middle: dado un prefijo y un sufijo de codigo Rust, generar el fragmento intermedio. El prompt debe construirse con los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), tal como muestra el ejemplo de la model card.

La model card describe un proceso de evaluacion propio con 720 prompts por build, filtrados con el editor de OpenInline sobre llama.cpp, y una comparativa de desarrollo con 2.256 casos Rust puntuados mediante el OpenInline Quality Score (OQS) v0.1. El documento de evaluacion esta publicado en el repositorio de GitHub del proyecto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de codigo Rust con relleno de huecos (fill-in-the-middle) entre un prefijo y un sufijo.
- Completado en linea orientado al editor: el modelo puede emitir inserciones exactas o detenerse de forma apropiada cuando falta informacion.
- Deteccion de informacion ausente: la evaluacion del autor mide "missing information stops", es decir, la capacidad de no inventar codigo cuando falta un valor requerido.
- Ediciones parciales y de sufijo sobre codigo existente (la evaluacion incluye una categoria especifica de "edits").
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`) a traves de llama-server.
- Integracion con la extension OpenInline para VS Code, incluido el ajuste "Model for rust".
- Capacidades conversacionales declaradas en los tags del Hub, aunque el uso principal es la completacion.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en el editor para proyectos Rust: el modelo recibe el codigo antes y despues del cursor con los marcadores FIM y devuelve la insercion, integrándose en VS Code mediante llama-server y la extension OpenInline. Es el caso de uso principal y el unico documentado por el autor.
- Servidor local de completado sin salida a la nube: al ejecutarse con llama.cpp en la propia maquina, las peticiones de codigo no salen del entorno del desarrollador, lo que encaja en equipos con requisitos de confidencialidad.
- Relleno de funciones a partir de firma y cuerpo parcial: el ejemplo de la model card completa `fn add(a: i32, b: i32) -> i32` insertando la expresion `a + b` entre prefijo y sufijo.
- Generacion de tests y aserciones en Rust: el modelo puede proponer comprobaciones, aunque la propia model card advierte de que conviene verificar las expectativas de los tests contra evidencia independiente.
- Edicion asistida de codigo existente: la evaluacion del autor incluye tareas de edicion parcial y de sufijo, utiles para modificar expresiones o anadir ramas en funciones ya escritas.
- Despliegue en portatiles y estaciones de trabajo sin GPU dedicada: la cuantizacion Q4_K_M (4,68 GB) permite ejecutar el modelo en CPU con llama.cpp, y la variante MLX 4-bit/8-bit cubre equipos Apple Silicon.
- Evaluacion comparativa de modelos de codigo en Rust: el autor publica el OQS y los scripts de evaluacion, utiles para quien quiera reproducir la medida en su propio panel de tareas.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados propios del autor. El primero mide exactitud de inserciones visibles o paradas correctas sobre 720 prompts por build, ejecutados con llama.cpp:

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base Q8_0 | 70 | 111 | 151 | 0 |
| Q8_0 | 99 | 128 | 223 | 0 |
| Base Q4_K_M | 69 | 112 | 159 | 0 |
| Q4_K_M | 94 | 127 | 224 | 0 |

El segundo compara el build MLX 8-bit fusionado con el modelo base Qwen2.5-Coder sobre 2.256 casos Rust puntuados con el OpenInline Quality Score (OQS) v0.1, de 0 a 100, y OQS-250, que solo cuenta una decision correcta si el editor la completa en menos de 250 ms:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 57,6 | 51,7 |
| Rust v0.1.0 | 65,7 | 59,5 |

Desglose de tareas del panel de desarrollo:

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 131 | 148 |
| Natural exact /512 | 194 | 240 |
| Supported facts /864 | 432 | 438 |
| Edits /192 | 102 | 118 |
| Missing information stops /432 | 0 | 23 |
| Intact stops /96 | 77 | 87 |

Diferencias con intervalos de confianza del 95 % (10.000 remuestreos por clusters emparejados): OQS +8,11 puntos (+5,41 a +10,91) y OQS-250 +7,78 puntos (+5,17 a +10,46). La medicion se realizo con OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una peticion a la vez y con la cache desactivada. El propio autor advierte de que la seleccion de checkpoints se hizo sobre este panel de desarrollo y que una sola semilla de entrenamiento y un conjunto fijo de tareas limitan la generalizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,7 GB para Q4_K_M y 8,1 GB para Q8_0, segun el tamano de los ficheros publicados; hay que sumar la memoria del contexto y del servidor.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor solo documenta ejecucion en llama.cpp y una comparativa en Mac Studio (Apple Silicon) con el build MLX.
- Cabe en GPU de consumo: Q4_K_M (4,68 GB) cabe en tarjetas con 8 GB de VRAM o mas; Q8_0 (8,10 GB) requiere al menos 12 GB para dejar margen al contexto.
- Opciones de despliegue: llama.cpp (`llama-completion` para pruebas puntuales y `llama-server` para servir el endpoint `/v1`), extension OpenInline para VS Code y builds MLX en los repos hermanos. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no se publican cifras de tokens por segundo. El unico dato de latencia es el umbral de 250 ms del OQS-250, que el build Rust cumple en el 59,5 % de las decisiones frente al 51,7 % del base, medido en un Mac Studio con una peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Rust | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM 7B (GGUF) | 7,62 B | no disponible | OQS 65,7 / OQS-250 59,5 (MLX 8-bit) | Apache 2.0 | GGUF, BF16, LoRA, MLX 8/4-bit |
| Qwen2.5-Coder Base 7B | 7,62 B | no disponible | OQS 57,6 / OQS-250 51,7 (panel del autor) | Apache 2.0 | Pesos abiertos en el Hub |
| Otros modelos de completado FIM para Rust | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es la del propio autor frente al modelo base, y solo cubre el build MLX 8-bit, no las cuantizaciones GGUF de este repositorio. No hay en la informacion disponible una comparacion con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El modelo tiende a ofrecer codigo cuando falta un valor requerido; la model card recomienda comprobar las expectativas de los tests contra evidencia independiente.
- Una expresion repetida puede hacer que una asercion pase sin ser correcta, por lo que hay que revisar las ediciones cerca de codigo existente y ejecutar los tests.
- Conviene revisar comparaciones booleanas y overrides explicitos, especialmente cuando hay un valor por defecto a la vista.
- La cuantizacion de 4 bits puede cambiar las completaciones; el autor recomienda Q8_0 cuando la memoria lo permita.
- La evaluacion publicada se hizo con una sola semilla de entrenamiento, un conjunto fijo de tareas y seleccion de checkpoints sobre el mismo panel, lo que limita la generalizacion de las cifras.
- El panel de evaluacion incluye propietarios de codigo fuente que tambien estan representados en el entrenamiento, lo que puede inflar los resultados.
- El prompt debe usar los marcadores FIM nativos de Qwen; no hay documentacion sobre uso conversacional ni sobre tool calling.
- No se especifican sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento tienen sus propias condiciones, que no se detallan en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA
- MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit
- MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit
- Checksums SHA256: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Guia de llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Inicio rapido: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- GitHub del proyecto: https://github.com/OpenInline/OpenInline
- Documento de evaluacion OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
