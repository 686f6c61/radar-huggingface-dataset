# ZeroYeanyi/Qwen4-HOPE-P37.5-Basalt-NVFP4

## Resumen

Qwen4-HOPE-P37.5-Basalt-NVFP4 es un paquete de pesos en formato de archivo unico para el motor de inferencia Basalt, derivado del checkpoint `aadeshdev/Qwen4-35B-A3B-HOPE` (rama `BF16/P37.5`). Se trata de una version del modelo Qwen4-35B-A3B sometida a una poda de expertos del 37,5 % mediante la tecnica HOPE (Higher-Order Pruning of Experts, desarrollada por AWS Labs), que reduce el numero de expertos enrutados por capa de 256 a 160, manteniendo 8 expertos activos por token. El resultado es un modelo MoE de aproximadamente 35 000 millones de parametros totales y 3 000 millones activos, con las proyecciones PLE, vision y el bloque MTP preservados.

El paquete ha sido convertido por el usuario ZeroYeanyi para el motor Basalt, aplicando cuantizacion NVFP4 a los pesos de los expertos, Q8_0 a las tablas PLE y una mezcla de Q6_K/Q8_0/BF16/F32 al resto de tensores. El formato NVFP4 exige hardware Blackwell (sm_120) y al menos 12 GB de VRAM, lo que restringe su uso a GPUs de ultima generacion. El objetivo del autor es ofrecer un despliegue de un solo archivo con carga rapida y consumo de memoria contenido: en una RTX 5070 Ti Laptop de 12 GB, la carga ocupa 13,3 GiB (repartidos entre VRAM y RAM) en 7,6 segundos.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una tecnica de poda de expertos publicada en arXiv (2609.18916), una cuantizacion FP4 de nueva generacion y un motor de inferencia especifico (Basalt) con soporte de decodificacion especulativa via MTP. No obstante, el modelo es un artefacto de conversion sin cambios en los valores de los pesos mas alla de la cuantizacion, con licencia Apache-2.0 y soporte unicamente de chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con poda de expertos HOPE y bloque MTP |
| Parametros totales | ~35 000 millones (heredado del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3000 millones (8 expertos activos por token) |
| Longitud de contexto | Hasta 131 072 tokens (probado en el paquete); 8192 en la configuracion de ejemplo |
| Tipos de cuantizacion | NVFP4 (expertos), Q8_0 (PLE, dense y tensores GGUF), Q6_K (dense), BF16/F32 (resto) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo unico propietario del motor Basalt) |
| Tamano del paquete | 35,90 GiB |
| Numero de expertos enrutados | 160 por capa (8 activos por token) |
| Expertos en bloque MTP | 256 (estructura original preservada) |
| Hardware requerido | GPU Blackwell (sm_120), >= 12 GB VRAM |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa en su version original. La tecnica HOPE (Higher-Order Pruning of Experts) reduce ese numero a 160 expertos por capa, es decir, una poda del 37,5 %, manteniendo el mismo numero de expertos activos por token (8). El bloque MTP (Multi-Token Prediction) se conserva intacto con sus 256 expertos originales, lo que permite decodificacion especulativa. Tambien se preservan las proyecciones PLE (n-gram embeddings), la proyeccion de vision y los tensores de "hiperconexion" (`hc8`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card del paquete de conversion no documenta el proceso de entrenamiento original de Qwen4-35B-A3B; solo indica que el checkpoint HOPE fue producido por AWS Labs y que este paquete es una conversion de formato sin alteracion de los valores de los pesos mas alla de la cuantizacion. La innovacion tecnica destacable es la propia poda HOPE, que reduce el coste de almacenamiento y computo de expertos manteniendo el rendimiento del modelo original, segun la publicacion asociada.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento de varios pasos con modo de "thinking" y presupuesto de razonamiento configurable (`--reasoning-effort high`, presupuesto de 16000 tokens).
- Generacion de codigo (Python verificado en la prueba de humo del autor; LiveCodeBench pendiente en la cola de evaluacion).
- Razonamiento matematico: 97 % en GSM8K sobre una muestra de 200 preguntas (194 correctas).
- Capacidades de vision a traves de la proyeccion `vision/mmproj`, activables con `--vision dynamic` (desactivadas por defecto).
- Decodificacion especulativa mediante el bloque MTP (256 expertos), con tasas de aceptacion del 54-63 % segun contexto.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; BFCL-v4 figura en la cola de evaluacion pero sin resultados publicados.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita; el modo de razonamiento con presupuesto de tokens sugiere soporte, pero no hay resultados de BFCL-v4.
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Generacion de codigo en produccion: el modelo genera codigo Python correctamente (verificado en la prueba de humo) y su ventana de contexto de hasta 131 072 tokens permite incluir repositorios completos o historiales largos de conversacion; la decodificacion especulativa con MTP a 135-144 tok/s lo hace viable para asistentes de codigo interactivos.
- Razonamiento matematico asistido: con un 97 % en GSM8K, es adecuado para tutoria de problemas aritmeticos y verificacion de calculos, usando el modo de razonamiento con presupuesto alto para descomponer problemas complejos.
- Atencion al cliente en chino e ingles: la ventana de contexto larga (hasta 131 072 tokens) permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia, aunque el soporte bilingue limita su uso a esos dos idiomas.
- Procesamiento de documentos largos: con 131 072 tokens de contexto y KV en int8, puede resumir o extraer informacion de informes extensos, contratos o transcripciones sin truncar.
- Despliegue en estaciones de trabajo con GPU Blackwell de gama media: con 12 GB de VRAM y un consumo de carga de 13,3 GiB (repartido entre VRAM y RAM), es adecuado para prototipado local en portatiles o equipos de sobremesa con RTX 50xx.
- Analisis de imagenes con vision activada: la proyeccion `vision/mmproj` permite entrada de imagenes en modo `dynamic`, util para tareas de descripcion o extraccion de informacion de capturas y documentos escaneados.
- Evaluacion de tecnicas de poda de expertos: como artefacto de investigacion, sirve para reproducir y comparar el efecto de HOPE frente al modelo base sin podar, con la ventaja de un unico archivo y carga en 7,6 segundos.

## Benchmarks y rendimiento

Resultados publicados en la model card (EvalScope 1.15.1, muestras reducidas):

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K | 97 % | 200 preguntas muestreadas, 194 correctas |
| IFEval | Pendiente | En cola de evaluacion nocturna |
| C-Eval | Pendiente | En cola de evaluacion nocturna |
| MMLU-Pro | Pendiente | En cola de evaluacion nocturna |
| BFCL-v4 | Pendiente | En cola de evaluacion nocturna |
| LiveCodeBench | Pendiente | En cola de evaluacion nocturna |
| XSTest | Pendiente | En cola de evaluacion nocturna |
| LongBench v2 | Pendiente | En cola de evaluacion nocturna |

Rendimiento de inferencia medido en RTX 5070 Ti Laptop 12 GB (Basalt v0.7.1):

| Metrica | Valor |
|---|---|
| Carga | 13,3 GiB (9,2 en cuda0 + 4,1 en RAM), 7,6 s |
| KV cache a 131 072 tokens, int8 | 0,3 / 1,7 GiB |
| Decode a 16K contexto, sin especulacion | 121 tok/s |
| Decode a 16K contexto, con MTP | 144 tok/s (aceptacion 63 %, dl=2,0) |
| Decode a 131 072 contexto, con MTP | 135 tok/s (aceptacion 54 %, exito de cache de expertos 95,7 %) |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB minimo (requisito del motor Basalt para FP4). En la prueba real, 9,2 GiB en GPU y 4,1 GiB en RAM del sistema.
- GPU recomendadas: cualquier GPU Blackwell (sm_120), como RTX 5070 Ti, RTX 5080, RTX 5090 o equivalentes profesionales. Ampere y Ada no pueden ejecutar la ruta FP4.
- Cabe en GPU de consumo: si, en RTX 50xx con 12 GB o mas (probado en RTX 5070 Ti Laptop de 12 GB).
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.basalt` y la dependencia de NVFP4.
- Latencia y throughput: 121 tok/s sin especulacion y 144 tok/s con MTP a 16K de contexto; 135 tok/s con MTP a 131 072 tokens. Carga en 7,6 s.
- Memoria adicional: la KV cache a 131 072 tokens en int8 ocupa 0,3 / 1,7 GiB; `--vram-reserve-mib 700 --ram-reserve-mib 1024` en la configuracion de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-HOPE-P37.5-Basalt-NVFP4 | ~35B totales, ~3B activos | 131 072 | Apache-2.0 | `.basalt` / Basalt | Objeto de esta ficha; requiere Blackwell |
| aadeshdev/Qwen4-35B-A3B-HOPE (BF16) | ~35B totales, ~3B activos | No disponible | Apache-2.0 | BF16 / safetensors | Modelo base sin cuantizar; 256 expertos por capa |
| Qwen/Qwen4-35B-A3B | ~35B totales, ~3B activos | No disponible | Apache-2.0 | safetensors | Modelo original sin poda; 256 expertos por capa |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere hardware Blackwell (sm_120): no funciona en Ampere ni Ada, lo que excluye la mayoria de GPUs del mercado de segunda mano y centros de datos con A100 o H100.
- Dependencia de un motor propietario: el formato `.basalt` solo lo interpreta el motor Basalt, sin soporte para vLLM, llama.cpp, Ollama o TGI.
- El router fusionado nativo solo cubre 256/512 expertos; con 160 expertos el motor recurre al `router_top10` generico, lo que reduce el rendimiento (unica diferencia de rendimiento conocida, sin impacto en correccion).
- La decodificacion especulativa con MTP (`--spec 8`) exige un fichero de perfil de expertos `qwen4exp-40x160.prof` en `data/profiles/`; sin el, el motor aborta con exit 2.
- Solo soporta chino e ingles; no hay soporte documentado de otros idiomas.
- Resultados de benchmarks incompletos: solo GSM8K esta publicado (97 %, muestra de 200); el resto de pruebas estan pendientes.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de XSTest ni de fidelidad publicadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de hardware Blackwell y del motor Basalt puede limitar la viabilidad en produccion.
- El paquete es una conversion de formato: no incorpora mejoras de calidad sobre el checkpoint HOPE original, solo cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZeroYeanyi/Qwen4-HOPE-P37.5-Basalt-NVFP4
- Modelo base (HOPE): https://huggingface.co/aadeshdev/Qwen4-35B-A3B-HOPE
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper HOPE: https://arxiv.org/abs/2609.18916
- Implementacion HOPE (AWS Labs): https://github.com/awslabs/HOPE
