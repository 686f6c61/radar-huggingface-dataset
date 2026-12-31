# Xylolabs/Pine-1-Preview-GGUF

## Resumen

Pine-1-Preview-GGUF es la distribucion cuantizada en formato GGUF de Pine-1-Preview, un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por Xylolabs. Se trata de un fine-tuning de Qwen/Qwen4-35B-A3B orientado a razonamiento, generacion de codigo y uso de herramientas, con soporte adicional de coreano. El modelo base combina 40 capas hibridas de Gated DeltaNet y Sparse Attention, 256 expertos y un encoder de vision, con un total de 35B parametros de los que 3B estan activos por token.

El repositorio GGUF esta preparado especificamente para llama.cpp (build b12969 o posterior) e incluye el cabezal MTP (multi-token prediction) nativo para decodificacion especulativa, los proyectores de vision (`mmproj`), sidecars MTP independientes y tablas de embedding por capa (PLE) intercambiables. La release proporciona cuantizaciones Q8_0 y Q4_K_M con metricas de divergencia KL frente a BF16, lo que permite ajustar el compromiso entre precision y memoria.

Su relevancia actual radica en que lleva un modelo MoE multimodal de 35B a hardware de consumo y estaciones de trabajo con 32-48 GB de VRAM o RAM unificada, manteniendo una ventana de contexto de 256K y decodificacion especulativa integrada, algo poco habitual en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas de Gated DeltaNet + Sparse Attention, 256 expertos, encoder de vision, cabezal MTP nativo |
| Parametros totales | 35B (56.376.690.560 parametros de pesos segun metadatos del Hub) |
| Parametros activos | 3B (35B-A3B) |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | Q8_0, Q4_K_M; PLE en Q8_0 o IQ4_NL; sidecars MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible de forma explicita; el modelo base menciona soporte de coreano y evaluaciones en ingles y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision, archivos PLE externos y sidecars MTP) |

## Arquitectura y entrenamiento

Pine-1-Preview es un modelo MoE multimodal derivado de Qwen/Qwen4-35B-A3B mediante fine-tuning por parte de Xylolabs. La arquitectura combina 40 capas hibridas de Gated DeltaNet (una variante de atencion lineal con estado recurrente) y Sparse Attention, con 256 expertos en total y 3B parametros activos por token. Incluye un encoder de vision que habilita entrada de imagenes junto con texto, y un cabezal MTP nativo (bloque `blk.40.*`, que anade 915 MB en Q8_0 y 557 MB en Q4_K_M) para decodificacion especulativa.

El modelo integra ademas una tabla n-gram de 20B (que ocupa entre 11,6 y 21,8 GB en cada archivo GGUF y se lee desde disco en llama.cpp) y tablas de embedding por capa (PLE) que pueden mantenerse en RAM del sistema mediante `--ple` y `-ot per_layer_token_embd=CPU`. Los detalles sobre el dataset de entrenamiento, numero de tokens, composicion y si se emplearon tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento avanzado, con resultados destacados en AIME 2026, GPQA Diamond, MMLU-Pro y SuperGPQA.
- Generacion y comprension de codigo, evaluada en LiveCodeBench v6 y HumanEval+.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con proyectores de vision incluidos.
- Seguimiento de instrucciones (IFEval EN, IFBench).
- Soporte de coreano, con evaluaciones en CLIcK, KMMLU-Pro y KoBALT, y una tasa baja de fuga CJK (KoBALT-700 CJK Leak de 8,7%).
- Decodificacion especulativa mediante cabezal MTP nativo o sidecars externos, compatible con `--spec-type draft-mtp`.
- Integracion con llama.cpp a traves de `llama-server --jinja` (compatible con endpoints estilo OpenAI).
- Fine-tuning orientado a razonamiento, programacion y uso de herramientas (tool use), segun la model card.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto y mantiene conversaciones multi-turno con una ventana de 256K, lo que permite incorporar capturas de pantalla o documentos escaneados en el contexto sin truncar el historial.
- Asistente de programacion en produccion: con soporte de tool calling y buena puntuacion en LiveCodeBench v6 y HumanEval+, puede integrarse en pipelines de CI/CD o en entornos de IDE para generar parches, explicar errores y sugerir tests.
- Procesamiento de documentos con tablas y figuras: el encoder de vision junto con el contexto largo permite extraer informacion estructurada de informes, facturas o articulos cientificos.
- Razonamiento matematica y cientifica asistido: los resultados en AIME 2026 (83,3%) y GPQA Diamond (86,4%) lo hacen adecuado para tutoria y resolucion de problemas de nivel universitario en estaciones de trabajo locales.
- Despliegue en local para privacidad de datos: las cuantizaciones Q4_K_M (35,7 GB) y Q8_0 (60,0 GB) caben en GPUs de 32-48 GB o en memoria unificada, permitiendo inferencia sin salida a la nube.
- Automatizacion de tareas en herramientas: aunque su puntuacion en AutomationBench (Zapier) es moderada (26,7%), puede servir en flujos controlados con validacion humana, especialmente en entornos coreanos o bilingues.
- Generacion de codigo y texto en coreano: las metricas en CLIcK, KMMLU-Pro y KoBALT superan a las del modelo base Qwen4-35B-A3B en fuga CJK (8,7% frente a 59,4%), lo que lo hace util para aplicaciones localizadas.
- Evaluacion e investigacion de tecnicas de decodificacion especulativa: al incluir MTP nativo y sidecars independientes, sirve como banco de pruebas para estudiar el impacto de drafters en calidad y latencia.

## Benchmarks y rendimiento

Resultados de precision frente a BF16 en NVIDIA H200 con llama.cpp (`-ngl 99`, contexto 512), medidos en WikiText-2, chat y texto retenido:

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Notas |
|---|---:|---:|---|---|---|---|
| Q8_0 | 59,99 GB | 0.014724 | 0.018401 / 93,91% | 0.006530 / 96,96% | 0.019241 / 94,51% | PLE Q8_0 |
| Q4_K_M | 35,73 GB | 0.025100 | 0.029135 / 92,55% | 0.011420 / 96,09% | 0.034744 / 92,91% | PLE IQ4_NL |

Comparativa de capacidades frente a modelos de la misma categoria (segun la model card del modelo base):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 93,3% / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 53,7% / 92,1% | 71,4% / 94,5% | 55,4% / 95,1% | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| AutomationBench-AA / OfficeQA Pro (ref) | - / - | 64,0% / 69,9% | 20,3% / - | - / - |
| KoBALT-700 CJK Leak (menor es mejor) | 8,7% | 13,7% | 28,1% | 59,4% |

Adicionalmente, la model card reporta la prueba 2027 CSAT (358 preguntas de texto, sin imagenes, sobre 352,5): Solar 327,7; Qwen4 304,4; Mi:dm 303,7; Pine-1-Preview 271,4.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M necesita aproximadamente 35,7 GB; Q8_0 necesita aproximadamente 60,0 GB. A estos valores hay que sumar la cache KV del contexto elegido, los proyectores de vision y unos 1 GB de buffers. La tabla n-gram (11,6-21,8 GB) no cuenta si se lee desde disco.
- Contexto practico: con 32 GB entra Q4_K_M hasta 256K de contexto; con 48 GB o mas entra Q8_0 hasta 256K.
- GPUs recomendadas: NVIDIA H200 (configuracion usada para medir KL); cualquier GPU con 48 GB o mas (A6000, L40S, A100 80 GB, H100) para Q8_0, y con 32-40 GB (A100 40 GB, RTX 6000 Ada) para Q4_K_M.
- Hardware de consumo: no cabe en GPUs con menos de 32 GB. Es viable en configuraciones con memoria unificada de 32 GB o mas (por ejemplo, Apple Silicon de gama alta) o manteniendo la PLE en RAM del sistema con `-ot per_layer_token_embd=CPU`.
- Opciones de despliegue: llama.cpp (build b12969 o posterior) mediante `llama-server`, `llama-cli` y `-hf` para descarga directa; requiere soporte de `--ple` y `draft-mtp`. No hay drivers oficiales de vLLM, TGI o Ollama documentados en la informacion disponible.
- Ahorro de memoria: la tabla PLE puede residir en RAM del sistema (`-ot per_layer_token_embd=CPU`), liberando VRAM a costa de mayor latencia de acceso.
- Decodificacion especulativa: activable con `--spec-type draft-mtp` y `--spec-draft-n-max 3` usando el MTP embebido o un sidecar externo (`-md`), lo que reduce latencia en generacion autoregresiva.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se documenta que la salida greedy puede diferir de la decodificacion plana porque los logits del modelo objetivo cambian con el tamano de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Formato |
|---|---|---:|---:|---|---|
| Pine-1-Preview-GGUF | 35B-A3B | 256K | 83,6% | Apache-2.0 | GGUF |
| Qwen4-35B-A3B | 35B-A3B | No disponible | 84,6% | No disponible | No disponible |
| Solar Mini 4.5 | 34B-A3B | No disponible | 82,7% | No disponible | No disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | No disponible | 80,4% | No disponible | No disponible |

Pine-1-Preview destaca frente a Qwen4-35B-A3B en capacidades coreanas (CLIcK 79,8% frente a 82,7% en el base en ese apartado, pero KoBALT-700 CJK Leak de 8,7% frente a 59,4%) y en multimodalidad empaquetada con MTP y PLE. Solar Mini 4.5 supera a Pine-1-Preview en LiveCodeBench, IFEval/IFBench, Automatizacion y benchmark coreano. Mi:dm K 3.0 Pro tiene 3,4 veces mas parametros totales (120B) y mejores resultados en AIME 2026.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documentan tecnicas especificas de mitigacion (RLHF, RAG), por lo que debe validarse la salida en aplicaciones de produccion.
- Sesgos: no se informa sobre analisis de sesgos; el modelo hereda los sesgos de Qwen4-35B-A3B y del dataset de fine-tuning, cuyo contenido no se detalla.
- Idiomas: los idiomas oficialmente soportados no estan especificados en la ficha; solo se menciona coreano y evaluaciones en ingles. El rendimiento en castellano no tiene datos publicados.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin royalties, pero obliga a conservar LICENSE y NOTICE y a mantener avisos de atribucion.
- Contexto: aunque la ventana es de 256K, la precision y la velocidad en contextos muy largos no se han medido en la informacion disponible; la tabla n-gram ocupa hasta 21,8 GB del archivo GGUF y su lectura desde disco puede afectar latencia.
- Salidas especulativas: la decodificacion con MTP puede alterar la salida greedy respecto a la decodificacion plana porque los logits del modelo objetivo cambian con el tamano de batch.
- Dependencia de version: requiere llama.cpp build b12969 o posterior con soporte de `--ple` y `draft-mtp`; versiones antiguas no son compatibles.
- Memoria: la PLE en modo CPU reduce VRAM pero anade latencia de acceso a RAM; debe verificarse el rendimiento real para cada despliegue.
- Rendimiento en tareas agenticas: AutomationBench (26,7%) y OfficeQA Pro no evaluado sugieren precaucion en flujos automatizados sin supervision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-preview-gguf/
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- Sitio de Xylolabs: https://xylolabs.com/en/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF/blob/main/accuracy-by-size.csv
- Licencia y avisos: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF/blob/main/LICENSE y https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF/blob/main/NOTICE
