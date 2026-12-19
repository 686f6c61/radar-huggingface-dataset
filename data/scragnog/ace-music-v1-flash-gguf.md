# scragnog/ACE-Music-V1-Flash-GGUF

## Resumen

ACE Music v1 Flash GGUF es un paquete de conversiones y cuantizaciones en formato GGUF del modelo ACE Music v1 Flash, un sistema de generacion de musica a partir de texto desarrollado por TimeDomain, Inc. (acemusic.ai). El modelo combina un modelo de lenguaje (basado en Qwen3.5-2B con arquitectura "looped") que planifica la composicion, escribe la partitura en formato ABC y emite tokens musicales, con un DiT (Diffusion Transformer) de flow-matching que genera latentes de audio, y un decodificador de audio que convierte esos latentes en audio estereo a 48 kHz.

El paquete lo mantiene el usuario scragnog y esta pensado para su uso desde HOT-Step CPP, un motor de inferencia en C++ que descarga estos ficheros desde su Model Manager. La relevancia de esta publicacion radica en que permite ejecutar un sistema text-to-music de tres etapas (LM + DiT + decoder) en hardware local mediante GGUF, con versiones cuantizadas Q8_0 y Q4_K_M que reducen el peso total del pipeline de forma significativa.

Los ficheros incluidos cubren el modelo de lenguaje (bf16, Q8_0, Q4_K_M), el DiT (bf16, Q8_0, Q4_K_M) y el decodificador de audio obligatorio (F16), ademas de un codificador de latentes MS2 opcional para entrenamiento de adaptadores. El repositorio ocupa 40,4 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: LM looped basado en Qwen3.5-2B + DiT de flow-matching + decodificador de audio |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el tamano de pesos no debe usarse para inferirlo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (full precision), Q8_0, Q4_K_M, F16 (decoder) |
| Idiomas soportados | No disponible |
| Licencia | ACE Music v1 Flash Community License Agreement (Copyright 2026 TimeDomain, Inc.) |
| Formato de pesos | GGUF |

Tamano de los ficheros por componente:

| Fichero | Componente | Tamano |
|---|---|---|
| `flash-lm-bf16.gguf` | LM (Qwen3.5-2B looped), precision completa | 4,1 GB |
| `flash-dit-bf16.gguf` | DiT flow-matching, precision completa | 5,9 GB |
| `flash-decoder-f16.gguf` | Decoder de audio (latentes a 48 kHz estereo) | 0,4 GB |
| `flash-lm-Q8_0.gguf` | LM, Q8_0 | 2,8 GB |
| `flash-dit-Q8_0.gguf` | DiT, Q8_0 | 3,7 GB |
| `flash-lm-Q4_K_M.gguf` | LM, Q4_K_M | 2,2 GB |
| `flash-dit-Q4_K_M.gguf` | DiT, Q4_K_M | 2,6 GB |
| `flash-latent-encoder-ms2-f16.gguf` | Codificador de latentes MS2 (opcional) | 82 MB |

## Arquitectura y entrenamiento

El sistema sigue una arquitectura de generacion musical en cascada. La primera etapa es un modelo de lenguaje "looped" derivado de Qwen3.5-2B que se encarga de la planificacion, la escritura de la partitura en notacion ABC y la emision de tokens musicales. La segunda etapa es un DiT (Diffusion Transformer) con flow-matching que transforma esas representaciones en latentes de audio. La tercera etapa es un decodificador de audio que convierte los latentes en audio estereo a 48 kHz.

Las cuantizaciones Q8_0 y Q4_K_M se generaron con la herramienta `quantize` de HOT-Step usando una matriz de importancia (imatrix) recogida de 16 canciones de calibracion. Solo se cuantizan las multiplicaciones de matrices grandes de cada capa: en el LM se mantienen a precision completa el embedding, la cabeza de salida, el estado del loop y las entradas de decaimiento de delta-net; en el DiT se mantienen a precision completa las tablas de texto y las proyecciones de entrada, salida y timestep. Todos los ficheros requieren el decodificador F16.

El repositorio incluye tambien los post-entrenamientos "King Balance" y "King Diverse" de longyu1315, que son variantes solo-LM (reutilizan el DiT y el decoder de Flash) entrenadas con la escritura de partituras ABC desactivada, disponibles en BF16, Q8_0 y Q4_K_M. Ademas se ofrece una conversion GGUF del codificador de latentes MS2 de mcnameface, que transforma audio estereo a 48 kHz en latentes de Flash para entrenamiento de adaptadores del DiT; su codigo es Apache-2.0 y sus pesos usan la misma licencia comunitaria.

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) mediante un pipeline de LM + DiT + decoder.
- Planificacion compositiva y escritura de partituras en notacion ABC por parte del modelo de lenguaje.
- Emision de tokens musicales que alimentan al DiT de flow-matching.
- Sintesis de audio estereo a 48 kHz mediante el decodificador F16.
- Variantes post-entrenadas (King Balance y King Diverse) orientadas a generacion sin escritura de partituras ABC.
- Codificador de latentes MS2 para convertir audio estereo de 48 kHz en latentes de Flash, orientado al entrenamiento de adaptadores del DiT.
- Ejecucion local mediante el motor HOT-Step CPP, que gestiona la descarga de los ficheros GGUF desde su Model Manager.
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues ni modos especiales de razonamiento.

## Casos de uso

- Generacion musical local en equipos de consumo: el pipeline completo en Q4_K_M (LM 2,2 GB + DiT 2,6 GB + decoder 0,4 GB) suma unos 5,2 GB, lo que permite generar musica a partir de texto en GPUs de gama media sin depender de servicios en la nube.
- Prototipado de bandas sonoras para videojuegos y aplicaciones interactivas: el LM planifica la estructura y escribe la partitura ABC, y el DiT y el decoder producen el audio final, lo que facilita iterar sobre descripciones textuales de estilo y duracion.
- Integracion en herramientas de creacion musical asistida: al ejecutarse mediante HOT-Step CPP con ficheros GGUF, puede embeberse en aplicaciones de escritorio que generen fragmentos musicales bajo demanda sin conexion.
- Experimentacion con variantes post-entrenadas: los modelos King Balance y King Diverse permiten comparar el comportamiento del LM con y sin escritura de partituras ABC reutilizando el mismo DiT y decoder, util para investigar el efecto de la planificacion simbolica en la calidad del audio.
- Entrenamiento de adaptadores del DiT: el codificador de latentes MS2 convierte audio estereo real en latentes de Flash, lo que habilita flujos de ajuste fino o adaptacion de estilo sobre el DiT existente.
- Despliegue en entornos con requisitos de licencia acotados: la licencia comunitaria permite uso comercial por debajo de 500.000 USD de ingresos anuales con atribucion visible a ACE Music, lo que encaja en estudios pequenos y proyectos independientes.
- Investigacion reproducible sobre pipelines multimodales texto-a-audio: la disponibilidad de pesos en BF16, Q8_0 y Q4_K_M con imatrix documentada permite estudiar el impacto de la cuantizacion en cada etapa del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la calidad medida frente a precision completa esta documentada en la guia del motor de HOT-Step (`docs/dev/engine.md`), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (sumando LM + DiT + decoder obligatorio):
  - BF16 completo: 4,1 + 5,9 + 0,4 = 10,4 GB de pesos.
  - Q8_0: 2,8 + 3,7 + 0,4 = 6,9 GB de pesos.
  - Q4_K_M: 2,2 + 2,6 + 0,4 = 5,2 GB de pesos.
  - A estas cifras hay que anadir el overhead de activaciones y buffers del motor, no cuantificado en la informacion disponible.
- GPU recomendadas: no disponible. Por volumen de pesos, la configuracion Q4_K_M puede caber en GPUs de consumo con 8 GB o mas de VRAM, y Q8_0 en GPUs con 12 GB o mas; el pipeline BF16 requiere del orden de 12 GB o mas. Estas estimaciones se basan solo en el tamano de los ficheros y no en mediciones del autor.
- Cabe en GPU de consumo: previsiblemente si en configuracion Q4_K_M y Q8_0 segun lo anterior, aunque no hay datos oficiales de consumo real.
- Opciones de despliegue: HOT-Step CPP (motor de referencia para estos ficheros, con Model Manager integrado). No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio incluye variantes del mismo sistema:

| Modelo | Tipo | Etapas | Formatos | Licencia |
|---|---|---|---|---|
| ACE Music v1 Flash (este repo) | Text-to-music | LM + DiT + decoder | GGUF (BF16, Q8_0, Q4_K_M, F16) | ACE Music v1 Flash Community License |
| King Balance (longyu1315) | Post-train solo-LM | LM + DiT/decoder de Flash | GGUF (BF16, Q8_0, Q4_K_M) | ACE Music v1 Flash Community License |
| King Diverse (longyu1315) | Post-train solo-LM | LM + DiT/decoder de Flash | GGUF (BF16, Q8_0, Q4_K_M) | ACE Music v1 Flash Community License |

No hay informacion disponible sobre otros sistemas text-to-music comparables (parametros, contexto, benchmarks o licencias) en la busqueda realizada.

## Limitaciones y advertencias

- Los ficheros son modificados: no son la release original de ACE Music v1 Flash, sino conversiones a GGUF realizadas con los conversores de HOT-Step y cuantizaciones posteriores con su herramienta `quantize`.
- Las cuantizaciones Q8_0 y Q4_K_M solo afectan a las multiplicaciones de matrices grandes; el resto de capas se mantiene a precision completa. La degradacion de calidad frente a BF16 no se cuantifica en la informacion disponible.
- Todos los ficheros requieren el decodificador `flash-decoder-f16.gguf`; no es opcional.
- El codificador de latentes MS2 tiene codigo Apache-2.0 pero pesos bajo la licencia comunitaria de ACE Music; hay que respetar ambas.
- Licencia: uso comercial permitido solo por debajo de 500.000 USD de ingresos anuales, y los productos que usen el modelo deben mostrar "ACE Music" enlazado a https://acemusic.ai segun el acuerdo. El texto completo esta en el fichero LICENSE del repositorio.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o cobertura de idiomas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El pipeline depende de HOT-Step CPP para su despliegue previsto; no se documentan alternativas de inferencia.
- El repositorio ocupa 40,4 GB, lo que implica un requisito de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scragnog/ACE-Music-V1-Flash-GGUF
- Sitio oficial de ACE Music: https://acemusic.ai
- Motor HOT-Step CPP: https://github.com/scragnog/HOT-Step-CPP
- King Balance (longyu1315): https://huggingface.co/longyu1315/king-balance-preview
- King Diverse (longyu1315): https://huggingface.co/longyu1315/king-diverse-preview
- Codificador de latentes MS2 (mcnameface): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder
