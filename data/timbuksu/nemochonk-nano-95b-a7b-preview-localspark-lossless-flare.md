# timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE es un paquete de inferencia (runtime core) publicado por el usuario timbuksu sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (revision 9cd610c3f4de49ebdaed5ca745acee74757713d6). No es un modelo entrenado desde cero, sino una distribucion empaquetada para un unico GPU NVIDIA Blackwell de 96 GiB (SM120 / gb202) con TP=1, manteniendo el modelo original en precision BF16 y MXFP4 sin perdida (bit-exact) frente al checkpoint de Mistral.

El paquete integra un drafter especulativo LocalSpark Mode B (GlobalKVTap con ventana local W=256), MTP adaptativo con anchuras de especulacion 1, 2, 4 y 8, y una cabeza LM BF12+CSR sin perdida. El modelo base es un Mixture of Experts (MoE) de 95B parametros totales y 7B activos, con capacidad de vision nativa (Pixtral) y contexto de 1.048.576 tokens.

Su relevancia radica en la eficiencia de despliegue: 61,31 GiB de VRAM residente, incluidos 58,2 GiB de pesos, lo que deja 33,11 GiB para cache KV (6.504.448 tokens de capacidad util), un 30,4% mas que la alternativa Eidonix TP1. El repositorio ocupa 62,5 GB. La licencia es Mistral 5 Ecosystem Open-Weight License (2026), por lo que conviene revisar terminos de uso comercial antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion Gated DeltaProduct (GDP) y MTP; vision nativa Pixtral |
| Parametros totales | 95B (indicado en el nombre del modelo base) |
| Parametros activos | 7B (indicado en el nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens (prefill en chunks de 4.096 tokens) |
| Tipos de cuantizacion | MXFP4 en expertos MoE (stock), BF16 en GDP y pesos no MoE, BF12 mas CSR en cabeza LM, MXFP8 en cabeza de draft |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | safetensors (repositorio de 62,5 GB) |

Especificaciones adicionales del paquete de despliegue:

| Parametro | Valor |
|---|---|
| Objetivo de despliegue | gb202-tp1: TP=1, SM120 (gb202), 100% residente en GPU |
| Precision objetivo | Sin perdida (bit_diff = 0 en 805.306.368 elementos frente al modelo base) |
| Drafter especulativo | LocalSpark Mode B (GlobalKVTap, ventana local 256), MTP adaptativo anchos 1/2/4/8, capacidad 128 |
| VRAM residente | 61,31 GiB cargados (61,22 GiB de asignacion fija, 58,2 GiB de pesos) |
| Capacidad KV util (96 GiB) | 6.504.448 tokens (33,11 GiB, 101.632 paginas, 728 slots de snapshot) |
| Concurrencia maxima | 32 peticiones, 4 concurrentes con imagen |
| Contrato de muestreo | temperature=1.0, top_p=1.0, top_k=-1, min_p=0.005, seed controlado por peticion |
| Publisher | timbuksu (Timothy Su), SHA-256 05eccfc726b6877c0d7fdcefacd3fb041650754753fabc00aceb1526c9cf1e09 |
| Runtime | Flare (NVIDIA/hyperflare-inference@11149c2cb2 o compatible) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parametros totales y 7B activos de la familia Mistral 5, con una arquitectura que combina atencion Gated DeltaProduct (GDP) en BF16 original y expertos MoE cuantizados en MXFP4 (formato nativo de tipos de bloque). El paquete no modifica los pesos del modelo base: la cabeza LM se reempaqueta a BF12+CSR sin perdida (bit_diff = 0 sobre los 805.306.368 elementos), y se anaden 30 tensores de un drafter LocalSpark Mode B que implementa MTP adaptativo con anchos de especulacion 1, 2, 4 y 8, y una cabeza de draft cuantizada en MXFP8. La recuperacion de los tensores del drafter se realizo fuera de linea mediante recover_localspark.py a partir de un tercer repositorio, dequantizando las proyecciones MXFP8 a BF16 (E4M3FN x E8M0_scale).

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO en el modelo base. Tampoco hay informacion sobre el proceso de anadido de vision Pixtral o de MTP mas alla de lo indicado en la model card. La unica innovacion documentada en este paquete es el propio pipeline de despliegue: decodificacion especulativa mediante MTP adaptativo con ventana local de 256 tokens (GlobalKVTap), cuantizacion sin perdida de la cabeza LM y una asignacion de memoria que deja 33,11 GiB de los 96 GiB del GPU para cache KV.

## Capacidades

- Generacion de texto multilingue (idiomas concretos no disponibles).
- Razonamiento con control de esfuerzo configurable: niveles nativos low, high y max del modelo base, mapeados desde valores reasoning_effort de estilo OpenAI.
- Supresion de modo thinking a nivel de plantilla: con reasoning_effort none se prefijea un bloque think vacio que evita tokens de razonamiento (no es un modo de pesos entrenado aparte).
- Generacion de codigo y matematicas (inferido de que es un LLM generalista, sin datos de benchmarks disponibles que lo confirmen).
- Vision nativa Pixtral: pipeline image-text-to-text, con imagen concurrente hasta 4.
- Tool calling y function calling: no documentado explicitamente en la model card.
- Razonamiento multi-paso y agentes: soportado por el modo thinking y contexto largo, aunque sin validacion publicada en la informacion disponible.
- Contexto muy largo: hasta 1.048.576 tokens, con capacidad efectiva KV de 6.504.448 tokens para multiplexado de peticiones.
- Decodificacion especulativa MTP con drafter LocalSpark Mode B integrado.
- Empaquetado firmado con verificacion de integridad SHA-256 y firma Ed25519 del publisher.

## Casos de uso

- Atencion al cliente con historial extenso: el modelo puede mantener conversaciones de multiples turnos con hasta 1.048.576 tokens de contexto y soporta 32 peticiones concurrentes, lo que permite atender juntas con historiales largos sin truncar.
- Analisis de documentos largos y repositorios de codigo completos: el contexto de un millon de tokens permite cargar bases de codigo enteras o expedientes extensos en una sola peticion, con prefill en chunks de 4.096 tokens.
- Procesamiento de documentacion con imagenes: la vision nativa Pixtral permite extraer informacion de capturas, diagramas o formularios en pipelines de ingesta, con hasta 4 imagenes concurrentes por servidor.
- Agentes autonomos con varias herramientas: el control de effort de razonamiento (low/high/max) permite ajustar el coste por peticion, usando niveles bajos para tareas rutinarias y max para planificacion compleja; util en flujos de CI/CD donde se quiera razonamiento variable.
- Asistente de revision de codigo en CI: el modelo puede recibir diffs y ficheros de contexto completos y generar reviews, integrándose via API OpenAI-compatible del runtime Flare con concurrencia de 32 peticiones.
- Investigacion con multiples sesiones simultaneas: los 728 slots de snapshot y 6.504.448 tokens de cache KV permiten servir a varios usuarios o experimentos a la vez con contextos persistentes, algo util para evaluacion comparativa de prompts.
- Despliegue en un unico nodo para I+D: el requisito de un solo GPU Blackwell de 96 GiB con TP=1 simplifica la reproduccion de resultados y elimina la dependencia de comunicacion entre GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta metricas de despliegue: bit_diff = 0 en 805.306.368 elementos respecto al modelo base, VRAM residente de 61,31 GiB y 6.504.448 tokens de capacidad KV util, con una reduccion de 2,03 GiB frente a Eidonix TP1 y un aumento del 30,4% en capacidad KV respecto a la misma referencia.

## Requisitos de hardware

- GPU obligatoria: una unica NVIDIA Blackwell SM120 (gb202) de 96 GiB de VRAM; el paquete esta empaquetado para esa configuracion exacta y no contempla otros destinos.
- VRAM estimada en inferencia: 61,31 GiB cargados (58,2 GiB de pesos), mas 33,11 GiB reservados a cache KV; queda margen de aproximadamente 1,58 GiB sobre los 96 GiB instalados.
- No cabe en GPU consumer: los 95B parametros y el requisito de VRAM lo excluyen de tarjetas como RTX 4090 (24 GiB) o RTX 5090 (32 GiB).
- Opciones de despliegue: runtime Flare (NVIDIA/hyperflare-inference@11149c2cb2 o compatible), mediante flare run sobre el repositorio con revision gb202. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP con anchos 1, 2, 4 y 8 esta activa por defecto, pero no se publican cifras de tokens por segundo.
- Requisitos adicionales: verificar pesos y aceptar la clave Ed25519 del publisher (SHA-256 05eccfc726b6877c0d7fdcefacd3fb041650754753fabc00aceb1526c9cf1e09) para arranque desatendido; no hay offload a CPU ni cuantizacion con perdida del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / DRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (timbuksu, gb202-tp1) | 95B totales / 7B activos | 1.048.576 | BF16 + MXFP4 + BF12+CSR, 61,31 GiB en 96 GiB | Mistral 5 Ecosystem Open-Weight License | Repo de 62,5 GB, 0 descargas, 0 likes |
| Eidonix TP1 (referencia citada) | 95B / 7B | no disponible | no disponible; 63,3 GiB aprox. segun la diferencia reportada de -2,03 GiB | no disponible | no disponible |
| brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE (gb202) | 95B / 7B | no disponible | core compilado en TP2 | no disponible | publicado en HF |
| jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202 | 95B / 7B | no disponible | overlay BF16 de drafter (pre-export) | no disponible | publicado en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview@9cd610c3 | 95B / 7B | no disponible | pesos originales BF16/MXFP4 | no disponible | modelo base en HF |

La comparativa se limita a los repositorios mencionados en la informacion disponible; no hay datos de rendimiento ni de licencias de las alternativas mas alla de lo indicado.

## Limitaciones y advertencias

- Restriccion de hardware severa: disenado exclusivamente para un GPU SM120 (gb202) de 96 GiB; no funciona en otras arquitecturas ni en configuraciones multi-GPU o con offload a CPU.
- No es un modelo nuevo: es un empaquetado de inferecia; los sesgos, alucinaciones y limitaciones del modelo base Mistral 5 se heredan integramente y no se evaluan de nuevo en la model card.
- El drafter LocalSpark Mode B no tiene safetensors oficiales publicados upstream; se reconstruyo a partir de un tercer repositorio, es marcado como experimental y su digest difiere del original pre-export de jcartu.
- La firma del paquete corresponde al publisher timbuksu, no a Mistral; conviene verificar la integridad y la clave Ed25519 antes de usar en produccion.
- Licencia "other" (Mistral 5 Ecosystem Open-Weight License, 2026): revisar el fichero LICENSE.md para condiciones comerciales y de redistribucion antes de desplegar.
- Sin datos de benchmarks publicados: no hay evidencia en la informacion disponible del rendimiento en MMLU, HumanEval, GSM8K ni similares, ni comparativas frente a modelos de la misma clase.
- El modo thinking suprimido (reasoning_effort none) es una restriccion de plantilla, no un peso entrenado sin razonamiento; el comportamiento puede degradarse en tareas que exijan planificacion.
- Idio mas soportados no documentados; al no estar listados, la calidad multilingue no esta garantizada para produccion.
- Regimen de muestreo fijo (temperature=1.0, top_p=1.0, top_k=-1, min_p=0.005): no es configurable y puede no ser adecuado para tareas deterministas que requieran baja temperatura.
- Repositorio con 0 descargas y 0 likes creado el 2026-12-23, sin validacion de la comunidad; riesgo de estabilidad y soporte limitado.

## Enlaces

- Hugging Face, repositorio principal: https://huggingface.co/timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base LocalSpark FLARE (brandonmusic): https://huggingface.co/brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE
- Repositorio origen del drafter reconstruido (jcartu): https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202
- Codigo de LocalSpark (brandonmmusic-max): https://github.com/brandonmmusic-max/LocalSpark
- Recetas runtime Flare para Blackwell: https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/558
- Licencia (LICENSE.md en el repo): https://huggingface.co/timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE/blob/main/LICENSE.md
- Manifiesto de publisher (referenciado en la model card): https://huggingface.co/timbuksu/NemoChonk-Nano-95B-A7B-Preview-LocalSpark-Lossless-FLARE/blob/main/publisher.json
- Runtime Hyperflare (NVIDIA, referencia de la model card): NVIDIA/hyperflare-inference@11149c2cb2 (sin URL publica en la informacion disponible)
