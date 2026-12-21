# Zapdev-Labs/Auren-GGUF

## Resumen

Auren-GGUF es el conjunto de cuantizaciones GGUF de Auren-BF16, un modelo de lenguaje de pesos abiertos desarrollado por Zapdev-Labs y afinado a partir de `thinkingmachines/Inkling-2-Mini-Base`. Está especializado en revisiones autorizadas de código y seguridad, no como asistente de propósito general. Su arquitectura es un transformer con mezcla de expertos (MoE) de tipo *looped*: 128 expertos con 8 activos por token, y las capas centrales (6 a 17) se ejecutan tres veces por token, lo que da una ventana de contexto de 512K tokens.

El repositorio distribuye ocho niveles de cuantización GGUF verificados con pruebas de humo, desde 23,49 GB (`Q6_K`) hasta 9,91 GB (`IQ2_XS`), todos generados con `llama.cpp` upstream a partir del maestro BF16 sin pérdidas. Además incluye una cabeza borrador `DSpark` para decodificación especulativa y pesos de borrador upstream de Inkling 2 Mini. El modelo tiene 26.070.385.152 parámetros totales y licencia Apache 2.0.

Su relevancia actual radica en la combinación de contexto muy largo (512K), arquitectura MoE eficiente en cómputo y un escalón de cuantizaciones con métricas de deriva (KLD) y perplejidad publicadas frente al maestro BF16, lo que permite elegir el compromiso tamaño/calidad con datos medidos en lugar de estimaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE *looped* (128 expertos, 8 activos; capas 6-17 ejecutadas 3× por token) |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | 8 de 128 expertos por token (número absoluto no disponible) |
| Longitud de contexto | 512K tokens |
| Tipos de cuantización | Q6_K, Q5_K_M, UD-Q4_K_XL, Q4_K_S, IQ4_XS, Q3_K_M, IQ2_M, IQ2_XS (más legacy: Q8_0, Q4_K_M, MXFP4_MOE, Q3_K_S) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); maestro en BF16 safetensors; borradores upstream en SafeTensors |
| Tamaño del repositorio | 318,1 GB |
| Modelo base | Zapdev-Labs/Auren-BF16 (afinado desde thinkingmachines/Inkling-2-Mini-Base) |
| Librería | llama.cpp |

## Arquitectura y entrenamiento

Auren emplea un transformer con mezcla de expertos de 128 expertos y 8 activos por token, con un esquema *looped* en el que las capas centrales 6 a 17 se aplican tres veces por token. Esta repetición de capas permite aumentar la profundidad efectiva sin incrementar el número de parámetros almacenados, y junto con el enrutamiento disperso reduce el cómputo por token frente a un modelo denso del mismo tamaño. La ventana de contexto alcanza 512K tokens.

El modelo es un ajuste fino de `thinkingmachines/Inkling-2-Mini-Base` orientado a revisión de código y seguridad, según indica la model card. No se dispone del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cabeza borrador `DSpark` (0,75 GB) proviene de los pesos MTP upstream de Inkling 2 Mini y no fue reentrenada sobre Auren; se ha verificado en vivo con `--spec-type draft-dspark`, con 13 de 21 tokens borrador aceptados en el prompt de prueba. Las cuantizaciones se generaron con `llama.cpp` upstream (commit `5917b39`) desde el maestro BF16, con calibración mediante `imatrix` y variantes `unsloth-dynamic` (UD) y `nvfp4` para expertos.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think).
- Revisión de código y análisis de vulnerabilidades como tarea principal.
- Razonamiento multi-paso y soporte de agentes, según las etiquetas del repositorio (`reasoning`, `security-review`).
- Decodificación especulativa mediante la cabeza borrador DSpark/MTP incluida.
- Ventana de contexto de 512K tokens para análisis de repositorios y documentos extensos.
- Formato conversacional compatible con plantilla de chat propia.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües limitadas: solo inglés declarado.
- No se declaran capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Revisión de seguridad de código en pipelines de CI/CD: el modelo puede analizar diferencias y ficheros completos en busca de vulnerabilidades, aprovechando su entrenamiento específico en análisis de vulnerabilidades y su contexto de 512K para incluir dependencias y contexto del repositorio.
- Auditoría de repositorios completos: con 512K tokens de contexto es posible cargar varios ficheros y documentación en una sola pasada para detectar patrones inseguros entre módulos.
- Asistente de revisión de código en entornos de desarrollo: integrado vía `llama.cpp` o servidor compatible con endpoints, responde a consultas sobre fragmentos de código y sugiere correcciones.
- Despliegue en equipos con GPU de consumo: los escalones IQ2_M (10,73 GB) e IQ2_XS (9,91 GB) permiten ejecutar el modelo en GPU de 12 GB o iGPU; la model card cita 512K de contexto en una Radeon 680M y 11,7 tok/s con IQ2_XS.
- Servicio de análisis en servidor con GPU de 24 GB: UD-Q4_K_XL (17,63 GB) ofrece fidelidad de código equivalente a Q5_K_M con 2,3 GB menos, adecuado para despliegues con presupuesto de VRAM ajustado.
- Generación acelerada con decodificación especulativa: la cabeza DSpark permite reducir la latencia en entornos con hardware limitado, aceptando 13 de 21 tokens borrador en la prueba publicada.
- Evaluación comparativa de cuantizaciones: los datos de KLD y perplejidad permiten seleccionar el escalón adecuado para cada restricción de memoria en un despliegue concreto.

## Benchmarks y rendimiento

Métricas de cuantización frente al maestro BF16 (contexto 2048, conjunto de seguridad/código retenido de 12 × 2048 tokens y WikiText-2):

| Cuantización | Tamaño | KLD ↓ | Mismo token top ↑ | PPL código ↓ | PPL WikiText-2 ↓ |
|---|---:|---:|---:|---:|---:|
| BF16 maestro | 49,0 GB | 0 | 100% | 2,420 | 4,947 |
| Q6_K | 23,49 GB | no ejecutado | no ejecutado | no ejecutado | no ejecutado |
| Q5_K_M | 19,91 GB | 0,0102 | 97,4% | 2,414 | 4,978 |
| UD-Q4_K_XL | 17,63 GB | 0,0105 | 97,4% | 2,414 | 4,958 |
| Q4_K_S | 16,07 GB | 0,0161 | 96,6% | 2,430 | 4,993 |
| IQ4_XS | 14,76 GB | 0,0172 | 96,3% | 2,436 | 4,976 |
| Q3_K_M | 13,72 GB | 0,0302 | 95,0% | 2,458 | 5,087 |
| IQ2_M | 10,73 GB | 0,0668 | 92,9% | 2,570 | 5,294 |
| IQ2_XS | 9,91 GB | 0,0677 | 92,5% | 2,531 | 5,410 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: de 23,49 GB (Q6_K) a 9,91 GB (IQ2_XS) para los pesos; el maestro BF16 ocupa 49,0 GB.
- GPU de 32 GB o 24 GB con descarga de expertos a CPU: Q6_K.
- GPU de 24 GB: Q5_K_M y UD-Q4_K_XL (este último con atención Q8_0 y expertos NVFP4; también en Blackwell).
- GPU de 20 a 24 GB, o 16 GB con `-ot exps=CPU`: Q4_K_S.
- GPU de 16 GB: IQ4_XS (contexto ajustado), Q3_K_M (con margen para contexto).
- GPU de 12 GB, iGPU y Colab T4: IQ2_M; la model card cita 512K de contexto en una Radeon 680M.
- Menos de 10 GB: IQ2_XS, con 11,7 tok/s en una Radeon 680M.
- Despliegue: `llama.cpp` (commit upstream `5917b39`), con soporte de decodificación especulativa `--spec-type draft-dspark` y del borrador DSpark.
- No se dispone de datos de latencia o throughput para el resto de configuraciones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está afinado para revisiones autorizadas de código y seguridad, no como asistente de propósito general; su uso fuera de ese dominio puede degradar la calidad.
- Solo soporta inglés; no hay soporte declarado de otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; en tareas de seguridad conviene validar las salidas.
- Las cuantizaciones IQ2_M e IQ2_XS presentan una deriva de distribución (KLD ≈ 0,067) unas 4 veces mayor que UD-Q4_K_XL, con mayor degradación en inglés general.
- La cabeza DSpark no fue reentrenada sobre Auren; su rendimiento especulativo puede diferir del óptimo.
- Los cuantizados en `legacy/` (72 GB) no se han vuelto a probar con la puerta de calidad actual.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia; no se indican restricciones adicionales en la información disponible.
- No se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zapdev-Labs/Auren-GGUF
- Modelo base BF16: https://huggingface.co/Zapdev-Labs/Auren-BF16
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Cuantizaciones: `Q6_K/Auren-Q6_K.gguf`, `Q5_K_M/Auren-Q5_K_M.gguf`, `UD-Q4_K_XL/Auren-UD-Q4_K_XL.gguf`, `Q4_K_S/Auren-Q4_K_S.gguf`, `IQ4_XS/Auren-IQ4_XS.gguf`, `Q3_K_M/Auren-Q3_K_M.gguf`, `IQ2_M/Auren-IQ2_M.gguf`, `IQ2_XS/Auren-IQ2_XS.gguf`
- Cabeza borrador: `DSpark/Auren-DSpark-BF16.gguf` y `DSpark/upstream/`
- Notebook de host en Colab: `colab_auren_host.ipynb`
- Sumas de verificación: `SHA256SUMS`
- Licencia: `LICENSE`
