# rpxlabs/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks

## Resumen

DeepSeek-V4.1-Flash-1214 es un checkpoint de la familia DeepSeek-V4.1-Flash almacenado por el usuario rpxlabs en formato de receta de despliegue. Este repositorio no contiene pesos: su contenido es un conjunto de scripts, configuraciones y binarios para servir el modelo en un clúster de 4 nodos NVIDIA DGX Spark (GB10, sm_121a) con tensor parallelism TP=4 mediante el motor de inferencia Phaeton (`dsgb10_rank` + `dsfront`).

La pieza diferencial es la receta de red: los cuatro nodos se conectan en un anillo switchless de dos raíles a 200 Gb/s con ConnectX-7 sobre RoCEv2, lo que permite colectivos distribuidos sin switch intermedio. La model card reporta métricas verificadas de decodificación single-stream de 97,1 tok/s en prosa y 126,3 tok/s en código, con soporte para endpoints compatibles con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), así como decodificación con atención CED, Engram y visión multimodal opcional.

Es relevante ahora porque documenta un patrón de despliegue bare-metal para hardware ARM/Grace-Blackwell de gama de escritorio, con una memoria unificada de 128 GB por nodo, y porque muestra cómo servir un modelo FP8/MXFP4 de gran tamaño sin GPUs de centro de datos tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint DeepSeek-V4.1-Flash; el repositorio no detalla la arquitectura del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (mencionados como formatos del checkpoint a descargar por separado) |
| Idiomas soportados | no disponible |
| Licencia | MIT para el código y la receta; los pesos quedan sujetos a la DeepSeek Model License |
| Formato de pesos | no disponible (los pesos no se almacenan en este repositorio) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento del modelo base DeepSeek-V4.1-Flash. La información disponible describe la pila de inferencia: Phaeton v3.11, con un motor C++ (`dsgb10_rank`) y un frontend en Rust (`dsfront`), compilados con CMake y Cargo. El paralelismo es de tipo tensor parallelism TP=4 repartido entre cuatro nodos DGX Spark de 128 GB de memoria unificada cada uno, con colectivos sobre RoCEv2 en un anillo dual-rail sin switch.

En el plano del kernel se mencionan optimizaciones concretas: ordenación por tipo de página con páginas de 2 MiB (`DSGB10_PAGE_KINDS=1`), con un ancho de banda sostenido de 252 a 257 GB/s agregado entre los cuatro Sparks sin páginas desconocidas (`unk=0`), decodificación CED, módulo Engram y un codificador de visión opcional (`vision_encoder.py`). También se reporta un ajuste de MTU 9000 / IBV_MTU_4096 en las cuatro interfaces ConnectX-7 por nodo, que según la model card aporta entre un 11% y un 14% de mejora en el throughput de los colectivos RoCEv2.

## Capacidades

- Generación de texto en modo single-stream con decodificación de 97,1 tok/s en prosa y 126,3 tok/s en código sobre TP=4.
- Generación de código: se reportan 8 de 8 pruebas de codificación superadas.
- Tool calling y salida JSON estricta: 207 de 207 pruebas estrictas de gramática JSON y tool-call superadas (`--encoding 1017`).
- Compatibilidad de API con dos interfaces: `/v1/chat/completions` (OpenAI) y `/v1/messages` (Anthropic).
- Capacidades multimodales mediante el codificador de visión opcional (`vision_encoder.py`).
- Marco de razonamiento CED y módulo Engram (mencionados en la lista de kernels y componentes activos).
- Idiomas y otras capacidades no disponibles.

## Casos de uso

- Servicio de chat y completado con API compatible con OpenAI y Anthropic: el motor `dsfront` expone los dos esquemas de forma nativa, lo que permite reutilizar clientes existentes sin adaptar el código de integración.
- Asistentes de programación sobre hardware local: la receta está calibrada para generar código en el entorno de Phaeton con 126,3 tok/s en single-stream, adecuado para IDE con autocompletado interactivo.
- Automatización con function calling en pipelines internos: las 207 pruebas de gramática JSON y tool-call validan casos de uso de agentes que necesitan salidas estructuradas y validación estricta de esquema.
- Despliegue en clústeres pequeños de 4 nodos DGX Spark: el repositorio incluye el script `start-live.sh`, `stop-live.sh` y los ficheros `cluster.env.example` y `4x-dgx-spark-switchless.conf.example` para levantar el servicio en minutos.
- Investigación portátil con modelos de gran tamaño: la memoria unificada de 128 GB por Spark permite cargar el checkpoint FP8/MXFP4 sin recurrir a GPUs de centro de datos.
- Prototipado multimodal: el codificador de visión opcional permite añadir imágenes al flujo de inferencia, útil para análisis de capturas o documentos en entornos de desarrollo.

## Benchmarks y rendimiento

Datos reportados en la model card del repositorio:

| Metrica | Resultado |
|---|---|
| Decodificación single-stream (c=1), prosa | 97,1 tok/s |
| Decodificación single-stream (c=1), código | 126,3 tok/s |
| Codificación | 8/8 PASS |
| Gramática JSON estricta y tool-call (PR #64, 207 conjuntos) | 207/207 PASS |
| Ancho de banda sostenido (4 Sparks) | 252–257 GB/s |
| Páginas desconocidas (`unk`) | 0 |
| `slot_tests` (Phaeton v3.11) | 3013/3013 PASS |
| `fused_tests` (Phaeton v3.11) | 1365/1365 PASS |
| `dsfront` | 114+2 tests PASS, 0 warnings |

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- 4 nodos NVIDIA DGX Spark, arquitectura `sm_121a` (GB10) con CUDA 13.0 o superior.
- 128 GB de memoria unificada por nodo.
- Red: cuatro interfaces ConnectX-7 por nodo en anillo dual-rail 200 Gb/s, sin switch, con RoCEv2 y MTU 9000 / IBV_MTU_4096 recomendado.
- SSH sin contraseña desde el nodo rank 0 hacia los ranks 1 a 3.
- No cabe en GPU consumer: el diseño exige un clúster de 4 nodos con memoria unificada.
- Despliegue mediante Phaeton (`dsgb10_rank` + `dsfront`), con CMake y Cargo; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput adicionales: no disponibles más allá de los valores single-stream citados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables ni referencias a alternativas equivalentes en la misma categoría.

## Limitaciones y advertencias

- Los pesos no están en este repositorio: hay que descargar el checkpoint FP8/MXFP4 por separado, y su licencia no es MIT sino la DeepSeek Model License.
- El diseño depende de un clúster específico de 4 DGX Spark con ConnectX-7; la receta no es directamente portable a otras topologías.
- Hardware muy concreto (`sm_121a`, GB10) con requisitos de CUDA 13.0 o superior.
- El throughput reportado es single-stream; no se publican cifras para escenarios concurrentes (batch > 1).
- El codificador de visión está marcado como opcional, pero su integración en producción no está documentada.
- No se documentan sesgos, alineación, tratamiento de datos ni idiomas soportados.
- Advertencia habitual de alucinación: no hay evaluación de fidelidad publicada en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rpxlabs/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
