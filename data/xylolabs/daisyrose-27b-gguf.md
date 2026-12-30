# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la version cuantizada en formato GGUF del modelo multimodal RadixArk/DaisyRose-27B, un fine-tune de Qwen3.8-27B preparado por Xylolabs para su ejecucion con llama.cpp en CUDA, Metal o CPU. El repositorio incluye el proyector de vision (mmproj) necesario para el procesamiento de imagenes, por lo que el pipeline declarado es image-text-to-text. El modelo base cuenta con 27.320.697.856 parametros (unos 27,3B) y esta orientado a conversacion en ingles y coreano.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo de 27B con capacidades de vision en hardware de consumo. Xylolabs ofrece un abanico amplio de cuantizaciones (desde Q2_K de 9,92 GB hasta Q8_0 de 29,05 GB) acompanadas de metricas objetivas de degradacion (KL frente a WikiText-2, chat y held-out), lo que facilita elegir el compromiso entre tamano y fidelidad. Ademas, la model card documenta requisitos de memoria concretos para 24, 32 y 48 GB.

El modelo piensa por defecto (modo thinking), y puede desactivarse mediante una opcion del chat template. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio acumula 28.112 descargas desde su creacion el 19 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3.8-27B; el repositorio solo distribuye pesos GGUF) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | hasta 128K segun la tabla de hardware (32K en configuraciones de 24-32 GB, 128K en 48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision mmproj-DaisyRose-27B-Q8_0.gguf; sidecar imatrix DaisyRose-27B.imatrix.gguf |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura del modelo base en la informacion proporcionada. El repositorio de Xylolabs solo documenta que se trata de una conversion a GGUF y cuantizacion de RadixArk/DaisyRose-27B, descrito a su vez como un fine-tune de Qwen3.8-27B. No se indican numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs aplica cuantizacion con imatrix (fichero imatrix de 0,02 GB) y, segun el changelog, reconstruyo Q2_K y Q6_K con bloque OBS/GPTQ el 6 de diciembre de 2026. Ademas se publican metricas de fidelidad rigurosas: KL y top-1 sobre WikiText-2, sobre el split de chat y sobre un conjunto held-out, con una nota que advierte que algunos ficheros (Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M e IQ3_S) compartieron aproximadamente el 1% de ventanas de calibracion de 48 caracteres con el split original de chat. Para la entrada de imagenes se distribuye un proyector de vision separado en cuantizacion Q8_0 (0,63 GB).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector mmproj: descripcion de imagenes, preguntas sobre imagenes, etc.
- Modo thinking por defecto: el modelo razona antes de responder; puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas.
- Soporte de chat template con `--jinja` en llama.cpp.
- Multilingue limitado a ingles (en) y coreano (ko).
- No se documenta soporte explicito de tool calling, function calling, agentes o multi-step reasoning en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Descripcion y analisis de imagenes en local: usando `llama-mtmd-cli` con el proyector mmproj incluido, se pueden generar descripciones o responder preguntas sobre imagenes sin salida a la nube, con privacidad total en hardware de consumo.
- Asistentes de codigo con agente: la model card sugiere lanzar llama-server en modo agente (la propia portada incluye un prompt para que un agente de programacion ejecute el modelo), lo que permite integraciones con clientes compatibles con la API de llama-server.
- Chat conversacional de contexto largo en produccion: con Q8_0 y 48 GB de VRAM se dispone de 128K de contexto, adecuado para conversaciones extensas o procesamiento de documentos largos acompanados de imagenes.
- Despliegue en estaciones de trabajo con 24 GB: Q4_K_M (16,6 GB) permite mantener 32K de contexto en GPU consumer de gama alta, util para prototipado e investigacion con modelos multimodales.
- Evaluacion de cuantizaciones en investigacion: las metricas KL y top-1 por cuantizacion permiten estudiar el compromiso tamano-fidelidad de GGUF con imatrix y GPTQ, como material reproducible para papers o experimentos.
- Servicio multimodal bilingue en ingles y coreano: util para entornos corporativos con usuarios de esos dos idiomas que requieran descripcion de imagenes y dialogo en local, sin depender de APIs externas.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por el autor (KL mas bajo y top-1 mas alto son mejores):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,00088 | 98,64% | 0,00144 | 99,20% | 0,00105 | 98,92% |
| Q6_K | 22,43 GB | 0,00206 | 97,82% | 0,00385 | 98,33% | 0,00304 | 98,04% |
| Q5_K_M | 19,64 GB | 0,00466 | 96,89% | 0,00922 | 97,78% | 0,00763 | 96,83% |
| Q4_K_M | 16,65 GB | 0,01068 | 95,28% | 0,01784 | 96,93% | 0,02064 | 95,44% |
| IQ4_NL | 15,80 GB | 0,01944 | 93,84% | 0,02661 | 95,43% | 0,03356 | 94,07% |
| Q4_K_S | 15,59 GB | 0,01971 | 93,70% | 0,02807 | 95,43% | 0,03456 | 93,73% |
| IQ4_XS | 15,54 GB | 0,01765 | 94,11% | 0,02356 | 95,74% | 0,03051 | 94,15% |
| Q3_K_M | 13,30 GB | 0,06027 | 89,33% | 0,06469 | 92,24% | 0,10162 | 88,75% |
| IQ3_M | 12,97 GB | 0,03804 | 91,00% | 0,05170 | 93,51% | 0,06467 | 91,31% |
| IQ3_S | 12,42 GB | 0,07008 | 88,53% | 0,06960 | 92,05% | 0,11621 | 88,46% |
| Q2_K | 9,92 GB | 0,10898 | 85,57% | 0,14168 | 88,08% | 0,19570 | 84,64% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio incluye un fichero BENCHMARKS.md con comparativas frente a rivales que no se ha detallado en esta ficha.

## Requisitos de hardware

- 24 GB de memoria: Q4_K_M (16,6 GB) con 32K de contexto, segun la tabla oficial del autor.
- 32 GB de memoria: Q6_K (22,4 GB) con 32K de contexto.
- 48 GB de memoria: Q8_0 (29,0 GB) con 128K de contexto.
- Opciones de despliegue: llama.cpp release b12531 o posterior, con soporte CUDA, Metal o CPU. Ejecutables documentados: `llama-mtmd-cli` (interfaz multimodal por linea de comandos) y `llama-server` (servidor HTTP con `--jinja` y `-c 32768`).
- El proyector de vision (mmproj-DaisyRose-27B-Q8_0.gguf, 0,63 GB) y el sidecar imatrix (0,02 GB) son ficheros adicionales a descargar aparte.
- No se han publicado cifras de latencia ni throughput en la informacion disponible.
- Las cuantizaciones de 2 y 3 bits (por debajo de 13,5 GB) permiten encajar el modelo en GPU consumer mas modestas, pero con caidas notables de fidelidad (hasta ~11 puntos de top-1 en Q2_K respecto a Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento medido |
|---|---|---|---|---|---|
| DaisyRose-27B-GGUF (este) | ~27,3B | hasta 128K | GGUF | apache-2.0 | KL y top-1 de cuantizacion publicados; sin benchmarks de tareas |
| RadixArk/DaisyRose-27B (base) | ~27,3B | no disponible | pesos originales | no disponible en la info | no disponible |
| Qwen3.8-27B | ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados sobre modelos comparables en la informacion proporcionada, por lo que la comparativa detallada queda como no disponible.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte para ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Sesgos: no se documentan sesgos conocidos, pero al tratarse de un fine-tune sobre un modelo de gran tamano conviene evaluar sesgos antes de produccion.
- Alucinacion: no hay evaluaciones de factibilidad o hallucination rate publicadas; el modo thinking por defecto puede mitigar parcialmente en tareas de razonamiento, pero no hay evidencia.
- Calibracion de cuantizaciones: varios ficheros (Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S) compartieron aproximadamente un 1% de ventanas de calibracion con el split de chat original, segun la propia model card; esto puede inflar ligeramente las metricas de chat de esos ficheros.
- Cuantizaciones agresivas: por debajo de Q4_K_M la fidelidad cae de forma notoria (top-1 de 95,28% a 85,57% en Q2_K), por lo que no se recomienda Q2_K para tareas sensibles.
- Contexto: 128K solo con Q8_0 y 48 GB de memoria; con configuraciones consumer de 24-32 GB el contexto efectivo baja a 32K segun la tabla del autor.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y que la cadena de modelos base (Qwen3.8-27B) es compatible con dicha licencia.
- Soporte de agentes: no hay documentacion de tool calling nativo; la integracion con agentes depende de las capacidades del chat template y del cliente, no del modelo en si.
- Versionado de llama.cpp: requiere release b12531 o posterior; versiones anteriores pueden no cargar correctamente las cuantizaciones o el chat template.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/daisyrose-27b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix BFP GPTQ de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/BENCHMARKS.md
