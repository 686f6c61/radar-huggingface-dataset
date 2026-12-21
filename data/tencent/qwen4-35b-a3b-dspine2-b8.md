# tencent/Qwen4-35B-A3B-DSpine2-b8

## Resumen

DSpine2 (checkpoint `tencent/Qwen4-35B-A3B-DSpine2-b8`) es un modelo borrador (draft model) de 0,6B parámetros desarrollado por Tencent para decodificación especulativa sobre el modelo objetivo `Qwen/Qwen4-35B-A3B`. No es un modelo de generación autónomo: su función es proponer bloques de tokens que el modelo objetivo verifica en paralelo, acelerando así la inferencia sin alterar la distribución de salida. Cada bloque de 8 tokens empareja un token ancla con siete propuestas.

El modelo se entrenó sobre secuencias de 128K tokens y está diseñado para funcionar con SGLang (versión 1.0.0 o superior) mediante el algoritmo `DSPINE2`, con soporte para ventanas de contexto de hasta 131.072 tokens. Su relevancia radica en que aborda uno de los cuellos de botella prácticos de los modelos MoE grandes: la latencia de decodificación en contextos largos, donde los borradores convencionales pierden tasa de aceptación.

Según la model card, DSpine2 alcanza una longitud media aceptada de 4,02 tokens por paso de verificación en el conjunto de evaluación global y de 5,12 tokens en contextos de 64K–128K, superando a los borradores comparables (DFlash2 y DMTP) en todas las categorías de tarea evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa compartida (QSA) y memoria linear-sparse (CLSM); capas con Gated DeltaNet |
| Parametros totales | 608.683.518 (0,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DSpine2 es un borrador de decodificación especulativa con bloques de 8 tokens (un ancla más siete propuestas). Incorpora tres componentes técnicos descritos en la model card: Complementary Linear-Sparse Memory (CLSM), que comparte la caché KV de atención dispersa (QSA) del modelo objetivo y añade información de sus estados Gated DeltaNet mediante una puerta aprendida; Spherical Dynamic Codebook Bridge (SDCB), que transfiere embeddings esperados de tokens entre capas usando una lista fija y clústeres de vocabulario seleccionados dinámicamente; y Causal Tail Corrector, que reordena los candidatos generados en paralelo posición a posición usando el ancla y las propuestas previas.

El entrenamiento se realizó sobre secuencias de 128K tokens. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se llevó a cabo con 3.000 prompts en ocho categorías de tarea, con longitudes de contexto de 0 a 128K, usando `Qwen/Qwen4-35B-A3B` como objetivo y parámetros de muestreo idénticos (`temperature=0.6`, `top_p=0.95`, `top_k=20`).

## Capacidades

- Generación de borradores de tokens para decodificación especulativa en bloques de 8 (1 ancla + 7 propuestas).
- Aceleración de la inferencia del modelo objetivo `Qwen4-35B-A3B` en SGLang mediante el algoritmo `DSPINE2`.
- Soporte de contextos largos de hasta 128K tokens, con mejor tasa de aceptación en el rango 64K–128K (5,12 tokens aceptados de media).
- Integración con la caché KV de atención dispersa (QSA) del modelo objetivo mediante CLSM.
- Reordenación causal de candidatos en paralelo mediante Causal Tail Corrector.
- No es un modelo de chat ni de generación directa: no dispone de capacidades propias de tool calling, agentes, visión o audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia de alto rendimiento con Qwen4-35B-A3B: desplegar DSpine2 como borrador en SGLang con `--speculative-algorithm DSPINE2` para reducir la latencia de decodificación del modelo objetivo, especialmente en despliegues con `--tp-size 1` y hasta 32 peticiones concurrentes.
- Generación de código en producción: la categoría Code Gen obtiene 4,11 tokens aceptados por paso, la más alta del conjunto evaluado, lo que lo hace adecuado para pipelines de autocompletado y generación de código donde la latencia por token es crítica.
- Edición de código asistida: con 4,82 tokens aceptados en Code Editing (la mejor cifra de la tabla), resulta adecuado para herramientas de refactorización y parches automáticos que requieren respuestas largas y coherentes.
- Agentes con tool calling: la categoría Tool Calling alcanza 4,73 tokens aceptados, por lo que el borrador mantiene una tasa alta de aceptación en flujos de llamadas a funciones encadenadas.
- Razonamiento matemático en producción: con 4,19 tokens aceptados en Math, es viable en servicios que resuelven problemas de GSM8K, MATH-500 o AIME 2024 con el modelo objetivo.
- Consulta sobre documentos largos: con 3,96 tokens aceptados en Long-Doc QA y 5,12 en el rango 64K–128K, es adecuado para sistemas RAG o de análisis documental con ventanas de contexto muy extensas.
- Generación de JSON y SQL estructurado: 4,02 tokens aceptados en JSON & SQL, útil en pipelines de extracción de datos y generación de consultas donde el formato de salida es rígido.

## Benchmarks y rendimiento

Los datos provienen de la model card y miden la longitud media aceptada (Mean Accepted Length) por paso de verificación, incluyendo el token bonus del modelo objetivo. Evaluación sobre 3.000 prompts en ocho categorías, con `Qwen/Qwen4-35B-A3B` como objetivo.

| Metodo | Block | Code Gen | Code Editing | Tool Calling | Math | Knowledge QA | Long-Doc QA | JSON & SQL | Chat & Writing | Overall |
|---|---|---|---|---|---|---|---|---|---|---|
| Native MTP | 4 | 2,53 | 2,66 | 2,69 | 2,51 | 2,37 | 2,52 | 2,52 | 2,33 | 2,50 |
| DFlash2 (RadixArk) | 8 | 3,49 | 3,41 | 3,18 | 3,32 | 2,86 | 2,81 | 3,10 | 2,63 | 3,07 |
| DFlash2 (incoai) | 8 | 3,58 | 3,53 | 3,26 | 3,34 | 2,87 | 2,89 | 3,21 | 2,67 | 3,14 |
| DFlash2 (dymoo) | 16 | 3,70 | 3,67 | 3,46 | 3,46 | 2,93 | 2,93 | 3,31 | 2,67 | 3,22 |
| DMTP (Piggy12) | 8 | 3,61 | 4,30 | 4,31 | 3,58 | 3,14 | 3,55 | 3,62 | 2,99 | 3,55 |
| DSpine2 | 8 | 4,11 | 4,82 | 4,73 | 4,19 | 3,56 | 3,96 | 4,02 | 3,37 | 4,02 |

DSpine2 obtiene la mejor puntuación en las ocho categorías y en el agregado (4,02 frente a 3,55 del siguiente mejor, DMTP). En contextos de 64K–128K la longitud media aceptada asciende a 5,12 tokens. La model card indica que el conjunto de evaluación completo y los scripts de reproducción se publicarán próximamente; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo, ya que no es un modelo generativo autónomo.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,2 GB en precisión nativa (tamaño del repositorio), más la memoria de la caché KV compartida con el modelo objetivo.
- GPU recomendadas: el despliegue de referencia usa `--tp-size 1` con SGLang; la VRAM total vendrá dominada por el modelo objetivo `Qwen4-35B-A3B`, no por el borrador. No se especifican GPU concretas en la información disponible.
- Cabida en GPU de consumo: el borrador en sí (0,6B parámetros, 1,2 GB) cabe en cualquier GPU de consumo moderna; el requisito real lo impone el modelo objetivo.
- Opciones de despliegue: SGLang 1.0.0 o superior con el paquete `sglang-dspine` instalado desde `git+https://github.com/tencent/dspine`; algoritmo `DSPINE2`; `--speculative-num-draft-tokens 8`; `--mamba-radix-cache-strategy extra_buffer`; `--mem-fraction-static 0.85`; `--context-length 131072`; `--max-running-requests 32`; `--cuda-graph-max-bs-decode 32`; `--trust-remote-code`.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia o throughput; el único dato de rendimiento es la longitud media aceptada (4,02 global, 5,12 en 64K–128K).
- No compatible con llama.cpp, Ollama ni TGI según la información disponible (la model card marca `inference: false` y el flujo documentado es exclusivamente SGLang).

## Comparativa con modelos similares

| Modelo | Parametros | Block | Contexto | Overall (Mean Accepted Length) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DSpine2 (Tencent) | 0,6B | 8 | 128K | 4,02 | Apache 2.0 | Hugging Face |
| DMTP (Piggy12) | no disponible | 8 | no disponible | 3,55 | no disponible | Hugging Face |
| DFlash2 (dymoo) | no disponible | 16 | no disponible | 3,22 | no disponible | Hugging Face |
| DFlash2 (incoai) | no disponible | 8 | no disponible | 3,14 | no disponible | Hugging Face |
| DFlash2 (RadixArk) | no disponible | 8 | no disponible | 3,07 | no disponible | Hugging Face |
| Native MTP | no disponible | 4 | no disponible | 2,50 | no disponible | Integrado en el objetivo |

Todos los comparables se evaluaron con el mismo modelo objetivo (`Qwen/Qwen4-35B-A3B`) y los mismos parámetros de muestreo. DSpine2 lidera en el agregado y en cada una de las ocho categorías.

## Limitaciones y advertencias

- No es un modelo de generación autónomo: requiere `Qwen/Qwen4-35B-A3B` como modelo objetivo y SGLang con el algoritmo `DSPINE2`; no puede usarse con llama.cpp, Ollama ni TGI.
- La model card marca `inference: false` en los metadatos, lo que refleja que no está pensado para inferencia directa.
- Dependencia de una versión concreta de SGLang (1.0.0) y del paquete `sglang-dspine` instalado desde el repositorio de Tencent; cambios de versión pueden romper la compatibilidad.
- El rendimiento medido (longitud media aceptada) depende de los parámetros de muestreo (`temperature=0.6`, `top_p=0.95`, `top_k=20`); otros ajustes pueden reducir la tasa de aceptación.
- El conjunto de evaluación y los scripts de reproducción no estaban publicados en el momento de redactar esta ficha ("se publicarán próximamente").
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de evaluación (código, matemáticas, QA, tool calling, JSON/SQL, chat).
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El checkpoint está fechado en diciembre de 2026 y actualizado un día después de su creación; conviene verificar si existen revisiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código: https://github.com/Tencent/DSpine
- Licencia: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8/blob/main/LICENSE.txt
- DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- DFlash2 (incoai): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- DFlash2 (dymoo): https://huggingface.co/dymoo/Qwen4-35B-A3B-DFlash2
- DMTP (Piggy12): https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Métricas de decodificación especulativa en SGLang: https://github.com/sgl-project/sglang/blob/v1.0.0/python/sglang/srt/speculative/spec_decoding_metrics.py#L36-L54
