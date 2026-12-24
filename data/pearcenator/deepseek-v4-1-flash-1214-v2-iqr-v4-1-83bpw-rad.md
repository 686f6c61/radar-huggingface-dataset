# Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD es una cuantizacion comunitaria de tipo mixto, publicada por Pearcenator, del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se distribuye en formato nativo Radiance (.rad), un contenedor de 236,09 GiB (253,6 GB en el repositorio de Hugging Face) pensado para inferencia de gran modelo en GPUs AMD RDNA4 de 32 GiB, concretamente las Radeon AI PRO R9700.

El paquete combina un tronco IQR-V4 de tasa mixta ponderada por trafico (bloques 0 a 39) con un borrador especulativo DSpark nativo en MXFP4 sin perdida (bloques 40 a 42), cabezas MLA y expertos compartidos en INT8 rotado, cabecera de lenguaje IQ8R, torre de vision completa en BF16 y tabla Engram en IQ4_NL. La tasa media declarada es de 1,83 bits por peso.

Su relevancia es pragmatica: permite ejecutar un modelo de la familia DeepSeek V4.1 Flash con ventanas muy largas (hasta 400K en configuracion de 4 GPU y 256 GiB de RAM) sobre hardware AMD consumer/workstation, con verificacion de calidad medida (KLD medio de 0,011615 frente a E4M3 nativo) y benchmarks de throughput publicados para 2 y 4 GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con attention MLA (multi-head latent attention), mezcla de expertos (MoE, inferido por la presencia de expertos compartidos y perfil de enrutado por capa) y torre de vision; decodificacion especulativa DSpark |
| Parametros totales | no disponible (el repo ocupa 253,6 GB; el contenedor .rad pesa 236,09 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 400K en la configuracion verificada de 4x R9700 + 256 GiB de RAM (16 secuencias concurrentes); 128K en la configuracion de 2x R9700 + 128 GiB |
| Tipos de cuantizacion | IQR-V4 de tasa mixta a 1,83 bpw (tronco), MXFP4 nativo (borrador DSpark), INT8 rotado i8a8h (MLA y expertos compartidos), IQ8R (cabecera LM), IQ4_NL (tabla Engram), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Radiance (.rad) con fichero de configuracion y receta de cuantizacion |

## Arquitectura y entrenamiento

La arquitectura base corresponde a DeepSeek-V4.1-Flash-1214, un modelo de la familia DeepSeek V4.1 con attention MLA y mezcla de expertos, al que se anade una torre de vision y una tabla Engram (memoria externa de tipo lookup). Sobre ese modelo, Pearcenator aplica una cuantizacion IQR-V4 de tasa mixta ponderada por trafico en las 40 primeras capas (blk.0 a blk.39) y conserva en precision nativa MXFP4, sin perdida, el borrador especulativo DSpark en las capas 40 a 42. El borrador se utiliza para decodificacion especulativa adaptativa por token, con una cabeza de confianza estatica entrenada (dspark-conf.bin, 526 KB) que ajusta la profundidad de verificacion.

La cuantizacion emplea precisiones heterogeneas segun la sensibilidad de cada componente: MLA y expertos compartidos en INT8 rotado (i8a8h), cabecera LM en IQ8R, torre de vision en BF16 completo y tabla Engram en IQ4_NL. Se publica la receta completa de cuantizacion (ds41-phaseb-tp4-mxfp4-draft.recipe) para reproducibilidad, ademas de un perfil de calor de enrutado de expertos por capa (43 capas) empleado para fijar expertos en VRAM. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La calidad de la cuantizacion se verifico midiendo divergencia KL frente al modelo nativo en E4M3 sobre 16.812 posiciones de token en 13 documentos de contexto largo: KLD medio 0,011615, mediana 0,005215, p99 0,089795, acuerdo top-1 del 94,71 % y perplejidad de 6,0148 (0,99789x respecto a E4M3 nativo).

## Capacidades

- Generacion de texto en dominios diversos (codigo, matematicas, prosa, razonamiento, resumen), con categorias de benchmark reportadas por el autor para cada una.
- Razonamiento con niveles de esfuerzo configurables (reasoning_effort) y soporte de niveles distintos de pensamiento (low, medium, high, max) aunque el mapeo por defecto de DeepSeek fusiona medium y high en 75.
- Decodificacion especulativa integrada mediante el borrador DSpark en MXFP4, con profundidad de verificacion adaptativa controlada por la cabeza de confianza.
- Vision: torre de vision completa en BF16, lo que indica capacidad multimodal de entrada de imagen.
- Memoria Engram: tabla de conocimiento externo codificada en IQ4_NL, residente en RAM en las configuraciones verificadas.
- Atencion en contexto largo: kernels de indice para ventanas mayores de 262K, con prefill verificado hasta 64K en los benchmarks y configuracion para 400K de contexto.
- Concurrencia: soporta generacion con multiples secuencias simultaneas (hasta 16 secuencias en la configuracion de 4 GPU).
- Soporte de plantilla de chat minja corregida para DeepSeek-V4.1-Flash, embebida en el contenedor .rad.
- No se documentan en la informacion disponible capacidades explicitas de tool calling, function calling ni audio.

## Casos de uso

- Inferencia local de modelos de gran tamano en infraestructura AMD: el paquete esta verificado para 4x Radeon AI PRO R9700 (128 GiB de VRAM) y 2x R9700 (64 GiB), con cero spill a NVMe, lo que permite desplegar un modelo DeepSeek V4.1 Flash en laboratorios o entornos de investigacion sin GPUs NVIDIA.
- Analisis de documentos extensos: la configuracion de 4 GPU soporta ventanas de hasta 400K tokens y 14,2 contextos completos de 400K en cache KV (9,51 GiB por tarjeta), adecuada para revision de contratos, auditoria de codigo o sintesis de corpus largos.
- Generacion de codigo y edicion de ficheros: en los benchmarks del autor las categorias de file_edit (150,7 t/s) y code (121,6 t/s) son de las mas rapidas en 4 GPU, lo que la hace viable para asistentes de programacion locales que editan ficheros completos.
- Razonamiento matematico y resolucion de problemas: la categoria math alcanza 148,2 t/s en 4 GPU y 70,6 t/s en 2 GPU, con capacidad de razonamiento multi-paso mediante niveles de esfuerzo configurables.
- Procesamiento de imagenes y documentos escaneados: la torre de vision en BF16 permite entrada multimodal en combinacion con el procesamiento de texto de contexto largo.
- Servicio concurrente de baja latencia: con TTFT p50 de 97,3 ms y 121,2 t/s de decodificacion combinada en 4 GPU, y hasta 225,6 t/s agregados con 8 secuencias concurrentes, es apto para backends de chat o resumen en produccion interna.
- Recuperacion aumentada con memoria Engram: la tabla Engram residente en RAM complementa el contexto largo en tareas de recuperacion de conocimiento factual repetitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica en su lugar metricas de calidad de cuantizacion (KLD) y de rendimiento de inferencia en su hardware de referencia.

Calidad de cuantizacion (16K KLD frente a E4M3 nativo, 16.812 posiciones):

| Metrica | Valor |
|---|---|
| KLD medio | 0,011615 |
| KLD mediana | 0,005215 |
| KLD p99 | 0,089795 |
| Acuerdo top-1 | 94,71 % |
| Perplejidad | 6,0148 (0,99789x frente a E4M3) |

Rendimiento en 4x Radeon AI PRO R9700 (128 GiB VRAM, 256 GiB RAM, BetterBench 26.12.2.2, 20 pasadas, prefill-staging off):

| Metrica | Resultado |
|---|---|
| Decodificacion combinada | 121,2 t/s (123,4 t/s en 5 pasadas) |
| Por categoria | json 163,5; file_edit 150,7; math 148,2; summarization 132,6; code 121,6; chat 98,8; reasoning 97,0; prose 83,2 t/s |
| Update p99 | 26,6 ms |
| TTFT p50 | 97,3 ms |
| Prefill frio 2K / 8K / 16K / 32K / 64K | 3.686 / 5.311 / 6.467 / 7.070 / 7.441 t/s |
| Capacidad de cache KV | 9,51 GiB por tarjeta (14,2 contextos de 400K) |
| Concurrencia c=1 / 2 / 4 / 8 | 106,8 / 154,8 / 203,8 / 225,6 t/s |

Rendimiento en 2x Radeon AI PRO R9700 (64 GiB VRAM, 128 GiB RAM, 5 pasadas):

| Metrica | Resultado |
|---|---|
| Decodificacion combinada | 58,3 t/s (59,4 t/s con page cache) |
| Por categoria | math 70,6; file_edit 69,4; json 69,2; summarization 63,1; code 60,8; reasoning 48,0; chat 46,3; prose 45,7 t/s |
| Prefill frio 16K / 32K / 64K | 3.127 / 3.569 / 3.629 t/s |
| Concurrencia c=1 / 2 / 4 | 56,7 / 64,6 / 60,4 t/s |

## Requisitos de hardware

- VRAM: el contenedor .rad ocupa 236,09 GiB. La configuracion minima verificada es de 2x 32 GiB de VRAM (64 GiB totales) con 128 GiB de RAM; la recomendada es de 4x 32 GiB de VRAM (128 GiB) con 256 GiB de RAM. Ambas sin spill de expertos a NVMe segun el autor.
- GPUs objetivo: AMD Radeon AI PRO R9700 (RDNA4, 32 GiB). El paquete esta construido y verificado especificamente para esa arquitectura; no se documenta compatibilidad con GPUs NVIDIA ni con tarjetas RDNA4 de menor VRAM.
- Memoria del sistema: 128 GiB de RAM para la configuracion de 2 GPU (contexto de 128K, 4 secuencias); 256 GiB para la de 4 GPU (contexto de 400K, 16 secuencias). La tabla Engram reside en RAM y el perfil de enrutado de 43 capas se usa para fijar expertos en VRAM.
- Opciones de despliegue: el formato .rad requiere el runtime Radiance, concretamente el repositorio Pearcenator/RadianceTP4-Lab. La build recomendada es v2.13.0 + TP4-Lab (ABI 53), con las optimizaciones PREFETCH_KB=16384, CHAIN_MAX_ROWS=64, DEC_MAP_MIN=64, ENGRAM_AHEAD y EP_BALANCE activadas por defecto. Se publica una matriz de 20 celdas de configuracion (tp1 a tp4 por 64 a 256 GiB de RAM). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la seccion de benchmarks. Con 4 GPU, TTFT p50 de 97,3 ms y decodificacion de 121,2 t/s; con 2 GPU, 58,3 t/s. La configuracion con prefill-staging desactivado mejora el prefill de 64K en un 16,2 % y libera 1,0 GiB por tarjeta de cache KV.

## Comparativa con modelos similares

No hay datos suficientes en la informacion disponible para comparar parametros, contexto o rendimiento con otros modelos de la misma categoria. La unica comparacion documentada es frente al propio modelo nativo en E4M3, con la metrica de KLD ya recogida en la seccion de benchmarks, y frente a la version V1 del paquete, que pesaba 16 GiB mas.

| Aspecto | Este paquete (V2 IQ4) | DeepSeek-V4.1-Flash-1214 nativo E4M3 | Version V1 |
|---|---|---|---|
| Tamano del contenedor | 236,09 GiB | no disponible | 252,09 GiB (16 GiB mayor) |
| KLD medio frente a E4M3 | 0,011615 | referencia | no disponible |
| Prefill 64K en 4 GPU | 7.441 t/s (staging off) | no disponible | no disponible |
| Licencia | MIT | no disponible | MIT |

## Limitaciones y advertencias

- La cuantizacion a 1,83 bpw media introduce divergencia frente al modelo nativo: KLD medio de 0,0116 y p99 de 0,0898, con un 5,29 % de desacuerdo top-1. Para tareas sensibles a la precision (codigo critico, matematicas exactas) conviene validar frente al modelo completo.
- El formato .rad solo funciona con el runtime Radiance y builds concretas; requerir la build v2.13.0 + TP4-Lab (ABI 53) y reconstruir plugins si se actualiza. El soporte de ecosistema es muy limitado comparado con GGUF o safetensors.
- El borrador DSpark ocupa las capas 40 a 42 en MXFP4 nativo y cuenta con soporte especifico en el runtime; errores de configuracion del borrador o de la cabeza de confianza degradan la calidad de la decodificacion especulativa.
- La combinacion de GLP v3 (steering hc_fold_pre_engram) con DSpark no es posible: el steering requiere num-speculative-tokens 0.
- Los niveles de pensamiento low, medium, high y max no son distintos por defecto en DeepSeek: medium y high se mapean ambos a 75, por lo que hay que configurar explicitamente el mapeo de cuatro niveles si se quiere esa granularidad.
- Requisitos de hardware muy especificos: GPUs RDNA4 de 32 GiB y entre 128 y 256 GiB de RAM. No sirve para equipos consumer convencionales.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad. Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia declarada es MIT, pero se hereda del modelo base cuyas condiciones de uso no se detallan en la informacion disponible; conviene verificar la licencia y terminos de deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El modelo ocupa 253,6 GB en el repositorio: el coste de almacenamiento y descarga es elevado.
- Las metricas de rendimiento fueron obtenidas por el autor en un entorno concreto (R9700 a 210 W / -70 mV, PCIe 4.0 x16); los valores en otro hardware pueden diferir significativamente.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Radiance TP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Configuracion de 4 GPU (TP4, 256 GiB): https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp4-ds41-256gib.yaml
