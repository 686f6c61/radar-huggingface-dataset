# ric-fulop/MIT-CBA-Glimmer15-Blood

## Resumen

MIT-CBA-Glimmer15-Blood es un paquete de inferencia nativo para Apple Silicon que combina un motor escrito en Blood (lenguaje de programación de sistemas) con Metal, un conjunto de pesos GGUF cuantizados y un agente RLM multimodal para el modelo Muse Glimmer 1.5 30B. Lo publica el usuario ric-fulop en Hugging Face bajo licencia Apache 2.0, y parte del modelo base meta-models/Muse-Glimmer-1.5-30B y de la cuantización unsloth/Muse-Glimmer-1.5-30B-GGUF.

El problema que resuelve es concreto: ejecutar un modelo multimodal de unos 27.850 millones de parámetros en Macs de 16 GB y 32 GB de memoria unificada, donde el stack oficial muse-inference (basado en Python, PyTorch y ExecuTorch) agota la memoria o se queda sin margen para el sistema operativo. El bundle sustituye ese runtime por un binario único de 1,4 MB sin dependencias de Python, con caché de visión SHA-256, KV paginado en INT4 global, batching continuo para 8 clientes y decodificación especulativa con DFlash-2.

La relevancia actual está en la eficiencia: según el autor, el decode en streaming pasa de 30,9 a 50,6 tok/s (1,64x), el arranque en frío de 21,1 s a 0,34 s (62x) y el consumo estable de 19,94 GB a 14,13 GiB (-24%), con paridad bit-exacta 128/128 en decodificación especulativa voraz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + vision encoder ViT-G/14 de 50 capas) sobre el modelo base Muse Glimmer 1.5 30B; detalles internos de arquitectura del LLM no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K-256K (KV paginado en losas de 4K; 114,5 MiB en reposo con tope de 256K) |
| Tipos de cuantizacion | 15 formatos GGML soportados por el runtime: F32, F16, BF16, Q4_0, Q4_1, Q8_0, IQ4_NL, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, IQ3_XXS, IQ3_S, IQ2_S; el bundle incluye UD-Q2_K_XL (12,44 GB), DFlash-2 INT4-Q4_K (1,88 GB) y mmproj INT4 (1,66 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llm, dflash y mmproj) |

## Arquitectura y entrenamiento

El componente de modelo sigue el diseño de Muse Glimmer 1.5 30B: un LLM multimodal con codificador visual ViT-G/14 de 50 capas y pipeline image-text-to-text. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. Lo que aporta este repositorio es el runtime de inferencia: un binario macOS arm64 de 1,4 MB compilado a partir de 12.938 lineas de Blood, Metal y FFI de Objective-C, con codigo fuente en src/.

Las innovaciones tecnicas del motor incluyen decodificacion especulativa con DFlash-2 (modelo borrador INT4-Q4_K de 1,88 GB) con paridad 128/128 bit-exacta frente a la generacion voraz de referencia, KV cache global INT4 paginado de forma perezosa con mapeo unificado de memoria GGUF sin copia (newBufferWithBytesNoCopy), cache de vision por SHA-256 que evita re-codificar imagenes repetidas (0,000 ms), LRU en disco de prefijos de 8 ranuras (0 B de VRAM extra), batching continuo para 8 clientes SSE y un agente RLM nativo con busqueda en arbol paralela de 4-8 ramas.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline conversational).
- Comprension de imagen y texto (image-text-to-text) con vision encoder ViT-G/14 de 50 capas; codificacion de una imagen PNG 128x64 en 244-374 ms.
- Razonamiento multimodal multi-turno con reutilizacion de cache de vision y de prefijos de contexto.
- Tool calling / function calling: el autor verifica llamadas a herramienta (emision exacta de JSON para ipython) con 6,15 s de latencia, en paridad con el stack oficial.
- Modo agente RLM nativo (comando blood_cpp rlm) con bucle ipython sobre KV en vivo (0 ms de re-prefill) y 4-8 ramas paralelas.
- Decodificacion especulativa (DFlash-2) con paridad bit-exacta en modo voraz.
- Servidor multiusuario: 8 flujos SSE concurrentes con batching continuo y KV paginado.
- Contexto largo: 64K-256K segun perfil, con paginacion perezosa.
- Etiquetas think: la model card no menciona modo de razonamiento explicito.

## Casos de uso

- Ejecucion local de un modelo de 27,8B en Macs de 16 GB: el perfil de 11,88 GiB mas DFlash-2 (13,81 GiB) permite cargar el modelo donde muse-inference hace OOM, util para desarrolladores con memoria unificada limitada.
- Servidor multiusuario en Mac mini o Mac Studio: con 8 clientes SSE y hasta 97 tok/s en pico r8, sirve como backend de pruebas internas o demos sin GPU dedicada.
- Agente multimodal con herramientas: el bucle RLM con ipython y tool calling (6,15 s por llamada) sirve para automatizar analisis de imagenes e invocacion de codigo en un unico proceso.
- Atencion al cliente o asistentes con imagenes repetidas: la VisionCache por SHA-256 hace que un turno con la misma imagen cueste 0,000 ms de ViT, adecuado para conversaciones donde el usuario reenvia capturas.
- Pipelines de documentos de larga duracion: el contexto de hasta 256K con KV paginado (114,5 MiB en reposo) y LRU de prefijos en disco (TTFT de 9,65 s a 0,84 s en reutilizacion) permite procesar sesiones extensas con un solo Mac.
- Despliegue embebido sin Python: el binario de 1,4 MB arranca en 0,34 s y no depende de PyTorch ni ExecuTorch, lo que simplifica empaquetado en entornos macOS controlados.
- Evaluacion e investigacion con cuantizaciones multiples: al soportar 15 formatos GGML sin recompilar, permite comparar UD-Q2_K_XL frente a UD-Q4_K_XL o INT4-Q4_K en el mismo hardware.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en Apple M5 Max de 128 GB frente al stack oficial muse-inference (model.pte 8da4w):

| Metrica | Stock muse-inference | MIT-CBA-Glimmer15-Blood | Mejora |
|---|---|---|---|
| Arranque del servidor en frio | 21,1 s | 0,34 s (0,94 s con cache de FS fria) | 62x |
| Memoria estable (servidor completo) | 19,94 GB RSS | 14,13 GiB (11,88 GiB perfil 16 GB) | -24% |
| Memoria KV en reposo con tope 256K | Asignacion estatica inicial | 114,5 MiB (12,17 GB alloc GPU total) | >1,1 GB ahorrados |
| Decode puro en streaming (1.024 tokens) | 30,9 tok/s | 50,6 tok/s (aciertos medios 6,77/8, 151 ciclos) | +63,8% |
| Streaming extremo a extremo | 27,7-29,4 tok/s | 48,1 tok/s (TTFT 1,07 s) | +64-74% |
| Paridad especulativa voraz 128 tokens | - | 46,39 vs 25,43 tok/s, 128/128 bit-exacta | 1,82x sin perdida |
| Tool call (JSON de ipython) | 6,11 s | 6,15 s | ~1,0x |
| Vision turno 1 (PNG 128x64) | 3,79 s | 244-374 ms ViT, 0 B VRAM persistente | n/a |
| Vision turno 2 (imagen repetida) | Re-codifica ViT cada turno | 0,000 ms, 0 B pico GPU | n/a |
| Reutilizacion de prefijo multi-turno | 99,3% en RAM | 97,5% de acierto en disco (recarga 15,3 ms; TTFT 9,65 s a 0,84 s) | 11,5x TTFT |
| Batching continuo multi-cliente | Concurrencia 1 en 32 GB | 8 flujos SSE (39,0 tok/s SSE; 97,0 tok/s pico r8) | Nueva capacidad |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,88 GiB en estado estable para perfil de 16 GB, 13,81 GiB con DFlash-2 en un Mac mini de 16 GB; 14,13 GiB con servidor completo (DFlash-2, batching de 8 y KV con tope de 256K) en Macs de 32/64/128 GB.
- GPU recomendadas: Apple Silicon. Las mediciones se hicieron en Apple M5 Max de 128 GB; el autor indica compatibilidad con Macs de 16 GB, 32 GB, 64 GB y 128 GB con memoria unificada.
- GPUs NVIDIA no soportadas: el motor es macOS arm64 con Metal. No cabe en consumer GPU de NVIDIA segun la documentacion disponible.
- Opciones de despliegue: binario nativo blood_cpp con servidor HTTP/SSE (hasta 8 clientes), modo agente RLM (blood_cpp rlm), perfiles como --mmproj, --dflash, --max-batch 8 y --max-tail 512. No usa vLLM, llama.cpp, Ollama ni TGI; requiere pesos GGUF propios o de terceros seleccionados con --model.
- Latencia y throughput: decode 50,6 tok/s puro y 48,1 tok/s extremo a extremo; TTFT de 1,07 s; arranque 0,34 s; codificacion de imagen 244-374 ms; reutilizacion de prefijo 15,3 ms; pico de 97,0 tok/s con 8 clientes. Estas cifras se obtuvieron en un M5 Max y escalan segun el chip y la cuantizacion.
- Cuantizacion flexible: al soportar 15 formatos GGML, los Macs de 32 GB o mas pueden cargar checkpoints de 4 bits como UD-Q4_K_XL o INT4-Q4_K via --model sin recompilar.

## Comparativa con modelos similares

No se dispone de datos de comparativas con otros modelos de la misma categoria en la informacion proporcionada. La unica comparacion documentada es frente al stack oficial muse-inference para el mismo modelo base:

| Aspecto | muse-inference (oficial) | MIT-CBA-Glimmer15-Blood |
|---|---|---|
| Runtime | Python + PyTorch + ExecuTorch + Helion | Binario nativo de 1,4 MB (Blood + Metal), sin dependencias |
| Pesos | model.pte 8da4w de 17,9 GB | GGUF UD-Q2_K_XL de 12,44 GB + DFlash-2 1,88 GB + mmproj 1,66 GB |
| Memoria estable | 19,94 GB RSS | 14,13 GiB (11,88 GiB perfil 16 GB) |
| Macs de 16 GB | No ejecuta (OOM) | Si, 11,88 GiB |
| Contexto maximo | 128K estatico | 256K con KV paginado |
| Concurrencia | 1 (bloqueada en 32 GB) | 8 clientes SSE |
| Decode | 30,9 tok/s | 50,6 tok/s (48,1 extremo a extremo) |
| Licencia | No disponible | Apache 2.0 |

## Limitaciones y advertencias

- Solo ingles: el modelo declara language: en, por lo que la calidad en castellano no esta verificada y no se recomienda su uso en produccion para otros idiomas.
- Arquitectura y entrenamiento del LLM base no documentados en la ficha; los detalles de diseno interno (tipo de atencion, MoE o denso) deben consultarse en la model card de meta-models/Muse-Glimmer-1.5-30B.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras del autor miden rendimiento, no exactitud.
- Restriccion de plataforma: el binario es macOS arm64 con Metal; no funciona en Linux, Windows ni aceleradores NVIDIA como los admitidos por llama.cpp o vLLM.
- La cuantizacion UD-Q2_K_XL de 2 bits reduce la fidelidad respecto al modelo original; el autor recomienda cuantizaciones de 4 bits en Macs de 32 GB o mas, y ninguna comparativa de calidad entre cuantizaciones esta publicada.
- Licencia: el repositorio es Apache 2.0, pero el modelo base y las cuantizaciones provienen de meta-models y unsloth; conviene verificar los terminos de uso del modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes; el proyecto es nuevo y el soporte y la comunidad son limitados.
- La paridad especulativa 128/128 se midio solo en modo voraz; el comportamiento en muestreo aleatorio no esta verificada.
- La memoria y el throughput dependen del chip: las cifras son de un M5 Max de 128 GB y no deben extrapolarse sin medir en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ric-fulop/MIT-CBA-Glimmer15-Blood
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion GGUF del modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Lenguaje Blood: https://blood-lang.org
