# Xylolabs/gemma-4-12B-it-Mobilint-ARIES

## Resumen

Gemma 4 12B IT Mobilint ARIES es un paquete de pesos cuantizados en formato `.mxqpack`, elaborado por Xylolabs, que adapta el modelo base google/gemma-4-12B-it al acelerador NPU Mobilint ARIES (MLA100). Se trata de un modelo multimodal image-text-to-text de 12.000 millones de parametros que combina decodificadores de texto con un sidecar multimodal unificado (vision y audio), cuantizado con esquemas W6A16, W8A16, W4A16 y W8A8.

La relevancia de este lanzamiento reside en que permite ejecutar un modelo de 12B en hardware NPU especifico, con consumos energeticamente muy bajos (del orden de 25 W en decodificacion) y dentro de un rango de 8 a 11 GiB de DRAM en el propio NPU. El proyecto es una iniciativa comunitaria independiente y no esta afiliada ni patrocinada por Mobilint.

La licencia declarada es Apache 2.0. Los pesos estan publicados en el repositorio de Hugging Face de Xylolabs, con la libreria `mobilint` como dependencia de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificadores de texto Gemma 4 (Global8) + sidecar multimodal unificado (vision y audio) |
| Parametros totales | 12B (modelo base google/gemma-4-12B-it) |
| Parametros activos | No disponible (no hay indicacion de MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W6A16 Hadamard+GPTQ (G8), W8A16 (G8), W4A16 mixed (G8), W8A8 (4-core); sidecar multimodal W8A16 |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (Mobilint MXQ) |

## Arquitectura y entrenamiento

La arquitectura se basa en los decodificadores de texto Gemma 4 12B IT dispuestos en configuracion "Global8", es decir, 8 nucleos de ejecucion en la NPU MLA100, con prefll en batch (M=64 en W6, M=128 en W8/W4). La cuantizacion principal para W6 combina Hadamard con GPTQ; tambien se proporcionan variantes W8A16, W4A16 mixed y W8A8. El sidecar multimodal unificado gestiona vision y audio con precision W8A16 (G8).

Los bundles se construyeron con `aries-open-compiler` (W6 y multimodal a partir del codigo fuente del 2026-12-21, en `v0.1.1`; W8 y W4 a partir del 2026-12-18, en `v0.1.0`) y estan pensados para ejecutarse con `aries-open-runtime` (v0.1.5 o superior) y `aries-open-driver` (1.15.0). El repositorio proporciona mediciones de calidad frente a FP32 en terminos de divergencia KL sobre Wiki y chat, asi como un setup de validacion de 8/8 preguntas y respuesta (QA) para el bundle W6.

## Capacidades

- Generacion de texto e instrucciones en el modelo base Gemma 4 12B IT.
- Capacidad multimodal image-text-to-text: descripcion y posterior QA sobre imagenes.
- Procesamiento de audio en el sidecar multimodal unificado (preciso en IDs y top-5 a 0-ULP en la variante publicada).
- Razonamiento, codigo y matematicas heredados del modelo base (no se detallan metricas adicionales en la informacion disponible).
- Soporte multilingue con foco en ingles y coreano, mas cobertura multilingue generica.
- Ejecucion sobre acelerador NPU Mobilint ARIES (MLA100) con driver y runtime propios.

## Casos de uso

- Inferencia multimodal en edge con NPU: desplegar un modelo de 12B con vision y audio sobre un host con NPU MLA100 y un consumo de unos 25 W, adecuado para dispositivos con restricciones de energia.
- Atencion al cliente con entrada de imagen: el sidecar permite describir imagenes enviadas por el usuario para soporte tecnico o recepcion de tickets, con coste energetico bajo.
- Analisis de documentos con imagenes: extraer descripciones y QA sobre capturas, formularios o fotografias en flujo offline sin GPU dedicada.
- Prototipado rapido en laboratorio: el repositorio incluye un quickstart con `aries-rt pack-llm` que permite lanzar inferencia multimodal en minutos sobre la NPU.
- Procesado de audio en local: usar el sidecar multimodal para tareas combinadas imagen-audio en aplicaciones de accesibilidad o transcripcion de contexto.
- Evaluacion de cuantizacion en produccion: los bundles W6/W8/W4 permiten comparar precision frente a FP32 (KL, MMLU) para elegir el compromiso adecuado antes de desplegar en NPU.
- Entorno controlado con requisitos de privacidad: ejecucion 100% local en host con NPU MLA100, sin envio de datos a servicios en la nube.

## Benchmarks y rendimiento

Datos publicados en el repositorio, medidos en MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy):

| Bundle | Precision | Tamano | DRAM NPU | Calidad | Rendimiento en MLA100 |
|---|---|---|---:|---|---|
| `gemma4_12b_it_w6a16o16_had_gptq_global8.mxqpack` | W6A16 Had+GPTQ (G8) | 10,10 GB | 8,42 GiB | Wiki KL 0,1071 (90,2 %), Chat KL 0,1092 (88,3 %), 8/8 QA | 6,14 tok/s, TTFT@128 1,92 s, 24,8 W, 4,03 J/tok |
| `gemma4_12b_w8a16o16_global8.mxqpack` | W8A16 (G8) | 13,07 GB | 11,18 GiB | Wiki KL 0,0662, Chat KL 0,0319, MMLU 71,10 % | 4,89 tok/s, TTFT@512 4,74 s, 25,1 W, 5,13 J/tok |
| `w4a16/gemma4_12b_w4a16o16_mixedw8_global8.mxqpack` | W4A16 mixed (G8) | 11,42 GB | 9,65 GiB | Wiki KL 0,2272, Chat KL 0,1889, MMLU 68,40 % | 5,63 tok/s, TTFT@512 4,69 s, 25,2 W, 4,48 J/tok |
| `w8a8/gemma4_12b_w8a8_4core.mxqpack` | W8A8 (4-core) | 13,01 GB | 11,15 GiB | Wiki KL 0,5007, top-1 79,64 % | 4,44 tok/s |
| `gemma4_12b_it_vision_global8_m64.mxqpack` | Unified MM W8A16 (G8) | 53,2 MB | sidecar | 0-ULP exactos en IDs/top-5 (64 vis / 96 aud tok) | 6,19 tok/s emparejado (audio: 24,9 W) |

Referencia: el modelo base en BF16 obtiene 70,90 % en MMLU-1000. El bundle W8A16 alcanza 71,10 % en la misma prueba.

## Requisitos de hardware

- Acelerador: NPU Mobilint ARIES (MLA100), con firmware 1.2.8, `aries-open-driver` 1.15.0 y `aries-open-runtime` v0.1.5 o superior.
- Bus y host de referencia: PCIe 4.0 x8; hardware de validacion Ryzen 5 9600X + 64 GB DDR5 + Ubuntu 26.04.1 LTS.
- DRAM en NPU: entre 8,42 GiB (W6) y 11,18 GiB (W8A16); W4A16 mixed, 9,65 GiB; W8A8, 11,15 GiB.
- GPU: no aplica; los bundles estan compilados para la NPU MLA100 y no se describe ejecucion en GPU en la informacion proporcionada.
- Opciones de despliegue: `aries-rt` (CLI de inferencia), `aries-open-runtime` y `aries-open-driver`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 4,44 a 6,14 tok/s en decodificacion segun bundle; TTFT@128 de 1,92 s y TTFT@512 en torno a 4,7 s; consumo de 24,8 a 25,2 W en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B IT Mobilint ARIES (este) | 12B | No disponible | MMLU-1000 71,10 % (W8A16); 4,44-6,14 tok/s en MLA100 | Apache 2.0 | Hugging Face, formato `.mxqpack` |
| google/gemma-4-12B-it (base FP/BF16) | 12B | No disponible | MMLU-1000 70,90 % (BF16) | No disponible en la informacion | Hugging Face |
| Otros modelos cuantizados Gemma 4 12B | No disponible | No disponible | No disponible | No disponible | No disponible |

En la informacion disponible solo se dispone del modelo base google/gemma-4-12B-it como referencia directa; no se han encontrado otros paquetes comparables.

## Limitaciones y advertencias

- Dependencia exclusiva del ecosistema Mobilint ARIES (MLA100) y de driver/runtime versionados; no es ejecutable en GPU convencional ni en stacks tipo llama.cpp/vLLM segun la informacion disponible.
- La calidad del bundle W6 y W4 se degrada respecto a BF16 (KL de 0,1071 y 0,2272 sobre Wiki, respectivamente); el W8A8 presenta un KL alto (0,5007) y top-1 de 79,64 %, inferior a los demas.
- Las mediciones de rendimiento del bundle `w8a8` en 4-core solo reportan tok/s, sin TTFT ni consumo energetico publicados.
- Los datos de calidad se limitan a KL sobre Wiki/chat, MMLU-1000 en W8/W4 y un conjunto pequeno de QA; no se publican resultados en HumanEval, GSM8K ni benchmark de vision/audio amplios.
- Puede presentar sesgos y alucinaciones hereditarios del modelo base Gemma 4 12B IT; no se documentan mitigaciones especificas en la informacion proporcionada.
- No es un producto oficial de Mobilint, Inc.; los nombres Mobilint y ARIES son marcas registradas de Mobilint.
- El repositorio ocupa 47,7 GB, lo que puede complicar la distribucion y almacenamiento si se descargan todos los bundles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets/compilador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros internos del bundle: BENCHMARKS.md, accuracy-by-size.csv, MANIFEST y NOTICE en la raiz del repo de Hugging Face.
