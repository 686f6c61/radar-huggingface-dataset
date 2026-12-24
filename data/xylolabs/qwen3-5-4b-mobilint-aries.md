# Xylolabs/Qwen3.5-4B-Mobilint-ARIES

## Resumen

Qwen3.5-4B-Mobilint-ARIES es un paquete cuantizado y empaquetado en formato `.mxqpack` del modelo Qwen/Qwen3.5-4B, preparado por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100). Se distribuyen dos variantes: W8A16 (Global8) y W4A16 mixta W8 con Hadamard+GPTQ, ambas generadas con el compilador aries-open-compiler y destinadas al runtime aries-open-runtime y al driver aries-open-driver sobre el dispositivo `/dev/aries0`.

El modelo base Qwen3.5-4B es un modelo de lenguaje causal con codificador de visión de 4.000 millones de parámetros, arquitectura híbrida basada en Gated Delta Networks (GDN) combinadas con capas de atención, y un entrenamiento multimodal con soporte declarado de 201 idiomas. El empaquetado por parte de Xylolabs busca llevar esa capacidad a inferencia local sobre hardware NPU de Mobilint, con métricas publicadas de calidad (KL respecto a FP32) y de rendimiento (tok/s, TTFT y consumo energético) medidas sobre una MLA100 real.

La relevancia actual reside en que se trata de un despliegue alternativo al ecosistema GPU: un modelo de 4B en cuantización de 4 y 8 bits dentro de un runtime específico de NPU, con licencia Apache-2.0 y trazabilidad del proceso de cuantización (hashes, benchmarks y manifiesto publicado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal híbrido: Gated DeltaNet (GDN) + atencion, con codificador de vision en el modelo base; layout indicado en la model card: 8 × (3 × (Gated DeltaNet → FFN) → 1 × ...), truncado en la informacion disponible |
| Parametros totales | 4B (modelo base Qwen3.5-4B); dimension oculta 2560, 32 capas, embedding de tokens 248320 (padded) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16 (Global8) y W4A16 mixta con W8, Hadamard + GPTQ (Global8) |
| Idiomas soportados | en, zh, ko, multilingual; el modelo base declara soporte de 201 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para Mobilint ARIES MLA100) |

Datos adicionales del empaquetado:

| Fichero | Precision | Tamano | NPU DRAM | Calidad | Rendimiento en MLA100 |
|---|---|---:|---:|---|---|
| `qwen35_4b_w8a16o16_global8.mxqpack` | W8A16 (Global8) | 5.56 GB | 3.95 GiB | Wiki KL 0.0016 (97.66% top-1), Chat KL 0.0016 (98.44% top-1) | 12.95 tok/s, TTFT@12 252.6 ms |
| `qwen35_4b_w4a16o16_had_gptq_mixedw8_global8.mxqpack` | W4A16 mixta W8 Hadamard+GPTQ (Global8) | 4.48 GB | 2.94 GiB | Wiki KL 0.0307 (93.36% top-1), Chat KL 0.0367 (89.84% top-1), MMLU 72.90% | 16.83 tok/s (128 tokens tras prompt de 128 tokens), primer token 556 ms, 24.2 W, 1.44 J/token |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina Gated Delta Networks con capas de atención y un esquema de mezcla dispersa (sparse Mixture-of-Experts) según la model card del autor original; en la informacion disponible no se detalla el numero de expertos ni los parametros activos. El modelo incorpora además un codificador de visión, entrenado con fusión temprana sobre tokens multimodales, lo que convierte al modelo base en un modelo de lenguaje y visión unificado. El layout visible en la model card del base apunta a bloques repetidos de tres capas GDN seguidas de FFN más una capa de atención, con 32 capas totales, dimension oculta de 2560 y un vocabulario de 248320 entradas.

En cuanto al entrenamiento, la informacion disponible del base menciona preentrenamiento y postentrenamiento, refuerzo (RL) escalado sobre entornos con hasta millones de agentes y distribuciones de tareas progresivamente complejas, y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a entrenamiento solo de texto. No se detallan el numero de tokens, la composición del dataset ni si se uso RLHF o DPO de forma explícita.

La variante distribuida aqui no es un reentrenamiento: es un proceso de cuantizacion y empaquetado realizado con aries-open-compiler (fuentes del 2026-12-21, releases v0.1.1 y v0.1.2). La variante de 4 bits aplica cuantizacion mixta W4/W8 con transformada de Hadamard y GPTQ, y ambas usan una estrategia Global8 de prefill por lotes a 8 núcleos con `M=64`.

## Capacidades

- Generacion de texto en modo conversacional y completado, con pipeline `text-generation`.
- Razonamiento y resolucion de problemas generales heredados del modelo base Qwen3.5-4B.
- Capacidad multimodal (visión) en el modelo base; no se confirma que el bundle `.mxqpack` exponga el codificador de visión.
- Soporte multilingue: etiquetas en, zh, ko y multilingual; el base declara 201 idiomas y dialectos.
- Ejecucion sobre NPU Mobilint ARIES MLA100 mediante `aries-rt` (v0.1.5 o superior) y `aries-open-driver` (v0.1.1).
- Prefill por lotes con configuracion Global8 de 8 núcleos y `M=64`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modo de razonamiento explicito para este bundle.

## Casos de uso

- Inferencia local en hardware NPU: desplegar un modelo de 4B en una MLA100 sin GPU, con 2.94 GiB de DRAM de NPU en la variante de 4 bits y 3.95 GiB en la de 8 bits, lo que permite integrar generacion de texto en equipos con restricciones de espacio y consumo.
- Asistentes conversacionales en ingles, chino y coreano: el bundle esta validado con prompts de chat EN+KO (KL 0.0016 en W8 y 0.0367 en W4), por lo que es adecuado para atencion al usuario multilingue en esos idiomas.
- Despliegue con presupuesto energetico ajustado: la variante de 4 bits consume 24.2 W y 1.44 J/token medidos en MLA100, un dato util para entornos embebidos o edge donde la eficiencia energetica es un requisito de diseño.
- Evaluacion comparativa de cuantizacion: al publicarse dos variantes con KL y top-1 medidos frente a FP32, el repositorio sirve para estudiar el compromiso entre tamano (5.56 GB frente a 4.48 GB), calidad y velocidad (12.95 frente a 16.83 tok/s).
- Prototipado de pipelines de generacion de texto en entornos de investigacion con acceso a una MLA100 y al stack aries-open, usando el comando `aries-rt pack-llm` con `--chat` y `--max-tokens`.
- Validacion de calidad de cuantizacion en produccion: los ficheros BENCHMARKS.md y MANIFEST con hashes SHA-256 permiten reproducir las mediciones y auditar el artefacto antes de desplegarlo.
- Procesamiento de texto en varios idiomas con una sola instancia: el soporte declarado de 201 idiomas del base facilita cubrir mercados con un unico modelo, siempre que se asuma la perdida de calidad documentada en la variante de 4 bits.

## Benchmarks y rendimiento

| Metrica | W8A16 (Global8) | W4A16 mixta W8 Hadamard+GPTQ |
|---|---:|---:|
| WikiText-2 KL (256 tokens) | 0.0016 | 0.0307 |
| WikiText-2 top-1 | 97.66 % | 93.36 % |
| Chat EN+KO KL | 0.0016 | 0.0367 |
| Chat EN+KO top-1 | 98.44 % | 89.84 % |
| MMLU | No disponible | 72.90 % |
| Throughput | 12.95 tok/s | 16.83 tok/s (128 tokens tras prompt de 128 tokens) |
| TTFT / primer token | TTFT@12 252.6 ms | 556 ms (primer token) |
| Consumo | No disponible | 24.2 W, 1.44 J/token |
| Tamano del fichero | 5.56 GB | 4.48 GB |
| DRAM de NPU | 3.95 GiB | 2.94 GiB |

Las mediciones se realizaron sobre Mobilint MLA100 con PCIe 4.0 x8, firmware 1.2.8, CPU Ryzen 5 9600X, 64 GB de DDR5 y Ubuntu 26.04.1 LTS, con decodificacion greedy y prefill Global8 de 8 núcleos con `M=64`. La comparacion de calidad se hizo frente a Hugging Face FP32 sobre WikiText-2 de 256 tokens y prompts de chat EN+KO. No se publican resultados de benchmarks estandar (MMLU solo para la variante de 4 bits, sin HumanEval ni GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: Mobilint ARIES MLA100 con PCIe 4.0 x8 y firmware 1.2.8; el dispositivo se expone como `/dev/aries0`.
- Memoria de NPU: 2.94 GiB para la variante W4A16 mixta y 3.95 GiB para la W8A16.
- Tamano en disco del repositorio: 10.0 GB; ficheros individuales de 5.56 GB y 4.48 GB.
- Entorno de referencia: Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS.
- Software obligatorio: `aries-open-driver` (v0.1.1) y `aries-rt` (v0.1.5 o superior); versiones anteriores rechazan ciertos textos en hindi, bengali y vietnamita y coreano descompuestos.
- No es compatible con GPU convencionales ni con formatos GGUF o safetensors: el artefacto es un `.mxqpack` que solo ejecuta el runtime de ARIES.
- Opciones de despliegue: `aries-rt pack-llm <fichero.mxqpack> --chat --prompt ... --max-tokens ...`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y rendimiento medidos: 12.95 tok/s con TTFT@12 de 252.6 ms en W8A16; 16.83 tok/s con primer token de 556 ms, 24.2 W y 1.44 J/token en W4A16 mixta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Mobilint-ARIES (W8A16) | 4B | No disponible | Wiki KL 0.0016, 12.95 tok/s en MLA100 | Apache-2.0 | Hugging Face, repo de 10.0 GB |
| Qwen3.5-4B-Mobilint-ARIES (W4A16 mixta) | 4B | No disponible | Wiki KL 0.0307, MMLU 72.90 %, 16.83 tok/s en MLA100 | Apache-2.0 | Hugging Face, repo de 10.0 GB |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo base en FP32/FP16, referencia de calidad | Apache-2.0 (segun el bundle derivado) | Hugging Face, pesos en formato Transformers |
| Otras cuantizaciones de Qwen3.5-4B (GGUF, AWQ, GPTQ para GPU) | 4B | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

La comparacion con alternativas de terceros para NPU ARIES o con cuantizaciones para GPU no puede realizarse con los datos disponibles: no se han proporcionado cifras de modelos comparables en el mismo hardware ni en el mismo formato `.mxqpack`.

## Limitaciones y advertencias

- El bundle solo se ejecuta en hardware Mobilint ARIES MLA100 con el stack aries-open; no es portable a GPU, CPU ni a otros formatos de serializacion.
- `aries-rt` en versiones anteriores a la v0.1.5 rechaza parte del texto en hindi, bengali y vietnamita y coreano descompuestos; hay que fijar la version del runtime.
- La variante de 4 bits degrada la calidad de forma medible: top-1 de 93.36 % en WikiText-2 frente a 97.66 % en W8A16, y KL de 0.0307 frente a 0.0016. En chat EN+KO el top-1 baja a 89.84 %.
- El fichero de 4 bits fue reemplazado el 2026-12-23; conviene verificar el hash en MANIFEST antes de desplegar.
- La model card no documenta la longitud de contexto, el numero de parametros activos ni las capacidades de tool calling o agentes del bundle, por lo que no deben asumirse en produccion.
- Aunque el modelo base es multimodal (vision), no se confirma que el bundle `.mxqpack` exponga el codificador de vision; hay que tratarlo como modelo de texto salvo verificacion.
- Riesgo de alucinacion inherente al modelo base: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos: no se documentan analisis de sesgo ni de seguridad en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos; el proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Mobilint, Inc., y "Mobilint" y "ARIES" son marcas de Mobilint, Inc.
- El rendimiento medido (12.95 y 16.83 tok/s) corresponde a un entorno concreto (Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy); no debe extrapolarse a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del modelo base (revision 851bf6e806): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
