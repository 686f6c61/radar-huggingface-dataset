# OrbitLabsCo/Qwen4-35B-A3B-Dflash2

## Resumen

Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) de decodificación especulativa desarrollado por OrbitLabsCo para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B, un modelo MoE de la familia Qwen. No se trata de un modelo generativo autónomo: propone tokens en paralelo que el modelo objetivo verifica después, reduciendo el número de pasos de decodificación necesarios para producir una secuencia de salida.

El borrador emplea la arquitectura DFlash2DraftModel, con 5 capas causales de atención GQA, un tamaño oculto de 2.048 y 395.158.784 parámetros en BF16. Su ventana de atención deslizante es de 2.048 tokens y propone 8 tokens por paso de verificación (un ancla más 7 propuestas). Está diseñado específicamente para servirse con SGLang junto al objetivo en su build NVFP4 `RadixArk/Qwen4-35B-A3B-NVFP4`.

La relevancia del modelo reside en su contribución a la eficiencia de despliegue: la decodificación especulativa con borradores ligeros permite aumentar la longitud de aceptación (acceptance length) y, con ello, el throughput en producción, manteniendo la calidad del modelo objetivo. El repositorio incluye una evaluación detallada de aceptación sobre seis datasets, aunque no publica métricas de calidad de respuesta propias, ya que estas dependen del modelo objetivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel, 5 capas causales GQA |
| Parametros totales | 395.158.784 (81 tensores BF16) |
| Parametros activos | no aplica (modelo borrador denso) |
| Longitud de contexto | 1.048.576 posiciones configuradas; evaluado a 40.960 tokens |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el objetivo se sirve en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (un único archivo BF16) |
| Tamaño oculto | 2.048 |
| Cabezas de atención | 16 query, 2 KV |
| Ventana deslizante | 2.048 tokens |
| Anchura de verificación | 8 tokens (1 ancla + 7 propuestas) |
| Selector | rango 256, top-k 16 |
| Capas auxiliares del objetivo | [19, 23, 27, 31, 35] |
| Caché KV del borrador | 5.120 bytes por token en BF16 |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en la arquitectura DFlash2DraftModel, compuesta por 5 capas transformer causales con atención GQA (16 cabezas de consulta y 2 de clave-valor) y un tamaño oculto de 2.048. La atención emplea una ventana deslizante de 2.048 tokens, lo que limita el coste de cómputo del borrador. El modelo incorpora un selector de rango 256 con top-k 16 y consume las activaciones de cinco capas auxiliares del modelo objetivo (19, 23, 27, 31 y 35) para generar sus propuestas.

El borrador propone 8 tokens por paso de verificación, compuestos por un ancla y 7 propuestas, que el modelo objetivo valida en bloque (block verification). El repositorio no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esta información no está disponible. El checkpoint publicado es únicamente el borrador: para servir el sistema completo se requiere el modelo objetivo, que aporta el embedding, la cabeza de salida, el tokenizador y la plantilla de chat.

## Capacidades

- Propuesta de tokens en paralelo para decodificación especulativa verificada por Qwen4-35B-A3B en SGLang.
- Generación de 8 tokens por paso de verificación (1 ancla y 7 propuestas) con verificación en bloque.
- Aprovechamiento de las activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo.
- Caché KV propio de 5.120 bytes por token en BF16, independiente del caché del objetivo.
- Compatibilidad con el contexto configurado del objetivo, hasta 1.048.576 posiciones (evaluado a 40.960 tokens).
- No dispone de capacidades generativas autónomas: no es un modelo de chat, código o razonamiento por sí mismo.
- No se documentan capacidades de tool calling, agentes, visión ni audio en el borrador.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el borrador junto a Qwen4-35B-A3B en SGLang con `--speculative-algorithm DFLASH` para reducir el número de pasos de decodificación y aumentar el throughput con concurrencia alta (evaluado a concurrencia 64).
- Servicio de razonamiento matemático: en cargas tipo GSM8K o MATH-500, la longitud de aceptación medida (5,535 y 5,017 con temperatura 1,0) reduce el coste por respuesta en comparación con decodificación no especulativa.
- Generación de código asistida: sobre HumanEval y MBPP la aceptación ronda 4,5 tokens por paso, adecuado para pipelines de autocompletado o generación de tests donde prima la latencia.
- Chat multi-turno: en MT-Bench la aceptación es menor (2,785 con temperatura 1,0), por lo que el borrador aporta menos beneficio en conversación abierta; útil aun así para reducir latencia en despliegues con muchas peticiones concurrentes.
- Evaluación comparativa de borradores: el harness de SpecForge permite medir la aceptación de este checkpoint frente a otras alternativas sobre los mismos prompts, como referencia para elegir el borrador en un despliegue concreto.
- Despliegue con cuantización NVFP4 del objetivo: el borrador está calibrado contra el build `RadixArk/Qwen4-35B-A3B-NVFP4`, lo que permite combinarlo con el objetivo cuantizado en hardware GB300 con TP1.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar el efecto de la ventana deslizante, el selector top-k y las capas auxiliares en la longitud de aceptación.

## Benchmarks y rendimiento

Los datos publicados miden longitud de aceptación (AL, tokens de salida divididos por pasos de verificación), no calidad de respuesta. Configuración: thinking activado, plantilla de chat por defecto, TP1 en GB300, objetivo NVFP4 en revisión `7d83fac3`, verificación en bloque, borrador BF16 con caché KV BF16, contexto de servicio de 40.960 tokens y concurrencia 64.

| Dataset | Llamadas | AL, T=1,0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Conjunto agregado (6) | 2.430 | 4,354 | 4,664 |

En 80 prompts de codificación de SPEED-Bench (temperatura 1,0, top_p 0,95, límite de salida de 4.096 tokens, concurrencia 64, mismo objetivo y verificación en bloque), la AL media fue de 3,91 en 5 ejecuciones, con rango de 3,88 a 3,94. No se publican resultados de MMLU, HumanEval en términos de precisión ni otras métricas de calidad, ya que estas corresponden al modelo objetivo.

## Requisitos de hardware

- VRAM del borrador: el checkpoint BF16 ocupa 0,8 GB en disco; en memoria, los 395 millones de parámetros en BF16 requieren aproximadamente 0,8 GB, más la caché KV del borrador a 5.120 bytes por token.
- VRAM del sistema completo: depende del objetivo Qwen4-35B-A3B en NVFP4, no especificado en la información disponible; la evaluación se realizó en GB300 con TP1.
- GPU recomendadas: GB300 para la configuración de referencia; el borrador en sí es lo bastante pequeño para ejecutarse en GPUs consumer, pero el objetivo MoE condiciona el requisito total.
- Despliegue: SGLang, con el build `radixark/sglang-day0-qwen4` en el commit `e5465283` que captura los taps DFlash de Qwen4.
- Parámetros de servicio relevantes: `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`.
- Advertencia de configuración: con el caché KV FP4 por defecto del objetivo, el borrador falla durante la captura del grafo CUDA; es obligatorio mantener el caché del borrador en BF16.
- Latencia y throughput absolutos: no disponibles; solo se publica la longitud de aceptación.

## Comparativa con modelos similares

No se dispone de información sobre otros borradores de decodificación especulativa para Qwen4-35B-A3B en la documentación proporcionada, por lo que la comparativa con alternativas concretas no está disponible.

| Modelo | Parámetros | Contexto | Función | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2 | 395.158.784 | 1.048.576 configurado; 40.960 evaluado | Borrador especulativo DFlash2 | no disponible |
| Qwen4-35B-A3B (objetivo) | no disponible en la información | no disponible en la información | Modelo generativo MoE | no disponible |
| Alternativas de borrador | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es autónomo: sin el objetivo Qwen4-35B-A3B no puede generar texto, ya que carece de embedding, cabeza de salida, tokenizador y plantilla de chat.
- La longitud de aceptación mide comportamiento de decodificación, no calidad de respuesta ni throughput; no debe interpretarse como una métrica de precisión.
- Las evaluaciones se realizaron a 40.960 tokens de contexto; no se establece la calidad de aceptación a la longitud máxima configurada de 1.048.576 tokens.
- Los resultados dependen del harness, la redacción de los prompts y los parámetros de muestreo; otros harnesses producen AL distinta para el mismo checkpoint.
- La aceptación es notablemente menor en conversación (MT-Bench, 2,785) que en matemáticas o código, por lo que el beneficio en cargas de chat es más limitado.
- Requiere un build específico de SGLang (`radixark/sglang-day0-qwen4`) y falla con el caché KV FP4 del objetivo; es necesario forzar BF16 en el borrador.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; la cobertura lingüística depende del modelo objetivo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, ya que corresponden al modelo objetivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen4-35B-A3B-Dflash2
- Modelo objetivo NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SGLang: https://github.com/sgl-project/sglang
- Build de SGLang para Qwen4: https://github.com/radixark/sglang-day0-qwen4
- SpecForge: https://github.com/sgl-project/SpecForge
- Dataset AIME 2026: https://huggingface.co/datasets/math-ai/aime26
