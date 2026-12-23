# qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4

## Resumen

`Qwen3.8-27B-DSpine-b16-QWP_4` es un modelo borrador (drafter) para decodificacion especulativa, cuantizado en 4 bits por el usuario qwegnai a partir de `tencent/Qwen3.8-27B-DSpine-b16`. Se distribuye en el formato propietario QWP1 de Qwegn, pensado para ejecutarse de forma nativa en Apple Silicon (M1-M6) mediante Metal 4, y se empareja con el modelo objetivo `qwegnai/Qwen3.8-27B-QWP_4` para decodificacion especulativa por bloques con paridad bit-exacta.

El modelo emplea una arquitectura `DSpineDraftModel` de 5 capas con atencion causal por bloques (`block_size = 16`), 5120 dimensiones ocultas, 17408 de capa intermedia, GQA con 32 cabezas Q y 8 KV, y un vocabulario de 248.320 tokens. Su funcion no es generar respuestas finales, sino proponer borradores de hasta 16 tokens que el modelo objetivo verifica, acelerando la decodificacion.

Es relevante porque el pack ocupa solo 1,46 GiB y, segun las mediciones del autor en un Apple M5 Max, eleva el throughput emparejado de 24,20 a 58,39 tok/s (pico de 161,8 tok/s) con una tasa de aceptacion del 62,2% y una latencia por paso de 56 ms. No es un archivo `safetensors`, `GGUF` ni `MLX`: solo carga en Qwegn v0.56.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpineDraftModel (qwen3), 5 capas, atencion causal por bloques, block_size = 16 |
| Parametros totales | no disponible (pack de 1,46 GiB en 4 bits; 67 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 8.192 tokens para el drafter; max_position_embeddings = 262.144 |
| Tipos de cuantizacion | Tile16_W4A8_G64 RTN (INT4 afin, grupo 64, clip_search = false); 36 proyecciones w4a8_g64 y 31 tensores BF16 |
| Idiomas soportados | no disponible (hereda la tokenizacion del modelo objetivo) |
| Licencia | Apache-2.0 |
| Formato de pesos | QWP1 (`model.qwp` + `manifest.json`); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El drafter es un transformer de 5 capas con atencion causal por bloques de tamano 16, 5120 dimensiones ocultas, 17408 de capa intermedia y GQA con 32 cabezas de consulta y 8 de clave-valor. Incluye un puente de codigo de prefijo seleccionado y una cola de refinamiento en serie con topK = 16, y propone borradores de B = 2 a 16 bloques para `Qwen3.8-27B`. La cuantizacion aplicada es Tile16_W4A8_G64 RTN pura en base estandar, con 36 proyecciones en INT4 de grupo 64 y 31 tensores en BF16 (libro de codigos de prefijo seleccionado, pesos del puente y normalizaciones).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base `tencent/Qwen3.8-27B-DSpine-b16` fue desarrollado por Tencent y cuantizado por QwegnAI; no se documentan innovaciones de entrenamiento propias del drafter en la informacion proporcionada.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa por bloques (hasta 16 bloques propuestos por paso).
- Verificacion bit-exacta contra el modelo objetivo en modo greedy (paridad confirmada con hash `f02cfbdbfe153899`).
- Refinamiento en serie con topK = 16 sobre el prefijo seleccionado.
- Soporte de ventana deslizante de 8.192 tokens para el drafter.
- Integracion con servidores OpenAI, Anthropic y Ollama a traves de Qwegn (`qwg serve`).
- No es un modelo de proposito general: no genera respuestas finales, no tiene modo thinking, vision ni audio propios, y no realiza tool calling ni razonamiento multi-paso por si mismo.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo y de su tokenizador).

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: emparejado con `Qwen3.8-27B-QWP_4` mediante `qwg serve --mtp-backend dspine`, reduce la latencia por paso de 119 ms a 56 ms y multiplica por 2,41 el throughput en un M5 Max.
- Despliegue de servidores compatibles con OpenAI o Anthropic en macOS: el drafter se integra en el servidor de Qwegn y acelera la generacion sin cambiar la API expuesta al cliente.
- REPL interactivo de desarrollo: con `qwg repl --mtp-drafts 7` se obtiene generacion de texto interactiva con menor tiempo de espera por token en tareas de programacion y escritura.
- Evaluacion de decodificacion especulativa en investigacion: el pack permite reproducir experimentos de acceptance rate (62,2% medido) y comparar configuraciones de cuantizacion (HQ4_G32 frente a Tile16_W4A8_G64) con paridad bit-exacta.
- Prototipado de pipelines de generacion de codigo en local: al reducir el footprint en 0,87 GiB respecto a la configuracion previa, libera memoria unificada para el modelo objetivo y el contexto KV.
- Pruebas de regresion de inferencia: la paridad bit-exacta frente a la generacion serie permite validar cambios en kernels Metal 4 sin alterar las salidas.

## Benchmarks y rendimiento

Mediciones del autor en un Apple M5 Max (Mac17,6, CPU de 18 nucleos, GPU Apple10 NAX de 40 nucleos, 128 GB de memoria unificada, 585 GB/s de DRAM), con contexto de 2K, temperatura 0, KV en q4 y `--no-load-vision`:

| Metrica | HQ4_G32 previo | Tile16_W4A8_G64 (este pack) | Ganancia |
|---|---|---|---|
| Throughput emparejado (2K) | 24,20 tok/s | 58,39 tok/s (pico 161,8 tok/s) | +141,3% (2,41x) |
| Tasa de aceptacion | 52,4% | 62,2% | +9,8 pp |
| Latencia paso draft + verify | 119 ms/paso | 56 ms/paso | -52,9% |
| Delta de huella | linea base | -0,87 GiB | menor uso de UMA |
| Paridad greedy vs objetivo serie | — | bit-exacta (sha=f02cfbdbfe153899) | 0 allocs en regimen estable |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 1,46 GiB para el pack del drafter, que se suma a los 17,47 GiB del pack objetivo `Qwen3.8-27B-QWP_4` en memoria unificada.
- GPU recomendadas: Apple Silicon M1-M6; los kernels INT8 NAX de Metal 4 requieren Apple10 (M5 o superior).
- Solo funciona en Apple Silicon con macOS 26.2 o superior recomendado; no hay soporte para GPU NVIDIA, AMD ni CPU x86 en la informacion disponible.
- Opciones de despliegue: exclusivamente Qwegn v0.56.0 o superior (`qwg serve`, `qwg repl`, `qwg pull`); no es compatible con vLLM, llama.cpp, Ollama nativo, TGI ni MLX (Ollama solo como API expuesta por Qwegn).
- Latencia y throughput: 56 ms por paso draft + verify y 58,39 tok/s emparejados en M5 Max con contexto de 2K; variaran segun chip, memoria y temperaturas.

## Comparativa con modelos similares

No se dispone de datos publicos de otros drafters comparables en la informacion proporcionada. La unica comparacion disponible es interna del propio autor, entre la configuracion previa HQ4_G32 y este pack Tile16_W4A8_G64 (ver tabla de benchmarks). No hay datos de parametros totales del drafter ni de alternativas como EAGLE, Medusa o drafters MLX, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo `Qwen3.8-27B-QWP_4` no genera respuestas utiles.
- Formato propietario QWP1: no carga en safetensors, GGUF, MLX ni en herramientas estandar de inferencia.
- Dependencia de version: requiere Qwegn v0.56.0 o superior con kernels Tile16_W4A8_G64; versiones anteriores no lo soportan.
- Plataforma restringida a Apple Silicon con macOS 26.2 o superior; sin soporte documentado en otros sistemas.
- Ventana del drafter limitada a 8.192 tokens, inferior al contexto del modelo objetivo (262.144); no dispone de sidecar LSA.
- Rendimiento medido en un unico equipo (M5 Max de 128 GB) y con contexto de 2K; puede degradarse con otros chips, contextos largos o carga termica.
- Riesgo de alucinacion: no aplica directamente al drafter, pero los borradores rechazados por el verificador pueden reducir la tasa de aceptacion en dominios muy especializados.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar tambien los terminos del modelo objetivo para uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del drafter.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Modelo objetivo emparejado: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
- Repositorio Qwegn: https://github.com/qwegnai/qwegn
