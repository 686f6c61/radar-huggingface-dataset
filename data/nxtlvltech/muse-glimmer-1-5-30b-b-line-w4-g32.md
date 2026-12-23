# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32

## Resumen

Muse-Glimmer-1.5-30B-B-Line-W4-g32 es una cuantizacion de 4 bits con agrupacion fina (grupo 32, `int4_asym_g32`) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `nxtlvltech`. El paquete ocupa 16,13 GB (16,1 GB en el repositorio de Hugging Face) y esta pensado para GPUs Intel Arc Pro B70 ejecutando el runtime B-Line, un fork modificado de Xenithium de Niluthon.

El modelo resuelve el problema de desplegar un modelo denso de 30.000 millones de parametros en VRAM de gama profesional con aceleracion XMX de Intel. Ademas de funcionar como pack autonomo de inferencia rapida en W4-g32, sirve como pack base (embeddings, normas y configuracion) que se combina con el overlay oficial INT4 QAT de Meta (`XEN_MUSE_QAT_FULL=1`) para aprovechar la ruta INT8xINT4 de oneDNN.

Su relevancia actual radica en que demuestra un ecosistema de cuantizacion y decodificacion especulativa (drafter Muse DBlaze) optimizado especificamente para hardware Intel Arc, con cifras de rendimiento publicadas de hasta 399,4 tok/s en configuraciones de 4x B70 con streaming SSE de OpenAI. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Muse-Glimmer-1.5-30B; 39 capas con atencion deslizante + 13 capas globales segun la KV cache descrita) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens en configuracion multi-usuario (`8 x 1M` en 48,4 GiB con 2x B70); ventana de 128K documentada con KV cache de ~965 MB (int8) o ~526 MB (int4) por usuario |
| Tipos de cuantizacion | INT4 asimetrico con grupo 32 (`int4_asym_g32`); KV cache en int8 o int4; overlay opcional INT4 QAT INT8xINT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario del runtime B-Line/Xenithium (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El pack es una cuantizacion post-entrenamiento del modelo `Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs. La arquitectura subyacente es un transformer denso con atencion hibrida: la model card menciona 39 capas con atencion deslizante y 13 capas globales, lo que explica el coste reducido de la KV cache (526 MB por usuario a 128K con `--kv int4`). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del pack reside en la cuantizacion de grupo 32 sobre pesos de 4 bits y en su integracion con el runtime B-Line: decodificacion especulativa mediante el drafter Muse DBlaze (`DBlaze-P7`, 5,20 GB, entrenado on-policy con `temp=1.0` en VRAM de Intel B70), ruta XMX INT8xINT4 de oneDNN para los pesos QAT oficiales de Meta, y una tecnica de "lossless copy lookup" (`--copy-lookup 1`) que acelera edicion de codigo hasta 1.781 tok/s sin coste en VRAM. Tambien se documenta un encoder de vision ViT-G/14 de 50 capas (pack Vision-Q8 de 2,05 GB) que puede ejecutarse en GPU (64 ms) o en CPU (0 GB de VRAM).

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con ventanas documentadas de hasta 128K y 1M tokens por usuario.
- Razonamiento matematico evaluado en GSM8K (20 prompts held-out).
- Capacidad multimodal de vision mediante el pack Vision-Q8 (ViT-G/14), con 22/22 aciertos en preguntas visuales segun el autor.
- Edicion de codigo acelerada mediante copy lookup lossless.
- Servidor HTTP compatible con streaming SSE de OpenAI, con soporte multi-usuario (`--slots 8`).
- Decodificacion especulativa con drafter dedicado (Muse DBlaze) y arboles de especulacion configurables (`tw15`, `tw23`).
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Servidor de inferencia de alta concurrencia: con `--slots 8` el pack sostiene 8 usuarios simultaneos con contextos de 1M tokens en 48,4 GiB (2x B70) o 20,4 GiB por tarjeta (4x B70), lo que lo hace adecuado para backends de chat multiusuario con sesiones largas.
- Edicion de codigo asistida: la funcion `--copy-lookup 1` alcanza 1.781 tok/s en modo greedy con 33,2 tokens por paso y cero coste de VRAM, ideal para tareas de reescritura o parcheo de ficheros donde gran parte del texto se copia literalmente.
- Atencion al cliente automatizada: la ventana de 128K con KV cache int4 (~526 MB por usuario) permite mantener historiales de conversacion extensos sin agotar VRAM en una sola Arc Pro B70.
- Analisis de documentos largos con preguntas y respuestas: el autor reporta 4/4 en pruebas de needle-in-a-haystack a contexto largo con KV int4, util para extraccion de informacion en contratos o informes extensos.
- Procesamiento de imagenes con preguntas abiertas: el pack Vision-Q8 responde preguntas visuales con 22/22 aciertos y 64 ms de latencia, y puede ejecutarse en CPU sin consumir VRAM cuando esta no es critica.
- Razonamiento matematico por lotes: los 20 prompts GSM8K held-out con 600 tokens de salida sirven de referencia para pipelines de resolucion de problemas aritmeticos con throughput sostenido de 164,7 tok/s en una sola B70.
- Despliegue en entornos con VRAM limitada: el pack IQ4-XS de la misma coleccion (14,83 GB) cubre tarjetas de 24 GB como la Arc Pro B60, mientras W4-g32 actua como base para el overlay QAT cuando se busca maxima velocidad.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento (throughput) sobre 20 prompts GSM8K held-out, no de precision en benchmarks academicos como MMLU o HumanEval.

| Configuracion | Muestreo | 1x B70 | 2x B70 | 4x B70 |
|---|---|---|---|---|
| B-Line + Muse DBlaze (tw15, K=15) | temp=1.0, p=0.95, k=64 | 164,7 tok/s | 243,6 tok/s | 317,9 tok/s (pico 413,6) |
| B-Line + Muse DBlaze (tw23, arbol 24 filas) | temp=1.0, p=0.95, k=64 | 170,3 tok/s | 249,1 tok/s | 302,4 tok/s |
| B-Line + Muse DBlaze (servidor HTTP) | temp=0.0 greedy | 193,9-200,2 tok/s | 294,8-298,9 tok/s | 399,4 tok/s |
| B-Line + Muse DBlaze (CLI directo, 256 tok) | temp=0.0 greedy | no disponible | 385,3 (pico 524) | 471,9 (pico 683) |
| Multi-usuario (`--slots 8`) | temp=1.0 | no disponible | 507,8 (8K) / 323,1 (128K) | 277,4 agregado |
| Copy lookup (`--copy-lookup 1`) | temp=1.0 / 0.0 | no disponible | 1.165 / 1.781 tok/s | 33,2 tok/paso |
| Muse Vision (`--vision 1` / `--vision-cpu 1`) | GPU / CPU | 64 ms / 0 GB | 64 ms / 0 GB | 64 ms / 0 GB |

Ademas, el autor reporta una divergencia KL de 0,00189 frente a BF16 para el pack Mix-B22 y de 0,00823 para Mix-A18; no se indica el valor KL especifico de W4-g32. La paridad de calidad de la KV cache int4 se documenta como 4/4 en needle-in-a-haystack y 20/20 en GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 16,13 GB en disco; con KV cache int4 a 128K (~526 MB por usuario), un despliegue de un usuario cabe en una GPU de 24 GB. Para 1M de contexto se documentan 3,69 GiB por usuario.
- GPU recomendadas: Intel Arc Pro B70 (objetivo principal, validado en configuraciones de 1, 2 y 4 tarjetas); Intel Arc Pro B60 (24 GB) para el pack IQ4-XS.
- Cabe en consumer GPU: no hay datos de validacion en GPUs de consumo (RTX 4090 u otras); el runtime B-Line esta orientado a XMX de Intel Arc.
- Opciones de despliegue: runtime B-Line v1.4.0-rc1 (fork de Xenithium), con servidor HTTP compatible con SSE de OpenAI y CLI directo. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 64 ms para el encoder de vision; entre 164,7 y 200,2 tok/s en una B70 segun configuracion; hasta 399,4 tok/s en servidor HTTP con 4x B70; 1.781 tok/s con copy lookup en 2x B70.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-B-Line-W4-g32 (este pack) | 30B denso | Hasta 1M (128K documentado) | B-Line/Xenithium | Apache-2.0 | Hugging Face (162 descargas) |
| Muse-Glimmer-1.5-30B-B-Line-Mix-B22 | 30B denso | Igual que el base | B-Line/Xenithium | Apache-2.0 | Hugging Face, 21,85 GB |
| Muse-Glimmer-1.5-30B-B-Line-Mix-A18 | 30B denso | Igual que el base | B-Line/Xenithium | Apache-2.0 | Hugging Face, 18,19 GB |
| Muse-Glimmer-1.5-30B-B-Line-IQ4-XS | 30B denso | Igual que el base | B-Line/Xenithium | Apache-2.0 | Hugging Face, 14,83 GB |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B denso | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de otros ecosistemas (Llama, Qwen, Mistral), por lo que la comparativa se limita a los packs de la misma coleccion.

## Limitaciones y advertencias

- El pack esta optimizado exclusivamente para GPUs Intel Arc Pro B70 con el runtime B-Line; no hay evidencia de funcionamiento en CUDA ni en otros motores de inferencia.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- El formato de pesos es propietario del runtime B-Line/Xenithium; no se ofrece safetensors ni GGUF, lo que limita la portabilidad.
- Los benchmarks publicados son de throughput sobre 20 prompts GSM8K y pruebas de needle-in-a-haystack, sin resultados de precision en MMLU, HumanEval u otros conjuntos estandar.
- El modelo base es de Meta Superintelligence Labs y la licencia Apache-2.0 permite uso comercial, pero el runtime B-Line es un fork de terceros (Niluthon/Xenithium) cuya madurez de produccion no se detalla.
- La cuantizacion a 4 bits con grupo 32 introduce degradacion de calidad no cuantificada de forma explicita para este pack concreto (solo se publican KL para Mix-B22 y Mix-A18).
- El pack Vision-Q8 y el drafter DBlaze-P7 son repositorios separados; el despliegue multimodal o especulativo completo requiere descargar varios paquetes.
- La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de descargas (162) y likes (1) sugieren un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pack Mix-B22: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Pack Mix-A18: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Pack IQ4-XS: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS
- Pack Vision-Q8: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Vision-Q8
- Drafter DBlaze-P7: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
- Runtime B-Line v1.4.0-rc1: https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.0-rc1
