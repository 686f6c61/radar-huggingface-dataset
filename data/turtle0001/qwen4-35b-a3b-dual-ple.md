# turtle0001/Qwen4-35B-A3B-Dual-PLE

## Resumen

Qwen4-35B-A3B-Dual-PLE es un adaptador de alineacion (un MLP SwiGLU de 15 millones de parametros) publicado por el usuario turtle0001 que se acopla sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts de 35 000 millones de parametros totales y unos 3 000 millones activos. El adaptador inyecta una segunda tabla de embeddings por capa ("PLE", per-layer embeddings) proyectada desde el modelo Qwen/Qwen3.8-Flash-Next, y aprende a mezclarla con la senal nativa del modelo base mediante una compuerta coseno en el espacio de la matriz de valores (`W_v`).

El problema que resuelve es la perdida de informacion al injertar embeddings de un modelo mas pequeno en uno mas grande: la mezcla se regula con un coeficiente `alpha_v` (0,75 por defecto) y un umbral de similitud coseno (`cos_min`, 0,35 por defecto) que suprime el ruido de colisiones de hash. El repositorio no contiene pesos completos del modelo, sino unicamente el fichero del alineador (`dual_ple_swiglu_15m_v3_s100.safetensors` / `.bin`, ~0,2 GB) y las instrucciones y forks necesarios para ejecutarlo con `llama.cpp` o con el motor Basalt.

Su relevancia practica es que permite experimentar con una modificacion de arquitectura sobre un MoE de 35B en hardware de consumo (16 GB de VRAM con cuantizacion Q8_0 de KV cache y offload selectivo de expertos a CPU), sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen4-35B-A3B) con adaptador SwiGLU Dual-PLE de 15M parametros |
| Parametros totales | 35B (modelo base) + ~15M (alineador Dual-PLE) |
| Parametros activos | ~3B (modelo base, segun la nomenclatura A3B) |
| Longitud de contexto | 32 768 tokens (configuracion de ejemplo en la model card) |
| Tipos de cuantizacion | Q8_0 para KV cache (`-ctk q8_0 -ctv q8_0`); cuantizaciones GGUF arbitrarias para el modelo base; tabla PLE secundaria en Q8_0 (40,53 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y .bin (alineador); GGUF (modelo base y tabla PLE); .basalt (pack para motor Basalt) |

## Arquitectura y entrenamiento

El componente publicado es un MLP SwiGLU de 15 millones de parametros (`dual_ple_swiglu_15m_v3_s100`) que actua como alineador entre la representacion de embeddings por capa del modelo base Qwen4-35B-A3B y una tabla PLE secundaria proyectada desde Qwen3.8-Flash-Next, almacenada en el fichero `qwen4-ple-graft-00002-of-00002.gguf` (40,53 GiB, cuantizacion Q8_0). En tiempo de inferencia, la salida del alineador se mezcla con la senal nativa del modelo base con un factor `alpha_v` (0,75 por defecto) y se filtra mediante una compuerta de similitud coseno en el espacio `W_v` con umbral `cos_min` (0,35 por defecto), pensada para suprimir ruido por colisiones de hash en la tabla injertada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el alineador fue entrenado (sufijo `s100` en el nombre del fichero) pero no detalla el procedimiento. La tabla PLE secundaria se lee de forma perezosa via `mmap` con `MADV_RANDOM`, por lo que no se carga completa en VRAM ni en RAM del sistema.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Ejecucion como servidor compatible con la API OpenAI de `llama-server` (`/v1/chat/completions`).
- Modo interactivo de linea de comandos mediante `llama-cli`.
- Control en tiempo de ejecucion del grado de mezcla Dual-PLE (`DUAL_PLE_ALPHA_V`), de la compuerta coseno (`DUAL_PLE_WV_COS_GATE`, `DUAL_PLE_COS_MIN`) y desactivacion completa para pruebas A/B (`DUAL_PLE_DISABLE`, solo en Basalt).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre injerto de embeddings entre modelos: el adaptador permite comparar el comportamiento de Qwen4-35B-A3B con y sin la tabla PLE secundaria de Qwen3.8-Flash-Next variando `alpha_v` entre 0,0 y 1,0, lo que facilita estudios de ablacion reproducibles.
- Pruebas A/B en produccion interna: con `DUAL_PLE_DISABLE=1` en Basalt se puede conmutar entre el modelo stock y la variante Dual-PLE sin cambiar el resto del stack, util para validar si la senal adicional mejora tareas concretas.
- Despliegue en estacion de trabajo con 16 GB de VRAM: la configuracion de ejemplo de `llama-server` con `-ngl 99`, KV cache Q8_0, `--lazy-mode on` y offload de expertos de las capas 20-39 a CPU permite servir el MoE de 35B en una RTX 30/40/50 con contexto de 32K.
- Servidor local compatible con OpenAI: `llama-server` expone `/v1/chat/completions`, por lo que puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Experimentacion con cuantizacion y offload: el flag `-ot 'per_layer_token_embd=CPU,blk\.[2-3][0-9]\.ffn_.*_exps\.=CPU'` permite medir el impacto de mover la tabla PLE y los expertos de capas altas a CPU sobre latencia y calidad.
- Evaluacion de mecanismos de compuerta: los parametros `DUAL_PLE_WV_COS_GATE` y `DUAL_PLE_COS_MIN` permiten estudiar como varia la perplejidad al activar o desactivar el filtrado por similitud coseno en el espacio `W_v`.
- Integracion en pipelines de investigacion con Basalt: el script `dual_ple_attach.py` empaqueta modelo base, tabla PLE y alineador en un unico fichero `.basalt`, lo que simplifica la distribucion de artefactos reproducibles entre miembros de un equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card proporciona flags orientados a 16 GB de VRAM (`-ngl 99 -ctk q8_0 -ctv q8_0 -fa on --lazy-mode on` con offload de expertos de capas 20-39 a CPU). No se indica una cifra exacta de VRAM minima o recomendada.
- La tabla PLE secundaria ocupa 40,53 GiB en Q8_0, pero se lee de forma perezosa via `mmap` (`MADV_RANDOM`), por lo que no requiere cargarse completa en VRAM ni en RAM.
- GPU recomendadas: el binario de `llama.cpp` publicado esta compilado para Linux x64 con CUDA 13 y dirigido a RTX 30/40/50; el binario de Basalt esta compilado para `sm_120` (RTX 50 series).
- Cabe en GPU de consumo: si, segun la configuracion de ejemplo para 16 GB de VRAM con offload parcial a CPU.
- Opciones de despliegue: `llama.cpp` (fork `marekoth/Qwen4-Dual-PLE-llama.cpp`, release `dual-ple-v1.0`) y Basalt (fork `marekoth/Qwen4-Dual-PLE-Basalt`, release `dual-ple-v1.0`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Dual-PLE (este) | 35B totales / ~3B activos + 15M alineador | 32 768 (config. de ejemplo) | Apache 2.0 | Requiere modelo base Qwen4-35B-A3B y tabla PLE secundaria de 40,53 GiB |
| Qwen4-35B-A3B (stock) | 35B totales / ~3B activos | no disponible | Apache 2.0 (segun el repo) | Modelo base sin la modificacion Dual-PLE; se obtiene poniendo `DUAL_PLE_ALPHA_V=0.0` |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Origen de la tabla PLE secundaria proyectada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo autonomo: requiere descargar por separado el modelo base Qwen4-35B-A3B, la tabla PLE secundaria `qwen4-ple-graft-00002-of-00002.gguf` (40,53 GiB) y uno de los dos forks (llama.cpp o Basalt). Sin esos artefactos el alineador de 15M no es funcional.
- Los binarios publicados estan compilados para Linux x64: `llama.cpp` con CUDA 13 (RTX 30/40/50) y Basalt con `sm_120` (RTX 50 series). No se mencionan builds para Windows, macOS ni otras arquitecturas.
- En `llama.cpp`, `DUAL_PLE_ALPHA_V` vale 0,0 si no se define, lo que equivale al modelo stock; es necesario exportar explicitamente las variables de entorno para activar Dual-PLE.
- `DUAL_PLE_DISABLE` solo esta disponible en Basalt, no en `llama.cpp`.
- El autor no documenta sesgos conocidos, tasas de alucinacion, idiomas soportados ni evaluaciones de calidad; no hay benchmarks publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado informacion sobre validacion externa del adaptador.
- La licencia Apache 2.0 se declara en el repositorio, pero no se detallan las condiciones de los artefactos derivados (tabla PLE secundaria, forks de llama.cpp y Basalt) que deben descargarse de otros repositorios.
- El contexto de 32 768 tokens aparece unicamente como ejemplo de configuracion en la model card; no se confirma como limite maximo del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turtle0001/Qwen4-35B-A3B-Dual-PLE
- Repo principal / informe tecnico: https://github.com/marekoth/qwen4-dual-ple
- Fork de llama.cpp y releases: https://github.com/marekoth/Qwen4-Dual-PLE-llama.cpp/releases/tag/dual-ple-v1.0
- Fork de Basalt y releases: https://github.com/marekoth/Qwen4-Dual-PLE-Basalt/releases/tag/dual-ple-v1.0
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen/Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
