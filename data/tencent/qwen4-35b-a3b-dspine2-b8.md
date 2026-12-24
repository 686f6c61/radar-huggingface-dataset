# tencent/Qwen4-35B-A3B-DSpine2-b8

## Resumen

DSpine2-b8 (identificador `tencent/Qwen4-35B-A3B-DSpine2-b8`) es un modelo borrador (draft model) de 0,6B de parámetros desarrollado por Tencent para decodificación especulativa sobre el modelo objetivo Qwen4-35B-A3B. No es un modelo de propósito general: su función es proponer bloques de tokens que el modelo objetivo verifica en paralelo, acelerando así la generación sin alterar la distribución de salida del modelo grande.

El modelo se entrenó con secuencias de 128K tokens y opera en bloques de 8 tokens: un token ancla más siete propuestas borrador. Incorpora tres innovaciones técnicas: memoria lineal-dispersa complementaria (CLSM), que comparte la caché KV de atención dispersa QSA del objetivo; un puente de libro de códigos dinámico esférico (SDCB) entre capas; y un corrector causal de cola que re-puntúa candidatos generados en paralelo.

Su relevancia radica en que la decodificación especulativa es hoy la palanca principal para reducir latencia en inferencia de modelos MoE grandes, y DSpine2 reporta una longitud media aceptada de 4,02 tokens por paso de verificación (5,12 en contextos de 64K–128K), frente a 2,50 de MTP nativo y 3,55 del mejor baseline DMTP. Los pesos ocupan 1,2 GB en el repositorio y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa; combina atención dispersa QSA compartida con estados Gated DeltaNet mediante compuerta aprendida (CLSM), puente de embeddings entre capas (SDCB) y corrector causal de cola |
| Parametros totales | 608.683.518 (0,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (entrenado y evaluado hasta 131.072) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DSpine2 es un draft model de 0,6B parámetros entrenado sobre secuencias de 128K tokens para acompañar a Qwen4-35B-A3B. Cada bloque de 8 tokens empareja un token ancla con siete propuestas. La arquitectura se apoya en tres componentes: CLSM, que reutiliza la caché KV de la atención dispersa QSA del modelo objetivo y añade información de los estados Gated DeltaNet mediante una compuerta aprendida; SDCB, que transfiere embeddings de tokens esperados entre capas usando una lista corta fija y clústeres de vocabulario seleccionados dinámicamente; y un corrector causal de cola que re-puntúa los candidatos generados en paralelo posición a posición, usando el ancla y las propuestas anteriores.

La evaluación se realizó con `Qwen/Qwen4-35B-A3B` como objetivo, parámetros de muestreo idénticos (`temperature=0.6`, `top_p=0.95`, `top_k=20`), contexto máximo de 128K y 3.000 prompts extraídos de particiones públicas de test y validación de HumanEval, MBPP, LiveCodeBench, LongSWE-Bench, CodeSpan, LongSpec, BFCL-v3, GSM8K, MATH-500, AIME 2024, MMLU-Pro, IFEval, Spider, MT-Bench y WildBench-v2. La métrica principal es la longitud media aceptada por paso de verificación, incluyendo el token bonus del modelo objetivo. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa en bloques de 8 (1 ancla + 7 borradores).
- Reutilización de la caché KV de la atención dispersa QSA del modelo objetivo mediante CLSM.
- Transferencia de embeddings entre capas con SDCB para alinear el vocabulario del borrador con el del objetivo.
- Re-puntuación causal de candidatos generados en paralelo (corrector causal de cola).
- Funcionamiento con contextos de hasta 128K tokens, con rendimiento creciente en rangos largos (5,12 tokens aceptados de media en 64K–128K).
- Integración con SGLang 1.0.0 mediante el algoritmo `DSPINE2` y el paquete `sglang-dspine`.
- No es un modelo de chat, razonamiento ni generación autónoma: no debe usarse como modelo principal.

## Casos de uso

- Aceleración de inferencia de Qwen4-35B-A3B en producción: desplegar DSpine2 como draft model en SGLang con `--speculative-algorithm DSPINE2` reduce el número de pasos de verificación necesarios, con una longitud media aceptada de 4,02 tokens por paso.
- Servicio de generación de código de larga duración: en tareas de generación y edición de código el modelo alcanza 4,11 y 4,82 tokens aceptados respectivamente, lo que reduce la latencia percibida en asistentes de programación con contextos extensos.
- Atención al cliente con contexto largo: en rangos de 64K–128K la longitud aceptada sube a 5,12, adecuado para conversaciones multi-turno con historial extenso servidas sobre el modelo objetivo.
- Pipelines de tool calling y agentes: con 4,73 tokens aceptados en tool calling y 4,02 en JSON/SQL, acelera agentes que encadenan llamadas a funciones con salidas estructuradas.
- Razonamiento matemático de alto coste: 4,19 tokens aceptados en matemáticas, útil cuando el modelo objetivo genera cadenas de razonamiento largas.
- Recuperación aumentada y QA sobre documentos largos: 3,96 tokens aceptados en long-doc QA, reduce el coste por consulta en escenarios con muchos documentos en contexto.
- Evaluación y benchmarking de infraestructura de decodificación especulativa: sirve como referencia para comparar configuraciones de SGLang y estrategias de caché Mamba/Radix en contextos de 128K.

## Benchmarks y rendimiento

Resultados de longitud media aceptada por paso de verificación (incluye el token bonus del objetivo), con Qwen4-35B-A3B como modelo objetivo y 3.000 prompts en ocho categorías, contextos 0–128K:

| Metodo | Bloque | Code Gen | Code Editing | Tool Calling | Math | Knowledge QA | Long-Doc QA | JSON & SQL | Chat & Writing | Overall |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Native MTP | 4 | 2,53 | 2,66 | 2,69 | 2,51 | 2,37 | 2,52 | 2,52 | 2,33 | 2,50 |
| DFlash2 (RadixArk) | 8 | 3,49 | 3,41 | 3,18 | 3,32 | 2,86 | 2,81 | 3,10 | 2,63 | 3,07 |
| DFlash2 (incoai) | 8 | 3,58 | 3,53 | 3,26 | 3,34 | 2,87 | 2,89 | 3,21 | 2,67 | 3,14 |
| DFlash2 (dymoo) | 16 | 3,70 | 3,67 | 3,46 | 3,46 | 2,93 | 2,93 | 3,31 | 2,67 | 3,22 |
| DMTP (Piggy12) | 8 | 3,61 | 4,30 | 4,31 | 3,58 | 3,14 | 3,55 | 3,62 | 2,99 | 3,55 |
| DSpine2 | 8 | 4,11 | 4,82 | 4,73 | 4,19 | 3,56 | 3,96 | 4,02 | 3,37 | 4,02 |

DSpine2 obtiene 4,02 tokens aceptados de media global y 5,12 en el rango 64K–128K. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K como precisión) porque la métrica evaluada es exclusivamente de aceptación especulativa.

## Requisitos de hardware

- VRAM del modelo borrador: 1,2 GB de repositorio en safetensors sin cuantizar según los metadatos del Hub; la VRAM efectiva de inferencia depende del formato, no disponible en la información proporcionada.
- El despliegue real es conjunto con Qwen4-35B-A3B, por lo que la VRAM dominante la determina el modelo objetivo, no el borrador.
- Configuración de referencia del autor: `--tp-size 1`, `--mem-fraction-static 0.85`, `--context-length 131072`, `--max-running-requests 32`, `--cuda-graph-max-bs-decode 32`, `--mamba-radix-cache-strategy extra_buffer`.
- GPU recomendadas: no disponibles en la información proporcionada; el comando de referencia usa tensor parallelism 1, lo que indica que el borrador cabe en una sola GPU, pero la memoria necesaria para el objetivo no se detalla.
- Opciones de despliegue: SGLang 1.0.0 o superior con el paquete `sglang-dspine` instalado desde `git+https://github.com/tencent/dspine`. No se menciona soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles de forma directa; el modelo reporta longitud media aceptada (4,02 global, 5,12 en 64K–128K) como proxy del ahorro por paso de verificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Longitud aceptada (Overall) | Bloque | Licencia | Disponibilidad |
| --- | --- | --- | ---: | :---: | --- | --- |
| DSpine2 (tencent) | 0,6B | 128K | 4,02 | 8 | Apache 2.0 | Hugging Face |
| DMTP (Piggy12) | no disponible | no disponible | 3,55 | 8 | no disponible | Hugging Face |
| DFlash2 (dymoo) | no disponible | no disponible | 3,22 | 16 | no disponible | Hugging Face |
| DFlash2 (incoai) | no disponible | no disponible | 3,14 | 8 | no disponible | Hugging Face |
| DFlash2 (RadixArk) | no disponible | no disponible | 3,07 | 8 | no disponible | Hugging Face |
| Native MTP | no disponible | no disponible | 2,50 | 4 | no disponible | Integrado en el objetivo |

Todos los comparables se evalúan contra el mismo objetivo (Qwen4-35B-A3B), con los mismos parámetros de muestreo y checkpoints públicos de Hugging Face. Los tamaños de parámetros y contextos de los baselines no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: la model card indica `inference: false`; debe usarse exclusivamente como draft model emparejado con Qwen4-35B-A3B. Su salida no es válida sin verificación del objetivo.
- Dependencia de SGLang: requiere SGLang 1.0.0 y el paquete `sglang-dspine` desde el repositorio de Tencent; no se documenta compatibilidad con otros motores de inferencia.
- La métrica publicada es de aceptación especulativa, no de calidad de generación; no hay datos de precisión en tareas estándar para este checkpoint.
- Idiomas soportados no disponibles; el rendimiento multilingüe no está documentado, y las tareas de evaluación son mayoritariamente en inglés.
- Riesgo de alucinación: no aplica de forma directa al ser un borrador, pero cualquier propuesta rechazada por el objetivo se descarta; no debe asumirse que sus salidas sean correctas sin verificación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Requiere la estrategia de caché `extra_buffer` para Mamba/Radix en la configuración de referencia; otras configuraciones no están validadas en la información disponible.
- El repositorio incluye una imagen de comparativa por longitud de contexto (`comparison_by_context.png`), pero los datos numéricos de esa comparativa no están disponibles en el texto.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código: https://github.com/Tencent/DSpine
- Licencia: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8/blob/main/LICENSE.txt
- Baseline DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Baseline DFlash2 (incoai): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Baseline DFlash2 (dymoo): https://huggingface.co/dymoo/Qwen4-35B-A3B-DFlash2
- Baseline DMTP (Piggy12): https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Métricas de decodificación especulativa en SGLang: https://github.com/sgl-project/sglang/blob/v1.0.0/python/sglang/srt/speculative/spec_decoding_metrics.py#L36-L54
- Sitio corporativo de Tencent: https://www.tencent.com/
