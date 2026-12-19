# omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-RadixArk-NVFP4-Basalt es un empaquetado cuantizado del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE de 35B parametros totales y 3B activos) distribuido en formato `.basalt`, un contenedor propio del motor de inferencia Basalt. Lo publica el usuario omkardamame y esta disenado especificamente para GPUs NVIDIA Blackwell de 16 GB (RTX 5060 Ti, 5070 Ti y 5080), con el objetivo de ejecutar un modelo de 35B con contexto de hasta 600K tokens y vision dinamica sin sacrificar precision en tool calling.

El pack combina expertos calibrados en NVFP4 (procedentes de RadixArk/Qwen4-35B-A3B-NVFP4, con 95,69% de top-1 y KLD de 0,0196), pesos densos en Q6_K, una tabla PLE (Per-Layer N-gram Table) de 20,5B en Q8_0 que se transmite desde NVMe por I/O directo sin consumir VRAM, y vision en BF16. Incluye scripts auxiliares para integrar un drafter DFlash2-v3 afinado con QAT y un shortlist de 24K, logrando decodificacion especulativa con velocidades medias de 557,8 tok/s en 308 prompts.

Es relevante porque demuestra una via practica para servir modelos MoE de gran tamano y contexto muy largo en hardware de consumo de gama media-alta, con un diseno explicito de compromisos entre precision, VRAM y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con tabla PLE de 20,5B parametros |
| Parametros totales | 35B (base); PLE de 20,5B adicionales en Q8_0 |
| Parametros activos | 3B (segun el nombre A3B del modelo base) |
| Longitud de contexto | Hasta 600K tokens con KV en int8 (595,7K verificados en prueba needle) |
| Tipos de cuantizacion | NVFP4 (expertos), Q6_K (densos), Q8_0 (PLE, fc.weight del drafter), BF16 (vision y drafter stock), int8 (KV cache) |
| Idiomas soportados | No disponible |
| Licencia | Other (heredada del modelo base Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (contenedor propio del motor Basalt), 46,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Sobre esa base, este pack incorpora una tabla Per-Layer N-gram Table (PLE) de 20,5B parametros que se mantiene en Q8_0 y se transmite en streaming desde disco via I/O directo, de modo que no ocupa VRAM. Los expertos estan calibrados en NVFP4 a partir de RadixArk/Qwen4-35B-A3B-NVFP4 (95,69% top-1, KLD 0,0196), los pesos densos en Q6_K y la torre de vision en BF16.

El pack se acompana de un drafter DFlash2-v3 (omkardamame/Qwen4-35B-A3B-DFlash2-v3) afinado con QAT para NVFP4_PLANES, con `fc.weight` en Q8_0, que habilita decodificacion especulativa. El script `splice_v080_df2.py` sustituye el vocabulario de draft por un shortlist de 24K y permite elegir entre drafter en NVFP4_PLANES (`--mode fp4_keepfc`, 431,5 MB, -118,5 MB de VRAM) o en Q8_0 (`--mode q8`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con resultados reportados en AIME 2025 y tareas de logica.
- Generacion y depuracion de codigo (evaluado en HumanEval+ y tareas de debugging).
- Tool calling y function calling, con evaluacion en BFCL v4 (106/120, 88,3% con DFlash2-v3).
- Razonamiento multi-paso y soporte de agentes.
- Capacidades de vision dinamica hasta 12 MP (4000x3000), con la torre de vision en BF16.
- Contexto largo verificado hasta 595,7K tokens (prueba needle PASS).
- Decodificacion especulativa mediante drafter DFlash2-v3 integrado en el pack.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 600K tokens, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling y 88,3% en BFCL v4, puede integrarse en pipelines de CI/CD para generar parches, revisar codigo o invocar herramientas externas.
- Agentes autonomos de varios pasos: el razonamiento multi-paso y el tool calling permiten encadenar llamadas a APIs y ejecutar tareas de planificacion en entornos controlados.
- Analisis de documentos extensos: la ventana de 600K tokens y la prueba needle PASS a 595,7K lo hacen adecuado para resumir o consultar contratos, informes o bases de codigo completas.
- Procesamiento de imagenes de alta resolucion: la vision dinamica hasta 12 MP permite inspeccionar capturas, planos o documentos escaneados en una sola pasada.
- Asistente de depuracion en local: con 619,8 tok/s en tareas de debugging y despliegue en una RTX 5070 Ti de 16 GB, es viable como asistente interactivo de desarrollo sin GPU de datacenter.
- Evaluacion de modelos en hardware de consumo: sirve como referencia para investigadores que quieran medir el impacto de cuantizacion NVFP4 y decodificacion especulativa en un MoE de 35B.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a una RTX 5070 Ti de 16 GB (30 GiB DDR5, relojes de stock, Swap 0B, sin flags con perdida) con Basalt v0.8.0, head_i8, shortlist de 24K y DFlash2-v3.

| Benchmark / Suite | Resultado | Notas |
|---|---|---|
| Media en 308 prompts / 7 suites | 557,8 tok/s | +11,9 tok/s sobre DFlash2-v2 (545,9 tok/s) |
| BFCL v4 | 106/120 (88,3%) a 547,4 tok/s | Tool calling |
| HumanEval+ | 735,4 tok/s | Generacion de codigo |
| Debugging | 619,8 tok/s | Tarea de depuracion |
| AIME 2025 | 572,9 tok/s | Razonamiento matematico |
| Logica | 633,7 tok/s (16/16) | Tarea de logica |
| Needle 595,7K | PASS en 63,7 s | Prefill 9.467 tok/s, Swap 0B |
| Vision 12 MP (4000x3000) | PASS en 7,5 s | Vision dinamica |

Datos de la generacion previa DFlash2-v2 en el mismo stack: 425,05 tok/s de media en 6 tareas, 404,67 tok/s en 7 tareas (incluyendo contexto de 530K a 282,4 tok/s), 421,9 tok/s de media y 745,7 tok/s de pico en un prompt de sistemas de 4K tokens con cache fria, 96/120 (80,0%) en BFCL v4 a 545,2 tok/s, y needle PASS a 556,3K en 58,6 s.

## Requisitos de hardware

- VRAM: disenado para 16 GB en GPUs NVIDIA Blackwell (RTX 5060 Ti, 5070 Ti, 5080 de 16 GB). La PLE en Q8_0 se transmite desde NVMe y no ocupa VRAM.
- GPU recomendadas: RTX 5060 Ti 16 GB, RTX 5070 Ti 16 GB, RTX 5080 16 GB. No se documentan requisitos para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en las Blackwell de 16 GB citadas. Requiere CUDA 13.5 o superior.
- Opciones de despliegue: motor Basalt v0.8.0 (stock, sin fork), con scripts auxiliares `splice_v080_df2.py`, `basalt_presets.json` y un drop-in de systemd opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 557,8 tok/s de media en 308 prompts; 9.467 tok/s de prefill en la prueba needle; 63,7 s para needle a 595,7K; 7,5 s para vision de 12 MP.
- Almacenamiento: el pack `.basalt` ocupa 46,2 GB; se recomienda NVMe para el streaming de la PLE.
- Memoria del sistema: la configuracion de referencia usa 30 GiB de DDR5 con Swap 0B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RadixArk-NVFP4-Basalt (este) | 35B totales / 3B activos + PLE 20,5B | Hasta 600K (int8 KV) | 557,8 tok/s media; BFCL v4 88,3% | Other | Hugging Face, formato .basalt |
| Qwen4-35B-A3B-DFlash2-v2 | 35B totales / 3B activos | Hasta 530K documentado | 425,05 tok/s media 6 tareas; BFCL v4 80,0% | Other | Hugging Face |
| Qwen4-35B-A3B-DFlash2-v3 | 35B totales / 3B activos | No disponible | Drafter QAT para NVFP4_PLANES | Other | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Other | Hugging Face |

No se dispone de datos de benchmarks de los modelos base ni de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" heredada del modelo base Qwen/Qwen4-35B-A3B: es necesario revisar los terminos exactos antes de uso comercial.
- El pack esta atado al motor Basalt v0.8.0 y a CUDA 13.5+; no es portable a otros motores de inferencia sin conversion.
- Los snapshots posteriores de `main` en Basalt regresaron la decodificacion a 128K en -45 a -80 tok/s en tarjetas de 16 GB, segun la model card; se recomienda fijar la version v0.8.0.
- El rendimiento depende del streaming de la PLE desde NVMe; un disco lento o saturado puede degradar la latencia.
- Los benchmarks se han medido en una unica configuracion (RTX 5070 Ti 16 GB, 30 GiB DDR5); no hay datos de otras GPUs.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion.
- El proceso de replicacion requiere descargar un checkpoint BF16 adicional para anadir head_i8; omitir ese paso reduce la precision del shortlist.
- Los scripts auxiliares (`splice_v080_df2.py`, `basalt_presets.json`) asumen rutas absolutas y permisos de escritura; las flags del motor no expanden `~`.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2-v3: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v3
- Drafter DFlash2-v2: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v2
- Repositorio Basalt v0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
