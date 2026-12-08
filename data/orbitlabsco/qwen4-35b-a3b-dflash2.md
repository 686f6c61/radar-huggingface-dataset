# OrbitLabsCo/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) de decodificación especulativa publicado por OrbitLabsCo para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B de Qwen. No es un modelo generativo autónomo: propone tokens en paralelo que el modelo objetivo verifica después, reduciendo el número de pasos de decodificación necesarios. Está diseñado específicamente para el motor de inferencia SGLang mediante el algoritmo DFLASH.

El checkpoint contiene 395.158.784 parámetros en BF16 distribuidos en 81 tensores, con arquitectura `DFlash2DraftModel` de 5 capas causales GQA, tamaño oculto de 2.048, 16 cabezas de consulta y 2 cabezas KV, y atención con ventana deslizante de 2.048 tokens. La anchura de verificación es de 8 tokens (un ancla y 7 propuestas) y utiliza un selector de rango 256 con top-k 16, además de capas auxiliares del modelo objetivo en las posiciones [19, 23, 27, 31, 35].

Su relevancia es práctica: con el objetivo servido en NVFP4 sobre GB300, el borrador alcanza una longitud de aceptación (AL) agrupada de 4,354 con temperatura 1,0 y 4,664 en modo greedy sobre 2.430 llamadas de seis benchmarks, lo que se traduce en una reducción significativa del coste de decodificación. La licencia Apache 2.0 facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel, 5 capas causales GQA (modelo borrador de decodificación especulativa) |
| Parametros totales | 395.158.784 |
| Parametros activos | no aplica (no es MoE; el modelo objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | Máximo configurado 1.048.576 posiciones (igual que el objetivo); evaluado a 40.960 tokens |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el objetivo se sirve en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors BF16 (un único archivo) |
| Tamano del repo | 0,8 GB |
| Hidden size | 2.048 |
| Cabezas de atencion | 16 query heads, 2 KV heads |
| Ventana deslizante | 2.048 tokens |
| Anchura de verificacion | 8 tokens (1 ancla + 7 propuestas) |
| Selector | Rank 256, top-k 16 |
| Capas auxiliares del objetivo | [19, 23, 27, 31, 35] |
| Draft KV cache | 5.120 bytes por token en BF16 |
| Libreria | sglang |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: adapter) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa con arquitectura `DFlash2DraftModel`: cinco capas transformer causales con atención de consultas agrupadas (GQA), tamaño oculto 2.048, 16 cabezas de consulta y 2 cabezas KV, y ventana de atención deslizante de 2.048 tokens. Incorpora un selector de rango 256 con top-k 16 y consume las activaciones de cinco capas auxiliares del modelo objetivo (19, 23, 27, 31 y 35). La anchura de verificación es de 8 tokens por paso: un token ancla más siete propuestas que el modelo objetivo valida en bloque.

El checkpoint se distribuye en BF16 (81 tensores) y requiere el modelo objetivo para funcionar, ya que este aporta los embeddings, la cabeza de salida, el tokenizador y la plantilla de chat. La model card no detalla el volumen ni la composición del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible. La innovación principal es el esquema de verificación en bloque (`--speculative-use-block-verification`) integrado en SGLang, que permite validar los 8 tokens propuestos en una sola pasada del objetivo.

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens por paso que el modelo objetivo verifica, acelerando la generación del objetivo Qwen4-35B-A3B.
- Integración nativa con SGLang mediante el algoritmo DFLASH y verificación en bloque.
- Aprovechamiento de taps de capas intermedias del objetivo (19, 23, 27, 31, 35) para condicionar las propuestas.
- Funcionamiento con contexto de servicio largo: configurado hasta 1.048.576 posiciones, evaluado a 40.960 tokens.
- Compatibilidad con decodificación tanto en modo greedy como con muestreo (temperature=1.0, top_p=0.95, top_k=20).
- No genera respuestas de forma autónoma: no tiene tokenizador, embeddings ni cabeza de salida propios.
- Capacidades multilingües: no disponibles (dependen íntegramente del modelo objetivo).

## Casos de uso

- Aceleración de inferencia en producción: desplegar Qwen4-35B-A3B con SGLang y este borrador para reducir el número de pasos de decodificación; con AL agrupada de 4,354 se obtienen de media más de 4 tokens aceptados por paso de verificación.
- Servicio de chat de baja latencia: en MT-Bench la AL es de 2,785 (T=1,0) y 3,008 (greedy), adecuada para conversaciones multi-turno donde prima el tiempo hasta el primer token y el throughput.
- Generación de código en pipelines: en HumanEval y MBPP la AL ronda 4,5–4,9, lo que lo hace apto para asistentes de código y generación en CI/CD con el objetivo servido en NVFP4.
- Razonamiento matemático de alto volumen: en GSM8K la AL es 5,535 (T=1,0) y 5,800 (greedy), útil para batch processing de problemas matemáticos donde el coste por token es crítico.
- Evaluaciones a gran escala: el harness de SpecForge y la configuración documentada permiten reproducir benchmarks con concurrencia 64 sobre GB300, útil para equipos que validan infraestructura de inferencia.
- Despliegue en clústeres con NVFP4: al combinarse con el objetivo cuantizado `RadixArk/Qwen4-35B-A3B-NVFP4`, permite servir el modelo grande con menor huella de memoria y mayor throughput.
- Investigación en decodificación especulativa: sirve como referencia reproducible de un borrador DFlash2 con métricas de aceptación publicadas por dataset.

## Benchmarks y rendimiento

Longitud de aceptación (AL = tokens de salida divididos entre pasos de verificación) medida con thinking activado, plantilla de chat por defecto, TP1 en GB300, objetivo NVFP4, contexto de servicio de 40.960 tokens y concurrencia 64:

| Dataset | Llamadas | AL, T=1.0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Agrupado (6 datasets) | 2.430 | 4,354 | 4,664 |

En 80 prompts de codificación de SPEED-Bench (temperature=1.0, top_p=0.95, límite de salida 4.096 tokens, concurrencia 64, mismo objetivo y verificación en bloque), la AL fue de 3,91 de media en 5 ejecuciones, con rango 3,88–3,94. La model card advierte que la longitud de aceptación mide comportamiento de decodificación, no calidad de respuesta ni throughput, y que no se ha establecido la calidad de aceptación a la longitud de contexto completa configurada.

## Requisitos de hardware

- VRAM del borrador: el checkpoint BF16 ocupa aproximadamente 0,8 GB en disco; en memoria, con 395 M parámetros en BF16, ronda 0,8 GB, más la caché KV del borrador de 5.120 bytes por token en BF16.
- El requisito dominante es el modelo objetivo Qwen4-35B-A3B (servido en NVFP4 en las evaluaciones), no el borrador.
- GPU de referencia en las evaluaciones: NVIDIA GB300 con TP1.
- Cabe en GPU de consumo para el borrador; el objetivo de 35B en NVFP4 requiere hardware de datacenter o GPUs de gran VRAM.
- Despliegue: SGLang con `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`. Se requiere una build de SGLang que capture los taps DFlash de Qwen4 (`radixark/sglang-day0-qwen4` en `e5465283`).
- Advertencia de configuración: mantener la caché KV del borrador en BF16; con la caché KV FP4 por defecto del objetivo, el borrador falla durante la captura de CUDA graph.
- Throughput y latencia: no se publican cifras absolutas de tokens por segundo; solo la AL y la configuración de servicio (concurrencia 64, contexto 40.960).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrbitLabsCo/Qwen4-35B-A3B-Dflash2 | Borrador de decodificación especulativa (DFlash2) | 395 M | 1.048.576 configurado | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE | 35B totales / 3B activos (según nombre) | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | Objetivo cuantizado NVFP4 | 35B totales | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros borradores de decodificación especulativa comparables en la información proporcionada; la comparación de rendimiento entre borradores no está disponible.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el objetivo Qwen4-35B-A3B no puede producir salidas (carece de embeddings, cabeza de salida, tokenizador y plantilla de chat).
- La AL mide comportamiento de decodificación, no calidad de respuesta ni throughput; no debe interpretarse como mejora de precisión.
- Las evaluaciones se realizaron a 40.960 tokens de contexto; no se establece la calidad de aceptación a la longitud máxima configurada de 1.048.576 posiciones.
- Dependencia estricta de SGLang y de una build concreta que capture los taps DFlash de Qwen4; otras versiones pueden no funcionar.
- Incompatibilidad conocida con la caché KV FP4 del objetivo: debe usarse BF16 en el borrador o falla la captura de CUDA graph.
- Los resultados de AL varían según el harness, la redacción del prompt y los parámetros de muestreo; no son directamente comparables entre herramientas.
- Idiomas soportados y sesgos: no disponibles en la información proporcionada; dependen del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero el cumplimiento debe verificarse también respecto a la licencia del modelo objetivo.
- Riesgo de alucinación: no evaluable para el borrador; heredado del objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- SGLang: https://github.com/sgl-project/sglang
- SpecForge (harness de benchmark): https://github.com/sgl-project/SpecForge
- Build de SGLang con taps DFlash de Qwen4: `radixark/sglang-day0-qwen4` (commit `e5465283`)
- Dataset AIME 2026 usado en evaluación: `math-ai/aime26`
