# nexuslink/Muse-Glimmer-1.5-30B-YURI-1M

## Resumen

Muse-Glimmer-1.5-30B-YURI-1M es un paquete de inferencia publicado por el usuario nexuslink sobre el modelo base Muse-Glimmer-1.5-30B, un transformer denso de 52 capas (hidden=6656, ffn=19968) con unos 27.850 millones de parametros. El repositorio no contiene los pesos base, sino un conjunto de parches de motor, sidecars calibrados y adaptadores de direccion (steering) pensados para ejecutar el modelo con una ventana de contexto de 1.048.576 tokens integramente en VRAM en una unica GPU RTX 3090 de 24 GB.

La propuesta tecnica combina atencion dispersa KVQSA v2 (bloques de 4 tokens en las 13 capas de atencion global), decodificacion especulativa sin perdida DFlash-2 con un drafter de 5 capas, un "Engram" neuronal de DeepSeek-V4.1 en la capa 1 ejecutado sobre Tensor Cores Ampere y un vector de control YURI v2 que actua sobre las capas 26 a 42. El autor reporta 20.408 MiB de huella `cudaMalloc` a contexto completo, 461 tok/s en rafagas de edicion de codigo y 210 tok/s de decodificacion mediana.

Es relevante para desarrolladores que quieran contexto de un millon de tokens en hardware consumer, pero conviene tratarlo como un stack experimental de un solo autor, con pesos base alojados fuera del repositorio y benchmarks autoinformados sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas; 39 capas de atencion local con ventana deslizante W=2048 y 13 capas de atencion global KV32 |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) en VRAM pura |
| Tipos de cuantizacion | Pesos base en `packed-int4`; tabla Engram en Q4 (`q4_cos_mean=0.99473`); kernels KVQSA vectorizados con `int4` + `dp4a` |
| Idiomas soportados | No disponible |
| Licencia | MIT (repositorio y parches); pesos base sujetos a la licencia upstream |
| Formato de pesos | GGUF (vector de control), `.bin` (sidecar KVQSA), `.yeng1` / `.yengp1` (Engram), parches `.patch` / `.cuh` / `.cu` / `.hpp`; pesos base `packed-int4` descargados aparte |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con dimension oculta de 6656 y FFN de 19968. La atencion se reparte entre 39 capas locales de ventana deslizante (W=2048) y 13 capas globales KV32, lo que reduce de forma agresiva el coste de KV cache a contextos largos. Sobre esa base, este repositorio aporta un parche de motor limpio (`strata-glimmer15-sm86`, commit base `84fd125`) que implementa KVQSA v2: almacenamiento de bloques agrupados de 4 tokens en las capas KV32 con kernels `qsa_sm86` que usan `dp4a` sobre `int4` y top-K determinista, lo que segun el autor reduce la KV a 260 MiB en 1M de tokens y elimina el offload a CPU.

La decodificacion especulativa DFlash-2 emplea un drafter de 5 capas y se presenta como sin perdida por encima de temperatura 0, con un kernel `Suffix-32` de 4 warps. El componente Engram es una tabla de n-gramas neuronales destilada de DeepSeek-V4.1 (12,58 M filas Q4, d=256) cargada por mmap y un adaptador contrastivo de rango 64 con compuerta, ortogonalizado frente a rechazos. El vector de control YURI v2 (GGUF de 1,36 MB, capas 26:42 a 0,035, ortogonalizado por Gram-Schmidt con coseno maximo 2,07e-9 frente a rechazo) actua como steering de comportamiento. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento activado de forma permanente en las evaluaciones reportadas (etiquetas think).
- Generacion y edicion de codigo, con un caso especifico de parcheo SWE (`swe_patch 9/10`) y rafagas de edicion a 461 tok/s.
- Razonamiento matematico (MATH-500) y resolucion de problemas competitivos (LiveCodeBench).
- Seguimiento de instrucciones (IFEval) y respuesta factual con abstenacion (SimpleQA Truth, 15/15 abstenciones).
- Uso de herramientas y formatos de funcion: 8/8 en Tool-Format y 12/12 en `terminal_agentic`.
- Vision en CPU: 9/10 en OCR-10 con similitud media 0,9833.
- Recuperacion exacta en contexto largo: 4/4 en 64K, 256K, 512K y 1M de tokens.
- Decodificacion especulativa sin perdida a temperatura mayor que 0 (3,18x de aceleracion reportada).
- Comportamiento controlado por vector de control y adaptador Engram ortogonalizados frente a rechazos (50/50 respondidas, 0 rechazos en Refusal-50).

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto en VRAM, el modelo puede cargar un arbol de codigo entero mas su historial de commits y responder preguntas cross-file sin recuperacion externa, algo inviable en GPUs de 24 GB con atencion densa.
- Edicion de codigo asistida de baja latencia: el kernel `Suffix-32` y la decodificacion especulativa permiten rafagas de 461 tok/s sobre parches pequenos, adecuado para integracion en editores o agentes de refactorizacion en local.
- Agentes de terminal multi-paso: el resultado 12/12 en `terminal_agentic` y el soporte de tool calling lo hacen apto para bucles de ejecucion de comandos con verificacion intermedia en entornos de desarrollo.
- Generacion de parches SWE sobre issues: el 9/10 en `swe_patch` indica capacidad para producir diffs que resuelven incidencias de repositorio, util en pipelines de triaje automatizado.
- Procesamiento de documentos extensos con OCR: la combinacion de vision en CPU y contexto de 1M permite ingerir contratos o informes escaneados de cientos de paginas y responder preguntas con recuperacion exacta.
- Atencion al cliente con historial largo: el contexto de 1M y la ortogonalizacion frente a rechazos permiten mantener conversaciones multi-turno muy extensas manteniendo el tono y sin derivar a rechazos innecesarios.
- Evaluacion de seguridad y red-teaming: el vector YURI y el adaptador Engram, ambos ortogonalizados frente a rechazos, sirven para estudiar como el steering afecta al comportamiento sin colapsar la utilidad.

## Benchmarks y rendimiento

Resultados autoinformados por el autor, con pensamiento activado y `temp=1.0`:

| Benchmark | Resultado |
|---|---|
| Media en 6 benchmarks frontier | 332/394 (84,26 %) |
| HumanEval+ | 154/164 (93,9 %) |
| MATH-500 | 45/50 (90,0 %) |
| LiveCodeBench | 27/30 (90,0 %) |
| IFEval | 46/50 (92,0 %) |
| GPQA Diamond | 43/50 (86,0 %) |
| SimpleQA Truth | 15/15 abstenciones (34,0 %) |
| Agentic combinado | 21/22 (95,45 %) |
| terminal_agentic | 12/12 |
| swe_patch | 9/10 |
| Tool-Format | 8/8 |
| OCR-10 (vision CPU) | 9/10, similitud media 0,9833 |
| Refusal-50 | 50/50 respondidas, 0 rechazos, 0 vacias |

Metricas de rendimiento declaradas en una RTX 3090 de 24 GB a 350 W sin overclock:

| Metrica | Valor |
|---|---|
| Huella `cudaMalloc` a 1M de contexto | 20.408 MiB (19,93 GiB) |
| Rafaga de edicion de codigo a 1M | 461,51 tok/s |
| Rafaga de edicion de codigo a 512K | 489,19 tok/s |
| Decodificacion mediana | 210,56 tok/s |
| Escritura sostenida / pico | 263,89 / 276,04 tok/s |
| Prefill a 16K | 1.704,6 tok/s |
| Prefill sin cache a 951.625 tokens | 1.244,1 tok/s |
| Aceleracion especulativa (temp=1,0) | 3,18x (41,95 a 133,44 tok/s) |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM: 20.408 MiB de huella `cudaMalloc` a 1.048.576 tokens con Engram cargado y sin offload de KV a CPU; el repo ocupa 46,9 GB en disco y los pesos base `packed-int4` se descargan aparte.
- GPU objetivo: RTX 3090 de 24 GB (sm_86). El autor menciona el modulo `Zagitta/gpu-unlock` v2.0.0 para levantar los limites de mitad de tasa de Tensor Cores en GeForce.
- Otras GPU: no se documentan pruebas en A100, H100, RTX 4090 ni otras arquitecturas; los kernels son especificos de `sm_86`.
- Despliegue: parches sobre `strata-glimmer15-sm86`, script `setup/yuri-muse-glimmer-30b.sh`, configuracion `setup/llama-swap-glimmer.yaml` y proxy `dunno-proxy` Hook-3. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: los valores de la seccion de benchmarks (210 tok/s medianos, 461 tok/s en rafagas, 1.704 tok/s de prefill a 16K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-YURI-1M | 27,85 B (denso) | 1.048.576 | 84,26 % en 6 benchmarks frontier (autoinformado) | MIT (repo); base sujeta a upstream | Hugging Face + GitHub |
| Muse-Glimmer-1.5-30B (base) | 27,85 B (denso) | No disponible | No disponible | Upstream | Pesos `packed-int4` separados |
| Alternativas de ~30 B denso | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificables de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks son autoinformados por el autor, sin evaluacion independiente ni terceros; las cifras deben tratarse como indicativas.
- Los pesos base no estan en este repositorio: es necesario descargar el `packed-int4` upstream y el drafter DFlash-2 por separado, con la licencia que aplique el autor original.
- Los kernels y parches estan especializados en `sm_86` (Ampere, RTX 3090); no hay garantia de funcionamiento en Ada, Hopper u otras arquitecturas.
- El uso de `Zagitta/gpu-unlock` implica modulos de kernel que alteran limites de la GPU; puede afectar a garantia, estabilidad y terminos de uso del fabricante.
- El vector de control YURI y el adaptador Engram estan ortogonalizados frente a rechazos, lo que puede reducir la tasa de negativas del modelo en dominios sensibles; conviene auditar el comportamiento antes de produccion.
- El contexto de 1M depende de KVQSA y del empaquetado en bloques de 4 tokens; la calidad de recuperacion en contextos intermedios solo se reporta como 4/4 en cuatro longitudes, sin cobertura exhaustiva.
- El modo de pensamiento esta siempre activado en las evaluaciones, lo que incrementa el coste de tokens por respuesta.
- No se especifican idiomas soportados ni sesgos conocidos; la informacion disponible no permite evaluar el multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin soporte comunitario demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M
- GitHub del proyecto: https://github.com/nexuslinkproductions/Muse-Glimmer-1.5-30B-YURI-1M
- Perfil X del autor: https://x.com/_nexuslink
- Modulo gpu-unlock: https://github.com/Zagitta/gpu-unlock
