# philbert440/DeepSeek-V4.1-Flash-1214-EXL3-franken-v100

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-franken-v100 es una cuantizacion EXL3 calibrada de terceros del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario philbert440. No es un modelo nuevo ni un reentrenamiento: es un empaquetado orientado a servir el modelo original en 8x Tesla V100-32GB (256 GiB de HBM2 Volta, paralelismo PP2xTP4), una plataforma sin soporte nativo de FP8 ni de las instrucciones tensor core modernas.

La particularidad tecnica es que los 40 expertos enrutados (routed experts) de la arquitectura MoE han sido ensamblados byte a byte desde tres packs EXL3 ya calibrados por otros autores (Tech2wild, nixlab y diffbot), con una tasa media de 3,125 bits por peso (5 capas a 4,0 bpw y 35 capas a 3,0 bpw, todas con codebook `mul1`), sin recuantizar nada y sin capas de 2 bits ni sin calibrar. Las capas densas, atencion, normas, vision y MTP/DSpark se mantienen en FP8/BF16/MXFP4 oficiales.

El resultado permite servir el contexto nativo de 1.048.576 tokens con decodificacion especulativa DSpark (k=5) y soporte de vision sobre hardware Volta, algo que el modelo base no puede hacer directamente. Es relevante para quienes tienen granjas de V100 amortizadas y quieren ejecutar un modelo frontera de contexto largo sin migrar a H100 o B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1), con capas densas en FP8/BF16/MXFP4 y expertos enrutados en EXL3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativo, KV en GPU; prefijo KV opcional en RAM de host) |
| Tipos de cuantizacion | EXL3 `mul1` calibrado: 4,0 bpw (K=4) en L00-L04 y 3,0 bpw (K=3) en L05-L39; media 3,125 bpw en expertos enrutados; densas en FP8 nativo SM70 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 4,3 GB; requiere ademas dos shards Engram FP8 de ~189 GiB del repo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de DeepSeek, con atencion, capas densas, normas, HC, vision y cabezas MTP/DSpark en precision oficial FP8, BF16 o MXFP4. Esta ficha no aporta datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card de deepseek-ai/DeepSeek-V4.1-Flash-1214.

La innovacion de este paquete es de despliegue, no de entrenamiento: un ensamblaje "franken" de tres cuantizaciones EXL3 calibradas distintas, asignadas por rango de capas para encajar en 8x V100-32GB con cero desbordamiento de expertos a CPU. Se anaden kernels EXL3 `group_v2` para decode y `layout=6/7` shared-X para prefill, lineales densos FP8 nativos en SM70, grafos CUDA de atencion externa, decodificacion especulativa DSpark adaptativa con `p_min=0.5` y cache de prefijo KV de 96 GiB en RAM de host. El paquete incluye dos tablas Engram (embeddings de n-gramas) FP8 sin cuantizar de ~189 GiB que deben descargarse del repo base 1214 (no reutilizar los shards 1017).

## Capacidades

- Generacion de texto y razonamiento de proposito general.
- Generacion de codigo, con rendimiento medido destacado (93,7 tok/s en modo code con decodificacion especulativa).
- Matematicas y tareas de reporte (verificadas en la prueba de autoconsistencia KL).
- Soporte de tool calling / function calling (latencia medida de 0,952 s).
- Capacidades de vision integradas (etiqueta `vision` y pesos de vision en FP8/BF16 oficiales).
- Contexto largo nativo de 1.048.576 tokens, con cache de prefijo KV opcional en RAM de host.
- Decodificacion especulativa DSpark (k=5) con aceptacion de borrador del 90,4 % en modo code.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto y prefill medido de 3.765 tok/s a 32K, el modelo puede ingerir un monorepo o una base de codigo extensa en una sola pasada y responder preguntas de arquitectura o refactorizacion.
- Asistente de programacion en produccion: el modo code alcanza 93,7 tok/s con TTFT de 0,198 s y tool calling de 0,952 s, adecuado para integrarse en pipelines de CI/CD o IDE con llamadas a herramientas.
- Atencion al cliente multi-turno con memoria larga: la cache de prefijo KV de 96 GiB en RAM de host permite reanudar conversaciones de 32K con TTFT de 0,491 s (79,1K tok/s en hit de prefijo).
- Procesamiento de documentos extensos con vision: la combinacion de contexto de un millon de tokens y soporte de vision permite analizar informes, contratos o expedientes con imagenes incrustadas.
- Servicio batch en hardware Volta amortizado: con 8x V100-32GB y B=2 se miden 92,1 tok/s agregados en code y 52,4 tok/s en prosa, lo que permite ofrecer inferencia a equipos internos sin adquirir GPU nuevas.
- Agentes multi-paso: el soporte de tool calling, el razonamiento multi-paso y la decodificacion especulativa lo hacen viable para flujos agenticos con varias llamadas encadenadas.
- Investigacion sobre cuantizacion: el ensamblaje de tres packs EXL3 con verificacion KL de autoconsistencia (peor media 0,0225) sirve como referencia reproducible para estudiar el impacto de bitrates mixtos en MoE.

## Benchmarks y rendimiento

Rendimiento medido en 8x V100-SXM2-32GB (PP2xTP4, DSpark k=5):

| Benchmark | Resultado |
|---|---|
| Code (t=0) | 93,7 tok/s (TTFT 0,198 s, AL 5,45, 90,4 % aceptacion de borrador) |
| Chat (t=0) | 44,9 tok/s (TTFT 0,177 s, AL 2,49) |
| Prosa (t=0 / t=1) | 36,6 / 35,1 tok/s (TTFT 0,17-0,19 s) |
| B=2 code / B=2 prosa (agregado) | 92,1 / 52,4 tok/s |
| Prefill 12K / 32K (frio) | 3.505 / 3.765 tok/s (TTFT 4,17 s / 10,33 s) |
| Hit de prefijo 32K | 79,1K tok/s (TTFT 0,491 s) |
| Tool calls | 0,952 s |
| Autoconsistencia KL (decode \|\| prefill, 64 tok) | PASS, peor media 0,0225 (code 0,0034, 64/64; prosa 0,0225, 62/64; math 0,0224, 60/64; report 0,0128, 61/64) |
| Contexto / pool KV | 1.048.576 tokens nativos en GPU + cache de prefijo KV opcional en RAM de host |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 8x Tesla V100-32GB (256 GiB HBM2 en total), con PP2xTP4. Los pesos EXL3 y densos caben integramente en GPU sin desbordamiento de expertos.
- GPU recomendadas: exclusivamente V100-SXM2-32GB segun la model card; el paquete esta optimizado para SM70 (kernels EXL3, FP8 denso nativo SM70, grafos CUDA).
- No cabe en GPU de consumo: el despliegue requiere 8 aceleradores de 32 GB.
- RAM de sistema: minimo ~256 GiB (con Engram por page cache/NVMe), 300-384 GiB recomendado (Engram residente ~208 GiB), 512-768+ GiB para cache KV en host de 64-96 GiB. Pico medido de 25,3 GiB de RSS con `ENGRAM_RESIDENT=0`, carga lazy y `--disable-custom-all-reduce`.
- Almacenamiento: los dos shards Engram FP8 (~189 GiB / 203 GB) deben descargarse del repo base 1214; se recomienda NVMe rapido (ZFS `recordsize=16K`).
- Opciones de despliegue: vLLM con el fork 1Cat-vLLM y el repositorio philbert440/deepseek-v4.1-v100; obligatorio `--load-format safetensors --safetensors-load-strategy lazy`.
- Latencia y throughput: ver tabla de benchmarks (93,7 tok/s en code, TTFT 0,177-0,198 s, prefill 3.505-3.765 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-franken-v100 (este) | no disponible | 1.048.576 | 93,7 tok/s code en 8x V100 | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | no disponible | no disponible | Hugging Face |
| Tech2wild/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face (pack donante) |
| nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face (pack donante) |
| diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | no disponible | no disponible | Hugging Face (pack donante) |

Los packs donantes estan pensados para otras plataformas (RTX PRO 6000) o para un unico bitrate homogeneo; este paquete es el unico documentado para 8x V100 con bitrate mixto y verificacion KL.

## Limitaciones y advertencias

- Es una cuantizacion de terceros no oficial: el autor no es DeepSeek y el rendimiento puede divergir del modelo base.
- Requiere descargar ~189 GiB adicionales de shards Engram del repo 1214; no reutilizar los shards 1017 (digests SHA-256 distintos).
- El repo pesa solo 4,3 GB porque omite los Engram; un despliegue completo necesita ~200 GB de almacenamiento y RAM/NVMe rapido.
- Depende de un fork especifico de vLLM (1Cat-vLLM) y de scripts del autor; no es un despliegue estandar.
- La carga eager provoca OOM de RAM de host en servidores con menos de 400 GiB; es obligatorio el modo lazy.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; deben evaluarse en el modelo base.
- Idiomas soportados: no disponible.
- Licencia MIT declarada en la model card; verificar compatibilidad con la licencia del modelo base antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- El contexto de 1.048.576 tokens depende de la cache KV en GPU mas el offload opcional en RAM; sin suficiente RAM de host el contexto efectivo se reduce.

## Enlaces

- Hugging Face: https://huggingface.co/philbert440/DeepSeek-V4.1-Flash-1214-EXL3-franken-v100
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de despliegue: https://github.com/philbert440/deepseek-v4.1-v100
- Fork de vLLM: https://github.com/1CatAI/1Cat-vLLM
- Pack donante 4,0 bpw: https://huggingface.co/Tech2wild/DeepSeek-V4.1-Flash-1214-EXL3-4.0bpw
- Pack donante 2,9 bpw: https://huggingface.co/nixlab/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Pack donante 3 bpw: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
