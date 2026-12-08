# RadixArk/Qwen4-35B-A3B-Dflash2

## Resumen

RadixArk/Qwen4-35B-A3B-Dflash2 es un modelo borrador (draft model) para decodificacion especulativa del modelo objetivo Qwen4-35B-A3B, desarrollado por RadixArk. No es un modelo generativo autonomo: propone tokens en paralelo que el modelo objetivo verifica en SGLang, acelerando la decodificacion sin alterar la distribucion de salida del modelo grande. Se distribuye como adaptador del modelo base Qwen/Qwen4-35B-A3B.

Tecnicamente es un transformer pequeno de 395.158.784 parametros (aproximadamente 395 millones) con arquitectura DFlash2DraftModel: 5 capas causales con atencion GQA, tamano oculto de 2.048, 16 cabezas de consulta y 2 de clave/valor, y ventana deslizante de 2.048 tokens. Propone bloques de 8 tokens (un ancla y 7 propuestas) por paso de verificacion. Su relevancia actual radica en que permite reducir el coste por token servido en despliegues de Qwen4-35B-A3B, con una longitud de aceptacion media (AL) de 4,354 en modo muestreado a temperatura 1,0 sobre seis datasets agregados.

El checkpoint se sirve junto al modelo objetivo en su variante NVFP4 (RadixArk/Qwen4-35B-A3B-NVFP4) y requiere una build de SGLang con soporte para los taps DFlash de Qwen4. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel, 5 capas causales GQA |
| Parametros totales | 395.158.784 (81 tensores BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 posiciones configuradas; evaluado a 40.960 tokens de contexto de servicio |
| Tipos de cuantizacion | BF16 (checkpoint publicado); KV cache del draft en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico fichero BF16) |

## Arquitectura y entrenamiento

El modelo es un draft de decodificacion especulativa basado en DFlash2. Consta de 5 capas transformer causales con atencion de consultas agrupadas (GQA): 16 cabezas de consulta y 2 de clave/valor, tamano oculto 2.048 y ventana deslizante de 2.048 tokens. Incorpora un selector de rango 256 con top-k 16 y toma informacion de capas auxiliares del modelo objetivo en las posiciones [19, 23, 27, 31, 35]. La anchura de verificacion es de 8 tokens (un ancla mas 7 propuestas). El KV cache del draft ocupa 5.120 bytes por token en BF16.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un draft, su entrenamiento se orienta a la aceptacion de tokens por parte del objetivo mas que a la calidad generativa. La innovacion principal es la propuesta paralela de bloques verificables por el modelo objetivo, con soporte de verificacion por bloques (`--speculative-use-block-verification`) en SGLang.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo objetivo Qwen4-35B-A3B en SGLang.
- Propuesta paralela de 8 tokens por paso (ancla mas 7 propuestas) para verificacion por el objetivo.
- Aprovechamiento de capas auxiliares del objetivo (taps en capas 19, 23, 27, 31 y 35) para mejorar la aceptacion.
- No genera texto de forma autonoma: carece de embedding, cabeza de salida, tokenizer y plantilla de chat propios, que aporta el modelo objetivo.
- No dispone de tool calling, capacidades de agente, vision ni audio por si mismo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de alto rendimiento: desplegar Qwen4-35B-A3B-NVFP4 con este draft en SGLang para reducir el coste por token generado, aprovechando una AL de 4,354 en modo muestreado sobre el agregado de seis datasets.
- Razonamiento matematico en produccion: con AL de 5,535 en GSM8K y 5,017 en MATH-500 a temperatura 1,0, resulta adecuado para pipelines que resuelven problemas matematicos de varios pasos donde la verificacion especulativa rinde mejor.
- Generacion de codigo: con AL de 4,519 en HumanEval y 4,521 en MBPP, encaja en asistentes de codigo y entornos de CI/CD que necesitan throughput alto con baja latencia.
- Chat conversacional multi-turno: aunque la AL baja a 2,785 en MT-Bench, el draft sigue acelerando conversaciones con contexto largo, gracias a la ventana de servicio de 40.960 tokens evaluada.
- Despliegue con concurrencia alta: la configuracion de referencia usa concurrencia 64 y TP1 sobre GB300, adecuada para servicios que atienden multiples peticiones simultaneas.
- Evaluacion de decodificacion especulativa: sirve como referencia para medir AL y comparar estrategias de draft mediante el harness de SpecForge.
- Tareas de codificacion con SPEED-Bench: AL media de 3,91 sobre 80 prompts de codigo, util para estimar ganancias en workloads de generacion de codigo.

## Benchmarks y rendimiento

Los datos corresponden a longitud de aceptacion (AL), definida como tokens de salida divididos entre pasos de verificacion. No miden calidad de respuesta ni throughput.

| Dataset | Llamadas | AL, T=1.0 | AL, greedy |
|---|---:|---:|---:|
| GSM8K | 1.319 | 5,535 | 5,800 |
| MATH-500 | 500 | 5,017 | 5,385 |
| AIME 2026 | 30 | 3,982 | 4,329 |
| HumanEval | 164 | 4,519 | 4,933 |
| MBPP | 257 | 4,521 | 4,817 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,785 | 3,008 |
| Agregado (6 datasets) | 2.430 | 4,354 | 4,664 |

En 80 prompts de codigo de SPEED-Bench (temperatura 1,0, top_p 0,95, salida maxima 4.096 tokens, concurrencia 64), la AL media fue de 3,91 sobre 5 ejecuciones, con rango de 3,88 a 3,94. Mediciones realizadas con thinking activado, plantilla de chat por defecto, TP1 sobre GB300, objetivo NVFP4 en revision `7d83fac3`, verificacion por bloques, draft en BF16 con KV cache BF16, contexto de servicio de 40.960 tokens y concurrencia 64.

## Requisitos de hardware

- VRAM del draft: aproximadamente 0,8 GB para los pesos BF16 (tamano del repo), mas el KV cache del draft de 5.120 bytes por token en BF16.
- VRAM total: dominada por el modelo objetivo Qwen4-35B-A3B en su variante NVFP4; el draft anade una sobrecarga pequena.
- GPU recomendadas: GB300 para la configuracion de referencia (TP1); H100 o A100 para despliegues equivalentes segun el objetivo.
- GPU de consumo: el draft por si solo cabria en cualquier GPU con mas de 1 GB libre, pero no es funcional sin el modelo objetivo, que excede la VRAM de GPU de consumo habituales.
- Despliegue: SGLang con la build `radixark/sglang-day0-qwen4` (commit `e5465283`), que captura los taps DFlash de Qwen4; requiere `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`.
- Latencia y throughput: no disponibles de forma directa; la AL de 4,354 en el agregado es el indicador publicado de comportamiento de decodificacion.

## Comparativa con modelos similares

No se dispone de datos de otros drafts de decodificacion especulativa para Qwen4-35B-A3B en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas equivalentes no esta disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395 M | 1.048.576 configurado; 40.960 evaluado | Draft especulativo DFlash2 para Qwen4-35B-A3B | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (objetivo) | no disponible (MoE, 3B activos por nombre) | no disponible | Modelo generativo objetivo | no disponible |
| RadixArk/Qwen4-35B-A3B-NVFP4 (objetivo cuantizado) | no disponible | no disponible | Objetivo en NVFP4 para servir con el draft | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo no puede generar texto, ya que carece de embedding, cabeza de salida, tokenizer y plantilla de chat.
- La metrica AL mide comportamiento de decodificacion, no calidad de respuesta ni throughput real.
- Las evaluaciones se realizaron a 40.960 tokens de contexto; no se establece la calidad de aceptacion a la longitud maxima configurada de 1.048.576 tokens.
- Con el KV cache FP4 por defecto del objetivo, el draft falla durante la captura de CUDA graph; es obligatorio usar `--speculative-draft-kv-cache-dtype bf16`.
- Requiere una build especifica de SGLang (`radixark/sglang-day0-qwen4`); otras versiones pueden no capturar los taps DFlash de Qwen4.
- El rendimiento de aceptacion depende del harness y de los ajustes de muestreo; otras configuraciones producen AL distinto para el mismo checkpoint.
- Idiomas soportados y sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo objetivo tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SGLang (build con soporte Qwen4 DFlash): https://github.com/sgl-project/sglang
- SpecForge (harness de evaluacion): https://github.com/sgl-project/SpecForge
- Dataset AIME 2026 usado en evaluacion: https://huggingface.co/datasets/math-ai/aime26
