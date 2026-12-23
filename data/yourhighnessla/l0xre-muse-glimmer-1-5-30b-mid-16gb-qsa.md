# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA es una cuantizacion GGUF de nivel 16 GB del modelo Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA bajo el formato propietario L0xRE-NEXT v0.2.0 RC1. El paquete incluye el cuerpo principal del modelo cuantizado con QSA (quantized speculative attention), un borrador especulativo DFlash2 en INT4-Q4_K con arbol de dos hojas y `n_max=7`, y un proyector de vision INT4 que se carga bajo demanda. El objetivo es ofrecer un modelo de 30B con contexto de 512k tokens ejecutable en GPUs de gama alta con 16 GB de VRAM.

La relevancia de esta publicacion radica en el enfoque de compresion agresiva combinada con decodificacion especulativa: segun las mediciones del autor en una RTX 5090, se alcanzan 157,5-192,4 tokens/s en generacion y 3.215-3.515 tokens/s en prefill con un pico de 15.497 MiB de VRAM, manteniendo una fidelidad respecto al modelo BF16 de referencia con KLD medio de 0,0224 y Top-1 del 94,09 %. El modelo base presenta 8.519.964.173 parametros segun los metadatos del Hub, aunque el nombre comercial indica 30B.

El proyecto es experimental y de nicho: cero descargas y cero likes en el momento de la consulta, licencia "other" sin especificar y dependencia obligatoria de un runtime propio (L0xRE-NEXT v0.2.0 RC1+), lo que limita su adopcion fuera del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta); incluye atencion especulativa QSA y borrador DFlash2 |
| Parametros totales | 8.519.964.173 (metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 512k tokens (segun tag `512k-context`); mediciones de accuracy a 65K (WT2 65K) |
| Tipos de cuantizacion | INT4-Q4_K (cuerpo y borrador DFlash2), INT4 (proyector de vision), QSA |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |

Artefactos incluidos en el repositorio:

| Archivo | Tamano (bytes) |
|---|---|
| `L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA.gguf` | 13.538.197.984 |
| `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` | 1.883.980.192 |
| `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` | 1.664.293.760 |
| `build_receipt_mid_qsa.json` y `SHA256SUMS` | no disponible |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base Muse Glimmer 1.5 30B ni sus datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se describe es la capa de optimizacion aplicada en esta publicacion: cuantizacion QSA del cuerpo y la cabeza del modelo, con el tensor `token_embd.weight` (1,03 GiB) desplazado a CPU y el resto del cuerpo y la cabeza (aproximadamente 11,58 GiB) en GPU.

La innovacion tecnica destacable es la decodificacion especulativa mediante DFlash2: un borrador cuantizado en INT4-Q4_K con `n_max=7` y un arbol de dos hojas, que permite proponer varios tokens por paso y verificarlos en paralelo. Ademas, el proyector de vision se carga bajo demanda, lo que evita reservar VRAM para capacidades multimodales cuando no se usan.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y generacion de codigo: las mediciones del autor incluyen pruebas de ensayo y codigo con 16 semillas.
- Capacidades multimodales: el paquete incluye un proyector de vision INT4 (`mmproj-...-INT4.gguf`) cargable bajo demanda, lo que indica soporte de entrada de imagenes.
- Contexto largo: ventana declarada de 512k tokens, con evaluacion de fidelidad a 65K.
- Decodificacion especulativa integrada mediante DFlash2 para acelerar la generacion.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, multi-step reasoning y thinking mode: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a la ventana declarada de 512k tokens, manteniendo la coherencia en hilos largos sin truncar el contexto.
- Analisis de documentos extensos: con 512k tokens de contexto y un pico medido de 15.497 MiB de VRAM, es viable procesar informes, contratos o bases de codigo completas en una sola pasada en una GPU de 16 GB.
- Generacion de codigo asistida: las mediciones del autor en tareas de codigo (157,5-192,4 tokens/s en una RTX 5090) lo hacen adecuado para autocompletado y generacion de funciones en entornos de desarrollo con latencia interactiva.
- Procesamiento de imagenes con descripcion textual: el proyector de vision INT4 permite incorporar capturas, diagramas o documentos escaneados a flujos de extraccion de informacion, cargando el proyector solo cuando se necesita.
- Despliegue en estaciones de trabajo con GPU consumer de gama alta: al caber en 16 GB de VRAM, es una opcion para prototipos y entornos de investigacion en equipos con RTX 5090 o similares, sin depender de clusters.
- Evaluacion comparativa de tecnicas de cuantizacion: el paquete incluye `build_receipt_mid_qsa.json` y `SHA256SUMS`, lo que facilita reproducir y auditar el proceso de cuantizacion en estudios de compresion de modelos.
- Servicio de chat compatible con endpoints: el tag `endpoints_compatible` sugiere integracion en infraestructuras de inferencia que exponen APIs compatibles, util para entornos de pruebas internos.

## Benchmarks y rendimiento

Datos medidos por el autor (no verificados de forma independiente):

| Metrica | Valor | Referencia |
|---|---|---|
| KLD medio (WT2 65K) | 0,0224 | no disponible |
| Top-1 (WT2 65K) | 94,09 % | no disponible |
| PPL (WT2 65K) | 8,458 | BF16 ref: 8,311 |
| Generacion (ensayo/codigo, 16 semillas) | 157,5 / 192,4 t/s | RTX 5090, Linux `sm120` |
| Prefill 10K / 90K | 3.215 / 3.515 t/s | RTX 5090, Linux `sm120` |
| Pico de VRAM | 15.497 MiB | RTX 5090 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,58 GiB para cuerpo y cabeza en GPU, mas 1,03 GiB de `token_embd.weight` en CPU; pico medido de 15.497 MiB en RTX 5090 con el borrador DFlash2 y el proyector cargados.
- GPU recomendadas: RTX 5090 (medicion oficial del autor, Linux `sm120`). No se han publicado mediciones en A100, H100 u otras GPU.
- Cabe en GPU consumer: si, en GPUs con al menos 16 GB de VRAM (el propio nombre del paquete indica "Mid-16GB"). No se detallan resultados en RTX 4090 u otras.
- Opciones de despliegue: requiere obligatoriamente L0xRE-NEXT v0.2.0 RC1+. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 157,5-192,4 tokens/s en generacion y 3.215-3.515 tokens/s en prefill (10K/90K) segun el autor en RTX 5090.
- Verificacion de integridad: comprobar los digests contra `SHA256SUMS` antes de usar.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas: la model card no identifica el modelo base Muse Glimmer 1.5 30B con un autor o publicacion de referencia, y no hay benchmarks estandar publicados. La comparativa se limita a la referencia interna del propio autor:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (QSA INT4) | 8.519.964.173 (metadatos) | 512k | PPL 8,458; Top-1 94,09 % | other | GGUF, runtime L0xRE-NEXT |
| Muse Glimmer 1.5 30B BF16 (referencia) | 30B (nombre comercial) | no disponible | PPL 8,311 | no disponible | no disponible |
| Alternativas de 30B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other" sin texto especificado: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Dependencia de un runtime propietario (L0xRE-NEXT v0.2.0 RC1+): no hay evidencia de compatibilidad con llama.cpp, vLLM, Ollama u otros motores estandar, lo que limita la portabilidad.
- Proyecto sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin verificacion independiente de los resultados de accuracy ni de velocidad.
- Discrepancia entre el nombre comercial (30B) y los parametros de los metadatos del Hub (8.519.964.173): conviene verificar el tamano real del modelo base antes de planificar recursos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como cualquier modelo generativo, puede producir contenido incorrecto con apariencia de certeza.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas.
- Contexto de 512k declarado pero evaluado solo a 65K (WT2 65K): el rendimiento en ventanas superiores a 65K no esta medido en la informacion disponible.
- Cuantizacion INT4 agresiva: la perdida de fidelidad respecto a BF16 es medible (PPL 8,458 frente a 8,311), lo que puede afectar a tareas sensibles a la precision.
- Arquitectura y datos de entrenamiento no documentados: dificulta evaluar sesgos conocidos y la procedencia de los datos.
- Fechas de creacion y actualizacion (diciembre de 2026) y ausencia de pipeline declarado en el Hub: metadatos incompletos que conviene revisar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Mid-16GB-QSA
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
