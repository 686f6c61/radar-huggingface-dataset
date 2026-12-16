# omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-RadixArk-NVFP4-Basalt es un pack cuantizado autocontenido en formato `.basalt` del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario omkardamame y esta especificamente optimizado para GPUs NVIDIA Blackwell de 16 GB (RTX 5060 Ti, 5070 Ti y 5080), un objetivo poco habitual en modelos de este tamano.

El pack combina expertos enrutados en NVFP4, proyecciones densas en Q6_K/Q8_0, hiperconexiones en BF16 y una tabla de n-gramas por capa (PLE) de 20.500 millones de parametros en Q8_0 que se transmite desde SSD sin ocupar VRAM ni RAM. El resultado es un modelo multimodal (image-text-to-text) con ventana de contexto de 864K tokens, decodificacion especulativa DFlash 2 y vision dinamica, todo dentro de unos 13,5 GiB de VRAM mas 5,9 GiB de RAM de sistema.

Su relevancia radica en que demuestra que un MoE de 35B puede servirse con contexto extremadamente largo en hardware de consumo, manteniendo precision de tool calling (81,7% en BFCL v4) y velocidades de decodificacion superiores a 500 tok/s, a costa de un fichero de 46,2 GB que exige almacenamiento NVMe rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, top-8) con hiperconexiones y tabla PLE de n-gramas por capa |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo base) |
| Longitud de contexto | 864K tokens (884.736 con KV en int8) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K/Q8_0 (proyecciones densas), BF16 (hiperconexiones y vision), Q8_0 (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt, 46.176.597.864 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos y enrutamiento top-8, complementado con hiperconexiones y una tabla de n-gramas por capa (PLE) de 20.500 millones de parametros que actua como memoria de contexto. El pack de omkardamame no reentrena el modelo: cuantiza los pesos del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4 y los empaqueta para el motor Basalt, manteniendo Q8_0 en la tabla PLE y BF16 en las hiperconexiones para preservar la precision en tool calling y esquemas estrictos.

La innovacion principal del pack es la gestion de memoria: la tabla PLE (21,8 GB) se transmite desde NVMe mediante `--ple-io direct` sin consumir VRAM ni RAM, lo que permite cargar el modelo en 13,5 GiB de VRAM con 864K de contexto en KV int8. Ademas, integra un borrador de bloques DFlash 2 con decodificacion especulativa (`--spec 8 --suffix-draft 2`), MTP y vision en BF16 con modo dinamico. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo de esfuerzo configurable (`reasoning_effort` con valores off, low, xhigh).
- Generacion y depuracion de codigo, evaluada en HumanEval+, LiveCodeBench v6 y tareas de debugging.
- Razonamiento matematico, evaluado en AIME 2025.
- Tool calling y function calling con esquemas estrictos (BFCL v4, 81,7% de acierto).
- Capacidades multimodales image-text-to-text con vision dinamica (hasta imagenes de 12 MP segun benchmarks).
- Contexto largo de hasta 864K tokens con KV cache en int8.
- Decodificacion especulativa integrada (DFlash 2 + MTP) para acelerar la inferencia.
- Soporte de conversaciones multi-turno con cache de conversacion configurable (hasta 2048 MiB en RAM).
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de 864K tokens y al cache de conversacion de 2 GiB, manteniendo el historial completo sin truncar en sesiones largas.
- Agentes autonomos con tool calling: su 81,7% en BFCL v4 y el soporte de esquemas JSON estrictos lo hacen adecuado para orquestar llamadas a APIs en flujos multi-paso, con la ventaja de correr en una GPU de 16 GB.
- Asistente de programacion en local: con 43,3% en LiveCodeBench v6 y 54,2% en debugging, puede integrarse en editores o pipelines de CI/CD para revision de codigo y generacion de tests en entornos sin conexion a la nube.
- Analisis de documentos e imagenes largas: la combinacion de vision dinamica (12 MP) y contexto de 864K permite procesar informes extensos con figuras y tablas en una sola pasada.
- Razonamiento matematico asistido: con 83,3% en AIME 2025 en modo `reasoning_effort=xhigh`, es util para tutoria o verificacion de derivaciones en entornos educativos o de investigacion.
- Procesamiento de logs y trazas de sistema: el contexto de 820K con decodificacion de 133 tok/s permite resumir y correlacionar eventos en ficheros de traza muy largos sin fragmentar.
- Prototipado de agentes multimodales en estacion de trabajo: al caber en RTX 5070 Ti con 30 GiB de RAM DDR5, sirve para desarrollar y depurar agentes que combinan vision y herramientas antes de escalar a produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 5070 Ti 16 GB, temperatura 0, N=332 en 8 suites:

| Setup | Overall (N=332) | BFCL v4 | LiveCodeBench v6 | AIME 2025 | Debugging | Decode medio | Aceptacion DFlash 2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Basalt v0.6.2+QoL-072 + RadixArk (este repo) | 255/332 (76,8%) | 98/120 (81,7%) | 13/30 (43,3%) | 25/30 (83,3%) | 13/24 (54,2%) | 516,2 tok/s | 80,2% |
| Basalt v0.6.2+QoL + RadixArk (baseline previo) | 258/332 (77,7%) | 99/120 (82,5%) | 13/30 (43,3%) | 26/30 (86,7%) | 14/24 (58,3%) | 515,8 tok/s | 79,9% |
| Basalt v0.6.2+QoL + aktor-lab Pack B-Q6K | 256/332 (77,1%) | 98/120 (81,7%) | 12/30 (40,0%) | 22/30 (73,3%) | 17/24 (70,8%) | 512,7 tok/s | 80,0% |
| Upstream Basalt v0.7.2 + RadixArk | 257/332 (77,4%) | 95/120 (79,2%) | 16/30 (53,3%) | 25/30 (83,3%) | 14/24 (58,3%) | 470,0 tok/s | 80,6% |
| Upstream Basalt v0.7.2 + NVFP4 oficial (34,4 GB) | 252/332 (75,9%) | 91/120 (75,8%) | 14/30 (46,7%) | 27/30 (90,0%) | 12/24 (50,0%) | 518,9 tok/s | 80,4% |

Rendimiento por longitud de contexto y vision:

| Setup | Prompts cortos (codigo/mate/tool) | 128K (prefill/decode) | 820K (prefill/decode) | Vision 12 MP |
|---|---|---|---|---|
| Este repo | 411-437 / 563 / 426 tok/s | 9.026 tok/s prefill | 5.695 / 133,1 tok/s | PASS |
| RadixArk baseline | 410-437 / 563 / 427 tok/s | 9.019 / 224,9 tok/s | 5.696 / 133,0 tok/s | 8.903 tok/s (PASS) |
| aktor-lab Pack B-Q6K | 404-448 / 554 / 416 tok/s | 9.021 / 217,6 tok/s | 5.695 / 123,4 tok/s | PASS |
| Upstream v0.7.2 + RadixArk | 365-383 / 516 / 347 tok/s | 11.290 / 181,1 tok/s | 8.979 / 148,2 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: 13,5 GiB en carga con contexto de 864K en KV int8, mas 5,9 GiB de RAM de sistema (19,4 GiB totales cargados).
- GPU recomendadas: RTX 5060 Ti 16 GB, RTX 5070 Ti 16 GB y RTX 5080 16 GB (Blackwell). El autor probo en RTX 5070 Ti con 30 GiB DDR5, Ryzen 5 7600 y SSD NVMe.
- Almacenamiento: fichero de 46,2 GB en NVMe; la tabla PLE de 21,8 GB se transmite desde SSD en tiempo de ejecucion, por lo que se requiere NVMe rapido para mantener el throughput.
- Cabe en GPU de consumo: si, en las tres Blackwell de 16 GB citadas. No esta disenado para GPUs de 48-96 GB (para esas existe el pack MXFP8 de 61,9 GB).
- Opciones de despliegue: motor Basalt (repo omkardamame/basalt-062-qol-072), con flags recomendados `--kv int8 --max-context 884736 --spec 8 --suffix-draft 2 --vision dynamic --ple-row-cache 4194304 --conversation-cache-mib 2048 --vram-reserve-mib 192 --max-running 1`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 516,2 tok/s de decodificacion media, 411-437 tok/s en prompts cortos de codigo, 563 tok/s en matematicas, 426 tok/s en tool calling, 133,1 tok/s a 820K de contexto y prefill de 5.695 tok/s a 820K.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | Overall (N=332) | Decode | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (RadixArk 46,2 GB) | 35B totales / 3B activos | 864K | 76,8% | 516,2 tok/s | other | Hugging Face |
| NVFP4 oficial 34,4 GB | 35B / 3B | no disponible | 75,9% | 518,9 tok/s | other | Hugging Face |
| aktor-lab Pack B-Q6K 46,2 GB | 35B / 3B | no disponible | 77,1% | 512,7 tok/s | other | Hugging Face |
| MXFP8 pack 61,9 GB | 35B / 3B | no disponible | no disponible | 75-225 tok/s en 16 GB | other | Hugging Face |

La comparativa se limita a variantes del mismo modelo base Qwen4-35B-A3B, ya que la informacion disponible no incluye otros modelos de la misma categoria para contrastar.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos concretos, por lo que el uso comercial requiere revisar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegar.
- Dependencia de hardware especifico: el pack esta calibrado para GPUs Blackwell de 16 GB y el motor Basalt; en otras GPUs o motores el rendimiento puede degradarse o no ser compatible.
- Dependencia de NVMe: la tabla PLE se transmite desde SSD en cada inferencia, por lo que un almacenamiento lento reduce drasticamente el throughput.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas; como cualquier LLM, puede generar contenido incorrecto, especialmente en contextos muy largos.
- Idiomas soportados no documentados: no se especifica la cobertura multilingue del pack.
- Precisión reducida en expertos: los expertos enrutados estan en NVFP4 (4 bits), lo que puede afectar a tareas de precision numerica fina, aunque el autor reporta 83,3% en AIME 2025.
- Memoria de sistema: requiere al menos 30 GiB de RAM DDR5 en el setup probado; con menos RAM el rendimiento a contexto largo puede caer.
- Contexto maximo con `--max-running 1`: la configuracion recomendada limita a una peticion concurrente, lo que restringe el throughput agregado en produccion.
- Sin datos de sesgo: no se ha publicado informacion sobre sesgos del modelo base ni del pack.

## Enlaces

- Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Motor Basalt (fork con QoL): https://github.com/omkardamame/basalt-062-qol-072
