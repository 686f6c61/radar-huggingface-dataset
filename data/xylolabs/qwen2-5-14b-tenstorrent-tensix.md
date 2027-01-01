# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen2.5-14B empaquetada en tiles de Tensix para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El proyecto lo mantiene Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y distribuye los pesos en dos variantes: BFP4 (13,764 GB empaquetados) y BFP8 (17,161 GB empaquetados).

El modelo parte del checkpoint base de Qwen2.5-14B, por lo que es un modelo de completado de texto (no instruction-tuned) con 14.000 millones de parametros en arquitectura transformer densa. Su interes practico reside en que permite ejecutar un modelo de 14B en hardware NPU de Tenstorrent con cuantizacion en punto flotante de bloque (bfloat4_b y bfloat8_b), reduciendo el peso en memoria frente a BF16 y ofreciendo metricas de throughput y energia medidas sobre Blackhole p300c.

La relevancia actual es acotada pero clara: es una de las pocas distribuciones publicas de Qwen2.5-14B lista para el stack tt-metal/ttnn/tt-forge, con KL de 0,08835 (BFP4) y 0,00178 (BFP8) frente a BF16 y verificacion de coincidencia greedy 32/32 con transformers en 1, 2 y 4 chips. El repositorio acumula 15 descargas y 0 likes, lo que indica un uso muy minoritario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-14B), pesos empaquetados en tiles Tensix |
| Parametros totales | 14B (modelo base Qwen/Qwen2.5-14B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b en formato block-floating-point (BFP); resto en bf16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix; carpeta bfp4-packed y bfp8-packed; unpack a BF16 con tensix-bfp-gptq |

Detalle de carpetas:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---:|---:|
| bfp4-packed/ | MLP gate/up bfloat4_b; atencion y MLP down bfloat8_b; resto bf16 | 13,764 | 0,08835 |
| bfp8-packed/ | Atencion y MLP bfloat8_b; resto bf16 | 17,161 | 0,00178 |

El KL se calcula sobre 8.184 posiciones del conjunto de test de WikiText-2 y Wikipedia en coreano.

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: es una cuantizacion post-entrenamiento (formato block-floating-point, con nombres bfloat4_b y bfloat8_b) de Qwen2.5-14B, un transformer denso de tipo decoder-only. Xylolabs modifica los tensores de las capas de atencion y del MLP y los reempaqueta en tiles Tensix para que el runtime tt-metal/ttnn los consuma directamente, evitando conversiones en tiempo de ejecucion. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, que corresponden al modelo original de Qwen.

Como innovacion tecnica destaca la cuantizacion por bloques con precision mixta: en BFP4 se rebajan a 4 bits solo las proyecciones gate y up del MLP, mientras que atencion y down-projection se mantienen en 8 bits y el resto en bf16, lo que limita la degradacion a un KL de 0,08835. En BFP8 todas las proyecciones de atencion y MLP van a 8 bits con KL de 0,00178. La model card indica coincidencia greedy 32/32 con transformers sobre 1, 2 y 4 chips y un PCC minimo por capa >= 0,999977. El decode se traza de forma simple con MTP desactivado sobre TT-NN 0.83.0.

## Capacidades

- Generacion de texto y completado de contextos (es un modelo base, no instruction-tuned).
- Razonamiento, conocimiento general, matematicas y generacion de codigo heredados de Qwen2.5-14B; la model card no detalla tareas concretas ni resultados por tarea.
- Soporte multilingue limitado en la practica: la ficha declara solo `en`, aunque el calculo de KL incluye Wikipedia en coreano.
- Ejecucion en NPU Tenstorrent mediante tensix-runner, con kernels compilados (tensix-kernels v0.4.0) y trazado opcional.
- Integracion en el ecosistema oTensix bajo el nombre corto `qwen2.5-base:14b`.
- Soporte de paralelismo tensorial TP2 y TP4 con topologia `FABRIC_1D_RING` en configuraciones multichip.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada; al ser un modelo base, esas capacidades quedan fuera del alcance del paquete.

## Casos de uso

- Completado de texto en local sobre TT-QuietBox 2: el checkpoint base sirve para completar prompts cortos en hardware Blackhole sin GPU, usando `tensix-runner run ... "The capital of France is"` como prueba de humo.
- Evaluacion comparativa de precision y rendimiento en NPU: la pareja bfp4-packed y bfp8-packed permite medir el compromiso calidad-energia (0,08835 frente a 0,00178 de KL y 2,669 frente a 2,913 J/tok a 1 chip) en un mismo modelo.
- Prototipos de investigacion sobre cuantizacion BFP: el modelo sirve de referencia reproducible para estudiar precision mixta por capa con las 8.184 posiciones de WikiText-2 y Wikipedia en coreano.
- Inferencia energicamente acotada a escala de rack de laboratorio: con 75,4 W a 1 chip en bfp4, un TT-QuietBox 2 puede sostener un servicio interno de completado con 28,23 tok/s sostenidos a batch 1.
- Despliegue escalado en 4 chips: con TP4 en bfp4 se alcanzan 4.324,86 tok/s de prefill pp512 y 46,23 tok/s sostenidos de decode, adecuado para prellenar prompts largos en un servicio interno.
- Base para afinado posterior o unpack a BF16: la herramienta tensix-bfp-gptq permite recuperar pesos BF16 para comparar frente a transformers o para adaptador y evaluacion en GPU.
- Integracion en pipelines de generacion con trazas: la opcion `--trace` y los kernels desde tensix-kernels facilitan la depuracion de rendimiento por capa antes de pasar a produccion en Wormhole o Blackhole.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (limite de placa 180 W), batch 1, decode trazado simple con MTP desactivado, TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| bfp4-packed | 2 | 824,14 | 36,73 | 33,38 | 37,55 | 122,2 | 3,255 |
| bfp4-packed | 4 | 4.324,86 | 43,27 | 39,12 | 46,23 | 219,1 | 4,739 |
| bfp8-packed | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |
| bfp8-packed | 2 | 819,49 | 32,93 | 30,16 | 33,65 | 127,3 | 3,783 |
| bfp8-packed | 4 | 3.697,36 | 42,02 | 37,83 | 42,92 | 225,4 | 5,252 |

Metrica de calidad: KL medio frente a BF16 de 0,08835 para bfp4-packed y 0,00178 para bfp8-packed, sobre 8.184 posiciones. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (medido en TT-QuietBox 2, p300c con limite de placa de 180 W) y Wormhole, segun la model card.
- Huella en disco: 27,8 GB de repositorio completo; solo bfp4-packed ocupa 13,764 GB empaquetados y bfp8-packed 17,161 GB empaquetados.
- VRAM en GPU: no aplica directamente; el paquete esta empaquetado en tiles Tensix y requiere unpack a BF16 para usarse en GPU, lo que implicaria del orden de 28 GB en BF16 (estimacion, no dato publicado).
- Cabe en consumer GPU: no disponible; no se documenta despliegue en RTX 4090 ni similares.
- Despliegue: tensix-runner (v0.4.0 de tensix-kernels), oTensix (nombre `qwen2.5-base:14b`), y unpack a BF16 con tensix-bfp-gptq. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Escalado: 1, 2 y 4 chips; TP2 y TP4 usan topologia `FABRIC_1D_RING`.
- Latencia y throughput: ver tabla de benchmarks (28,23 tok/s sostenidos a 1 chip en bfp4; 46,23 tok/s en 4 chips; prefill pp512 de 2.151,12 tok/s en 1 chip y 4.324,86 en 4 chips).
- Nota de rendimiento de 2 chips en prefill: los valores publicados (824,14 y 819,49 tok/s) son inferiores a los de 1 chip (2.151,12 y 2.144,01 tok/s); se reproduce el dato tal cual aparece en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix | 14B | no disponible | BFP4/BFP8 en tiles Tensix | 46,23 tok/s sostenidos y 4.324,86 tok/s de prefill pp512 con 4 chips Blackhole (bfp4) | Apache 2.0 | Hugging Face, 15 descargas |
| Qwen/Qwen2.5-14B | 14B | no disponible | BF16 original | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF/AWQ de Qwen2.5-14B | 14B | no disponible | GGUF, AWQ | no disponible | segun el proyecto derivado | no disponible en esta ficha |
| Modelos en NPU Tenstorrent de rango similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica diferencia documentada y medible frente al modelo base es el formato de pesos y el hardware objetivo; no hay comparativa de calidad de tareas publicada.

## Limitaciones y advertencias

- Es un modelo base (text completion), no instruido: no garantiza seguimiento de instrucciones ni formato de chat coherente sin adaptacion o afinado.
- Cobertura de idiomas declarada solo en ingles; el uso en castellano o en otros idiomas no esta validado en la ficha.
- El paquete esta ligado a hardware Tenstorrent: no es un checkpoint ejecutable directamente en vLLM, llama.cpp u Ollama.
- La cuantizacion BFP4 introduce un KL de 0,08835 frente a BF16, apreciable en tareas generativas largas; para tareas sensibles conviene bfp8-packed (KL de 0,00178).
- Las metricas se reportan a batch 1 con decode trazado simple y MTP desactivado; el rendimiento con batches mayores o con otras versiones de TT-NN no esta documentado.
- La primera ejecucion compila los kernels y tardara mas de lo habitual; las cifras dependen de la version de tensix-kernels (v0.4.0) y de TT-NN (0.83.0).
- La licencia Apache 2.0 se hereda de Qwen2.5; las modificaciones constan en el fichero NOTICE. Es un proyecto comunitario no afiliado ni respaldado por Tenstorrent Inc., y su nombre usa marcas registradas de dicha empresa.
- Riesgo de alucinacion: no se documenta ninguna evaluacion al respecto en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Muy baja traccion comunitaria (15 descargas, 0 likes) y soporte limitado a la documentacion del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Benchmarks detallados: BENCHMARKS.md y LICENSE/NOTICE en el repositorio de Hugging Face
