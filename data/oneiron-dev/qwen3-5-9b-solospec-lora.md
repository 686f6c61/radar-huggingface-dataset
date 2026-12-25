# oneiron-dev/Qwen3.5-9B-SoloSpec-LoRA

## Resumen

Qwen3.5-9B-SoloSpec-LoRA es un adaptador LoRA de 128,0 MiB publicado por oneiron-dev que convierte a Qwen/Qwen3.5-9B en su propio modelo borrador (*drafter*) para decodificación especulativa mediante NVIDIA SoloSpec. El adaptador se activa únicamente en las filas de borrador y se desactiva en las filas de verificación dentro de la misma pasada, de modo que no hace falta cargar un segundo modelo en memoria. El resultado declarado por el autor es un aumento de velocidad de 1,62x de extremo a extremo (297,18 frente a 183,68 tok/s) y de 1,72x en la fase de decodificación (337,39 frente a 196,53 tok/s) sobre una única RTX 4090 con pesos W4A16 y decodificación voraz.

El interés del proyecto es práctico: demuestra que un adaptador de bajo rango puede actuar como borrador sobre el propio modelo base en arquitecturas híbridas como la de Qwen3.5, sin duplicar el coste de VRAM de un modelo especulativo independiente. El pico de memoria medido es de 15.514 MiB en una tarjeta de 24 GiB, incluyendo base empaquetada, cachés KV y GDN, adaptador y *runner*. La versión actual (v1, 25 de diciembre de 2026) mejora un 3,00% el rendimiento de extremo a extremo respecto a la v0 (1,5707x → 1,6179x) y reduce el pico de VRAM de 15.852 a 15.514 MiB.

Las limitaciones son estrictas y están declaradas por el autor: solo se ha medido con un usuario, batch 1, muestreo voraz, sin modo de razonamiento, respuestas de hasta 128 tokens nuevos, texto en inglés y una única GPU (RTX 4090). Las herramientas habituales (llama.cpp, vLLM, SGLang, mlx-lm) no soportan aún SoloSpec para este diseño híbrido de Qwen3.5, por lo que el repositorio incluye un *runner* CUDA temporal para RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B, que el autor describe como diseño híbrido con caché GDN; el adaptador se usa como drafter en decodificación especulativa SoloSpec |
| Parametros totales | No disponible para el adaptador (tamano del repo: 0,3 GB; adaptador LoRA: 128,0 MiB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (el autor indica que no se han probado contextos largos) |
| Tipos de cuantizacion | Pesos base empaquetados en W4A16 en el *runner* CUDA del autor; no se documentan otros formatos |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA en safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA que modifica el comportamiento de Qwen/Qwen3.5-9B para que este prediga tokens futuros como borrador. En cada pasada, el adaptador se enciende para las filas de borrador y se apaga para las filas de verificación, de forma que el mismo modelo base genera las propuestas y las verifica a continuación. Se trata de una implementación de decodificación especulativa con una sola copia de los pesos, en contraste con los esquemas clásicos que requieren un modelo borrador separado en memoria. El adaptador ocupa 128,0 MiB, frente a los aproximadamente 18 GB de un 9B en BF16.

El autor no publica detalles del conjunto de entrenamiento del adaptador ni del proceso de ajuste (número de tokens, composición del dataset o técnicas de alineamiento como RLHF o DPO): esa información no está disponible. Sí se documenta la metodología de evaluación: 581 prompts retenidos (541 de IFEval, 20 de HumanEval y 20 de GSM8K), decodificación voraz, un solo usuario, batch 1, modo de razonamiento desactivado y hasta 128 tokens nuevos, ejecutado sobre una RTX 4090 con un *runner* CUDA propio en W4A16.

El adaptador está ligado a la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B y no funciona con otros modelos. El autor advierte explícitamente de que no debe fusionarse en los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado. Las herramientas de inferencia estándar (llama.cpp, vLLM, SGLang, mlx-lm) no soportaban SoloSpec para este diseño a fecha del 25 de diciembre de 2026, por lo que el repositorio distribuye un *runner* CUDA temporal para RTX 4090 (SM 89).

## Capacidades

- Aceleración de inferencia de Qwen3.5-9B mediante decodificación especulativa con un único modelo en memoria.
- Generación de texto en modo borrador y verificación dentro de la misma pasada, controlada por el *runner* SoloSpec.
- Equivalencia de salida verificada por el autor: 0 diferencias en los 581 prompts de la evaluación frente al camino de decodificación simple del mismo *runner* en W4A16.
- Medición en decodificación voraz con hasta 128 tokens nuevos por petición.
- Soporte multilingüe: solo inglés, según la model card.
- No soporta, según el autor: muestreo no voraz, varios usuarios simultáneos, contextos largos, modo de razonamiento (*thinking*), visión ni GPUs distintas de la RTX 4090.

## Casos de uso

- Generación de código en CI/CD con un único servidor: para equipos que ejecutan Qwen3.5-9B en una RTX 4090 y necesitan el mayor rendimiento posible en generación de fragmentos cortos (hasta 128 tokens), el adaptador ofrece 1,62x de velocidad sin añadir un segundo modelo en VRAM.
- Servicios de chat de baja latencia con un solo usuario por tarjeta: en despliegues donde una 4090 atiende a un usuario a la vez y las respuestas son cortas, el aumento de 297,18 tok/s reduce el tiempo de respuesta percibido, siempre que no se use muestreo estocástico.
- Evaluación rápida de prompts de instrucciones (IFEval): el panel de evaluación del autor está mayoritariamente compuesto por tareas IFEval, por lo que el adaptador encaja en validaciones por lotes de prompts cortos con decodificación voraz.
- Prototipado de decodificación especulativa sobre arquitecturas híbridas: investigadores que quieran reproducir o comparar técnicas de *drafting* sobre modelos Qwen3.5 pueden usar el *runner* incluido y el adaptador como referencia reproducible (con `SHA256SUMS` y JSON de datos de publicación).
- Benchmarking de memoria en GPUs de 24 GiB: el pico de 15.514 MiB deja margen para pruebas de presupuesto de VRAM en un entorno controlado, comparando con un BF16 no cuantizado.
- Reproducción académica de resultados: el repositorio publica los datos de la evaluación en `oneiron-release.json`, lo que facilita la verificación de las cifras declaradas de velocidad y de equivalencia de tokens.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput end-to-end (tok/s) | 297,18 | SoloSpec vs 183,68 en decodificación simple (1,6179x) |
| Throughput de decodificación (tok/s) | 337,39 | SoloSpec vs 196,53 en decodificación simple (1,7167x) |
| Tokens aceptados por ronda (media) | 1,9029 | Decodificación especulativa con SoloSpec |
| Pico de VRAM | 15.514 MiB | RTX 4090 de 24 GiB (v1; la v0 alcanzaba 15.852 MiB) |
| Diferencias de tokens | 0 / 581 | Frente al camino simple del mismo *runner* en W4A16 |
| Mejora frente a v0 | +3,00% E2E | 1,5707x → 1,6179x |

Los datos provienen del `model-index` declarado por el autor y no están verificados por un tercero (`verified: false`). La evaluación usa 581 prompts retenidos (541 IFEval, 20 HumanEval, 20 GSM8K), decodificación voraz, un solo usuario, batch 1, modo de razonamiento desactivado y hasta 128 tokens nuevos, en una RTX 4090 con el *runner* CUDA en W4A16. No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K en exactitud) en la información disponible; la comparativa con modelos similares en capacidad no está disponible.

## Requisitos de hardware

- VRAM: 15.514 MiB de pico en el *runner* CUDA del autor, incluyendo Qwen3.5-9B empaquetado en W4A16, cachés KV y GDN, el adaptador de 128,0 MiB y el propio *runner*.
- GPU objetivo: NVIDIA RTX 4090 (SM 89, 24 GiB). El autor indica que no se ha probado en otras GPUs.
- ¿Cabe en GPU de consumo? Sí, en una RTX 4090 de 24 GiB; no hay datos para tarjetas con menos VRAM.
- Opciones de despliegue: el repositorio incluye un *runner* CUDA temporal para RTX 4090 (`infer.py`) y no funciona con llama.cpp, vLLM, SGLang ni mlx-lm a fecha del 25 de diciembre de 2026.
- Descarga: `hf download oneiron-dev/Qwen3.5-9B-SoloSpec-LoRA --local-dir ./Qwen3.5-9B-SoloSpec-LoRA` descarga el adaptador y el *runner*, no el modelo base; el autor indica que esta descarga no fue cronometrada.
- Latencia y throughput: 297,18 tok/s end-to-end y 337,39 tok/s en decodificación, en decodificación voraz, batch 1, hasta 128 tokens nuevos.
- El adaptador debe permanecer separado de los pesos base (no fusionar); la verificación de integridad se hace con `SHA256SUMS`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Los esquemas alternativos de decodificación especulativa (modelo borrador independiente, Medusa, EAGLE y similares) no aparecen medidos en este material, y no se han publicado cifras comparativas con otros adaptadores o *runners*.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-SoloSpec-LoRA | LoRA de 128,0 MiB sobre Qwen3.5-9B | No disponible | 297,18 tok/s E2E (RTX 4090, W4A16, voraz) | Apache-2.0 | Hugging Face; *runner* CUDA propio en el repo |
| Qwen3.5-9B + decodificación simple | 9B | No disponible | 183,68 tok/s E2E (RTX 4090, W4A16, voraz) | Apache-2.0 | Hugging Face |
| Modelos borrador independientes | No disponible | No disponible | No disponible | No disponible | No disponible |
| Medusa / EAGLE sobre Qwen3.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Validado solo con decodificación voraz. No se ha probado muestreo no voraz ni temperaturas distintas de la voraz.
- Validado solo con un usuario y batch 1. No hay datos para concurrencia o lotes mayores.
- Validado solo con respuestas de hasta 128 tokens nuevos. No hay datos para generaciones largas.
- Validado solo con inglés. La model card declara únicamente `en`.
- Validado solo en RTX 4090 (SM 89) con CUDA y pesos base W4A16. No se ha probado en otras GPUs ni con otras cuantizaciones.
- No se ha probado con modo de razonamiento (*thinking*) ni con visión.
- No hay datos de contexto largo: la longitud máxima de contexto no está documentada y el autor desaconseja usarlo con contextos extensos.
- La equivalencia de salida ("0/581 diffs") compara el *runner* con adaptador frente al mismo *runner* sin adaptador en W4A16, no frente a BF16 ni frente a otros motores de inferencia.
- El adaptador está ligado a la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B. No funciona con otras versiones del modelo base.
- No debe fusionarse en los pesos base: las filas de verificación deben ejecutarse con el adaptador desactivado.
- Las integraciones nativas (llama.cpp, vLLM, SGLang, mlx-lm) no lo soportan todavía; el *runner* CUDA es temporal y específico de RTX 4090, lo que implica mantenimiento manual.
- Riesgo de alucinación no cuantificado: el autor no ha medido tasas de alucinación ni variaciones de calidad en las tareas evaluadas.
- Licencia Apache-2.0 declarada, pero el autor no documenta el estado legal del adaptador en producción ni ofrece garantías sobre los resultados declarados (`verified: false`). No se ha verificado el pico de VRAM ni las cifras de velocidad por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Datos de publicación (JSON): https://huggingface.co/oneiron-dev/Qwen3.5-9B-SoloSpec-LoRA/resolve/main/oneiron-release.json
