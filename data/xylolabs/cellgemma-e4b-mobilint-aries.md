# Xylolabs/cellgemma-e4b-Mobilint-ARIES

## Resumen

CellGemma E4B en formato Mobilint ARIES es un paquete `.mxqpack` cuantizado y compilado para la NPU Mobilint ARIES (MLA100), publicado por Xylolabs a partir del modelo `google/cellgemma-e4b` de Google DeepMind. No es un modelo nuevo: es la adaptación de CellGemma E4B a un acelerador hardware concreto, empaquetada con `mblt-open-compiler` y ejecutable con `mblt-open-runtime` (`aries-rt`).

CellGemma E4B es un modelo ligero de arquitectura Gemma 4 E4B (decoder-only, no conversacional) especializado en biología computacional: predice la respuesta celular a perturbaciones (fármacos, CRISPR simple y combinatorio, citocinas) a partir de expresión génica basal. Su vocabulario extiende el tokenizador base con símbolos de genes codificantes humanos, de forma que el modelo genera genes diferencialmente expresados en formato `+GENE` / `-GENE` en lugar de texto libre.

La relevancia de esta variante concreta es de despliegue: ofrece precisión W8A16 con una pérdida de calidad medida frente a FP32 (KL de 0,0196 en WikiText-2 y 0,0099 en secuencias de chat, con 94,53 % y 94,92 % de top-1), un tamaño de 8,61 GB y 4,44 GiB de DRAM en NPU, y un rendimiento medido de 11,37 tok/s con 24,14 W en una MLA100. La licencia, sin embargo, es propietaria de Xylolabs, no Apache 2.0 como el modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (Gemma 4 E4B) con vocabulario extendido con genes humanos |
| Parametros totales | "E4B" (Google; cifra exacta no disponible en la informacion proporcionada) |
| Parametros activos | No disponible (no se indica si es MoE en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (variante Global8), empaquetado en `.mxqpack` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `xylolabs-proprietary-1.0` para los ficheros compilados y textos; el modelo base `google/cellgemma-e4b` sigue bajo Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle compilado para NPU Mobilint ARIES); no safetensors ni GGUF |

Datos adicionales del bundle: tabaño de 8,61 GB, 4,44 GiB de DRAM en NPU, vocabulario de 282.240 tokens, compilado con `mblt-open-compiler` (build de desarrollo anterior a `v0.1.1`) y ejecutable con `mblt-open-runtime` v0.1.5 o posterior y `aries-open-driver` 1.15.0. Tamaño del repo en Hugging Face: 8,6 GB.

## Arquitectura y entrenamiento

CellGemma parte de la arquitectura Gemma 4 E4B y la adapta a un dominio biológico específico extendiendo el tokenizador base con símbolos de genes codificantes humanos. Según la model card del modelo base, se preentrenó sobre datos de RNA-seq de célula única sin perturbación procedentes de scBaseCount, HCA y CellxGene, con tareas como anotación de tipo celular, y posteriormente se afinó sobre 10 conjuntos de datos públicos de perturbación: tratamientos con moléculas pequeñas, perturbaciones CRISPR simples y combinatorias, citocinas y estudios clínicos.

El sistema funciona en dos etapas. La etapa 1 (CellGemma) es el modelo de lenguaje decoder-only, que genera genes diferencialmente expresados ordenados por relevancia (`+GENE` para sobreexpresados, `-GENE` para infraexpresados). La etapa 2 (ExpressionDecoder) está formada por decodificadores MLP ligeros específicos por conjunto de datos (`decoders/<dataset>/`) que mapean la salida ordenada de genes y la expresión basal a expresión génica continua posterior a la perturbación. En lugar de predecir la respuesta completa, CellGemma predice el residuo respecto a una línea base de desplazamiento de media, de modo que el modelo solo necesita aprender las respuestas específicas de cada perturbación que no son compartidas. Un único checkpoint de CellGemma cubre todos los conjuntos de datos y tipos de perturbación, mientras que los ExpressionDecoder son específicos por conjunto de datos. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta de los conjuntos de datos ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto no conversacional orientada a predicción de respuestas celulares a perturbaciones.
- Predicción de genes diferencialmente expresados ordenados por relevancia en formato `+GENE` / `-GENE`.
- Manejo de información de perturbación (tipo de célula, perturbación, por ejemplo `cell_type: T cell | perturbation: IFNG`).
- Vocabulario nativo de 282.240 tokens que incluye símbolos de genes codificantes humanos.
- Integración con ExpressionDecoder para convertir la salida de genes en expresión génica continua posterior a la perturbación.
- Ejecución en NPU Mobilint ARIES MLA100 mediante `aries-rt` y driver `aries-open-driver`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- Soporte multilingüe limitado al inglés según el campo `language`.

## Casos de uso

- Predicción de respuesta a fármacos en cribado in silico: el modelo recibe la expresión génica basal y la perturbación con una molécula pequeña y devuelve los genes diferencialmente expresados; es adecuado porque se afinó específicamente sobre conjuntos de datos de tratamientos con moléculas pequeñas.
- Análisis de experimentos CRISPR simples: dado un gen eliminado y la línea celular, el pipeline puede predecir los genes afectados antes de ejecutar el experimento de laboratorio, reduciendo el número de ensayos necesarios.
- Estudio de perturbaciones CRISPR combinatorias: el modelo cubre perturbaciones combinatorias en el entrenamiento, por lo que puede emplearse para priorizar combinaciones candidatas.
- Respuesta a citocinas y estudios clínicos: los conjuntos de datos de afinado incluyen citocinas y estudios clínicos, de modo que puede usarse para modelar respuestas a estímulos inmunitarios en contextos de investigación.
- Anotación de tipo celular a partir de RNA-seq de célula única: el preentrenamiento con datos de scBaseCount, HCA y CellxGene, junto con tareas de anotación de tipo celular, habilita este uso como paso previo a la predicción de perturbaciones.
- Despliegue en borde o laboratorio con NPU dedicada: con 4,44 GiB de DRAM en NPU y 24,14 W medidos, el bundle permite ejecutar el modelo en una estación con MLA100 sin depender de GPU de gran memoria.
- Evaluación reproductible en entornos de investigación: el paquete incluye métricas, hashes SHA-256 y el repositorio `npu-benchmarks`, lo que facilita la verificación de resultados frente a FP32.

## Benchmarks y rendimiento

Resultados medidos por el autor en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill por lotes de 8 núcleos `Global8` con `M=64`), evaluados sobre WikiText-2 de 256 tokens y secuencias de prueba de chat con el vocabulario completo de 282.240 tokens frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Cuantizacion | W8A16 (Global8) |
| Tamano del fichero | 8,61 GB |
| DRAM en NPU | 4,44 GiB |
| WikiText-2 KL | 0,0196 |
| WikiText-2 top-1 | 94,53 % |
| WikiText-2 coseno | 0,99999 |
| Chat KL | 0,0099 |
| Chat top-1 | 94,92 % |
| Chat coseno | 0,99999 |
| Throughput (`tg128`) | 11,37 tok/s |
| TTFT@12 | 262,6 ms |
| Consumo | 24,14 W |
| Energia por token | 2,123 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas biológicas) en la información disponible.

## Requisitos de hardware

- Memoria en NPU: 4,44 GiB de DRAM para el bundle W8A16 Global8.
- Hardware objetivo: NPU Mobilint ARIES MLA100 con `aries-open-driver` 1.15.0 y `aries-rt` v0.1.5 o posterior sobre `/dev/aries0`.
- Entorno de referencia medido: PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X y 64 GB DDR5.
- No cabe en GPU de consumo ni en tarjetas convencionales: el formato `.mxqpack` está compilado para la NPU MLA100 y no se distribuyen pesos en safetensors, GGUF ni otros formatos para CUDA o CPU.
- Despliegue: `aries-rt` con el subcomando `pack-llm` y descarga previa mediante `hf download`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput medidos: 11,37 tok/s con `tg128`, TTFT de 262,6 ms y 2,123 J/tok en la MLA100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-Mobilint-ARIES | Familia E4B (cifra exacta no disponible) | No disponible | `.mxqpack` (NPU ARIES) | `xylolabs-proprietary-1.0` (compilado) | Hugging Face, 0 descargas |
| google/cellgemma-e4b | Familia E4B (cifra exacta no disponible) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, modelo base |
| Otros modelos de biologia de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base `google/cellgemma-e4b` es la alternativa directa: misma arquitectura y conocimiento biológico, pero bajo Apache 2.0 y sin el empaquetado específico para NPU. Este bundle añade portabilidad hacia MLA100 a cambio de una licencia propietaria sobre los ficheros compilados. No se dispone de alternativas comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria: los ficheros compilados y los textos están bajo `xylolabs-proprietary-1.0`, no Apache 2.0. Cualquier uso comercial del bundle requiere revisar el archivo `LICENSE`; el modelo base subyacente sí sigue bajo Apache 2.0.
- Idiomas: solo inglés (`en`).
- Modelo no conversacional: no está diseñado para diálogo general ni para instrucciones libres; su salida esperada son genes diferencialmente expresados, no texto explicativo.
- Dependencia de versión: se requiere `aries-rt` v0.1.5 o posterior; las versiones anteriores tokenizan incorrectamente los nombres de genes.
- Dependencia de hardware: exclusivo para NPU Mobilint ARIES MLA100; no ejecutable en GPU o CPU con las herramientas habituales.
- Riesgo de alucinación: no evaluado en la información disponible; la salida son correlaciones de expresión génica y no debe interpretarse como evidencia clínica sin validación experimental.
- Sesgos: no documentados en la información disponible, aunque el entrenamiento sobre 10 conjuntos de datos públicos de perturbación implicará sesgos de cobertura de tipos celulares y condiciones experimentales.
- No afiliación: proyecto comunitario independiente, sin afiliación ni patrocinio de Mobilint, Inc.; es una marca registrada de Mobilint.
- Ámbito biológico: orientado a perturbaciones sobre la expresión génica humana; no se documenta su uso en otras especies o modalidades.
- Cobertura de decodificación: un único checkpoint cubre todos los conjuntos de datos, pero los ExpressionDecoder son específicos por conjunto de datos, lo que limita la generalización a conjuntos no contemplados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/cellgemma-e4b-Mobilint-ARIES
- Modelo base en Hugging Face: https://huggingface.co/google/cellgemma-e4b
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/cellgemma-e4b-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio mblt-open-compiler: https://github.com/XylolabsInc/mblt-open-compiler
- Repositorio mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio npu-benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/main
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de CellGemma: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación de CellGemma: https://gemma.ai/models/cellgemma/model-card/
- Banner de CellGemma: https://gemma.ai/assets/cellgemma/cellgemma_banner.png
- Licencia Apache 2.0: https://gemma.ai/resources/apache-2/
- Modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Ficheros internos del repo citados: `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `LICENSE-ORIGINAL`, `NOTICE`
