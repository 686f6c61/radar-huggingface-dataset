# oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash

## Resumen

Qwen3.5-4B-ja-receipt-MMFlash es un modelo borrador (*drafter*) de decodificación especulativa, no un modelo generativo autónomo. Lo desarrolla Oneiron (`oneiron-dev`) y está diseñado para acelerar la inferencia del modelo objetivo `oneiron-dev/Qwen3.5-4B-ja-receipt`, un modelo de extracción de información de recibos japoneses. El borrador propone bloques de 7 tokens en paralelo que el modelo de 4B verifica en una sola pasada forward, manteniendo la salida idéntica a la del modelo objetivo bajo decodificación con esquema JSON estricto.

Técnicamente es un `DFlashDraftModel` de 5 capas y 58 tensores canónicos en BF16, con 537.427.200 parámetros reales según los safetensors publicados (el nombre "4B" del repositorio hace referencia al modelo objetivo, no al borrador). Se ha adaptado mediante LoRA residual de inicialización cero sobre las 36 proyecciones lineales del borrador, partiendo de `FSCCS/Qwen3.5-4B-MMFlash`.

Su relevancia es práctica: en una RTX 4090, acelera la decodificación de un recibo individual de 0,55 a 1,62 rec/s (2,96x) en BF16, y hasta 2,19 rec/s (4,00x) combinado con pesos FP8 del objetivo y planificación asíncrona, sin degradar la precisión crítica en el conjunto de test retenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlashDraftModel (borrador de decodificación especulativa, 5 capas, transformer) |
| Parámetros totales | 537.427.200 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el servicio de referencia usa `--max-model-len 4608`) |
| Tipos de cuantización | BF16 (pesos publicados); el objetivo admite FP8 |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (58 tensores canónicos BF16) |

## Arquitectura y entrenamiento

El borrador es un `DFlashDraftModel` de 5 capas que emite bloques de `k = 7` tokens especulativos por paso, verificados por el modelo objetivo de 4B en una única pasada forward. Está emparejado con el objetivo mediante *hidden-state taps* en las capas [1, 8, 15, 22, 29] del modelo de referencia. La adaptación se realizó con Zero-Init Residual LoRA (`r = 32`, `alpha = 32`) sobre las 36 proyecciones lineales del borrador, entrenada con doble bloque (`B = 16` y `B = 8`) con ponderación KL visual y regularización KL de anclaje, y fusionada limpiamente de vuelta en los 58 tensores BF16 canónicos.

Los datos de entrenamiento consisten en rollouts greedy on-policy del modelo objetivo sobre `llm-jp/jawildtext` (split `receipt_kie` TRAIN, Apache-2.0) y `raihan-js/invoice-check-jp` (CC BY 4.0), con solapamiento cero con DEV, TEST y BizDocVQA. El borrador base es `FSCCS/Qwen3.5-4B-MMFlash` (Apache-2.0). No se documenta el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de las fuentes citadas.

## Capacidades

- Generación de tokens especulativos para acelerar la decodificación del objetivo `Qwen3.5-4B-ja-receipt`.
- Decodificación especulativa con bloques de 7 tokens (`num_speculative_tokens: 7`) y verificación en una sola pasada.
- Compatible con decodificación estructurada JSON estricta (esquema `xgrammar`) sin pérdida de precisión.
- Funciona con los backends de atención `FLASH_ATTN` (BF16) y `TRITON_ATTN` (FP8 + async scheduling).
- Integración con vLLM >= 0.31 mediante `--speculative-config` con método `dflash`.
- Soporte de calibración de confianza por campo y documento (AUROC 0,9264 a nivel de campo y 0,7513 a nivel de documento en TEST).
- No es un modelo autónomo: no genera texto, no razona ni responde prompts por sí mismo; requiere el modelo objetivo.

## Casos de uso

- Procesamiento por lotes de recibos japoneses: con `c = 16` alcanza 4,57 rec/s en BF16 y 5,28 rec/s en FP8, adecuado para pipelines de digitalización masiva de facturas y tickets.
- Extracción en tiempo real de un recibo individual: 1,62 rec/s en BF16 y 2,19 rec/s en FP8 sobre una sola RTX 4090, útil para aplicaciones interactivas de captura de gastos.
- Servicio de KIE (key information extraction) con decodificación JSON estricta: mantiene el parseo correcto en 499/500 casos del test retenido.
- Despliegue con presupuesto de VRAM ajustado: el borrador añade solo ~1,05 GiB sobre el objetivo (20,89 GiB frente a 19,84 GiB en BF16), permitiendo servir en una única GPU consumer de 24 GB.
- Calibración de confianza para revisión humana: los valores AUROC y las puertas LTT (34,3 % de cobertura al 1 %, 86,7 % al 5 %, 89,7 % al 10 %) permiten enrutar automáticamente los campos de baja confianza a revisión manual.
- Aceleración de pipelines existentes basados en `Qwen3.5-4B-ja-receipt`: se integra como configuración de vLLM sin cambiar el prompt ni el esquema de salida, con paridad de precisión crítica del 94,0 % frente al control BF16.
- Evaluación de decodificación especulativa en producción: sirve como referencia reproducible de ganancias de throughput con `k = 7` y distintos backends de atención.

## Benchmarks y rendimiento

Resultados en el split TEST retenido de `JaWildText receipt_kie` (`n = 500`), una RTX 4090, decodificación greedy (`temperature = 0`) y esquema JSON estricto:

| Configuración de servicio | Parse OK | `c = 16` rec/s | `c = 24` rec/s | `c = 1` rec/s | tau (`c = 16` / `c = 1`) | ACR TEST | Paridad crítica vs BF16 | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Objetivo BF16 sin borrador | 499/500 | 3,11 | — | 0,55 | 1,00 / 1,00 | 48,8 % | control | 19,84 GiB |
| Objetivo BF16 + este borrador (`k = 7`) | 499/500 | 4,57 (1,47x) | 4,70 | 1,62 (2,96x) | 5,73 / 5,59 | 48,8 % | 94,0 % | 20,89 GiB |
| Objetivo FP8 + este borrador (`k = 7`, async) | 499/500 | 5,28 (1,70x) | 5,46 | 2,19 (4,00x) | 5,71 / 5,58 | 48,6 % | 84,8 % | 21,54 GiB |

Comparación de borradores sobre el objetivo BF16 (`k = 7`), split DEV (`n = 100`):

| Borrador | DEV `c = 16` | DEV `c = 1` | tau (`c = 16` / `c = 1`) |
|---|---:|---:|---:|
| `FSCCS/Qwen3.5-4B-MMFlash` sin adaptar | 2,77 rec/s | 0,80 rec/s | 3,76 / 4,15 |
| Este borrador adaptado | 4,14 rec/s | 1,48 rec/s | 5,54 / 5,65 |

Calibración de confianza en TEST (`n = 500`, calibrador congelado `receipt_calibrator_v1.json`): AUROC de campo 0,9264, AUROC de documento 0,7513, cobertura de campo del 34,3 % al umbral LTT del 1 % (0,6 % de error empírico), 86,7 % al 5 % (6,3 % de error) y 89,7 % al 10 % (7,4 % de error).

## Requisitos de hardware

- VRAM pico medida: 20,89 GiB (BF16 + borrador) y 21,54 GiB (FP8 + borrador + async) sobre una RTX 4090.
- GPU recomendadas: RTX 4090 (validada en los benchmarks); A100 y H100 no están documentadas en la información disponible.
- Cabe en GPU consumer de 24 GB (RTX 4090, y presumiblemente RTX 3090/4090 con 24 GB); no cabe en GPUs de 16 GB o menos con esta configuración de servicio.
- Despliegue mediante vLLM >= 0.31 con `--speculative-config '{"method":"dflash",...}'` y `--trust-remote-code`; requiere `--limit-mm-per-prompt '{"image":1}'`.
- Backends de atención soportados: `FLASH_ATTN` (BF16, sin async scheduling) y `TRITON_ATTN` (FP8 con async scheduling).
- Throughput: 0,55–2,19 rec/s en modo individual y 3,11–5,46 rec/s en lotes de 16–24 según configuración. Latencia por recibo no documentada de forma explícita.
- Configuración de referencia: `--max-model-len 4608`, `--gpu-memory-utilization 0.90`, `--max-num-seqs 24` (BF16) o 32 (FP8).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash` (este) | Borrador especulativo adaptado | 537 M | no disponible | Acelerar `Qwen3.5-4B-ja-receipt` | Apache-2.0 | Hugging Face |
| `FSCCS/Qwen3.5-4B-MMFlash` | Borrador especulativo genérico | no disponible | no disponible | Aceleración genérica del objetivo | Apache-2.0 | Hugging Face |
| `oneiron-dev/Qwen3.5-4B-ja-receipt` | Modelo objetivo KIE | ~4B (no confirmado) | no disponible | Extracción de recibos japoneses | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros borradores comparables fuera del `FSCCS/Qwen3.5-4B-MMFlash` sin adaptar, ya incluido en la tabla de rendimiento.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona emparejado con `oneiron-dev/Qwen3.5-4B-ja-receipt`; los *hidden-state taps* en las capas [1, 8, 15, 22, 29] están acoplados a ese objetivo concreto.
- El nombre del repositorio ("4B") puede inducir a error: el borrador tiene 537 M de parámetros, no 4B.
- Dominio restringido a OCR de recibos y facturas japonesas; no está validado para otros dominios ni para texto general.
- Idiomas limitados a japonés e inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La paridad de precisión crítica cae al 84,8 % al combinar FP8 con planificación asíncrona, frente al 94,0 % en BF16; evaluar el impacto antes de adoptar FP8 en producción.
- El ACR en TEST es del 48,8 % (BF16) y 48,6 % (FP8), por lo que la extracción exacta de los cuatro campos críticos falla en aproximadamente la mitad de los documentos; requiere revisión humana o calibración de confianza.
- Dependencia de vLLM >= 0.31 y de `--trust-remote-code`; no se documenta soporte en llama.cpp, Ollama, TGI u otros motores.
- No se documentan sesgos conocidos ni tasas de alucinación específicas en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero las fuentes de datos (`llm-jp/jawildtext` Apache-2.0, `raihan-js/invoice-check-jp` CC BY 4.0) imponen sus propias condiciones de atribución.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt-MMFlash
- Modelo objetivo: https://huggingface.co/oneiron-dev/Qwen3.5-4B-ja-receipt
- Borrador base: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Sitio del autor: https://oneiron.dev
- Dataset de entrenamiento: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset de entrenamiento: https://huggingface.co/datasets/raihan-js/invoice-check-jp
