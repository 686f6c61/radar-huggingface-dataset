# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros desarrollado por Qwen, con aproximadamente 3.000 millones de parámetros activos por token. Esta ficha corresponde a una cuantización extrema de solo 2,75 bits por peso (IQ2_S, 15,0 GB de repositorio) producida por el autor WaveCut sobre la base GGUF GSQ-RCO de ISTA-DASLab, empaquetada como artefacto v3 para NInfer-all, el fork de NInfer mantenido por el propio autor.

El interés practico de esta variante es que comprime un MoE de 35B con torre de visión y cabecera MTP hasta un tamano que cabe en GPUs de consumo de 24 GB (el autor cita expresamente la RTX 3090 y la RTX 4090), manteniendo los bloques ggml originales byte a byte en todos los tensores salvo las matrices de hiper-conexión, recuantizadas a Q8_0. Incluye la torre de visión, el bloque MTP con cabecera de propuesta y el borrador DFlash2 de RadixArk, lo que permite decodificación especulativa sin ficheros adicionales.

Es relevante ahora porque el autor publica comparativas de velocidad y divergencia KL frente a una cuantización QUASAR IQ2_S del mismo tamano, y porque el artefacto exige un motor fuera del upstream: NInfer estándar rechaza el fichero. No hay información disponible sobre idiomas soportados, benchmarks de calidad ni longitudes de contexto certificadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet y 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos por token más un experto compartido; embedding de n-gramas con hash, torre de visión y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S global (~2,75 bits por peso); por tensor: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 y BF16 según componente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (en el repositorio de aquesta cuantización) |
| Formato de pesos | GGUF dentro del motor NInfer v3 (librería ninfer); 15,0 GB de repositorio |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B combina 30 capas Gated DeltaNet con 10 capas de atención dispersa (QSA). Cada capa MoE contiene 256 expertos enrutados, de los que se activan 8 por token más un experto compartido, y el modelo incorpora un embedding de n-gramas con hash, una torre de visión y un bloque MTP (multi-token prediction). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La especificidad de este artefacto reside en la cuantización. GSQ cuantiza cada tensor individualmente y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamano global. Los expertos enrutados se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes, y el motor multiplica los bloques en sitio sin descomprimirlos. Los expertos compartidos quedan en Q8_0, las claves y valores de la atención QSA y las proyecciones a y b de Gated DeltaNet en BF16, y las matrices de hiper-conexión se recuantizan a Q8_0. Como innovación de inferencia, el fichero incluye la cabecera de propuesta (131.072 filas de la cabecera de salida en Q5_K) y el borrador DFlash2, que habilitan decodificación especulativa; el autor informa de 283,5 tok/s sin borradores y 416,4 tok/s con los borradores por defecto en una RTX 4090.

## Capacidades

- Generación de texto y razonamiento multi-turno, con el pipeline declarado como image-text-to-text.
- Procesamiento de imágenes mediante la torre de visión incluida en el fichero GGUF.
- Decodificación especulativa nativa: bloque MTP con cabecera de propuesta y borrador DFlash2 embebidos.
- Atención dispersa (QSA) y capas DeltaNet híbridas, orientadas a secuencias largas.
- No hay información disponible sobre soporte de tool calling, function calling, modo agente o capacidades de audio.
- Capacidades multilingües: no disponible (el campo de idiomas del repositorio figura vacío).

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 24 GB: la cuantización a 2,75 bits cabe en una RTX 3090 o RTX 4090, lo que permite ejecutar un MoE de 35B en hardware de consumo sin servidor dedicado.
- Decodificación especulativa en baja latencia: al incluir el bloque MTP y el borrador DFlash2 en el mismo fichero, se puede activar la generación con borradores para pasar de 283,5 a 416,4 tok/s en RTX 4090, útil en asistentes interactivos de escritorio.
- Prototipado de aplicaciones multimodales (image-text-to-text): la torre de visión integrada permite describir o responder preguntas sobre imágenes sin cargar un segundo modelo.
- Evaluación de técnicas de cuantización extrema: el artefacto y su comparativa de divergencia KL frente a QUASAR IQ2_S sirven para reproducir estudios de degradación de calidad en MoE cuantizados a 2 bits.
- Contextos de memoria limitada con muchas peticiones simultáneas: los ~3B parámetros activos reducen el coste por token frente a un modelo denso de 35B, y el almacenamiento expert-major facilita el streaming de expertos desde CPU o disco mediante el motor NInfer-all.
- Experimentación con atención dispersa sobre documentos largo: las 10 capas QSA permiten probar patrones de atención dispersa en tareas de recuperación de información dentro de documentos extensos.
- Uso interno en empresas con requisito de despliegue on-premise: la licencia Apache 2.0 del artefacto permite uso comercial sin restricciones de contribución, siempre que se asuma la dependencia de un fork no estándar del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares en la model card). Únicamente el autor aporta mediciones propias de divergencia KL y velocidad de decodificación:

| Metrica | Este artefacto (GSQ-RCO IQ2_S) | QUASAR IQ2_S | Contexto |
|---|---|---|---|
| Divergencia KL media | Referencia | 11-31 % menor en 8 textos | Cuanto menor, mejor |
| Decodificación sin borradores (RTX 4090) | 283,5 tok/s | 257,5 tok/s | Valores del autor |
| Decodificación con borradores por defecto (RTX 4090) | 416,4 tok/s | 402,4 tok/s | Valores del autor |
| Tamano del repositorio | 15,0 GB (2,75 bits/peso) | 13,93 GiB | - |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 15,0 GB; con caché KV, índice y estados DeltaNet, el objetivo declarado es una GPU de 24 GB, que es plausible pero no certifica el autor.
- GPU recomendadas: RTX 3090 y RTX 4090 son las citadas por el autor; el despliegue previsto es NInfer-all, no node.js ni motores alternativos.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más; no hay datos para tarjetas de 16 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all, desde los releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). NInfer estándar, llama.cpp, vLLM, Ollama o TGI no están soportados según la model card.
- Latencia y throughput: 283,5 tok/s sin borradores y 416,4 tok/s con los borradores por defecto en RTX 4090, medidos por el autor; el rendimiento en otras GPU es no disponible.
- Requisito de versión: NInfer-all a partir del commit `bd95713857`, release 2026-12-06.2; la caché de contexto en disco y los perfiles de expertos previos se invalidan con este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO IQ2_S (NInfer-all, este artefacto) | 35B (3B activos) | no disponible | 283,5 / 416,4 tok/s en RTX 4090; KL de referencia | Apache 2.0 | Hugging Face; requiere NInfer-all |
| Qwen4-35B-A3B QUASAR IQ2_S (NInfer-all, WaveCut) | 35B (3B activos) | no disponible | 257,5 / 402,4 tok/s; KL 11-31 % menor en 8 textos | no disponible | Hugging Face; requiere NInfer-all |
| Qwen4-35B-A3B GSQ-RCO GGUF (ISTA-DASLab, base) | 35B (3B activos) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B original (Qwen) | 35B (3B activos) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Dependencia de un motor no estándar: los builds oficiales de NInfer rechazan este fichero; si el autor deja de mantener el fork, el artefacto puede quedar inutilizable.
- Cuantización a 2,75 bits por peso (IQ2_S), con expertos en IQ1_S en varias proyecciones: la degradación frente al modelo original es previsible y el autor reconoce mayor divergencia que QUASAR IQ2_S (11-31 % en ocho textos). Riesgo de alucinación y de errores de razonamiento superior al de cuantizaciones de 4 bits o más.
- Bloque MTP actualizado el 7 de diciembre de 2026: los ficheros descargados antes contienen la versión antigua; conviene descargar de nuevo y asumir que las cachés de contexto en disco y los perfiles de expertos anteriores se reinician.
- Licencia: el artefacto declara Apache 2.0, pero no hay información disponible sobre la licencia del modelo base Qwen4-35B-A3B ni del GGUF de ISTA-DASLab; verificar antes de uso comercial.
- Idiomas soportados no disponibles: no se puede asumir calidad equilibrada en castellano.
- Longitud de contexto no disponible: las 30 capas DeltaNet y las 10 QSA sugieren soporte de secuencias largas, pero no hay cifra publicada que se pueda validar.
- Sin soporte de tool calling, function calling ni agentes documentado en la model card.
- Se recomienda validar la calidad con evaluaciones propias antes de producción, dado que no hay benchmarks de calidad publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer (motor en el que se basa el fork): https://github.com/Neroued/ninfer
- NInfer-all (fork necesario): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Commit `bd95713857`: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Commit del bloque MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Comparativa con QUASAR IQ2_S: https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#quasar-iq2_s
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Papers citados en los tags: arxiv.org/abs/2604.18556 y arxiv.org/abs/2605.00649 (referencias incluidas por el autor; no se ha verificado su contenido)
