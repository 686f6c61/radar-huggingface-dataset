# Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF es una cuantizacion GGUF de precision mixta no uniforme del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo denso de 27B parametros con codificador de vision nativo (pipeline image-text-to-text), disenado por Qwen para tareas de codigo, trabajo profesional, investigacion y agentes de largo horizonte. La cuantizacion emplea la tecnica propietaria GSQ-RCO (mixed-precision) con calibracion imatrix y un proyector de vision en Q8_0.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 27B en equipos con memoria limitada: las variantes cuantizadas van desde 8.423 GB (IQ2_XS, 2.50 bpw) hasta 11.771 GB (IQ3_S, 3.50 bpw), frente a los aproximadamente 54 GB que ocuparia el modelo en BF16. El autor publica metricas de divergencia KL frente a BF16 medidas en NVIDIA H200 con llama.cpp, lo que facilita evaluar el compromiso entre tamano y fidelidad.

La licencia heredada del modelo base es Apache-2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; layout hibrido 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | GGUF GSQ-RCO mixed-precision: IQ3_S (3.50 bpw), IQ3_XXS (3.00 bpw), IQ2_S (2.75 bpw), IQ2_XS (2.50 bpw); proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp); repo de 40.2 GB con asignaciones por tensor en `tensor-allocation/` |

Specs adicionales del modelo base: hidden dimension 5120, 64 capas, token embedding 248.320 (padded), Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimension 128), Gated Attention con 24 cabezas Q y 4 KV (dimension 256, RoPE 64), FFN con dimension intermedia 17.408, MTP (Multi-Token Prediction) entrenado con multiples pasos.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal hibrido que alterna bloques de Gated DeltaNet (atencion lineal) con bloques de Gated Attention clasica en un patron de 3:1, mas un FFN por bloque. Esta combinacion busca reducir el coste de atencion en contextos largos (hasta 262.144 tokens nativos, extensible a 1M) manteniendo calidad. Incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos, lo que habilita decodificacion especulativa. El codificador de vision es nativo, con soporte para imagenes y videos.

El entrenamiento del modelo base incluye fases de pre-entrenamiento y post-entrenamiento, con control flexible de razonamiento: el modo thinking esta activado por defecto y puede desactivarse por peticion, con `reasoning_effort` para ajustar la profundidad y `preserve_thinking` para retener contexto de razonamiento historico. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset, ni si se empleo RLHF o DPO.

La cuantizacion GSQ-RCO de Xylolabs aplica precision mixta no uniforme por tensor, calibrada con imatrix, sobre el checkpoint `37561816e6` de Qwen/Qwen3.8-27B. El repo incluye el proyector de vision `mmproj-Qwen3.8-27B-Q8_0.gguf` (0.63 GB) para entrada de imagen.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (on por defecto, desactivable por peticion) y ajuste de profundidad via `reasoning_effort`.
- Comprension de imagen y video de forma nativa (pipeline image-text-to-text), incluyendo diagramas STEM, documentos y videos de hasta una hora.
- Codigo y trabajo profesional: el modelo base reporta mejoras en coding, professional work e investigacion.
- Ejecucion agentica de largo horizonte: planificacion autonoma y manejo de feedback del entorno para completar tareas end-to-end.
- Soporte de tool calling / function calling: la version hospedada en Qwen Cloud menciona herramientas integradas; en la cuantizacion local no se detalla el formato exacto de herramientas.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub no esta poblado).
- Decodificacion especulativa mediante MTP (Multi-Token Prediction).
- Compatibilidad con harnesses y herramientas de desarrollo populares segun la model card del base.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a los 262.144 tokens de contexto nativo (extensible a 1M), con modo thinking desactivable para respuestas rapidas en produccion.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante llama.cpp o servidores compatibles, con soporte de tool calling para invocar linters, compiladores o APIs.
- Agentes autonomos de largo horizonte: tareas multi-paso que requieren planificacion y consumo de feedback del entorno, aprovechando el entrenamiento agentico del modelo base y la decodificacion especulativa MTP para reducir latencia.
- Analisis de documentos y diagramas STEM: procesamiento de PDFs, figuras tecnicas y capturas mediante el proyector de vision Q8_0 incluido (0.63 GB), adecuado para extraccion de informacion estructurada.
- Analisis de video de larga duracion: resumen y Q&A sobre videos de hasta una hora, util en monitorizacion, formacion o revision de contenido.
- Despliegue en equipos con memoria limitada: las variantes IQ2_XS (8.423 GB) e IQ2_S (9.259 GB) permiten ejecutar un modelo multimodal de 27B en GPUs de 12-16 GB o en Apple Silicon con 16 GB unificados.
- Investigacion y asistencia profesional: redaccion tecnica, sintesis de literatura y analisis de datos con razonamiento configurable segun el coste computacional aceptable.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas KL por variante, util para equipos que necesitan elegir el punto de operacion optimo entre tamano y fidelidad.

## Benchmarks y rendimiento

Metricas de divergencia KL frente a BF16 publicadas por el autor, medidas en NVIDIA H200 con llama.cpp (`59b7165`, `-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | bpw | Wiki KL | Chat KL | Held KL | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 11.771 GB | 3.50 | 0.040198 | 0.053141 | 0.080825 | 0.058055 | 7/7 |
| GSQ-RCO IQ3_XXS | 10.094 GB | 3.00 | 0.074296 | 0.094621 | 0.158487 | 0.109135 | 7/7 |
| GSQ-RCO IQ2_S | 9.259 GB | 2.75 | 0.097694 | 0.146850 | 0.206293 | 0.150279 | 7/7 |
| GSQ-RCO IQ2_XS | 8.423 GB | 2.50 | 0.139696 | 0.162800 | 0.270117 | 0.190871 | 7/7 |

Todas las variantes obtienen 7/7 en la columna "Answers". No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion ni para el modelo base en la model card citada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8.5 GB (IQ2_XS) y 12 GB (IQ3_S) solo para pesos; anadir ~0.63 GB del proyector de vision y el overhead de contexto KV (dependiente de la longitud de contexto y del backend).
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia del autor; en produccion, A100/H100 para contextos muy largos, y GPUs de 16-24 GB (RTX 4090, RTX 4080, L4) para las variantes IQ3_XXS/IQ3_S con contextos moderados.
- Cabe en GPU de consumo: si, las variantes IQ2_XS e IQ2_S caben en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en Apple Silicon con 16 GB unificados; IQ3_S requiere ~16 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para imagen), Ollama (via importacion de GGUF), y servidores compatibles con GGUF. El modelo base tambien es compatible con vLLM, SGLang y TokenSpeed en formato Transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo reporta metricas de fidelidad KL, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF | ~27B denso | 262.144 (ext. 1M) | GGUF mixed-precision | Apache-2.0 | Cuantizacion de Qwen3.8-27B con KL publicado |
| Qwen/Qwen3.8-27B (base) | ~27B denso | 262.144 (ext. 1M) | Transformers (BF16) | Apache-2.0 | Modelo original; ~54 GB en BF16 |
| Qwen3.8-27B cuantizaciones GGUF estandar (Q4_K_M, Q5_K_M) | ~27B denso | 262.144 | GGUF | Apache-2.0 | No se dispone de datos de KL en la informacion proporcionada |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes del mismo tamano o categoria. Las unicas alternativas documentadas son las cuantizaciones estandar de llama.cpp, sin metricas publicadas en esta ficha.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4.5 bpw estan destinadas a entornos con memoria limitada; el autor lo advierte explicitamente y las metricas KL muestran degradacion creciente (Mean KL de 0.058 en IQ3_S a 0.191 en IQ2_XS).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base no publica tasas de alucinacion en la model card citada.
- Idiomas soportados: no disponible; el campo de idiomas del Hub no esta poblado, por lo que no se puede garantizar cobertura multilingue concreta.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: Apache-2.0 heredada del base; permite uso comercial, pero conviene revisar el archivo LICENSE del repo y las asignaciones por tensor en `tensor-allocation/`.
- El proyector de vision es Q8_0 (0.63 GB) y debe pasarse explicitamente con `--mmproj` en `llama-mtmd-cli`; sin el, no hay entrada de imagen.
- El modelo base se distribuye tambien como servicio hospedado en Qwen Cloud con 1M de contexto por defecto y herramientas integradas; la cuantizacion local no replica necesariamente esas caracteristicas de produccion.
- La cuantizacion GGUF no es compatible con vLLM/SGLang en formato nativo; para esos backends hay que usar el checkpoint Transformers original.
- El repo ocupa 40.2 GB en total, aunque cada variante individual pesa entre 8.4 y 11.8 GB; descargar solo la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de la tecnica GSQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen3.8-27B Overview (servicio hospedado): https://www.qwencloud.com/models/qwen3.8-27b
- Qwen Cloud: https://www.qwencloud.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF/blob/main/accuracy-by-size.csv
