# nexuslink/Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090

## Resumen

Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090 es un paquete de inferencia local publicado por el usuario nexuslink que combina los pesos cuantizados en GGUF (IQ4_XS) de un modelo MoE de la familia Qwen4 con unos 35.000 millones de parametros totales y unos 3.000 millones activos, junto con una LoRA de "abliteration" (Heretic, escala 0.8) y un drafter especulativo DFlash2 de 5 capas. El objetivo es servir el modelo con 512K tokens de contexto sobre una unica GPU RTX 3090 de 24 GB, algo que el autor consigue desplazando la tabla n-gram PLE de 20,5B parametros (11,52 GB) a RAM del host y usando el motor CUDA `seppia` con su esquema `SealKV` `seal2`.

El repositorio funciona como espejo byte a byte de ficheros de cuatro proyectos upstream (ukisai, OS-Software, RadixArk y el motor seppia), con sumas SHA256 publicadas, scripts de servicio y codigo de benchmark. El interes practico reside en que es una receta reproducible de inferencia a 512K de contexto con vision y decodificacion especulativa en hardware de consumo de hace seis anos, con metricas publicadas por el autor (539,3 tok/s de mediana en decodificacion sobre "Hard-20" y 4.656-6.635 tok/s de prefill).

El modelo esta etiquetado como `image-text-to-text`, `conversational`, `uncensored` y `abliterated`, con licencia Apache-2.0 para los pesos, aunque el motor `seppia` que da soporte a esta configuracion se distribuye bajo BUSL-1.1. No hay informacion publicada en la ficha sobre idiomas soportados ni sobre la composicion del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer; 11 capas de atencion completa segun la documentacion de cuantizacion; el nombre del ID implica 35B totales y A3B activos |
| Parametros totales | ~35B (indicado en el nombre del modelo); el PLE n-gram table anade 20,5B parametros adicionales en un shard separado |
| Parametros activos | ~3B (A3B, indicado en el nombre del modelo) |
| Longitud de contexto | 512K tokens (524.288, servido con `--ctx 524288` y 32K de presupuesto de salida) |
| Tipos de cuantizacion | IQ4_XS (pesos base), IQ4_NL (tabla PLE), BF16 (proyector de vision, cargado en w4a8), int8 (drafter DFlash2), LoRA en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos); el motor `seppia` es BUSL-1.1 (gratis por debajo de 1M USD); `gpu-unlock` es GPL-2.0 |
| Formato de pesos | GGUF (llama.cpp) + safetensors (drafter DFlash2) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con aproximadamente 35B de parametros totales y ~3B activos por token, segun la nomenclatura "35B-A3B". La documentacion del paquete menciona 11 capas de atencion completa que se comprimen mediante el esquema `SealKV` `seal2` a 3.388 bytes por token (unos 1,78 GB a 512K de contexto). Se incluye un proyector de vision (`mmproj-BF16.gguf`, 902,8 MB) que aporta la capacidad image-text-to-text.

El build integra tres componentes de terceros: una LoRA de abliteration ("Heretic") de 199,6 MB que se fusiona en los pesos base una sola vez al cargar con escala 0.8, sin coste en inferencia; un drafter especulativo DFlash2 de 5 capas (790,3 MB en safetensors, cargado en int8) que acelera la decodificacion mediante decodificacion especulativa pura; y un shard PLE (20,5B parametros en IQ4_NL, 11,52 GB) que se fija en RAM del host con `--embed-host on` y se accede mediante gather zero-copy en GPU, liberando VRAM. No hay informacion disponible sobre el dataset de entrenamiento, numero de tokens, composicion ni si se aplicaron RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo de un solo turno y multi-turno.
- Razonamiento estructurado (el autor reporta 500+ tok/s en razonamiento estructurado y 20/20 en el benchmark propio "Hard-20 IQ").
- Capacidad de vision mediante image-text-to-text (proyector BF16).
- Tool calling / function calling: el autor reporta 8/8 llamadas a herramientas correctas.
- Recuperacion de informacion en contexto muy largo: 5/5 en pruebas de "needle recall" a 350K tokens.
- Modo de razonamiento con etiquetas think activadas o desactivadas (el autor reporta 0/50 rechazos en ambos modos).
- Generacion sin censura ("uncensored"/"abliterated") mediante la LoRA Heretic fusionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 512K tokens de contexto efectivo puede mantener conversaciones multi-turno con historial extenso y documentacion de producto cargada en el prompt, sin truncar el contexto. Es adecuado porque el esquema `SealKV` limita el coste de KV a ~3.388 bytes/token.
- Asistentes de codigo en local: con tool calling verificado (8/8) y decodificacion especulativa a ~300-539 tok/s, puede integrarse en un bucle de agente que edita ficheros y ejecuta comandos, aunque la ausencia de datos de HumanEval o SWE-bench impide garantizar calidad en tareas complejas.
- Analisis de documentos extensos sobre una RTX 3090: la ventana de 512K permite procesar libros, contratos o expedientes completos (con "needle recall" 5/5 a 350K) en un equipo de escritorio.
- Generacion asistida de codigo en CI/CD: por su tamano MoE (~3B activos) y soporte de llama.cpp, puede desplegarse como servidor de inferencia en runners con GPU 24 GB para tareas de revision o generacion de tests.
- Procesamiento de imagenes y texto combinados: la pipeline image-text-to-text permite describir capturas, transcribir diagramas o responder preguntas sobre imagenes en flujos de documentacion tecnica.
- Experimentacion con decodificacion especulativa: util para investigar el impacto de un drafter DFlash2 de 5 capas en throughput real, dado que el autor publica scripts de benchmark reproducibles.
- Despliegue en entornos de investigacion con restricciones de censura: para trabajos academicos sobre seguridad y red-teaming donde la ausencia de refusals es un requisito experimental, con las advertencias legales y eticas correspondientes.
- Prototipado de agentes con escritura larga: la combinacion de 512K de contexto y 32K de presupuesto de salida permite generar articulos o informes extensos en una sola pasada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no son benchmarks estandarizados de terceros; se ofrecen tal cual):

| Metrica | Resultado |
|---|---|
| "Hard-20 IQ" (benchmark propio del autor) | 20/20 |
| Rechazos (thinking off y on) | 0/50 |
| Tool calling | 8/8 |
| Needle recall a 350K tokens | 5/5 |
| Decodificacion mediana en Hard-20 | 539,3 tok/s |
| Escritura sostenida (mediana) | 390,0 tok/s (rango 355,9-435,8; confirm 448,9) |
| Escritura general (`c1`) | 294,3 tok/s |
| Prefill de 4K a 512K | 4.656-6.635 tok/s |
| VRAM usada a 512K contexto | 22.758 MiB (22,2 GiB) con `gpu-unlock` |
| Ancho de banda DRAM (burst corto) | 969,9 GB/s (lectura SM sostenida 802-832 GB/s) |
| Tiempo de prefill | no disponible (la tabla se corta en la informacion proporcionada) |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval, GSM8K o MATH en la informacion disponible. La comparacion con modelos similares tampoco esta disponible en forma de datos cuantitativos.

## Requisitos de hardware

- VRAM estimada: 22.758 MiB (22,2 GiB) a 512K de contexto segun el autor, con el shard PLE de 11,52 GB en RAM del host y el resto (pesos base IQ4_XS 20,52 GB → parte residente en VRAM, drafter int8, vision y KV cache) en la GPU.
- GPU objetivo: una unica RTX 3090 de 24 GB con el modulo `gpu-unlock` v2.0.0, que elimina el limite de tasa mitad de tensor cores FP16/BF16/TF32 de las GeForce.
- Otros modelos: no disponible; la receta esta ajustada explicitamente a RTX 3090 (sm_86) con la build `sm_86` del motor `seppia`.
- Memoria del sistema: no disponible en detalle, pero se necesita al menos espacio para el shard PLE de 11,52 GB en RAM, adicional al resto del sistema.
- Opciones de despliegue: motor CUDA `seppia` (requerido para `SealKV`, PLE en host y DFlash2), llama.cpp (formato GGUF nativo), y los scripts de servicio del repositorio de GitHub del autor.
- Latencia y throughput: 539,3 tok/s mediana en Hard-20, 390 tok/s sostenido en escritura, 294,3 tok/s en escritura general y 4.656-6.635 tok/s de prefill entre 4K y 512K tokens, todo con un request a la vez y GPU en exclusiva.
- No se documentan opciones alternativas como vLLM, Ollama o TGI en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos de la misma categoria en la informacion disponible. Los modelos upstream citados en la ficha (ukisai/Swift-Qwen4-35B-A3B-GGUF, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF, RadixArk/Qwen4-35B-A3B-Dflash2) no son alternativas sino origen de ficheros del mismo stack.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|
| Este build (nexuslink) | ~35B totales / ~3B activos + PLE 20,5B | 512K | Apache-2.0 pesos; BUSL-1.1 motor seppia | HF + GitHub | 20/20 Hard-20, 8/8 tool calls (autor) |
| Alternativas de la misma clase | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo ha sido abliterado con la LoRA Heretic a escala 0.8: la eliminacion de rechazos puede degradar la calidad en tareas sensibles de seguridad y hacer que el modelo responda a peticiones daninas; debe usarse con filtros y politicas externas.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de factualidad; el modo "uncensored" aumenta la probabilidad de completar afirmaciones sin advertencias.
- Idiomas soportados: no disponibles; no se garantiza el comportamiento en castellano ni en otros idiomas.
- Licencias: los pesos son Apache-2.0, pero el motor `seppia` es BUSL-1.1 (gratis solo por debajo de 1M USD de uso comercial) y `gpu-unlock` es GPL-2.0 con implicaciones de kernel module en produccion.
- La configuracion esta ajustada a una RTX 3090 con `gpu-unlock`; en otras GPUs o sin el modulo, los numeros de rendimiento y la longitud de contexto pueden no cumplirse.
- Los benchmarks son propios del autor ("Hard-20 IQ", "needle recall"), en configuracion de un solo request y GPU exclusiva; no hay evaluaciones independientes.
- Requiere al menos 11,52 GB de RAM del host libres para el shard PLE, lo que excluye despliegues con poca memoria del sistema.
- La informacion disponible no detalla el dataset, la composicion de expertos ni el proceso de entrenamiento del modelo base, lo que limita una evaluacion rigurosa de procedencia.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/nexuslink/Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090
- GitHub del autor (scripts de servicio, configs de cliente y benchmarks): https://github.com/nexuslinkproductions/Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090
- Documento tecnico THEORY.md: https://github.com/nexuslinkproductions/Swift-Qwen4-35B-A3B-IQ4_XS-Heretic-LoRA-3090/blob/main/docs/THEORY.md
- Modelo base cuantizado (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA Heretic (OS-Software): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor seppia: https://github.com/sfumato-ai/seppia y https://github.com/zengjiajun0623/seppia
- Modulo gpu-unlock: https://github.com/Zagitta/gpu-unlock
- Perfil del autor en X: https://x.com/_nexuslink
