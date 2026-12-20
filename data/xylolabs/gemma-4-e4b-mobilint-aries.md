# Xylolabs/gemma-4-E4B-Mobilint-ARIES

## Resumen

`gemma-4-E4B-Mobilint-ARIES` es un bundle cuantizado en formato `.mxqpack` del modelo base `google/gemma-4-E4B`, empaquetado por Xylolabs Inc. para su ejecución sobre el acelerador NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una compilación específica de hardware del decodificador de texto de Gemma 4 E4B, generada con el compilador `aries-open-compiler` y destinada al runtime `aries-open-runtime` (>= `fd4c127`) y al driver `aries-open-driver` (`a1bfa28`).

El paquete emplea cuantización W8A16 con esquema Global8, ocupa 8,28 GB en disco y requiere 4,39 GiB de DRAM en la NPU. La relevancia de esta publicación radica en que demuestra la viabilidad de ejecutar un modelo de la familia Gemma 4 en hardware NPU de bajo consumo (21,1 W medidos en carga) con una fidelidad numérica muy alta respecto al modelo en FP32: KL de 0,0103 en WikiText-2 (95,3 % top-1) y KL de 0,0200 en prompts de chat (96,1 % top-1).

El modelo está pensado para despliegues en el borde o en estaciones de trabajo con tarjeta MLA100, no para GPU convencionales. La licencia es Apache 2.0 y el proyecto es una iniciativa comunitaria independiente, sin afiliación con Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; bundle del decodificador de texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (esquema Global8), formato `.mxqpack` |
| Idiomas soportados | ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle compilado para NPU MLA100) |

Datos adicionales del bundle: tamano del repositorio 8,3 GB; tamano del fichero `gemma4_e4b_w8a16o16_global8.mxqpack` 8,28 GB; DRAM requerida en NPU 4,39 GiB; libreria `mobilint`; pipeline `text-generation`.

## Arquitectura y entrenamiento

El bundle deriva del checkpoint `google/gemma-4-E4B` en la revision `11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd`. Segun la model card, se trata unicamente del decodificador de texto del modelo base preentrenado, sin cabecera de vision ni otros componentes multimodales. No se detalla en la informacion disponible la arquitectura interna (tipo de atencion, numero de capas, dimensiones de los expertos si los hubiera) ni los datos de entrenamiento del modelo original.

La innovacion tecnica relevante de esta publicacion no esta en el modelo sino en el proceso de compilacion y empaquetado: el compilador `aries-open-compiler` (commit `dfbc74a`) transforma los pesos a un formato cuantizado W8A16 con agrupacion Global8 y los empaqueta en `.mxqpack` para ejecucion en la NPU MLA100. El runtime emplea prefill por lotes con `M=64` y decodificacion greedy en las mediciones publicadas. La fidelidad de la cuantizacion se valida frente a FP32 mediante divergencia KL y coincidencia top-1, y frente a BF16 mediante un subconjunto fijo de 1.000 preguntas de MMLU zero-shot ejecutado en la propia tarjeta (BF16: 66,6 %).

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas multilingues (segun los metadatos del modelo base).
- Razonamiento y conocimiento general evaluado mediante MMLU zero-shot (66,5 % en el bundle cuantizado frente a 66,6 % en BF16).
- Ejecucion sobre NPU Mobilint ARIES (MLA100) mediante `aries-open-runtime`, con prefill por lotes (`M=64`) y decodificacion greedy.
- Soporte de prompts de chat (la model card reporta metricas especificas de "Chat KL" ademas de las de WikiText-2).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia de texto en el borde con NPU dedicada: el bundle esta compilado para MLA100 y consume 21,1 W en carga, lo que lo hace adecuado para equipos con restricciones termicas o de alimentacion donde no se quiere depender de una GPU.
- Estaciones de trabajo con acelerador ARIES: el flujo de uso documentado (`hf download` seguido de `aries-rt pack-llm`) permite desplegar generacion de texto local con un comando, integrable en scripts de automatizacion.
- Evaluacion comparativa de cuantizacion: al publicar KL frente a FP32 y coincidencia top-1, el bundle sirve como referencia para medir el impacto de W8A16 Global8 en un modelo Gemma 4 E4B.
- Generacion de texto multilingue EN/KO: los prompts de chat evaluados incluyen ingles y coreano, por lo que es utilizable en aplicaciones que mezclan ambos idiomas.
- Prototipado de pipelines de inferencia en NPU: el repositorio `npu-benchmarks` y el `MANIFEST` con checksums permiten reproducir las mediciones y validar el despliegue antes de llevarlo a produccion.
- Complemento base para tareas de continuacion de texto: al ser el decodificador de texto del modelo base preentrenado (sin ajuste de instrucciones documentado), encaja en escenarios de completado y generacion condicionada, no en asistente conversacional afinado.
- Sustitucion de GPU en entornos de bajo consumo: con 4,39 GiB de DRAM en NPU y 11,37 tok/s medidos, cubre cargas de generacion moderadas donde el coste energetico por token (1,85 J/tok) es el criterio principal.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre MLA100 en vivo (PCIe 4.0 x8, firmware `1.2.8`, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, Global8 con prefill por lotes `M=64`, decodificacion greedy):

| Metrica | Valor |
|---|---|
| MMLU zero-shot (subconjunto fijo de 1.000 preguntas, en tarjeta) | 66,5 % (BF16: 66,6 %) |
| WikiText-2, 256 tokens: KL vs FP32 | 0,0103 |
| WikiText-2, 256 tokens: coincidencia top-1 | 95,3 % |
| Prompts de chat EN+KO: KL vs FP32 | 0,0200 |
| Prompts de chat EN+KO: coincidencia top-1 | 96,1 % |
| Throughput de decodificacion | 11,37 tok/s |
| TTFT con prompt de 512 tokens | 2.080 ms |
| Consumo | 21,1 W |
| Energia por token | 1,85 J/tok |

No se han publicado en la informacion disponible resultados de benchmarks estandar adicionales (HumanEval, GSM8K, etc.) ni comparaciones con modelos similares.

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES (MLA100). El bundle `.mxqpack` no es ejecutable en GPU ni CPU con los runtimes habituales.
- DRAM en NPU: 4,39 GiB para el fichero `gemma4_e4b_w8a16o16_global8.mxqpack`.
- Tamano en disco: 8,28 GB el fichero cuantizado; 8,3 GB el repositorio completo.
- Interfaz del host en las mediciones: PCIe 4.0 x8.
- Entorno de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, firmware `1.2.8`.
- Software: `aries-open-compiler` (commit `dfbc74a`), `aries-open-runtime` (>= `fd4c127`), `aries-open-driver` (`a1bfa28`); comando de ejecucion `aries-rt pack-llm`.
- No cabe en GPU de consumo (RTX 4090, etc.) en el formato entregado; no se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 11,37 tok/s de decodificacion, TTFT de 2.080 ms con 512 tokens de prompt, 21,1 W y 1,85 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `gemma-4-E4B-Mobilint-ARIES` (este bundle) | no disponible (base Gemma 4 E4B) | no disponible | W8A16 Global8, `.mxqpack` | Apache 2.0 | NPU Mobilint ARIES (MLA100) |
| `google/gemma-4-E4B` (modelo base) | no disponible | no disponible | pesos originales del modelo base | no disponible en la informacion proporcionada | GPU/CPU segun runtime estandar |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Unicamente se dispone de datos del modelo base y del bundle; no hay en la informacion proporcionada otros bundles cuantizados comparables ni resultados de terceros para contrastar. La unica comparacion cuantitativa disponible es interna: el bundle W8A16 frente al modelo en BF16/FP32 (MMLU 66,5 % frente a 66,6 %; KL 0,0103 y 0,0200).

## Limitaciones y advertencias

- Dependencia de hardware propietario: solo se ejecuta en NPU Mobilint ARIES (MLA100) con el stack `aries-open-*` en las versiones indicadas; no hay rutas de despliegue alternativas documentadas.
- Es el decodificador de texto de un modelo base preentrenado, no un modelo ajustado para instrucciones; el comportamiento conversacional o de seguimiento de instrucciones no esta garantizado por la model card.
- Idiomas: la evaluacion de chat se limita a ingles y coreano; el rendimiento en castellano u otros idiomas no esta medido en la informacion disponible.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de tasas de alucinacion; el MMLU de 66,5 % indica capacidad de conocimiento general moderada, no fiabilidad factual.
- Sesgos: no se publican analisis de sesgos del modelo base ni del bundle cuantizado.
- La cuantizacion W8A16 introduce una divergencia medible frente a FP32 (KL 0,0103 en WikiText-2, 0,0200 en chat); en tareas sensibles a la precision numerica conviene validar frente al modelo en BF16.
- Licencia Apache 2.0 declarada por el empaquetador; el modelo base `google/gemma-4-E4B` puede tener condiciones propias que deben revisarse antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-E4B/tree/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador / assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros referenciados en la model card: `BENCHMARKS.md` y `MANIFEST` dentro del repositorio de Hugging Face
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
