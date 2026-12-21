# Xylolabs/cellgemma-e4b-Mobilint-ARIES

## Resumen

cellgemma-e4b-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo google/cellgemma-e4b, preparado por Xylolabs Inc. para su ejecución en la NPU Mobilint ARIES (MLA100). CellGemma es un modelo ligero de Google DeepMind construido sobre la arquitectura Gemma 4 E4B y ajustado para predecir respuestas celulares a perturbaciones (fármacos, CRISPR, citocinas) a partir de datos de expresión génica basal.

El modelo base opera como un sistema de dos etapas: un modelo de lenguaje decoder-only con vocabulario extendido de símbolos de genes humanos que predice genes diferencialmente expresados (residuales respecto a una línea base de desplazamiento medio), y decodificadores MLP específicos por dataset que convierten esa salida en vectores continuos de expresión y log-fold change. Este repositorio contiene únicamente el bundle cuantizado W8A16 para la NPU ARIES, no los decodificadores de expresión.

La relevancia de este paquete es de despliegue: permite ejecutar inferencia de CellGemma en hardware NPU de bajo consumo (23,97 W activos según el autor) con una pérdida de calidad mínima respecto al modelo FP32 (KL de 0,0196 en WikiText-2 y coseno de 0,99999).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (Gemma 4 E4B), cuantizada para NPU |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (Global8) en formato `.mxqpack` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES/MLA100); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base google/cellgemma-e4b se construye sobre la arquitectura Gemma 4 E4B, un transformer decoder-only, y extiende el vocabulario del tokenizador base con símbolos de genes codificantes de proteínas humanas (el paquete reporta un vocabulario de 282.240 tokens). Según la model card del modelo base, se preentrenó con datos de scRNA-seq de una sola célula no perturbados procedentes de scBaseCount, HCA y CellxGene en tareas como anotación de tipos celulares, y después se ajustó con 10 datasets públicos de perturbación: moléculas pequeñas, CRISPR simple y combinatorio, citocinas y estudios clínicos.

CellGemma predice el residual respecto a una línea base de desplazamiento medio: la salida son genes diferencialmente expresados ordenados (`+GENE` para sobreexpresados, `-GENE` para infraexpresados). Un segundo componente, ExpressionDecoder, son MLP específicos por dataset que mapean esa salida a expresión continua y LFC. Este repositorio no incluye esos decodificadores.

El paquete de Xylolabs se generó con el compilador aries-open-compiler (commit `ce5b43b`) para el runtime aries-open-runtime (`>= 2933c50`) y el driver aries-open-driver (`13c3856`). La cuantización W8A16 con esquema Global8 se midió frente a Hugging Face FP32 sobre WikiText-2 de 256 tokens y secuencias de prueba de chat, con KL de 0,0196 (94,53 % top-1) en WikiText y KL de 0,0099 (94,92 % top-1) en chat.

## Capacidades

- Predicción de respuestas celulares a perturbaciones: fármacos (nombre, SMILES y concentración), CRISPR simple y combinatorio, citocinas y condiciones clínicas.
- Generación de listas ordenadas de genes diferencialmente expresados (residuales) a partir de expresión basal.
- Modelo no conversacional: no está diseñado para diálogo general ni instrucciones abiertas.
- Vocabulario extendido con símbolos de genes humanos codificantes de proteínas.
- Capacidad de inferencia en NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt`.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Investigación en biología computacional: predecir la firma transcripcional de un tratamiento con un fármaco concreto a partir de la expresión basal de una célula, usando el prompt con nombre, SMILES y concentración.
- Cribado virtual de perturbaciones CRISPR: generar genes candidatos sobreexpresados o infraexpresados tras un knockout simple o combinatorio antes de validación experimental.
- Priorización de citocinas y condiciones clínicas: obtener una lista ordenada de genes diferenciales para decidir qué experimentos de laboratorio realizar primero.
- Despliegue en entornos con hardware NPU de bajo consumo: ejecutar inferencia local en una MLA100 con 23,97 W activos y 2,108 J/token, útil para laboratorios con restricciones de energía o sin GPU dedicada.
- Integración en pipelines de análisis transcriptómico: el bundle `.mxqpack` se carga con `aries-rt pack-llm` y puede encadenarse con los ExpressionDecoder del repositorio base para obtener vectores continuos de LFC.
- Reproducción y evaluación de cuantización: el paquete publica hashes SHA-256, MANIFEST y métricas de KL frente a FP32, lo que permite auditar la fidelidad de la cuantización en un entorno de producción.

## Benchmarks y rendimiento

Datos medidos por el autor en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill batcheado Global8 de 8 núcleos con M=64), evaluados sobre WikiText-2 de 256 tokens y secuencias de chat frente a Hugging Face FP32:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del archivo | 8,61 GB |
| DRAM de la NPU | 4,44 GiB |
| WikiText KL | 0,0196 (94,53 % top-1, coseno 0,99999) |
| Chat KL | 0,0099 (94,92 % top-1, coseno 0,99999) |
| Throughput (`tg128`) | 11,37 tok/s |
| TTFT@12 | 262,6 ms |
| Consumo activo | 23,97 W |
| Energia por token | 2,108 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (MLA100), accesible en `/dev/aries0`.
- DRAM de la NPU requerida: 4,44 GiB para el bundle W8A16.
- Tamano en disco del bundle: 8,61 GB.
- No cabe en GPU consumer: el formato `.mxqpack` es específico de la NPU ARIES y no se ejecuta en CUDA ni en CPU.
- Software necesario: `aries-open-driver` (commit `13c3856`) y `aries-rt` de `aries-open-runtime` (`>= 2933c50`).
- Despliegue: descarga con `hf download` y ejecución con `aries-rt pack-llm`.
- Throughput medido: 11,37 tok/s en `tg128`; TTFT@12 de 262,6 ms; consumo de 23,97 W activos y 2,108 J/token.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/cellgemma-e4b-Mobilint-ARIES | no disponible | no disponible | `.mxqpack` (W8A16) | Apache-2.0 | NPU Mobilint ARIES (MLA100) |
| google/cellgemma-e4b | no disponible | no disponible | safetensors (FP32/BF16) | Apache-2.0 | GPU/CPU estándar |
| Otros modelos de perturbación celular | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoría (modelos de predicción de respuesta celular a perturbaciones) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo no conversacional: no debe usarse para diálogo general ni como asistente.
- Solo inglés (`en`); no se documenta soporte multilingüe.
- El paquete contiene únicamente la etapa 1 (CellGemma); sin los ExpressionDecoder específicos por dataset no se obtienen vectores continuos de expresión ni LFC.
- La cuantización W8A16 introduce una pérdida medible frente a FP32 (KL de 0,0196 en WikiText-2), aceptable según el autor pero no nula.
- Formato y runtime propietarios de la NPU ARIES: no es portable a GPU, CPU ni a otros aceleradores.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Riesgo de alucinación en la generación de genes: el modelo produce listas ordenadas de símbolos de genes y puede generar genes plausibles pero incorrectos para la perturbación; requiere validación experimental.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base proviene de Google DeepMind y el paquete incluye un NOTICE con atribuciones que deben conservarse.
- No se documentan sesgos específicos ni límites de contexto en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/cellgemma-e4b-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Repositorio del modelo base en GitHub: https://github.com/google-gemma
- Blog de lanzamiento de CellGemma: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación de CellGemma: https://gemma.ai/models/cellgemma/model-card/
- Licencia Apache 2.0 de Gemma: https://gemma.ai/resources/apache-2/
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
