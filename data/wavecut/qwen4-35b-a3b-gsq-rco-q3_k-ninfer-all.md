# WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros desarrollado por Qwen, del que este repositorio distribuye una cuantización específica en formato GGUF realizada por WaveCut sobre la base de ISTA-DASLab. El artefacto emplea la cuantización GSQ-RCO a 3,50 bits por peso (Q3_K) y está empaquetado para NInfer-all, un fork del motor de inferencia NInfer que añade soporte para la familia de modelos Qwen4 y los formatos `gguf_*` que el NInfer original rechaza.

El modelo combina 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA) con 256 expertos enrutados por capa, de los cuales se activan ocho más un experto compartido por token, lo que da unos 3.000 millones de parámetros activos. Incluye además una torre de visión, un bloque MTP (multi-token prediction) y proyecciones de n-gramas con hash, lo que lo habilita para tareas de imagen-texto a texto. Su relevancia actual radica en que demuestra que un MoE de 35B con capacidades multimodales puede ejecutarse en una GPU de consumo como la RTX 4090 gracias a la cuantización agresiva y a la decodificación especulativa con borradores MTP y DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con torre de visión y bloque MTP |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido de 256 por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO Q3_K (3,50 bits por peso); expertos en Q2_0, Q2_K, Q3_K y Q5_K; proyecciones de atención y DeltaNet en Q8_0; cabeza de salida en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |
| Tamano del repositorio | 18,2 GB (16,98 GiB como archivos) |
| Motor de inferencia | NInfer-all (fork de NInfer, rama `master`) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de 40 capas que alterna 30 capas Gated DeltaNet (un mecanismo de estado lineal recurrente) con 10 capas de atención dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan ocho más un experto compartido por token, resultando en unos 3.000 millones de parámetros activos sobre un total de 35.000 millones. El modelo incorpora además una torre de visión para entrada de imágenes, un bloque MTP para predicción multi-token y proyecciones de n-gramas con hash (PLE).

La cuantización GSQ-RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño: los expertos enrutados usan Q2_0/Q2_K/Q3_K/Q5_K según capa y proyección, las proyecciones de atención y Gated DeltaNet se almacenan en Q8_0, las claves y valores de atención en BF16 y la cabeza de salida en Q6_K. El artefacto conserva byte a byte los bloques de las 40 capas y la cabeza de salida, y el motor multiplica los bloques in situ. El cabezal de propuesta (proposal head) usa 131.072 filas de la cabeza de salida en sus bloques Q6_K para la decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de alto nivel, con modo de esfuerzo configurable (`xhigh` en las evaluaciones publicadas).
- Razonamiento matemático y científico (AIME25, GPQA-Diamond).
- Generación y resolución de código (LiveCodeBench v6, DeepSWE 1.1).
- Capacidades multimodales de imagen a texto gracias a la torre de visión (pipeline `image-text-to-text`).
- Decodificación especulativa mediante bloque MTP y borradores DFlash2 (OceanZ) para acelerar la inferencia.
- Razonamiento multi-paso y agentes, inferido del rendimiento en DeepSWE 1.1.
- Soporte de tool calling y function calling: no disponible explícitamente en la información.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Asistente multimodal en GPU de consumo**: el modelo puede procesar imágenes y texto en una RTX 4090 gracias a sus 16,98 GiB en Q3_K, lo que permite desplegar un asistente visual local sin depender de la nube.
- **Generación de código en producción**: con un 71,62 en LiveCodeBench v6 y 63,7 en DeepSWE 1.1, es adecuado para pipelines de revisión y generación de código; su naturaleza MoE de 3B activos reduce el coste por token frente a modelos densos de 35B.
- **Razonamiento matemático y científico**: los resultados de 94,33 en AIME25 y 87,37 en GPQA-Diamond lo hacen apto para tutoría, verificación de demostraciones y resolución de problemas técnicos.
- **Agentes autónomos multi-paso**: el rendimiento en DeepSWE 1.1 (63,7) sugiere capacidad para tareas de ingeniería de software con múltiples pasos, integrándose en bucles de agente con decodificación especulativa para reducir latencia.
- **Inferencia local con decodificación especulativa**: el bloque MTP y los borradores DFlash2 permiten acelerar la generación en entornos con presupuesto de VRAM ajustado, útil para prototipado y demos en estaciones de trabajo.
- **Evaluación comparativa de cuantizaciones**: al existir una variante IQ3_S del mismo modelo con idéntico presupuesto de bits, este artefacto sirve para medir el impacto de los tipos escalares frente a los tipos IQ en calidad y velocidad.

## Benchmarks y rendimiento

Resultados de ISTA-DASLab sobre los GGUF, medidos con esfuerzo `xhigh` y tabla de n-gramas BF16:

| Benchmark | GSQ-RCO Q3_K (este) | GSQ-RCO IQ3_S | Original BF16 |
|---|---:|---:|---:|
| AIME25 | 94,33 | 94,33 | 95,33 |
| GPQA-Diamond | 87,37 | 86,20 | 88,72 |
| LiveCodeBench v6 | 71,62 | 72,19 | 70,86 |
| DeepSWE 1.1 | 63,7 | 61,1 | 62,8 |
| Media de los cuatro | 79,26 | 78,46 | 79,44 |

Los errores estándar rondan los 2 puntos en AIME25 y GPQA-Diamond, y DeepSWE 1.1 usa una sola semilla (0,9 puntos por tarea). No se ejecutaron benchmarks de calidad en NInfer. La perplejidad a 40 KB en NInfer es un 0,5 % mayor para este archivo que para IQ3_S. La decodificación es un 7 % más lenta sin borradores y un 2 % más lenta con borradores automáticos respecto a IQ3_S.

## Requisitos de hardware

- **VRAM estimada**: 16,98 GiB para los pesos en Q3_K; con overhead de contexto y buffers de atención, se recomienda al menos 20-24 GB de VRAM.
- **GPU recomendadas**: RTX 4090 (24 GB) es el objetivo declarado por el autor (tag `rtx-4090`); también cabe en A100 40GB, H100 y RTX 3090/4090 con margen ajustado.
- **Cabe en GPU de consumo**: sí, en RTX 4090 y GPUs con 24 GB o más.
- **Opciones de despliegue**: exclusivamente NInfer-all (fork de NInfer, rama `master`), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer original rechaza el archivo.
- **Latencia y throughput**: no disponibles en cifras absolutas; solo se conoce la comparativa relativa de velocidad frente a IQ3_S (7 % más lento sin borradores, 2 % más lento con borradores).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO Q3_K (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, solo NInfer-all |
| Qwen4-35B-A3B GSQ-RCO IQ3_S | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, NInfer-all |
| Qwen4-35B-A3B original BF16 | 35B totales / ~3B activos | no disponible | Apache 2.0 | Safetensors BF16 |

El Q3_K iguala o supera a IQ3_S en GPQA-Diamond y DeepSWE 1.1, con una media de 0,8 puntos superior, a cambio de una decodificación más lenta y una perplejidad ligeramente peor. Frente al BF16 original, la media de los cuatro benchmarks cae solo 0,18 puntos.

## Limitaciones y advertencias

- **Dependencia exclusiva de NInfer-all**: el archivo es rechazado por el NInfer original; requiere el fork `iamwavecut/ninfer-all` y la versión 2026-12-15.1 o posterior.
- **Riesgo de alucinación**: no se han publicado evaluaciones específicas de fidelidad o alucinación; como todo LLM, requiere verificación en producción.
- **Idiomas**: no disponible; no se ha confirmado el soporte multilingüe ni la calidad por idioma.
- **Contexto**: la longitud de contexto no está documentada en la información disponible, lo que impide dimensionar aplicaciones de contexto largo.
- **Licencia**: Apache 2.0 permite uso comercial, pero el artefacto hereda las condiciones del modelo base de Qwen; conviene revisar la licencia del modelo original.
- **Cuantización agresiva**: 3,50 bits por peso con expertos en Q2_0/Q2_K puede degradar tareas sensibles a precisión; los benchmarks muestran una caída mínima, pero el margen de error es de ~2 puntos.
- **Caveat de producción**: el proyecto depende de financiación personal del autor para alquiler de GPU; el mantenimiento del fork no está garantizado a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release 2026-12-15.1: https://github.com/iamwavecut/ninfer-all/tree/2026-12-15.1
- Contacto del autor: https://selit.ski/#contact
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
