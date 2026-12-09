# teejer/ERNIE-5.5-Flash-Preview-MLX-mixed-4-8

## Resumen

ERNIE-5.5-Flash-Preview-MLX-mixed-4-8 es una conversion a formato MLX del modelo baidu/ERNIE-5.5-Flash-Preview, publicada por el usuario teejer para su ejecucion en Apple Silicon. Se trata de un modelo de lenguaje de arquitectura MoE (mezcla de expertos) con 294.541 millones de parametros totales y 14.000 millones activos por token, disenado por Baidu. Esta version concreta aplica cuantizacion mixta: 8 bits (mxfp8, grupo 32) para proyecciones de atencion, proyecciones latentes de MoE, expertos compartidos y capas densas, y 4 bits (mxfp4, grupo 32) unicamente para los 512 expertos enrutados (126 tensores `ffn.switch_mlp.*`).

El modelo base incorpora 43 capas (1 densa y 42 MoE), tamano oculto de 4096, 37 capas de atencion HCA y 6 MLA-DSA con 64 cabezas, 512 expertos enrutados con top-10 mas 1 experto compartido, vocabulario de 201.216 tokens y una ventana de contexto de 1 millon de tokens. Ademas incluye la cabeza borrador DSpark para decodificacion especulativa (MTP), lo que permite acelerar la generacion en el hardware objetivo.

Su relevancia radica en que hace viable en equipos Apple Silicon de gran memoria (como un M3 Ultra de 512 GB) un modelo de casi 300.000 millones de parametros con contexto de 1M, mediante un empaquetado de 145 GiB en 45 shards de safetensors y un plugin especifico para mlx-serve. Es una pieza pensada para inferencia local de alta capacidad, no para despliegue en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (1 capa densa + 42 MoE), atencion hibrida 37 HCA + 6 MLA-DSA, 64 cabezas |
| Parametros totales | 294.541.289.030 (~294,5 B) |
| Parametros activos | 14 B (top-10 de 512 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Mixta: mxfp8 8-bit grupo 32 (atencion, proyecciones latentes MoE, expertos compartidos, capas densas) y mxfp4 4-bit grupo 32 (expertos enrutados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 45 shards, 145 GiB (164 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 43 capas en total, de las cuales una es densa y 42 son MoE con 512 expertos enrutados (top-10 por token) mas un experto compartido. El tamano oculto es 4096, con 64 cabezas de atencion, y combina dos mecanismos de atencion: 37 capas HCA y 6 capas MLA-DSA. El vocabulario alcanza 201.216 tokens y el contexto maximo es de 1 millon de tokens. Incluye una cabeza borrador DSpark orientada a decodificacion especulativa (multi-token prediction), que en esta conversion se conserva junto con el tokenizer.

Esta version MLX no reentrena ni modifica el modelo: solo cuantiza los pesos a formatos afines mxfp8 y mxfp4 con grupo 32, manteniendo el resto sin cambios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; la model card remite a la del modelo base para arquitectura y evaluacion.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 1 millon de tokens.
- Razonamiento y generacion de codigo (la model card reporta 35 tok/s en decodificacion de codigo con MTP en M3 Ultra).
- Decodificacion especulativa mediante la cabeza DSpark (MTP), que acelera la generacion.
- Soporte de peticiones concurrentes con batching (tres peticiones de 120 tokens escalan a 2,2x).
- Capacidades multilingues: no disponible en detalle; el vocabulario de 201.216 tokens sugiere cobertura amplia, pero no se especifican idiomas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo puede generar y completar codigo en un Mac Studio o Mac Pro con M3 Ultra de 512 GB, aprovechando el MTP para alcanzar unos 35 tok/s en tareas de codigo.
- Analisis de documentos largos: con 1M de tokens de contexto, permite procesar libros tecnicos, expedientes o repositorios completos en una sola pasada sin troceado.
- Prototipado de agentes de razonamiento multi-paso: el contexto extendido y la decodificacion especulativa permiten mantener cadenas de razonamiento largas con latencia contenida en hardware local.
- Servicio de inferencia privado: al ejecutarse integramente en el equipo, es adecuado para entornos donde los datos no pueden salir a la nube (sanidad, legal, defensa).
- Investigacion en cuantizacion y MLX: sirve como banco de pruebas para evaluar el equilibrio entre mxfp8 y mxfp4 en modelos MoE de gran tamano.
- Generacion de resumenes y extraccion de informacion sobre corpus extensos: el contexto de 1M y el vocabulario amplio facilitan tareas de recuperacion y sintesis sobre documentacion tecnica.
- Batching de peticiones concurrentes: con el batching de mlx-serve se pueden atender varias solicitudes simultaneas (2,2x con tres peticiones de 120 tokens), util para demos o equipos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia en un M3 Ultra de 512 GB con decodificacion greedy:

| Metrica | Valor |
|---|---|
| Decodificacion (greedy) | 13,4-13,7 tok/s |
| Prefill a 9k tokens | 263 tok/s |
| Decodificacion en codigo con MTP | 35 tok/s |
| Decodificacion con muestreo y MTP | 43 tok/s |
| Batching (3 peticiones de 120 tokens) | 2,2x |

## Requisitos de hardware

- VRAM/ memoria unificada: el pack ocupa 145 GiB (164 GB) en disco; la cache KV no esta incluida y anade consumo adicional segun la longitud de contexto.
- GPU recomendadas: Apple Silicon de gran memoria; las mediciones se hicieron en un M3 Ultra de 512 GB.
- Cabe en GPU de consumo: no en tarjetas convencionales de 24-48 GB; requiere memoria unificada de al menos ~192 GB para el pack mas cache.
- Opciones de despliegue: mlx-serve con el plugin `ernie55` (comando `mlx-serve --model <repo> --mtp --warmup-full`); requiere el ABI de prefill por lotes de mlx-serve#1623 y la correccion del round-ladder de mlx-serve#1583.
- Latencia y throughput: 13,4-13,7 tok/s en decodificacion greedy, 263 tok/s de prefill a 9k tokens, hasta 43 tok/s con MTP y muestreo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de calidad ni comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo derivado y cuantizado: la cuantizacion mixta 4/8 bits puede degradar la calidad respecto al modelo base en tareas sensibles.
- La cache KV no forma parte del pack; el consumo de memoria crece con el contexto y puede superar la memoria disponible en contextos muy largos.
- El soporte de serving es experimental: el plugin esta en estado draft y depende de PRs y correcciones no fusionadas de mlx-serve.
- Solo se ejecuta en Apple Silicon mediante MLX; no es compatible con vLLM, TGI o llama.cpp.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los riesgos habituales de los modelos de lenguaje de gran escala.
- Licencia Apache-2.0 aplicable a los pesos de ERNIE 5.5 Flash Preview; ERNIE 5.5 Flash Base queda bajo su propia licencia.
- El modelo base es una version "Preview", sujeta a cambios y sin garantias de estabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/teejer/ERNIE-5.5-Flash-Preview-MLX-mixed-4-8
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Plugin CommunityServe: https://github.com/CommunityServe/plugins/pull/79
- ABI de prefill por lotes: https://github.com/ddalcu/mlx-serve/pull/1623
- Correccion round-ladder: https://github.com/ddalcu/mlx-serve/issues/1583
