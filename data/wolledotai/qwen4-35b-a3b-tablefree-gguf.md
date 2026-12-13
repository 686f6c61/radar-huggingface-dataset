# wolledotai/Qwen4-35B-A3B-TableFree-GGUF

## Resumen

Qwen4-35B-A3B-TableFree-GGUF es una distribucion cuantizada del modelo Qwen4-35B-A3B en el que se ha eliminado la tabla de lookup de embeddings (PLE) de 41 GB que acompanaba a los pesos originales, sustituyendola por un proceso de destilacion quirurgica en dos etapas. El resultado es un modelo base BF16 de 71,81 GB que funciona con llama.cpp estandar sin fichero sidecar ni flag `--ple`, manteniendo intactos el codificador de vision (334 tensores) y el modulo MTP (multi-token prediction) de la version de diciembre. Lo publica wolledotai (WolleAI) bajo licencia Apache 2.0.

El repositorio ofrece cuatro artefactos: tres cuantizaciones GGUF (Q3_K_XL de 15,52 GB, Q4_K_XL de 22,08 GB y Q8_K_XL de 40,81 GB) generadas mediante Quantization-Aware Distillation con profesor intacto en lugar de PTQ convencional, mas el proyector de vision `mmproj-BF16.gguf` de 0,90 GB. La pieza mas destacada es la Q3_K_XL, que cabe en GPUs de 16 GB y Macs de 24 GB o mas, con una recuperacion declarada del 98,75% respecto al BF16 original en el promedio de dos suites (AIME 2025 y ChartQA).

La relevancia actual del proyecto reside en el ahorro de huella: elimina 39,1 GiB de RAM de CPU en inferencia, reduce el tamano del fichero 7,3 veces frente al BF16 stock y acelera la generacion 1,83 veces en la misma GPU (232 tok/s de mediana, 274 de pico en una RTX 4090). El coste es una perdida acusada en trivia de nombres propios a libro cerrado (TriviaQA cae del 80,2% al 57,3% en BF16), mientras razonamiento, matematicas, vision y codigo se mantienen practicamente intactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder y MTP (multi-token prediction); pesos derivados de Qwen4-35B-A3B |
| Parametros totales | 35.875.202.944 (35,9 B) |
| Parametros activos | 3 B (denominacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan un tope de 65.536 tokens) |
| Tipos de cuantizacion | Q3_K_XL (15,52 GB), Q4_K_XL (22,08 GB), Q8_K_XL (40,81 GB); sin tensores de 2 bits; imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 35,9 B parametros totales con 3 B activos por token, heredado de Qwen4-35B-A3B, e incluye un codificador de vision de 334 tensores y un modulo MTP de diciembre. La innovacion del proyecto no esta en la arquitectura sino en el tratamiento de la tabla PLE de capa 2: eliminarla de forma directa rompe el modelo (perplejidad pasa de 4,6 a 30,8), por lo que el autor aplico una destilacion quirurgica en dos etapas que absorbe la tabla en los pesos del modelo TableFree BF16, alcanzando una perplejidad de 4,76 sin tocar vision ni MTP.

Sobre esa base, las cuantizaciones Q4_K_XL y Q3_K_XL no se generaron con PTQ estandar (que degrada severamente el razonamiento en MoE a 3 bits) sino con Quantization-Aware Distillation progresiva con profesor intacto, mas optimizacion quirurgica de tensores. Las perplejidades resultantes son 4,82 para Q4 y 4,92 para Q3, y el autor afirma que superan al PTQ de 4 bits estandar con un tamano de 3 bits. Todo el proyecto, incluido el base BF16, se completo con menos de 150 dolares de computo en RunPod.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (`--reasoning-effort high` en los benchmarks).
- Matematicas de competicion: AIME 2025 al 90,0% en Q3_K_XL y 93,3% en el BF16 stock.
- Vision integrada mediante `mmproj-BF16.gguf`: respuesta a imagenes y graficos (ChartQA al 94,0% en Q3_K_XL).
- Codigo: LiveCodeBench v6 al 56,7% en Q3_K_XL.
- Razonamiento cientifico: GPQA-Diamond al 84,0% en 100 items y 86,4% en 184 items.
- Soporte de tool calling y trabajo agentico con fundamento en herramientas, segun declara el autor como practicamente sin perdida.
- MTP (multi-token prediction) activable, con consumo de 0 MiB de VRAM cuando esta desactivado y 14,06 GiB en Q3_K_XL con MTP-2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think para modo de razonamiento, segun la model card.

## Casos de uso

- Asistente de razonamiento en GPU de consumo: la Q3_K_XL ocupa 13,69 GiB de VRAM y cabe en una RTX 4090 o en Macs de 24 GB o mas, lo que permite desplegar un MoE de 35,9 B con vision en hardware de escritorio sin servidor dedicado.
- Analisis de graficos y documentos escaneados: el codificador de vision intacto y el 94,0% en ChartQA lo hacen adecuado para extraer series de datos de imagenes de dashboards, informes o capturas, integrado via llama.cpp.
- Razonamiento matematico en produccion: con un 90,0% en AIME 2025 en cuantizacion de 3 bits, sirve para tutoria automatica, verificacion de calculos o generacion de problemas resueltos donde el coste por token importa.
- Agentes con tool calling: el soporte agentico con fundamento en herramientas y el bajo consumo de RAM de CPU (0,40 GiB frente a 39,1 GiB del stock) permiten ejecutar pipelines multi-paso en entornos con memoria limitada.
- Generacion y revision de codigo: el 56,7% en LiveCodeBench v6 y la integracion con llama.cpp permiten montar un asistente de codigo local en CI/CD o en el IDE sin depender de APIs externas.
- Despliegue en portatiles y equipos de desarrollo: la Q3_K_XL de 15,52 GB y su perfil de RAM minimo la hacen viable en estaciones de trabajo con 16 GB de GPU, ideal para prototipado e investigacion sin infraestructura cloud.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye tres niveles (Q3, Q4, Q8) con perplejidades y benchmarks documentados, util como referencia para estudiar el impacto de QAD frente a PTQ en modelos MoE.

## Benchmarks y rendimiento

| Modelo | Disco total | RAM PLE en CPU | MTP-2 misma GPU | AIME 2025 (30) | ChartQA Vision (100) | Media 2 suites |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4 BF16 stock (+41 GB PLE) | 112,81 GB | 39,1 GiB | 110,1 tok/s (1,00x) | 93,3% (28/30) | 93,0% (93/100) | 93,2% |
| TableFree BF16 | 71,81 GB | 0,97 GiB | 161,7 tok/s (1,47x) | No disponible | 93,0% (93/100) | No disponible |
| TableFree Q3_K_XL | 15,52 GB | 0,40 GiB | 201,1 tok/s (1,83x) | 90,0% (27/30) | 94,0% (94/100) | 92,0% (98,75%) |
| TableFree Q4_K_XL | 22,08 GB | No disponible | 164,1 tok/s | No disponible | 91,0% (91/100) | No disponible |

Suites adicionales de Q3_K_XL: GPQA-Diamond 84,0% (84/100) y 86,4% en 184 items frente al 86,9% oficial del stock; LiveCodeBench v6 56,7% (17/30); AIME con semilla bonus 96,3% (26/27). En la evaluacion emparejada de 5 suites, Q3_K_XL obtiene 170/200 (85,0%), Q4_K_XL 169/200 (84,5%) y un PTQ de 4 bits estandar 167/200 (83,5%). Mediciones realizadas con llama.cpp stock (`9aeaa88`), `--reasoning-effort high`, tope de 65.536 tokens, semilla 101 y `gt65k=0`.

## Requisitos de hardware

- VRAM para Q3_K_XL: 13,69 GiB (14,06 GiB con MTP-2); cabe en GPUs de 16 GB y Macs de 24 GB o mas.
- VRAM para Q4_K_XL: 19,61 GiB; requiere GPU de 24 GB o Mac de 32 GB o mas.
- VRAM para Q8_K_XL: 37,05 GiB; requiere GPU de 48 GB o mas o Mac de 64 GB o mas.
- Proyector de vision `mmproj-BF16.gguf`: 0,84 GiB adicionales, valido para cualquiera de las cuantizaciones.
- GPU recomendadas: RTX 4090 (benchmarks medidos en una unidad), A100/H100 para Q8_K_XL o despliegues concurrentes; consumer GPU de 16 GB para Q3_K_XL.
- RAM de CPU: 0,40 GiB en Q3_K_XL frente a 39,1 GiB del stock BF16, lo que elimina la necesidad de memoria del sistema abundante.
- Despliegue: llama.cpp stock sin flags especiales; el modelo base BF16 en safetensors es compatible con vLLM y transformers para fine-tuning y RL.
- Rendimiento medido: 201,1 tok/s con MTP-2 en Q3_K_XL (232 tok/s de mediana y 274 de pico), 1,83x mas rapido que el BF16 stock en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B stock BF16 | 35,9 B (3 B activos) | No disponible | AIME 93,3%, ChartQA 93,0% | Apache 2.0 | Requiere 112,81 GB y 39,1 GiB de RAM PLE |
| TableFree Q3_K_XL (este) | 35,9 B (3 B activos) | No disponible | AIME 90,0%, ChartQA 94,0% | Apache 2.0 | GGUF de 15,52 GB, llama.cpp stock |
| TableFree Q4_K_XL (este) | 35,9 B (3 B activos) | No disponible | ChartQA 91,0%, 84,5% en 5 suites | Apache 2.0 | GGUF de 22,08 GB |
| PTQ 4 bits estandar de referencia | 35,9 B (3 B activos) | No disponible | 83,5% en 5 suites | Apache 2.0 | No disponible |
| Unsloth UD-Q3_K_XL | 35,9 B (3 B activos) | No disponible | No disponible | Apache 2.0 | 2,0x mas grande que este Q3_K_XL |

## Limitaciones y advertencias

- Perdida de conocimiento factografico: TriviaQA cae del 80,2% al 57,3% en BF16 al eliminar la tabla PLE; la trivia de nombres propios a libro cerrado es el punto debil del modelo.
- La recuperacion del 98,75% se mide en dos suites (AIME 2025 y ChartQA); en otras tareas el deterioro puede ser distinto y no esta cuantificado.
- Los benchmarks de velocidad y calidad se midieron en una unica RTX 4090 con llama.cpp `9aeaa88`; el rendimiento en otras GPUs, backends o versiones de llama.cpp puede variar.
- No hay datos publicados sobre sesgos, idiomas soportados ni comportamiento en contextos multilingues, lo que limita su uso en produccion internacional sin evaluacion previa.
- Riesgo de alucinacion inherente a modelos de razonamiento; el modo `--reasoning-effort high` y el tope de contexto usado en las pruebas sugieren cadenas de pensamiento largas que conviene monitorizar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 debe cumplir tambien sus propios terminos; conviene revisar la model card original.
- El MTP consume VRAM adicional solo cuando se activa (0,36 GiB en Q3_K_XL); en GPUs de 16 GB justas puede no caber con MTP-2.
- La cuantizacion Q3_K_XL, aunque supera al PTQ de 4 bits en las suites medidas, sigue siendo una cuantizacion agresiva: para tareas de alta precision factografica conviene usar Q4_K_XL o Q8_K_XL.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree-GGUF
- Modelo base BF16: https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree
- WolleAI: https://wolle.ai
- Autor: https://gr.bio
- Hilo en X: https://x.com/grdotbio/status/2131421996013490547
- Equipo Qwen: https://huggingface.co/Qwen
