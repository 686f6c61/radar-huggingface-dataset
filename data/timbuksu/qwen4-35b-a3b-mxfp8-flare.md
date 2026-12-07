# timbuksu/Qwen4-35B-A3B-MXFP8-FLARE

## Resumen

Qwen4-35B-A3B-MXFP8-FLARE es un runtime core empaquetado y firmado para el modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token. Lo publica el usuario timbuksu a partir de dos artefactos previos: el checkpoint cuantizado en MXFP8 de eidonix y el drafter de difusion por bloques DFlash2 de RadixArk. El resultado es un paquete listo para servir con Flare, un motor de inferencia nativo en Rust que ejecuta kernels CUDA precompilados y grafos CUDA capturados sin runtime de Python ni compilacion en caliente.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de empaquetado de inferencia: pesos MXFP8, tablas de embeddings n-gram en FP8 servidas desde disco o RAM del host, y decodificacion especulativa con un drafter de difusion por bloques. Por otro, ilustra las limitaciones de estos artefactos tan especializados: el paquete solo funciona en una GPU NVIDIA Blackwell SM120 de 96 GiB (RTX PRO 6000), no es cargable por Transformers, vLLM, SGLang ni llama.cpp, y el propio autor reconoce que el rendimiento en servicio aun no se ha medido.

El contexto declarado alcanza 1.048.576 tokens, la concurrencia maxima es 32 y el pipeline es image-text-to-text, por lo que el modelo admite entrada de imagen ademas de texto. La licencia es Apache-2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion QSA, hiper-conexiones, torre de vision y tabla de embeddings n-gram PLE (engram) |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (top-8 de 256 expertos por capa, 40 capas) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (E4M3 + escalas E8M0 de grupo 32) en expertos enrutados y atencion densa; FP8_E4M3_GLOBAL en la tabla PLE; BF16 en capas densas 0-3, indexadores QSA, embeddings, lm_head, normas, hiper-conexiones y torre de vision; KV cache FP8 E4M3 con claves selectoras BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (runtime core propietario de Flare, no cargable por frameworks estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos por capa, de los que se activan los 8 mejores por token, lo que da 3B parametros activos sobre 35B totales. Incorpora atencion QSA con indexadores `index_qk_proj`, hiper-conexiones y una tabla de embeddings n-gram PLE (engram) en la capa 1 de 19,07 GiB en FP8. La torre de vision justifica el pipeline image-text-to-text. El paquete FLARE no reentrena nada: es una exportacion del checkpoint MXFP8 de eidonix con el drafter DFlash2 de RadixArk, preparada con `ignition export` sobre una RTX PRO 6000 Blackwell.

La innovacion tecnica principal es la decodificacion especulativa con un drafter de difusion por bloques de 5 capas causales que propone hasta 7 tokens por ronda, verificados contra el `lm_head` exacto en BF16 del modelo objetivo. El runtime Flare sirve 120 grafos CUDA capturados (5.678 kernels en 3.753 modulos) desde Rust, con kernels precompilados y sin compilacion en tiempo de ejecucion. La tabla PLE queda fuera de la VRAM de la GPU y se sirve desde disco por defecto o desde RAM del host con `--embedding-table-storage ram`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Entrada de imagen y texto (pipeline image-text-to-text), con concurrencia de imagen de 4.
- Mezcla de expertos con 3B parametros activos, orientada a throughput alto en una sola GPU.
- Decodificacion especulativa integrada (hasta 7 tokens borrador por ronda) y grafos no especulativos alternativos mediante `--include-no-mtp`.
- Servicio concurrente de hasta 32 peticiones simultaneas con chunk de prefill de 4096 tokens.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de largo contexto en una sola GPU: con 1.048.576 tokens de ventana, el modelo puede procesar documentos completos, bases de codigo o historiales extensos sin trocear, aprovechando el prefill por chunks de 4096 tokens y la concurrencia de 32.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre tablas, diagramas o capturas dentro de un mismo flujo, con hasta 4 imagenes concurrentes.
- Despliegue on-premise con huella de VRAM fija: el core ocupa 38,89 GiB fijos mas KV cache, lo que facilita el dimensionamiento en un nodo con RTX PRO 6000 Blackwell de 96 GiB y evita sorpresas de memoria en produccion.
- Backend de agentes con decodificacion especulativa: el drafter DFlash2 reduce el coste por token generado en cargas de salida larga, adecuado para pipelines de agentes que encadenan muchas llamadas cortas.
- Prototipado de investigacion en cuantizacion MXFP8: el paquete documenta la receta completa (capas BF16 sensibles, expertos MXFP8, KV cache FP8) y sirve como referencia reproducible para experimentos de cuantizacion en Blackwell.
- Evaluacion de motores de inferencia alternativos: util para comparar Flare frente a vLLM o SGLang sobre el mismo modelo base, aunque el artefacto no sea portable entre motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el throughput en servicio y la paridad de generacion en vivo no se han medido todavia sobre este core exportado. Solo se documentan datos de preparacion: 120 grafos CUDA capturados, 5.678 kernels en 3.753 modulos, 791/791 kernels ajustados y 155/155 compilaciones de forward completadas.

## Requisitos de hardware

- VRAM fija del core: 38,89 GiB (37.844,86 MiB de pesos y constantes, 1.232 MiB de pool de captura de grafos, 574,07 MiB de tensores auxiliares y 140,42 MiB de E/S de grafos y estado persistente), mas la KV cache correspondiente a la concurrencia y el contexto utilizados.
- GPU soportada: una unica NVIDIA Blackwell SM120 (`gb202`) de 96 GiB, como la RTX PRO 6000 Blackwell Server Edition. No cabe en una RTX 5090 de 32 GiB.
- Almacenamiento: el repo pesa 60,5 GB; la tabla PLE de 19,07 GiB se sirve desde disco por defecto o desde RAM del host con `--embedding-table-storage ram`, lo que exige memoria del sistema adicional.
- Despliegue: exclusivamente mediante el runtime Flare (`flare run`). No es cargable por vLLM, SGLang, llama.cpp, Ollama, TGI ni Transformers; para esos motores debe usarse el checkpoint fuente `eidonix/Qwen4-35B-A3B-MXFP8`.
- Latencia y throughput: no disponibles; no medidos sobre este core.
- Arranque desatendido: requiere aprobar explicitamente el publisher `timbuksu` y la huella SHA-256 de su clave de firma Ed25519.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8-FLARE (este) | 35B totales, 3B activos | 1.048.576 | MXFP8, FP8, BF16 mixto | Apache-2.0 | Solo Flare en SM120 de 96 GiB |
| eidonix/Qwen4-35B-A3B-MXFP8 | 35B totales, 3B activos | no disponible | MXFP8 (ModelOpt) | Apache-2.0 | Frameworks estandar que carguen ModelOpt |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, 3B activos | no disponible | no disponible | no disponible | Drafter para decodificacion especulativa |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | BF16 original | Apache-2.0 | Transformers, vLLM, SGLang, llama.cpp |

La comparativa de rendimiento frente a alternativas no esta disponible: no hay benchmarks publicados para este core ni datos numericos de los modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad nula: el artefacto solo funciona con el runtime Flare y una GPU SM120 de 96 GiB; no es cargable por Transformers, vLLM, SGLang ni llama.cpp.
- Rendimiento no verificado: el autor declara que el throughput en servicio y la paridad de generacion no se han medido sobre este core exportado.
- Requisito de memoria del host: usar la tabla PLE en RAM exige alojar 19,07 GiB adicionales fuera de la GPU; en modo disco, la latencia de acceso depende del almacenamiento.
- Firma y confianza: el arranque interactivo exige aceptar manualmente el publisher y su clave; el modo desatendido requiere pasar flags `--dangerously-*`, lo que traslada la responsabilidad de verificacion al operador.
- Sesgos y alucinacion: no disponible en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B, no documentados aqui.
- Idiomas: no disponible; no se declara cobertura linguistica en la model card.
- Licencia: Apache-2.0 heredada del modelo base, sin restricciones adicionales declaradas por el empaquetador, aunque conviene revisar los terminos del checkpoint fuente de eidonix.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, publicacion reciente y sin validacion comunitaria; tratarlo como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE
- Checkpoint fuente MXFP8: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime de inferencia: NVIDIA/hyperflare-inference (commit 4a1a5cc1)
- Kernels: local-inference-lab/flashinfer (commit 0c7f0878)
- Recetas: local-inference-lab/hyperflare-recipes (commit 6a411e94), issues #165 y #202
