# xero0000/Gemma-4-26B-A4B-It-ESE-Mobile-GGUF

## Resumen

Gemma-4-26B-A4B-It-ESE-Mobile-GGUF es una cuantizacion experimental de tipo GGUF del modelo google/gemma-4-26B-A4B-it, publicada por el usuario xero0000 bajo licencia Gemma. Se trata de una variante hibrida de cuantizacion disenada especificamente para ejecutar un modelo MoE de 26.000 millones de parametros totales (con 4.000 millones activos, segun la nomenclatura A4B) en telefonos Android de gama alta con 12 GB de RAM, como el Samsung Galaxy S25 Ultra con Snapdragon 8 Elite, y tambien en GPUs NVIDIA de consumo.

El trabajo combina dos esquemas de cuantizacion distintos segun la sensibilidad de cada tensor: IQ1_KT/IQ2_KT con codificacion de escala conjunta de 5 pasadas (ESE_KT_JCD=5) sobre las proyecciones ffn_gate_up_exps, e IQ3_KS_R16 (3,19 bits por peso, con escala K no lineal intercalada cada 16 filas) sobre ffn_down_exps, cuya anchura de fila es 704 y no es divisible por 256. El resultado es un unico archivo GGUF de 7,49 GiB que, segun el autor, obtiene 12/12 en una bateria de tareas ejecutables de codigo, matematicas y JSON.

Su relevancia radica en que demuestra que un MoE de esta escala puede ejecutarse en movil con decodificacion de aproximadamente 14 tok/s en rafaga y 11,8 tok/s sostenidos, gracias al motor de streaming de expertos Expert Streaming Engine (ESE) v2.4.1, que reduce el buffer de computo de 1.029,50 MiB a 130,75 MiB y habilita cache de prefijo FlashKV sobre UFS 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion pura: 25 capas de atencion de ventana deslizante (SWA) y 5 de atencion completa, sin estado recurrente |
| Parametros totales | 26B (segun nomenclatura del modelo base: 26B-A4B) |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | 8.192 tokens en la configuracion movil recomendada; hasta 32.768 tokens en la configuracion de escritorio CUDA |
| Tipos de cuantizacion | Hibrida: IQ1_KT/IQ2_KT (ffn_gate_up_exps), IQ3_KS_R16 a 3,19 bpw (ffn_down_exps, anchura 704), IQ4_KS_R16 (ffn_down denso), Q5_K/Q4_K (atencion y token_embd); KV cache en q4_0 |
| Idiomas soportados | No disponible (la model card no detalla la cobertura linguistica de esta cuantizacion) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | GGUF (un unico archivo de 7,49 GiB, sin sidecar Engram) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, un transformer de tipo mezcla de expertos con 26.000 millones de parametros totales y 4.000 millones activos por token. La model card de esta cuantizacion indica que Gemma-4 emplea atencion pura, con 25 capas de atencion de ventana deslizante y 5 capas de atencion completa, y sin estado recurrente (a diferencia de arquitecturas hibridas recurrentes o DeltaNet). Esta ausencia de estado recurrente es lo que permite aplicar cache de prefijo persistente FlashKV sobre almacenamiento UFS 4.0.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. La innovacion tecnica de esta publicacion reside en la cuantizacion y en el motor de ejecucion: el reparto hibrido de precision entre tensores, los kernels nativos ARM64 NEON (i8mm) y CUDA para la anchura de fila 704, la decodificacion especulativa mediante SAM (ngram-mod) y el motor Expert Streaming Engine v2.4.1, que incluye --defer-experts para IQ3_KS_R16, compresion del buffer de computo con ggml_softcap_inplace y parametros -b 256 -ub 128, y la cache FlashKV con io_uring y CRC32C por hardware.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional (modelo -it, ajustado para instrucciones).
- Generacion de codigo ejecutable: la model card reporta 12/12 en tareas como LRUCache, merge_intervals, Dijkstra, Trie, programacion dinamica de expresiones regulares, ordenacion topologica y mediana de dos arrays ordenados en O(log min(m,n)).
- Matematicas: algebra, combinatoria y aritmetica modular evaluadas en la bateria de 12 tareas.
- Generacion de JSON y llamadas a herramientas (tool calling), con soporte de plantilla Jinja (--jinja).
- Modo de razonamiento desactivable mediante enable_thinking: false, usado en las pruebas del autor.
- Ejecucion en Android mediante ESE Studio y en escritorio mediante llama-server con CUDA.
- Cache de prefijo entre turnos y reinicios del servidor con FlashKV (hasta 176 tokens de prefijo restaurados en las pruebas).
- Decodificacion especulativa con SAM (ngram-mod), con una mejora reportada del 19% en tareas de refactorizacion de codigo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en movil: el modelo puede generar y corregir funciones completas (estructuras de datos, algoritmos de grafos, expresiones regulares) en un telefono Android de 12 GB, con 49,46 tok/s de prefill y 14,46 tok/s de decodificacion en rafaga, suficiente para completar funciones de decenas de lineas en pocos segundos.
- Atencion al cliente y chat multi-turno en dispositivo: con 8.192 tokens de contexto y cache FlashKV que persiste el prompt de sistema entre turnos y reinicios (TTFT de 6.197 ms a 1.255 ms, 4,94 veces mas rapido), es adecuado para agentes conversacionales que deben mantener instrucciones largas sin reenviarlas.
- Automatizacion de herramientas y JSON en local: el soporte de --jinja y la puntuacion 12/12 en tareas de tool-call JSON permiten integrarlo como backend de agentes que emiten llamadas estructuradas sin depender de la nube.
- Refactorizacion de codigo asistida con decodificacion especulativa: el modo SAM (ngram-mod) acelera un 19% la decodificacion en ediciones de codigo, util para tareas repetitivas de renombrado, extraccion de funciones o correccion de imports.
- Servidor local en escritorio con tres GPUs NVIDIA: en configuracion CUDA con -ngl 99 y 32.768 tokens de contexto, el autor reporta 157,5 tok/s de media y 238,6 tok/s de pico, apto para entornos de desarrollo que necesitan un asistente de codigo de baja latencia sin salida a internet.
- Evaluacion e investigacion de cuantizacion extrema en MoE: el repositorio incluye una ablacion comparativa (JCD=0 frente a JCD=5, y un hibrido IQ2_KT de 8,08 GiB con 10/12) que sirve como referencia para estudiar el impacto de la precision en tensores sensibles de un MoE.
- Despliegue en entornos con restricciones de memoria: el unico archivo de 7,49 GiB y el buffer de computo de 130,75 MiB permiten ejecutar el modelo en dispositivos donde un GGUF convencional de 26B no cabria.

## Benchmarks y rendimiento

Bateria de 12 tareas ejecutables de codigo, matematicas y JSON (enable_thinking: false, --jinja):

| Candidato | Tamano | Puntuacion | Notas |
|---|---:|---:|---|
| Baseline (ESE_KT_JCD=0, mismo mapa de tensores) | 7,49 GiB | 11/12 (91,7%) | Fallo en el import de LRUCache |
| Gemma-4-26B-A4B-It-ESE-Pocket-KT1-KS3-JCD5.gguf (JCD=5) | 7,49 GiB | 12/12 (100,0%) | Version seleccionada |
| Hibrido IQ2_KT en todas las capas (JCD=5) | 8,08 GiB | 10/12 (83,3%) | Mayor huella y menor puntuacion |

Rendimiento en Samsung Galaxy S25 Ultra (12 GB, Snapdragon 8 Elite, UFS 4.0, ESE v2.4.1, contexto 8K, KV q4_0, --defer-experts):

| Configuracion | Prefill (tok/s) | Decodificacion (tok/s) | Telemetria |
|---|---:|---:|---|
| CPU (-t 8, K=8, rafaga) | 49,46 | 14,46 | Buffer de computo de 130,75 MiB, graph splits = 1 |
| CPU (-t 8, -ser 4,0.15, TopK=6 + SER, sostenido 96 s) | 42,43 | 11,76 - 11,83 | Gobernador walt (+69% frente a performance fijado) |
| llama-server --jinja + FlashKV UFS 4.0 | 35,02 en frio | 9,56 - 11,87 | 176 tokens de prefijo restaurados, TTFT 4,94 veces menor |
| llama-server --jinja + SAM (ngram-mod) | 49,27 | 11,30 (+19%) | Borradores especulativos n-gram en edicion de codigo |

Rendimiento en escritorio con tres GPUs NVIDIA (CUDA): 157,5 tok/s de media y 238,6 tok/s de pico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo GGUF ocupa 7,49 GiB; en movil se ejecuta con 12 GB de RAM totales y un buffer de computo de 130,75 MiB (frente a 1.029,50 MiB sin las optimizaciones). En escritorio con CUDA, el autor no detalla el reparto de VRAM por GPU.
- GPU recomendadas en escritorio: configuracion de tres GPUs NVIDIA con -ngl 99; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita; el autor indica que el modelo esta pensado para "GPUs NVIDIA de consumo" pero solo reporta cifras de una configuracion de tres GPUs.
- Movil: verificado en Samsung Galaxy S25 Ultra (SM-S938U1, Snapdragon 8 Elite, 12 GB, UFS 4.0) con kernels ARM64 NEON i8mm.
- Opciones de despliegue: ESE Studio v2.4.1 para Android, ESE CLI (llama-server) en Android, Linux y escritorio, con soporte de --jinja, FlashKV, SAM (ngram-mod) y --defer-experts. Requiere Expert Streaming Engine v2.4.1 o superior.
- Latencia y throughput: prefill de 49,46 tok/s y decodificacion de 14,46 tok/s en rafaga en movil; 11,76-11,83 tok/s sostenidos; TTFT de 1.255 ms con FlashKV frente a 6.197 ms sin cache; 157,5 tok/s de media en escritorio CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-It-ESE-Mobile-GGUF (esta ficha) | 26B totales / 4B activos | 8K movil, 32K escritorio | 12/12 en bateria propia; 14,46 tok/s en S25 Ultra | Gemma | GGUF en Hugging Face, requiere ESE v2.4.1 |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / 4B activos | No disponible | No disponible en la informacion | Gemma | Pesos originales en Hugging Face |
| Hibrido IQ2_KT en todas las capas (misma familia) | 26B totales / 4B activos | 8K | 10/12 en la misma bateria; 8,08 GiB | Gemma | Variante descartada por el autor |
| Baseline ESE_KT_JCD=0 (misma familia) | 26B totales / 4B activos | 8K | 11/12 en la misma bateria; 7,49 GiB | Gemma | Variante de ablacion |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ1_KT/IQ2_KT en las proyecciones ffn_gate_up_exps implica una perdida de precision considerable; el propio autor muestra que variantes con mas bits (IQ2_KT en todas las capas, 8,08 GiB) obtienen peor puntuacion (10/12), lo que indica que el resultado depende fuertemente del reparto de precision y no es extrapolable.
- La evaluacion se limita a una bateria propia de 12 tareas ejecutables con enable_thinking: false; no hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, por lo que el rendimiento general no esta validado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base; se recomienda validar la calidad antes de usarlo en produccion.
- Requiere Expert Streaming Engine v2.4.1 o superior para --defer-experts con IQ3_KS_R16 y para el soporte CUDA mmq_id; no funciona con versiones estandar de llama.cpp sin estas modificaciones.
- La ventana de contexto en movil se limita a 8.192 tokens en la configuracion recomendada; ampliarla aumenta el consumo de memoria y reduce el margen en dispositivos de 12 GB.
- El rendimiento sostenido en movil depende del gobernador termico: el autor reporta 11,76-11,83 tok/s con el gobernador walt frente a valores inferiores con performance fijado, por lo que la latencia puede degradarse bajo carga prolongada.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar sus terminos antes de desplegar el modelo en productos.
- No se detalla la cobertura de idiomas ni el comportamiento multilingue de esta cuantizacion; no hay datos sobre sesgos ni tasas de alucinacion.
- La model card incluye imagenes de la interfaz ESE Studio Android que no forman parte del paquete de pesos; el repositorio ocupa 8,0 GB, por encima del archivo GGUF de 7,49 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/xero0000/Gemma-4-26B-A4B-It-ESE-Mobile-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Expert Streaming Engine (ESE): https://github.com/xero00000/expert-streaming-engine
- Releases de ESE Studio: https://github.com/xero00000/expert-streaming-engine/releases
