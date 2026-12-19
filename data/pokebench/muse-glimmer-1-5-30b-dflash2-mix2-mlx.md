# PokeBench/Muse-Glimmer-1.5-30B-DFlash2-Mix2-MLX

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-Mix2-MLX es un *drafter* de decodificacion especulativa (speculative decoding) en formato MLX, publicado por PokeBench. No es un modelo de lenguaje completo, sino un modelo auxiliar de tipo DFlash-2 que se acopla a un modelo objetivo (`PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX`) para proponer tokens candidatos que el modelo grande verifica en paralelo, acelerando la generacion autoregresiva.

El modelo deriva del drafter QAT oficial de Meta, `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`, y ha sido convertido a MLX con una mezcla de cuantizaciones (4 bits bit-exacto para las proyecciones de atencion, 4 bits y 2 bits con `oQe` para las proyecciones MLP) para reducir el peso a 1,11 GiB. Su relevancia radica en que permite ejecutar un modelo de 30B en Macs Apple Silicon de 16 GB de memoria unificada (por ejemplo, un M2 Pro), manteniendo el drafter dentro del limite de Metal de macOS sin necesidad de `sudo`.

El repositorio ocupa 1,2 GB, usa la libreria `mlx` y se distribuye bajo licencia Apache 2.0. No se dispone de informacion sobre el pipeline ni sobre los idiomas soportados por el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash-2 (5 capas, con proyecciones de atencion y MLP; arquitectura base del modelo objetivo etiquetada como qwen3) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el drafter; la ventana de borrador configurada en oMLX es de 512 tokens (`dflash_draft_window_size: 512`) |
| Tipos de cuantizacion | 4 bits bit-exacto (`gs=128`) en `fc` y las 20 proyecciones `self_attn`; 4 bits `oQe` (`gs=128`) en 10 matrices de convolucion agrupada `kernel_projection` y `hidden_projection`; 2 bits `oQe` (`gs=64`) en 15 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`); BF16 sin cuantizar en los codebooks del selector de candidatos |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El drafter consta de 5 capas con proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`), mas matrices de convolucion agrupada (`kernel_projection`, `hidden_projection`) y un selector de candidatos con codebooks de predecesor y sucesor. La cuantizacion replica bit a bit el esquema QAT 4-bit de Meta (`fractional_q4`, `gs=128`) en las proyecciones de atencion, con un RMSE de 2,1e-5 frente al empaquetado afin de MLX. Las proyecciones MLP se cuantizan a 2 bits con `oQe` (minimos cuadrados), lo que ahorra 416 MiB respecto a 4 bits completos, y las convoluciones agrupadas a 4 bits `oQe`, ahorrando 157 MiB frente a BF16. Los codebooks del selector de candidatos se mantienen en BF16 para que el selector fusionado de Metal de oMLX (`fused_select_eligible=True`) siga activo en un unico lanzamiento.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO. El modelo es una conversion y recuantizacion del drafter QAT oficial de Meta, no un entrenamiento nuevo. La innovacion tecnica principal es la mezcla de precisiones (`Mix2`) que reduce el peso a 1,11 GiB con una penalizacion nula de aceptacion segun el autor, y que en un M2 Pro de 16 GB supero en velocidad de decodificacion, tasa de aceptacion y margen de memoria en prefill de 5K tanto a la conversion MLX completa en 4 bits (1,55 GiB) como a la variante `Mix3` con MLP en 3 bits (1,28 GiB).

## Capacidades

- Decodificacion especulativa: propone bloques de tokens candidatos (`dflash_block_size: 8`) que el modelo objetivo verifica en paralelo.
- Modo de verificacion `dflash` con ventana de borrador de 512 tokens.
- Selector de candidatos fusionado en Metal (`fused_select_eligible=True`) gracias a mantener los codebooks en BF16.
- Integracion con oMLX v0.8.7 o superior mediante `model_settings.json` (version 4) con `dflash_enabled: true`.
- No es un modelo de generacion autonomo: no se le atribuyen capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues por si mismo.
- No se dispone de informacion sobre capacidades especiales adicionales (modo thinking, audio, etc.).

## Casos de uso

- Aceleracion de inferencia local en Mac de 16 GB: el drafter se empareja con el modelo objetivo `Muse-Glimmer-1.5-30B-oQe-9.2G-MLX` (9,26 GiB) para cargar un total de 11,02 GB dentro del limite de Metal de 12.124 MiB de macOS, sin `sudo` ni OOM, alcanzando 22,1-34,0 tok/s en un M2 Pro de 16 GB.
- Asistentes de codigo en portatil: la decodificacion especulativa con 79,5-93,2% de aceptacion y 4,06-6,33 tokens por ciclo reduce la latencia percibida en tareas de autocompletado y generacion de codigo sobre un modelo de 30B en hardware de consumo.
- Chat interactivo de baja latencia: el prefill en frio de 5K tokens a 80,1 t/s permite manejar conversaciones multi-turno con prompts largos en un Mac de 16 GB.
- Despliegue con oMLX: el flujo de instalacion con `hf download` y los scripts `setup-omlx.sh` y `serve.sh` permiten levantar un servidor local de inferencia con decodificacion especulativa activada por configuracion.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta una comparativa entre `Mix2`, `Mix3` y 4 bits completos, util para investigar el compromiso entre tamano, tasa de aceptacion y memoria.
- Prototipado en investigacion de speculative decoding: sirve como caso de estudio de conversion bit-exacta de pesos QAT de Meta a MLX y de cuantizacion por minimos cuadrados (`oQe`) en proyecciones MLP.
- Integracion en pipelines de generacion por lotes en Apple Silicon: al mantener el drafter dentro del limite de memoria de Metal, se pueden ejecutar sesiones concurrentes o prompts largos sin reconfigurar el sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son mediciones de inferencia en un Apple M2 Pro de 16 GB:

| Metrica | Valor |
|---|---|
| Peso del drafter | 1,11 GiB (1.134 MiB) |
| Peso del modelo objetivo | 9,26 GiB |
| Carga total | 11,02 GB |
| Limite de Metal en macOS | 12.124 MiB |
| Prefill en frio (5K) | 80,1 t/s |
| Velocidad de decodificacion | 22,1-34,0 tok/s |
| Tasa de aceptacion | 79,5-93,2% |
| Tokens por ciclo | 4,06-6,33 tok/cycle |
| RMSE frente al QAT de Meta | 2,1e-5 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,11 GiB para el drafter; 11,02 GB en total junto con el modelo objetivo `Muse-Glimmer-1.5-30B-oQe-9.2G-MLX`.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (validado en Apple M2 Pro de 16 GB). No se dispone de datos para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 16 GB; no se dispone de informacion para GPUs de consumo de NVIDIA o AMD.
- Opciones de despliegue: oMLX v0.8.7 o superior (unica opcion documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 80,1 t/s de prefill en frio de 5K tokens y 22,1-34,0 tok/s de decodificacion en Apple M2 Pro de 16 GB.
- Requiere macOS con el limite de Metal por defecto (12.124 MiB) y no necesita `sudo`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PokeBench/Muse-Glimmer-1.5-30B-DFlash2-Mix2-MLX | Drafter DFlash-2 MLX | 1,11 GiB | Ventana de borrador 512 tokens | 22,1-34,0 tok/s, 79,5-93,2% aceptacion (M2 Pro 16 GB) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Conversion MLX completa en 4 bits del drafter | Drafter MLX | 1,55 GiB | No disponible | Inferior en velocidad, aceptacion y margen de memoria segun el autor | Apache 2.0 (upstream) | No disponible |
| Variante Mix3 (MLP en 3 bits) | Drafter MLX | 1,28 GiB | No disponible | Inferior en velocidad, aceptacion y margen de memoria segun el autor | Apache 2.0 (upstream) | No disponible |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | Drafter QAT oficial | 1,75 GB (GGUF 1,88 GB) | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros drafters de decodificacion especulativa comparables en formato MLX.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX` y oMLX v0.8.7 o superior; sin ellos no puede generar texto.
- Solo esta validado en Apple Silicon de 16 GB (M2 Pro); no hay datos de rendimiento en otras plataformas.
- La cuantizacion a 2 bits de las proyecciones MLP introduce aproximacion (aunque el autor reporta cero penalizacion de aceptacion); no se dispone de evaluaciones independientes que lo confirmen.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo objetivo.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- La fecha de creacion (2026-12-19) y el modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` no se han podido verificar de forma independiente en la informacion proporcionada.
- Licencia Apache 2.0 con un archivo adicional `USAGE_POLICY.md`; conviene revisar dicho documento antes de un uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-DFlash2-Mix2-MLX
- Modelo objetivo: https://huggingface.co/PokeBench/Muse-Glimmer-1.5-30B-oQe-9.2G-MLX
- Modelo base (drafter QAT de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- oMLX v0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
