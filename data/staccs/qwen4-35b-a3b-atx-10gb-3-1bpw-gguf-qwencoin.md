# staccs/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin es una cuantizacion GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta version concreta la publica el usuario staccs y esta optimizada para tarjetas graficas Ampere (RTX 30-series) con 10 GB de VRAM, comprimiendo los 35.900 millones de parametros totales a 3,1 bits por peso.

La cuantizacion emplea formatos propios de llamAmpere (AI6.5NL, AmpInt+, SJ-KVaRN) que no cargan en llama.cpp estandar: requiere llamAmpere v0.8.1 o superior. Mantiene una ventana de contexto de 262.144 tokens (256K) con los expertos enrutados en RAM del sistema y una cache de expertos en VRAM, ademas de una tabla de embeddings N-gram externa de 20B parametros que se descarga aparte.

El modelo base es multimodal (image-text-to-text) e incorpora una cabeza MTP (multi-token prediction) integrada. La model card anade capas de "atestacion" criptografica (SHA-256, QWork/1) y verificacion formal con Lean 4, presentadas como parte del producto pero sin pesos de verificador entrenados. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP integrada y tabla N-gram de embeddings por capa |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K); hasta 1M en GPU completa de 24 GB segun la model card |
| Tipos de cuantizacion | 3,1 bpw; mezcla de AI6.5NL (6,5 bits), AmpInt+ (5 bits), expertos enrutados a 2,5 y 3 bits, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llamAmpere); tabla N-gram externa en GGUF (q8_0, q5_1, iq4_nl) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35,9B parametros totales. Esta cuantizacion conserva la estructura del modelo original sin modificar bits base (segun la model card, "0 base bits modified") y es compatible con cargadores estrictos de vLLM, SGLang y Transformers. La cuantizacion distribuye la precision de forma selectiva: atencion sensible, expertos compartidos y cabeza de salida en 6,5 y 5 bits; los expertos enrutados en una mezcla hibrida de 80 tensores a 2,5 bits y 40 a 3 bits con ponderacion Hessiana; embeddings y hyper-connections en Q8_0; normas y compuertas en BF16.

La model card menciona una tabla N-gram de embeddings por capa de 20B parametros que se distribuye por separado y se puede transmitir desde SSD NVMe sin ocupar VRAM. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card describe ademas circuitos de consenso (SHA-256, QWork/1) y un verificador Lean 4 (v4.36.0 con nanoda 0.4.17) presentados como "shards" que acompanan a los pesos, sin pesos de verificador aprendidos (zero learned verifier weights).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento multi-paso y modo agente segun la model card (acciones con "warrant" previo).
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Contexto largo de hasta 256K tokens con cache KV de 4 bits SJ-KVaRN.
- Cabeza MTP (multi-token prediction) integrada para decodificacion acelerada.
- Soporte de "axiom packages" y verificacion formal Lean 4 segun la model card (no son capacidades del modelo base, sino del entorno llamAmpere).

## Casos de uso

- Analisis de documentos extensos: con 256K tokens de contexto puede procesar informes, contratos o bases de codigo completas en una sola pasada, manteniendo los expertos en RAM y la cache KV en VRAM.
- Asistente multimodal en estacion de trabajo: al ser image-text-to-text, permite describir capturas, diagramas o graficos dentro de una conversacion larga en una RTX 3080 de 10 GB.
- Despliegue local en hardware de gama media: pensado para RTX 3080 10 GB, permite ejecutar un MoE de 35,9B en un equipo de escritorio con 14 GB de RAM libre adicional.
- Prototipado de agentes con contexto largo: la ventana de 256K y la cabeza MTP facilitan tareas de razonamiento encadenado sobre historiales extensos.
- Investigacion en cuantizacion extrema: util para estudiar el impacto de 2,5-3 bits en expertos enrutados frente a BF16, con tablas N-gram comparables en distintos niveles de precision.
- Entornos con verificacion formal: la integracion con Lean 4 y SHA-256 permite experimentar con flujos de "atestacion" de pasos de razonamiento en investigación, aunque sin garantias de produccion.
- Servicio de inferencia con contexto largo en una sola GPU: mediante llama-server con `-c 262144` y cache SJ-KVaRN para escenarios de resumen o QA sobre corpus grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 10 GB para el modelo cuantizado (9.216 MiB con margen para escritorio, ~4,7 GB libres para cache de expertos y KV de 256K). Hasta 1M de contexto en GPU completa de 24 GB.
- RAM del sistema: al menos el tamano del archivo (13,95 GB) libre, ademas del sistema operativo; los expertos enrutados residen en RAM.
- Almacenamiento: tabla N-gram externa de 21,76 GB (q8_0), 15,36 GB (q5_1) o 11,52 GB (iq4_nl), transmitida desde SSD NVMe.
- GPU recomendadas: RTX 3080 10 GB (objetivo principal); RTX 3090/4090 de 24 GB para contexto completo en GPU.
- Consumer GPU: si, en RTX 30-series Ampere de 10 GB o mas con llamAmpere v0.8.1+.
- Despliegue: exclusivamente llamAmpere (Linux y Windows), no compatible con llama.cpp estandar. La model card indica compatibilidad de carga con vLLM, SGLang y Transformers para los pesos base sin modificar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-10GB-3.1bpw (esta ficha) | 35,9B MoE | 256K (1M en 24 GB) | Apache 2.0 | GGUF llamAmpere |
| Qwen4-35B-A3B (base) | 35,9B MoE | no disponible | Apache 2.0 | safetensors, vLLM/SGLang |
| Alternativas de 30-40B MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere llamAmpere v0.8.1 o superior; no carga en llama.cpp estandar.
- La cuantizacion a 2,5-3 bits en los expertos enrutados puede degradar la calidad frente a BF16; la model card no publica metricas de perplejidad o KLD del modelo completo.
- Depende de una tabla N-gram externa de hasta 21,76 GB que debe descargarse por separado.
- La model card incluye afirmaciones sobre "atestacion criptografica", "consenso QWork/1" y verificacion Lean 4 que no son capacidades verificadas del modelo base y deben tratarse con cautela.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion de sesgos en la informacion disponible.
- Idiomas soportados no documentados.
- Licencia Apache 2.0 permite uso comercial, pero la cuantizacion concreta y sus formatos propietarios dependen de las condiciones de llamAmpere.
- El rendimiento real depende de la velocidad del SSD NVMe y del ancho de banda de RAM al residir los expertos fuera de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram complementaria: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
