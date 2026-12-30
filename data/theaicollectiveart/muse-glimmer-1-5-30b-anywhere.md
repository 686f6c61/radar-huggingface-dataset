# TheAiCollectiveART/Muse-Glimmer-1.5-30B-Anywhere

## Resumen

Muse-Glimmer-1.5-30B-Anywhere (FEQ Format) es una conversion cuantizada del modelo meta-models/Muse-Glimmer-1.5-30B, un Transformer denso de 52 capas con 30.000 millones de parametros publicado por Meta Superintelligence Labs bajo licencia Apache-2.0. La conversion la firma TheAiCollective.art (Autonomous Recycled Tech) y su objetivo es reducir el peso original en BF16 (59,55 GB) hasta unos 9,1-10,9 GiB para que el modelo pueda ejecutarse en equipos convencionales de 8 GiB de memoria, incluidos portatiles, sobremesas y telefonos.

El formato empleado es FEQ (Framework, Engine & Quantized Packaging), un esquema de cuantizacion propio distribuido junto con los runtimes FEQ v4.6+ y Construct U v1.27+. La relevancia del artefacto radica en que permite inferencia local en CPU (y ARM64 con NEON) de un modelo de 30.000 millones de parametros con dos niveles de calidad seleccionables (Fast con NVQ2F-68 y Quality con RVQ92_sym10), manteniendo una SNR medida entre 10,466 dB y 17,979 dB segun componente.

El repositorio, de 17,3 GB, se publico el 24 de diciembre de 2026 y se actualizo el 30 de diciembre de 2026 con compatibilidad para FEQ v4.7.5 y Construct U v1.36.0. La model card no documenta datos de entrenamiento, idiomas, contexto ni benchmarks, por lo que buena parte de las especificaciones queda marcada como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas |
| Parametros totales | 30.000 millones (segun nombre del modelo; el repo contiene pesos cuantizados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FEQ: Q4_256_FWHT (4,0625 bpw) en atencion y lm_head, NVQ2F-68 (2,125 bpw, tier Fast) o RVQ92_sym10 (2,875 bpw, tier Quality) en MLP, Q8_row (8,0 bpw) en embed_tokens, FP32 en RMSNorms |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos originales de Meta Superintelligence Labs y conversion de TheAiCollective.art) |
| Formato de pesos | FEQ (Framework, Engine & Quantized Packaging) |

Otros datos de la model card: dimension de embedding 6656, vocabulario de 202.048 tokens, tamaño del repo 17,3 GB, dos tiers incluidos simultaneamente (Fast ~9,1 GiB y Quality ~10,9 GiB).

## Arquitectura y entrenamiento

El modelo base es un Transformer denso de 52 capas con dimension oculta de 6656 y un vocabulario de 202.048 tokens. La model card detalla la composicion de la cuantizacion por componente: atencion (proyecciones q, k, v, gate y o) en Q4_256_FWHT a 4,0625 bits por peso con SNR media de 17,979 dB y huella de 2,10 GiB; MLP (gate, up y down) en dos alternativas, NVQ2F-68 a 2,125 bpw con SNR de 10,466 dB (5,13 GiB) o RVQ92_sym10 a 2,875 bpw con SNR de 13,72 dB (6,94 GiB); lm_head de 202.048 x 6656 en Q4_256_FWHT con SNR de 18,008 dB (0,64 GiB); embed_tokens en Q8_row a 8,0 bpw (1,25 GiB) con streaming mediante pread y cuantizacion exacta; y todas las RMSNorms en FP32 (5,3 MiB). Las RMSNorms se almacenan pre-centradas como 1+w.

La model card no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF, DPO o similar. Las innovaciones tecnicas documentadas dentro de este artefacto se refieren a la cadena de cuantizacion y empaquetado (formatos FGHT con transformada FWHT de 256 puntos, codebooks vectoriales NVQ2F-68 y RVQ92_sym10, streaming de embeddings) y a la compatibilidad con runtime: FEQ v4.7.5 incorpora una correccion de wraparound int16 en ARM64 NEON NVQ2F-68 y endurecimiento del build C11 con glibc Linux; Construct U v1.36.0 anade STT TinyASR v0.2.0 offline y extraccion de chat-voice.js.

## Capacidades

- Generacion de texto autoregresiva propia de un Transformer denso de 52 capas.
- Inferencia local en CPU y en ARM64 con extensiones NEON (correccion NVQ2F-68 en FEQ v4.7.5).
- Ejecucion en plataformas modestas via Construct U: portatiles, sobremesas y telefonos con 8 GiB de memoria.
- Seleccion de tier de calidad: Fast (NVQ2F-68, ~9,1 GiB) o Quality (RVQ92_sym10, ~10,9 GiB).
- Servicio HTTP local mediante feq serve --model muse-glimmer-1.5-30b --port 8080.
- Reconocimiento de voz offline (STT) mediante TinyASR v0.2.0 integrado en Construct U v1.36.0.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales sin conexion en portatiles de 8 GiB: con ~9,1 GiB de huella, el modelo se ejecuta con FEQ en CPU, lo que permite asistencia tipo chat sin depender de APIs externas ni de GPU dedicada.
- Procesamiento de documentos sensibles en equipos de sobremesa: la inferencia local evita enviar texto por la red y mantiene el dato en el entorno del usuario, util para entornos con requisitos de privacidad.
- Servicio HTTP interno en entornos aislados: feq serve expone el modelo en localhost:8080, encajando en proyectos con restricciones de salida a Internet o con proxies corporativos.
- Prototipado gratuito de aplicaciones de IA generativa: el modelo pesa menos de 11 GiB, por lo que no requiere instancias cloud con GPU y permite iterar con un coste energetico y economico reducido.
- Traslado a entornos ARM64 (servidores o desarrollos con NEON): FEQ v4.7.5 corrige el wraparound int16 en NVQ2F-68 y refuerza el build C11 sobre glibc Linux, lo que lo hace viable en plataformas ARM con esas caracteristicas.
- Interfaces de voz offline para aplicaciones de escritorio: Construct U v1.36.0 incluye TinyASR v0.2.0 como STT offline y el modulo chat-voice.js, habilitando pipelines de voz-a-texto combinados con el LLM local.
- Educacion y demostraciones de cuantizacion: el repositorio incluye dos tiers de MLP con diferentes SNR (10,466 dB y 13,72 dB), lo que permite comparar el efecto de la cuantizacion en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica publicada es la SNR de cuantizacion por componente, no calidad de tarea:

| Componente | Formato | bpw | Huella | SNR media |
|---|---|---|---|---|
| Atencion x 52L | Q4_256_FWHT | 4,0625 | 2,10 GiB | 17,979 dB |
| MLP Fast Tier | NVQ2F-68 | 2,125 | 5,13 GiB | 10,466 dB |
| MLP Quality Tier | RVQ92_sym10 | 2,875 | 6,94 GiB | 13,72 dB |
| lm_head | Q4_256_FWHT | 4,0625 | 0,64 GiB | 18,008 dB |
| embed_tokens | Q8_row | 8,0 | 1,25 GiB | Exacta |
| RMSNorms | FP32 | 32 | 5,3 MiB | Exacta |

## Requisitos de hardware

- VRAM/RAM: tier Fast ~9,1 GiB y tier Quality ~10,9 GiB de huella de pesos (mas overhead de runtime no documentado).
- Equipos objetivo declarados: portatiles, sobremesas y telefonos con 8 GiB de memoria.
- Cabe en consumer GPU: no documentado; el artefacto esta orientado a CPU y CPU ARM64 con NEON.
- GPU recomendadas: no disponible.
- Despliegue: FEQ (Framework-Engine-Quantized) via pip desde GitHub con extras [hub]; runtime Construct U v1.27+; servidor HTTP con feq serve. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Descarga: feq download --model muse-glimmer-1.5-30b (Fast) o con la bandera --rvq92 (Quality).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Ejecucion local en 8 GiB |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Anywhere (FEQ) | 30B denso (52 capas) | No disponible | Apache-2.0 | FEQ | Si, ~9,1-10,9 GiB |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B denso (52 capas) | No disponible | Apache-2.0 | BF16 (59,55 GB) | No |
| Alternativas de 30B en BF16/GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable identificable en la informacion disponible es el modelo base en BF16 de 59,55 GB, que no cabe en un equipo de 8 GiB. No se dispone de datos de terceros para comparar rendimiento, idioma o contexto.

## Limitaciones y advertencias

- No hay benchmarks publicados: no es posible verificar la calidad de las salidas ni el impacto real de la cuantizacion en tareas concretas.
- SNR de cuantizacion baja en el tier Fast: la MLP con NVQ2F-68 presenta 10,466 dB, inferior a los 13,72 dB del tier Quality; en aplicaciones sensibles a calidad conviene usar RVQ92.
- Riesgo de alucinacion: inherente a modelos generativos; no se documenta mitigacion.
- Contexto e idiomas no disponibles: no se puede planificar aplicaciones multilingues o de ventana larga sin verificar el modelo base.
- Dependencia de paquetes externos instalados desde GitHub (FEQ, Construct U): hay que auditar las versiones y revisar las notas de seguridad, en particular la correccion de wraparound int16 en NEON y el endurecimiento C11 de FEQ v4.7.5.
- Requiere glibc Linux y una cadena de compilacion C11 para ARM64; no se documentan builds para Windows, macOS u otros libc.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener los avisos de atribucion a Meta Superintelligence Labs y a TheAiCollective.art (ficheros LICENSE y NOTICE).
- Repositorio con poca traccion (32 descargas, 0 likes): comunidad y soporte limitados; la model card no informa de pruebas de estabilidad en produccion.
- El pipeline no esta declarado y la documentacion no describe API de mensajes ni formato de prompt, por lo que la integracion requiere revisar el codigo de FEQ/Construct U.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheAiCollectiveART/Muse-Glimmer-1.5-30B-Anywhere
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card)
- FEQ v4.7.5: https://github.com/DannyB-bit/Framework-Engine-Quantized/releases/tag/v4.7.5
- Construct U v1.36.0: https://github.com/DannyB-bit/construct-u/releases/tag/v1.36.0
- Repositorio FEQ: https://github.com/DannyB-bit/Framework-Engine-Quantized
- Repositorio Construct U: https://github.com/DannyB-bit/construct-u
- Publicador: https://TheAiCollective.art
