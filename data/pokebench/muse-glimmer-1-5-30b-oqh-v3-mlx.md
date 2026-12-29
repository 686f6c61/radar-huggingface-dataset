# PokeBench/Muse-Glimmer-1.5-30B-oQh-V3-MLX

## Resumen

Muse-Glimmer-1.5-30B-oQh-V3-MLX es una cuantización de tipo MLX, en 3 bits mayoritarios y sin tensores de 2 bits (el autor la denomina "zero 2-bit"), del modelo denso de texto Muse-Glimmer-1.5-30B de meta-models. El modelo base tiene un backbone de texto de 27,85B parámetros; el codificador de visión fue eliminado en este paquete. La cuantización está diseñada de forma explícita para Apple Silicon con 16 GB de memoria unificada, ajustándose al límite por defecto de Metal de 11,84 GiB sin requerir privilegios de administrador ni ajustes de sistema.

La relevancia del paquete está en el compromiso entre precisión y huella de memoria: el autor reporta 865 sobre 970 preguntas correctas (89,2%) frente a 872 de la versión completa en BF16 (99,2% de la precisión original) y unas tasas de 13,9–14,0 tok/s en un MacBook Pro M2 Pro base de 16 GB, con pico de memoria de 11,4 GB y sin errores de memoria (OOM). No se dispone de información sobre datos de entrenamiento, arquitectura interna ni idiomas soportados en la documentación proporcionada.

La ficha describe, por tanto, una receta de cuantización y su empaquetado, no un modelo entrenado desde cero. Cualquier evaluación de capacidades debe remitirse al modelo base, cuyos detalles no están disponibles en la información consultada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de texto (codificador de vision eliminado); detalles internos no disponibles |
| Parametros totales | 27,85B (backbone de texto del modelo base, segun la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (se documenta una prueba de chat multi-turno con 3.996 tokens en prefills) |
| Tipos de cuantizacion | MLX `oQh v1` Hadamard + affine: 3-bit mayoritario, 4-bit y 8-bit lossless; 0% de tensores de 2 bits segun el autor |
| Idiomas soportados | No disponible (campo `language` ausente en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx); repo de 11,5 GB |

Detalle de la receta de cuantizacion reportada por el autor (418 tensores del bloque de lenguaje):

| Tipo de tensor | Cantidad | Configuracion |
|---|---:|---|
| Affine lossless 8-bit | 107 | `gs=128`; todos los `k_proj` (52), `v_proj` (52) y `o_proj` de capas {5, 31, 48} |
| Hadamard `oQh` 4-bit row-scale | 22 | `block=256`; `mlp.down_proj` de capas L30–51 |
| Hadamard `oQh` 4-bit group-scale | 10 | `block=256, gs=128`; `o_proj` de capas {0, 1, 2, 4, 6, 30, 32, 49, 50, 51} |
| Affine 4-bit | 2 | `gs=128`; `embed_tokens` (mapeado en disco) y `lm_head` |
| Hadamard `oQh` 3-bit row-scale | 277 | `block=256`; todos los `q_proj`, `self_attn.gate_proj`, `mlp.gate_proj`, `mlp.up_proj` (52 cada uno), 39 `o_proj` restantes y `mlp.down_proj` de L0–29 |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: aplica GPTQ con Hessiana en BF16 sobre rotaciones Walsh-Hadamard con signo de 256 bloques, con 309 modulos nativos `oQh v1` fusionados a lo largo de 52 capas. El autor indica que la conversion se realizo en `oMLX v0.8.10.dev1` con `mlx 0.33.0`. El modelo base es `meta-models/Muse-Glimmer-1.5-30B` segun la relacion `base_model_relation: quantized`.

Junto con la cuantizacion, el paquete se apoya en dos mecanismos adicionales descritos por el autor: embeddings `embed_tokens` mapeados en disco con 0 MB de GPU/RAM, y un borrador `ContextCopyOnlyDrafter` de 0 MB de RAM procedente del proyecto `VibeCodyH/glimmer15-16gb-mac` para acelerar la decodificacion. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset, numero de tokens, tecnicas de alineamiento (RLHF, DPO) ni innovaciones de atencion del modelo base: la model card no los documenta.

## Capacidades

- Generacion de texto y conversacion multi-turno: pipeline `text-generation` y tag `conversational`.
- Razonamiento matematico: el autor reporta 308/320 en MATH-320 y 115/120 (95,8%) en un conjunto de 120 preguntas de MATH nivel 4–5.
- Conocimiento general en formato de opcion multiple: 313/400 en MMLU-Pro-400 segun el autor.
- Generacion y edicion de codigo: 244/250 en MBPP-250, con tasas especificas de edicion de codigo en sus mediciones de velocidad.
- Tool calling / function calling: 28/30 (93,3%) en BFCL-30.
- Modo de razonamiento explicito: la model card menciona un ajuste de esfuerzo de razonamiento (`reasoning_effort`) en su configuracion de muestreo recomendada, sin detallar el mecanismo; no se documenta si emplea etiquetas think.
- Capacidades multilingues: no disponibles.
- Vision: no incluida; el codificador de vision fue eliminado en este paquete.
- Audio: no disponible.

## Casos de uso

- Asistente local en MacBook de 16 GB: el paquete cabe en el limite de Metal por defecto (10,32 GB cargados, 11,4 GB de pico) sin ajustes de sistema, por lo que permite un chatbot de texto generalista en un equipo portatil consumer.
- Generacion de codigo asistida en local: con 244/250 en MBPP-250 y 18,8–19,6 tok/s en ediciones de codigo segun el autor, resulta util para ciclos cortos de edicion en editor o plugin sin depender de la nube.
- Resolucion de problemas matematicos y de razonamiento: los 308/320 en MATH-320 y los 115/120 en MATH 4–5 lo hacen adecuado para practica guiada, generacion de ejercicios y verificacion de pasos en entornos sin conexion.
- Agentes con llamadas a herramientas: los 28/30 en BFCL-30 sugieren que puede encadenar solicitudes de herramientas en un bucle de agente simple, siempre que el prompt y los resultados se mantengan dentro del contexto disponible.
- Chat multi-turno de contexto largo en cliente: el autor documenta 3.996 tokens de prefill en frio en 52,15 s y 1,17 s en el segundo turno gracias a una cache KV paginada en SSD, lo que permite conversaciones largas con reanudacion rapida.
- Laboratorio de cuantizacion y experimentacion: la receta `oQh` por capa (8-bit en `k_proj`/`v_proj`, 3-bit en `q_proj` y MLP) sirve como caso de estudio reproducible para investigadores que ajusten precision por capa en MLX.
- Evaluacion comparativa de cuantizaciones en Apple Silicon: el repositorio incluye un banco de 970 preguntas homogeneo (MATH-320 + MMLU-Pro-400 + MBPP-250) que permite reproducir comparaciones contra variantes GGUF.

## Benchmarks y rendimiento

Evaluacion de 970 preguntas (MATH-320 + MMLU-Pro-400 + MBPP-250) reportada por el autor, con muestreo recomendado por meta-models (`temperature=1.0, top_p=0.95, top_k=64, reasoning_effort=low`) y las mismas semillas:

| Modelo | Formato | MATH-320 | MMLU-400 | MBPP-250 | Total / 970 | vs BF16 | Velocidad en M2 Pro 16 GB |
|---|---|---:|---:|---:|---:|---:|---|
| Full BF16 (`meta-models/Muse-Glimmer-1.5-30B`) | BF16 (56 GB) | 308/320 | 319/400 | 245/250 | 872 (89,9%) | 100,0% | No aplica (56 GB) |
| `Muse-Glimmer-1.5-30B-oQh-V3-MLX` (este repo) | MLX `oQh v1` (0% 2-bit) | 308/320 | 313/400 | 244/250 | 865 (89,2%) | 99,2% | 13,9–14,0 t/s (18,8–19,6 en edicion), 0 OOM |
| `oracomputing` `Ora-3.1bpw` | GGUF (10,74 GB) | 305/320 | 315/400 | 245/250 | 865 (89,2%) | 99,2% | 8,6 t/s en solitario (DFlash-2 en OOM) |
| `oracomputing` `Ora-2.5bpw` | GGUF (8,88 GB) | 303/320 | 310/400 | 240/250 | 853 (87,9%) | 97,8% | 8,5 en solitario; 11,0–11,6 con DFlash de 1,9 GB |
| `magnitudedev` `IQ3_XXS` | GGUF (10,51 GiB) | 290/320 | 307/400 | 246/250 | 843 (86,9%) | 96,7% | 9,6 t/s en solitario |
| `ISTA-DASLab` `GSQ-RCO IQ2_XS` | GGUF (10,99 GB) | 292/320 | 310/400 | 236/250 | 838 (86,4%) | 96,1% | 8,0 t/s (en M4) |
| `PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX` (V1) | MLX `oQe` | 257/320 | 294/400 | 228/250 | 779 (80,3%) | 89,3% | ~14,8 t/s en solitario |

Telemetria de hardware reportada (oMLX 0.8.10.dev1 + MLX 0.33.0, M2 Pro de 16 GB):

- 10,67 GiB en disco, 10,01 GiB de pesos en GPU sin contar embeddings, 10,32 GB cargados, 11,4 GB de pico (`phys_footprint`), OOM = False.
- Decodificacion greedy: 13,9 t/s con borrador activo frente a 12,7 t/s en solitario (+9,4%); 18,78 t/s en `edit` (+47,2%). Con `t=1.0`: 14,0 frente a 12,4 t/s (+12,9%).
- Chat multi-turno de 4K: 52,15 s de prefill en frio (3.996 tokens) frente a 1,17 s y 1,58 s en los turnos 2 y 3 con cache KV en SSD.

Todos estos datos son mediciones autoinformadas por el autor del repositorio y con los modulos cuantizados especificos de esta receta; no se han verificado de forma independiente.

## Requisitos de hardware

- Memoria: el autor reporta 10,67 GiB en disco y 11,4 GB de pico, dentro del limite de Metal por defecto de 16 GB en Apple Silicon. El modelo no esta pensado para GPUs convencionales con CUDA.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada; las mediciones se tomaron en un M2 Pro base de 16 GB y se comparan con una referencia en M4.
- Cabe en GPU consumer: no hay datos de despliegue en CUDA. En Apple Silicon encaja en equipos de 16 GB; para 8 GB no hay datos disponibles.
- Despliegue: exclusivamente MLX (`mlx 0.33.0` y `oMLX v0.8.10.dev1`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,9–14,0 t/s de decodificacion agregada en M2 Pro 16 GB con carga de fondo; ~14,8 t/s en solitario y 21–25+ t/s en edicion segun el autor. Prefill de 4K en 52,15 s; segundo turno en 1,17 s con cache KV en SSD.
- Requisitos adicionales: la cuantizacion necesita los modulos `oQh v1` de oMLX y el borrador `ContextCopyOnlyDrafter` del proyecto de scripts; sin ellos el rendimiento reportado no es reproducible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntuacion reportada (970 preguntas) | Formato | Velocidad en M2 Pro 16 GB |
|---|---|---:|---|---:|---|---|
| `Muse-Glimmer-1.5-30B-oQh-V3-MLX` (este repo) | 27,85B | No disponible | Apache 2.0 | 865 (89,2%) | MLX safetensors | 13,9–14,0 t/s |
| `oracomputing` `Ora-3.1bpw` | No disponible | No disponible | No disponible | 865 (89,2%) | GGUF 10,74 GB | 8,6 t/s (DFlash-2 falla por OOM) |
| `oracomputing` `Ora-2.5bpw` | No disponible | No disponible | No disponible | 853 (87,9%) | GGUF 8,88 GB | 8,5–11,6 t/s |
| `magnitudedev` `IQ3_XXS` | No disponible | No disponible | No disponible | 843 (86,9%) | GGUF 10,51 GiB | 9,6 t/s |
| `PokeBench` `oQe-9.2G-MLX` (V1 del mismo autor) | 27,85B (base) | No disponible | Apache 2.0 | 779 (80,3%) | MLX `oQe` | ~14,8 t/s |

Las alternativas comparadas son otras cuantizaciones del mismo modelo base, no modelos distintos. No se dispone de comparativas frente a modelos de parametros similares con arquitectura o entrenamiento diferentes.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no el modelo oficial: el autor es PokeBench y el modelo base es de meta-models. El rendimiento descrito depende de una version concreta de oMLX con modulos nativos `oQh v1`; con otra version del runtime los pesos pueden no cargar o no reproducir los resultados.
- Todos los benchmarks son autoinformados por el autor, con 0 descargas y 0 likes en el repositorio en el momento de la consulta: no existe verificacion independiente.
- La precision reportada es del 99,2% frente a BF16 en un banco de 970 preguntas; el autor informa de cero diferencias estadisticamente significativas en los tres subconjuntos, pero la perdida de calidad en tareas fuera de ese banco no esta medida.
- La cuantizacion de 3 bits con rotaciones Hadamard no se ha estudiado aqui en tareas de contexto largo, tool calling extenso ni generacion creativa; solo hay un resultado reportado de BFCL-30 (28/30).
- Idiomas: no disponibles. Si el modelo base es principalmente ingles, el uso en castellano degradara, pero esta afirmacion no puede confirmarse con los datos aportados.
- Sesgos y alucinacion: no hay informacion especifica sobre el modelo base ni sobre los efectos de la cuantizacion en la tasa de alucinacion.
- Licencia Apache 2.0 en este repositorio; debe comprobarse que el modelo base `meta-models/Muse-Glimmer-1.5-30B` tambien lo sea, porque la model card del paquete no detalla condiciones de redistribucion.
- El repositorio no incluye scripts de despliegue: las instrucciones remiten a un proyecto externo (`VibeCodyH/glimmer15-16gb-mac`), lo que anade dependencias no versionadas a la reproducibilidad.
- El prompt de la model card solo muestra el inicio de los comandos de descarga; no hay documentacion completa de inferencia en el propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-oQh-V3-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de scripts y borrador: https://github.com/VibeCodyH/glimmer15-16gb-mac
- Release de oMLX citada: https://github.com/jundot/omlx/releases/tag/v0.8.10.dev1
- Variante previa V1: `PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX` (referenciada en la model card; no se proporciona URL)
