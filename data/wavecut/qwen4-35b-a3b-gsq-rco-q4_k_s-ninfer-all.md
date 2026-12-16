# WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token, desarrollado por Qwen y empaquetado en formato GGUF por ISTA-DASLab. Esta ficha concreta corresponde a un artefacto de cuantización GSQ-RCO en Q4_K_S (4,50 bits por peso) publicado por el usuario WaveCut y adaptado exclusivamente al motor de inferencia NInfer-all, un fork de NInfer.

El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA) con 256 expertos enrutados por capa, de los que se activan ocho más un experto compartido, e incluye una torre de visión, una tabla de embeddings de n-gramas con hash y un bloque MTP (multi-token prediction). Por su tamaño y perfil de activación, está pensado para ejecutarse en GPU de consumo de gama alta, como una RTX 5090, manteniendo capacidades de razonamiento, código y entrada multimodal imagen-texto.

El artefacto ocupa 20,99 GiB y solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan. Su relevancia radica en que muestra una cuantización mixta por tensor que conserva casi todo el rendimiento del modelo en BF16 (79,91 de media en cuatro benchmarks frente a 79,44 del original) con un formato optimizado para un motor concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet, 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, torre de visión, bloque MTP, embeddings de n-gramas con hash |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (4,50 bits por peso); cuantización mixta por tensor GSQ-RCO: expertos Q2_K/Q3_K/IQ4_XS/Q4_K, expertos compartidos Q8_0, atención Q8_0/BF16, output head Q6_K, tabla de tokens BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; 20,99 GiB) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos híbrida. De las 40 capas, 30 emplean Gated DeltaNet (un mecanismo de estado recurrente lineal) y 10 usan atención dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan ocho más un experto compartido por token, lo que reduce el coste computacional a unos 3000 millones de parámetros activos. El modelo incorpora además una torre de visión para entradas imagen-texto, un bloque MTP para decodificación especulativa y una tabla de embeddings de n-gramas con hash.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO. Lo que sí se documenta es el proceso de cuantización: GSQ cuantiza cada tensor de forma individual y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño, manteniendo los bloques de las 40 capas y el output head byte a byte. El artefacto incluye un drafter DFlash2 y una cabeza MTP ajustada, y la cabeza de propuesta usa las 131 072 filas más frecuentes del output head en sus bloques Q6_K.

## Capacidades

- Generación de texto y razonamiento, con modo de esfuerzo configurable (`xhigh` en las evaluaciones publicadas).
- Razonamiento matemático y de competición (AIME25, GPQA-Diamond).
- Generación y resolución de código (LiveCodeBench v6, DeepSWE 1.1).
- Entrada multimodal imagen-texto mediante torre de visión (pipeline `image-text-to-text`).
- Decodificación especulativa con bloque MTP y drafter DFlash2 integrado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo mantiene 95,67 en AIME25 en esta cuantización, por lo que es adecuado para resolver problemas de competición y verificar derivaciones paso a paso en un entorno de investigación.
- Generación de código en producción: con 71,81 en LiveCodeBench v6 y 64,6 en DeepSWE 1.1, puede integrarse en pipelines de revisión y generación de parches, aunque requiere el motor NInfer-all.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas, diagramas o páginas escaneadas junto con texto en tareas de extracción y resumen.
- Despliegue local en estación de trabajo con RTX 5090: el artefacto de 20,99 GiB cabe en una GPU de 32 GB y ofrece decodificación especulativa con MTP para reducir latencia.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad frente a BF16 (0,47 puntos de media en los cuatro benchmarks) en estudios de compresión.
- Investigación sobre arquitecturas híbridas: al combinar Gated DeltaNet y atención dispersa, es útil para estudiar el comportamiento de mecanismos recurrentes lineales frente a atención clásica en tareas de contexto largo.
- Asistente de razonamiento con esfuerzo ajustable: el modo `xhigh` permite priorizar calidad en tareas complejas y reducir esfuerzo en consultas simples.

## Benchmarks y rendimiento

| Benchmark | GSQ-RCO Q4_K_S (este) | GSQ-RCO Q3_K | GSQ-RCO IQ3_S | Original BF16 |
|---|---:|---:|---:|---:|
| AIME25 | 95,67 | 94,33 | 94,33 | 95,33 |
| GPQA-Diamond | 87,54 | 87,37 | 86,20 | 88,72 |
| LiveCodeBench v6 | 71,81 | 71,62 | 72,19 | 70,86 |
| DeepSWE 1.1 | 64,6 | 63,7 | 61,1 | 62,8 |
| Media de los cuatro | 79,91 | 79,26 | 78,46 | 79,44 |

Los datos son de ISTA-DASLab, medidos sobre los GGUF con esfuerzo `xhigh` y tabla de n-gramas en BF16. El autor indica errores estándar de unos 2 puntos en AIME25 y GPQA-Diamond y una sola semilla en DeepSWE 1.1, donde cada tarea vale 0,9 puntos. No se ejecutó ningún benchmark de calidad en NInfer. En velocidad, sobre una RTX 5090 D este archivo decodificó un 6 % más lento que UD-IQ4_XS sin drafts y un 4 % más lento con drafts automáticos, con una perplejidad de 40 KB un 0,5 % superior.

## Requisitos de hardware

- VRAM estimada: 20,99 GiB de pesos; con overhead de contexto y buffers se recomienda una GPU de 24 GB o más, siendo 32 GB el objetivo declarado (RTX 5090).
- GPU recomendadas: RTX 5090 o RTX 5090 D (probado por el autor); no hay datos para A100, H100 ni otras.
- GPU de consumo: cabe en RTX 5090 (32 GB); no cabe en GPUs de 16 GB o menos sin offload.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), mediante binarios de sus releases o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo, y no se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos; solo comparativas relativas frente a UD-IQ4_XS (6 % más lento sin drafts, 4 % más lento con drafts automáticos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 4 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GSQ-RCO Q4_K_S (este) | 35B totales / ~3B activos | no disponible | 79,91 | Apache 2.0 | Solo NInfer-all |
| GSQ-RCO Q3_K | 35B / ~3B | no disponible | 79,26 | Apache 2.0 | NInfer-all (16,98 GiB) |
| GSQ-RCO IQ3_S | 35B / ~3B | no disponible | 78,46 | Apache 2.0 | NInfer-all (16,98 GiB) |
| UD-IQ4_XS (Unsloth) | 35B / ~3B | no disponible | no disponible | Apache 2.0 | GGUF estándar (20,15 GiB) |
| Qwen4-35B-A3B BF16 | 35B / ~3B | no disponible | 79,44 | Apache 2.0 | Pesos originales |

## Limitaciones y advertencias

- Dependencia total del motor: el archivo solo funciona en NInfer-all; las builds estándar de NInfer lo rechazan. Se convirtió y verificó con las fuentes del 16 de diciembre de 2026 (commit `2c20ee728d`).
- Licencia Apache 2.0, que permite uso comercial, pero la viabilidad práctica depende de un fork mantenido por un único autor que solicita patrocinio para costear las GPU.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; los benchmarks disponibles se centran en matemáticas, ciencia y código.
- Idiomas soportados no documentados, por lo que no se puede garantizar calidad multilingüe fuera del inglés.
- Longitud de contexto no disponible; las arquitecturas híbridas con Gated DeltaNet pueden comportarse de forma distinta a la atención completa en contextos muy largos.
- Las cifras de benchmarks provienen de ISTA-DASLab y no se replicaron en NInfer; los errores estándar (unos 2 puntos en AIME25 y GPQA-Diamond) hacen que las diferencias entre cuantizaciones sean en parte ruido.
- El rendimiento en velocidad es inferior al de UD-IQ4_XS en la misma GPU (4-6 % más lento) y la perplejidad es un 0,5 % mayor.
- No hay datos sobre soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Q3_K: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all
- Variante IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de conversión: https://github.com/iamwavecut/ninfer-all/commit/2c20ee728d
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Artículos referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649
