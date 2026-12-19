# WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all es un artefacto cuantizado en formato GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen. Esta version concreta la publica el usuario WaveCut como build de cuantizacion GSQ-RCO (Q4_K_S, 4,50 bits por peso) generada especificamente para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor.

El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atencion dispersa QSA), 256 expertos enrutados por capa con 8 activos mas un experto compartido, un modulo de embedding de n-gramas con hash, una torre de vision y un bloque MTP (multi-token prediction). El pipeline declarado es image-text-to-text, por lo que cubre tanto texto como imagenes. Su relevancia practica radica en que permite ejecutar un modelo MoE multimodal de 35B en una unica GPU de consumo (se menciona una RTX 5090 D) con un peso de archivo de 20,99 GiB, a costa de depender de un motor de inferencia no estandar.

La ficha se basa unicamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa (8 activos + 1 compartido), embedding de n-gramas con hash, torre de vision, bloque MTP |
| Parametros totales | 35B (aproximadamente) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S (4,50 bits por peso) como build principal; el repo base ISTA-DASLab ofrece tambien Q3_K, IQ3_S y UD-IQ4_XS (este ultimo de Unsloth) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `ninfer`, artefacto NInfer v3) |

Detalle de la representacion interna de pesos en este artefacto:

| Componente | Representacion |
|---|---|
| Expertos enrutados (40 capas x 256) | Bloques GGUF propios, un tipo por capa y proyeccion: gate y up Q2_K en 1 capa, Q3_K en 4, IQ4_XS en 32, Q4_K en 3; down IQ4_XS en 27, Q4_K en 13 |
| Expertos compartidos | Q8_0 |
| 10 capas de atencion dispersa (QSA) | Query y output Q8_0; key y value BF16; indexer BF16 |
| 30 capas Gated DeltaNet | Query-key-value-gate y output Q8_0; proyecciones a y b BF16 |
| Cabecera de salida y tabla de tokens | Q6_K y BF16 |
| Cabecera de propuesta (drafter) | 131.072 filas de la cabecera de salida en bloques Q6_K |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 40 capas que alterna dos mecanismos de atencion: 30 capas de Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 capas de atencion dispersa denominada QSA. Cada capa enruta cada token hacia 8 de sus 256 expertos, a los que se suma un experto compartido, lo que da lugar a unos 3B de parametros activos. Incorpora ademas un embedding de n-gramas con hash, una torre de vision (de ahi el pipeline image-text-to-text) y un bloque MTP para prediccion multi-token, que en este artefacto se aprovecha como cabecera de propuesta para decodificacion especulativa.

La cuantizacion GSQ-RCO es el rasgo tecnico diferenciador de esta publicacion: GSQ cuantiza cada tensor de forma individual y RCO asigna a cada tensor su tipo ggml bajo una restriccion de presupuesto de tamano. El artefacto conserva byte a byte los bloques de las 40 capas y la cabecera de salida, y el motor multiplica los bloques in situ. Se desconoce el detalle del entrenamiento original de Qwen4-35B-A3B (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que no aparece en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de nivel alto, segun los benchmarks reportados (AIME25, GPQA-Diamond).
- Generacion de codigo y resolucion de tareas de ingenieria de software (LiveCodeBench v6, DeepSWE 1.1).
- Capacidades multimodales de imagen a texto: el pipeline declarado es image-text-to-text y el modelo incluye torre de vision.
- Decodificacion especulativa mediante cabecera MTP afinada y drafter DFlash2 incluidos en el artefacto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con esfuerzo configurable: la model card menciona evaluaciones en esfuerzo `xhigh`, lo que sugiere niveles de esfuerzo de razonamiento, aunque no se detalla el mecanismo.

## Casos de uso

- Inferencia local en GPU de consumo: con 20,99 GiB de archivo y unos 3B de parametros activos, el modelo cabe en una RTX 5090 (32 GB) y permite ejecutar un MoE de 35B con calidad cercana al BF16 en un equipo de escritorio. La model card reporta pruebas en una RTX 5090 D.
- Analisis de imagenes y documentos: al incluir torre de vision y pipeline image-text-to-text, puede usarse para describir imagenes, extraer informacion de capturas o responder preguntas sobre contenido visual combinado con texto.
- Razonamiento matematico y cientifico asistido: los resultados en AIME25 (95,67) y GPQA-Diamond (87,54) lo hacen adecuado para tutoria o resolucion de problemas de nivel avanzado en local, con esfuerzo `xhigh`.
- Generacion y revision de codigo: los 71,81 puntos en LiveCodeBench v6 y 64,6 en DeepSWE 1.1 lo sitúan como candidato para asistencia de programacion y tareas de reparacion de software, siempre que el motor NInfer-all soporte el flujo.
- Decodificacion especulativa de baja latencia: el artefacto incluye cabecera MTP afinada y drafter DFlash2, pensados para acelerar la generacion en entornos con poca VRAM donde no cabe un modelo mayor.
- Experimentacion en investigacion de cuantizacion: al ser un build GSQ-RCO con evaluaciones publicadas frente a Q3_K, IQ3_S y BF16, sirve para estudiar el compromiso entre tamano, perplejidad y rendimiento en MoE hibridos.

## Benchmarks y rendimiento

Los datos proceden de ISTA-DASLab, medidos sobre los GGUF en esfuerzo `xhigh` con la tabla de n-gramas en BF16. La model card advierte de errores estandar de unos 2 puntos en AIME25 y GPQA-Diamond y de una sola semilla en DeepSWE 1.1 (cada tarea vale 0,9 puntos). No se ejecuto ningun benchmark de calidad en NInfer.

| Benchmark | GSQ-RCO Q4_K_S (este archivo) | GSQ-RCO Q3_K | GSQ-RCO IQ3_S | Original BF16 |
|---|---:|---:|---:|---:|
| AIME25 | 95,67 | 94,33 | 94,33 | 95,33 |
| GPQA-Diamond | 87,54 | 87,37 | 86,20 | 88,72 |
| LiveCodeBench v6 | 71,81 | 71,62 | 72,19 | 70,86 |
| DeepSWE 1.1 | 64,6 | 63,7 | 61,1 | 62,8 |
| Media de los cuatro | 79,91 | 79,26 | 78,46 | 79,44 |

Datos de velocidad y perplejidad reportados en la model card: en una RTX 5090 D, este archivo decodifico un 6 % mas lento que UD-IQ4_XS sin borradores y un 4 % mas lento con borradores automaticos; su perplejidad de 40 KB fue un 0,5 % mayor.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 20,99 GiB, por lo que se necesita algo mas de 21 GB de VRAM para los pesos, mas overhead de contexto y estado de las capas recurrentes; no se detalla el consumo total.
- GPU recomendadas: la model card menciona pruebas en RTX 5090 D (32 GB). No se indican otras GPU probadas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090/4090/5090) segun el margen de contexto; no hay datos para tarjetas de 16 GB.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama `master`), disponible en GitHub releases o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer original rechaza este archivo porque la familia de modelo y los formatos `gguf_*` solo existen en el fork. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras absolutas; solo se reportan comparativas relativas frente a UD-IQ4_XS (6 % y 4 % mas lento segun borradores).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GSQ-RCO Q4_K_S (este archivo) | 35B totales / ~3B activos | No disponible | Media de 79,91 en los cuatro benchmarks | Apache 2.0 | Solo NInfer-all |
| GSQ-RCO Q3_K | 35B / ~3B | No disponible | Media de 79,26 | Apache 2.0 | NInfer-all, 16,98 GiB |
| GSQ-RCO IQ3_S | 35B / ~3B | No disponible | Media de 78,46 | Apache 2.0 | NInfer-all, 16,98 GiB |
| UD-IQ4_XS (Unsloth) | 35B / ~3B | No disponible | No disponible; perplejidad 0,5 % menor y 4-6 % mas rapido que este archivo | Apache 2.0 | NInfer-all, 20,15 GiB |
| Qwen4-35B-A3B BF16 original | 35B / ~3B | No disponible | Media de 79,44 | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Dependencia de motor: el archivo solo funciona en NInfer-all; el NInfer upstream lo rechaza. Esto limita la portabilidad y ata el despliegue a un fork mantenido por una sola persona que, segun la model card, busca patrocinio para costear las GPU.
- Sin benchmarks ejecutados en NInfer: las puntuaciones provienen de ISTA-DASLab sobre los GGUF, no de este runtime; el rendimiento real en NInfer-all no esta medido en calidad.
- Ruido estadistico: errores estandar de unos 2 puntos en AIME25 y GPQA-Diamond y una unica semilla en DeepSWE 1.1; la diferencia de 0,65 puntos frente a Q3_K esta dentro del ruido, por lo que el mayor tamano no garantiza mejora medible.
- Perdida de calidad por cuantizacion: 4,50 bits por peso implican degradacion frente al BF16, con perplejidad ligeramente superior a UD-IQ4_XS.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan evaluaciones de fiabilidad ni de tasas de alucinacion.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los artefactos derivados deben conservar los avisos correspondientes; no se detallan restricciones adicionales.
- El artefacto se convirtio y verifico con las fuentes del 16 de diciembre de 2026 (commit `2c20ee728d`); versiones posteriores del motor podrian requerir reconversion.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q4_K_S-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Q3_K: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-Q3_K-NInfer-all
- Build IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
- Build UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- NInfer-all (fork del motor): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de conversion: https://github.com/iamwavecut/ninfer-all/commit/2c20ee728d
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Articulos referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no se dispone de sus titulos en la informacion proporcionada)
