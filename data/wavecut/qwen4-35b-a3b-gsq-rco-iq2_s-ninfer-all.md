# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros desarrollado por Qwen, con unos 3.000 millones de parámetros activos por token. Esta ficha describe el artefacto publicado por WaveCut, `Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all`, que es una cuantización de precisión mixta (2,75 bits por peso de media) del GGUF IQ2_S de ISTA-DASLab, empaquetada específicamente para el motor de inferencia NInfer-all, un fork de NInfer mantenido por el propio autor.

El artefacto incluye la torre de visión, el bloque MTP (multi-token prediction) y el borrador DFlash2 de RadixArk, además de una cabecera de propuesta para decodificación especulativa. Su objetivo es permitir la ejecución de un modelo MoE multimodal de 35B en GPUs de consumo con 24 GB de VRAM, como la RTX 3090 o la RTX 4090, a velocidades de decenas de cientos de tokens por segundo.

Es relevante ahora porque combina cuantización agresiva en el rango de 2-3 bits con soporte de visión y decodificación especulativa, y porque el ecosistema de motores de inferencia empieza a divergir entre implementaciones que no son intercambiables: este archivo solo funciona en NInfer-all, no en NInfer estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa con 8 activos más 1 experto compartido, embedding de n-gramas con hash, torre de visión y bloque MTP |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GSQ-RCO con precisión mixta: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S en expertos enrutados; Q4_K, Q5_K, Q6_K, IQ4_XS en capas de atención y DeltaNet; Q8_0 en expertos compartidos; BF16 en proyecciones auxiliares; media de 2,75 bits por peso |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato propietario extendido de NInfer-all v3, con bloques ggml byte a byte) |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B es una transformer MoE híbrida de 40 capas: 30 capas usan Gated DeltaNet (una variante de atención lineal con compuertas) y 10 capas usan atención dispersa QSA. Cada capa MoE contiene 256 expertos enrutados de los que se activan 8 por token, más un experto compartido siempre activo, lo que da lugar a unos 3B de parámetros activos sobre 35B totales. Además incorpora un embedding de n-gramas con hash, un bloque MTP (multi-token prediction) con su cabecera de propuesta y una torre de visión, lo que explica la etiqueta de pipeline `image-text-to-text`.

En cuanto al entrenamiento, la información disponible corresponde únicamente a los artefactos cuantizados, no a la model card del modelo original de Qwen. No hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; todo ello debe consultarse en la model card oficial de Qwen4-35B-A3B.

La innovación destacable de esta ficha es el método de cuantización GSQ-RCO: GSQ cuantiza cada tensor de forma individual y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño global. El artefacto conserva los bloques ggml de cada tensor byte a byte (salvo las matrices de hyper-connection, recuantizadas a Q8_0) y el motor multiplica los bloques in-place, lo que evita descomprimir a un formato intermedio. Los expertos están almacenados en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes.

## Capacidades

- Generación de texto y razonamiento en modelos MoE de gran escala, con un régimen de activación de aproximadamente 3B de parámetros.
- Procesamiento de imágenes y texto (pipeline `image-text-to-text`), gracias a la torre de visión incluida en el artefacto.
- Decodificación especulativa con dos mecanismos: el bloque MTP con cabecera de propuesta (131.072 filas de la cabecera de salida en bloques Q5_K, correspondientes a los tokens más frecuentes) y el borrador DFlash2 de RadixArk.
- Coeficiente de generación elevado por token activo bajo: al activar solo unos 3B de parámetros sobre 35B totales, el modelo es adecuado para inferencia en hardware de consumo siempre que la memoria permita cargar los pesos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Atención de contexto largo mediante las capas QSA y DeltaNet: la longitud máxima de contexto no está especificada en la información disponible.

## Casos de uso

- **Inferencia local de un MoE de 35B en GPU de consumo:** con 15,0 GB de tamaño de repositorio, el artefacto cabe en una RTX 3090 o RTX 4090 de 24 GB y permite ejecutar un modelo de 35B con aproximadamente 3B de parámetros activos en estación de trabajo local. Es el caso de uso principal para el que se publicó.
- **Prototipado de aplicaciones multimodal de visión y lenguaje:** al incluir la torre de visión, permite probar pipelines de descripción de imágenes, extracción de texto de capturas y preguntas sobre imágenes en una sola GPU sin recurrir a servicios en la nube.
- **Generación de texto interactiva con decodificación especulativa:** con el bloque MTP y el borrador DFlash2, el motor produce varios tokens por paso de verificación; en RTX 4090 se reportan 283,5 tok/s sin borradores y 416,4 tok/s con los borradores por defecto, útil en asistentes de chat o autocompletado local.
- **Evaluación de cuantizaciones de precisión ultrabaja:** el artefacto permite comparar el efecto de IQ2_S frente a alternativas como QUASAR IQ2_S midiendo divergencia KL, calidad de generación y velocidad en el mismo motor y hardware.
- **Investigación en arquitecturas híbridas DeltaNet y atención dispersa:** al conservar la estructura completa de capas (30 Gated DeltaNet + 10 QSA) y las matrices de hyper-connection en Q8_0, sirve para estudiar el comportamiento de la atención lineal en comparación con la atención dispersa sobre pesos reales.
- **Banco de pruebas de motores de inferencia (benchmarking de NInfer-all):** el autor ha publicado medidas de velocidad y divergencia KL para varios artefactos; este archivo es un punto de referencia reproducible para validar versiones del motor en RTX 4090, Pascal y Volta.
- **Despliegue en entornos sin acceso a internet:** al ser un GGUF autocontenido de 15,0 GB con licencia Apache 2.0, puede distribuirse internamente en medios físicos o repositorios privados para entornos aislados.

## Benchmarks y rendimiento

La información disponible incluye medidas de velocidad en RTX 4090 y comparaciones de divergencia KL entre cuantizaciones, pero no resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad sin borradores | 283,5 tok/s | NInfer-all, RTX 4090, Qwen4-35B-A3B GSQ-RCO IQ2_S |
| Velocidad con borradores por defecto | 416,4 tok/s | NInfer-all, RTX 4090, Qwen4-35B-A3B GSQ-RCO IQ2_S |
| Velocidad comparada (QUASAR IQ2_S) | 257,5 tok/s sin borradores; 402,4 tok/s con borradores | NInfer-all, RTX 4090 |
| Divergencia KL frente a QUASAR IQ2_S | 11-31% mayor en ocho textos | QUASAR IQ2_S permanece más cerca del modelo original |
| Tamaño del artefacto | 15,0 GB (repositorio); 13,93 GiB el QUASAR IQ2_S equivalente | No disponible el tamaño exacto desplegado en VRAM |
| Precisión media | 2,75 bits por peso | Configuración GSQ-RCO del GGUF base |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 15,0 GB; con el overhead del motor de inferencia, se necesitan aproximadamente 16-18 GB de VRAM para pesos y cachés, aunque la cantidad exacta no se especifica. Cabe en GPUs de 24 GB.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) aparecen explícitamente en las etiquetas y en las medidas de rendimiento. El autor señala imágenes Docker con CUDA 12.9 para Pascal y Volta, lo que indica compatibilidad con GPUs de esas generaciones (por ejemplo, GTX 10xx y V100), aunque sin cifras de rendimiento publicadas.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 3090, RTX 4090 y equivalentes; no se confirma su ajuste en tarjetas de 16 GB.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master` del repositorio `iamwavecut/ninfer-all`), desde el commit `bd95713857` o la release `2026-12-06.2`, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). Los builds estándar de NInfer rechazan este archivo porque la familia del modelo y los formatos `gguf_*` solo existen en NInfer-all. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 283,5 tok/s sin borradores y 416,4 tok/s con borradores por defecto en RTX 4090. No se publican cifras de latencia del primer token ni de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut Qwen4-35B-A3B GSQ-RCO IQ2_S (este artefacto) | 35B totales / ~3B activos | No disponible | 283,5 tok/s sin borradores; 416,4 tok/s con borradores en RTX 4090; KL 11-31% mayor que QUASAR | Apache 2.0 | Solo en NInfer-all |
| WaveCut Qwen4-35B-A3B QUASAR IQ2_S | 35B totales / ~3B activos | No disponible | 257,5 tok/s sin borradores; 402,4 tok/s con borradores en RTX 4090; KL más baja (más fiel al modelo original); 13,93 GiB | Apache 2.0 | Solo en NInfer-all |
| ISTA-DASLab Qwen4-35B-A3B GSQ-RCO-GGUF | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | GGUF cuantizado en formato estándar, base de este artefacto |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |

## Limitaciones y advertencias

- **Compatibilidad de motor estricta:** el archivo solo funciona en NInfer-all desde el commit `bd95713857`. NInfer estándar lo rechaza. Esto limita el despliegue a una implementación no oficial y menos probada que llama.cpp, vLLM u Ollama.
- **Pérdida de calidad por cuantización:** la media de 2,75 bits por peso y el uso extensivo de tipos IQ1_S e IQ1_M en capas concretas implican una degradación frente al modelo original. El autor indica que su divergencia KL es un 11-31% mayor que la de QUASAR IQ2_S en ocho textos de comparación.
- **Actualización del bloque MTP:** el 7 de diciembre de 2026 se sustituyó el bloque MTP por los pesos publicados por Qwen; los archivos descargados antes deben descargarse de nuevo. Además, como el identificador del artefacto es nuevo, la caché de contexto en disco y los perfiles de expertos anteriores no son reutilizables.
- **Sesgos y alucinación:** no hay información publicada en este artefacto sobre sesgos, fiabilidad factual o tasas de alucinación. La cuantización agresiva puede aumentar los errores de generación respecto a los pesos en BF16.
- **Idiomas:** no se especifica la cobertura de idiomas en la información disponible; de la model card del modelo original pueden venderse capacidades multilingües, pero no están documentadas aquí.
- **Longitud de contexto:** no se especifica la ventana máxima de contexto soportada por el artefacto ni la configuración de caché.
- **Torre de visión incluida pero sin resultados publicados:** aunque el pipeline declarado es `image-text-to-text`, no se documentan métricas de calidad en visión.
- **Licencia:** Apache 2.0 según la model card, lo que permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y las condiciones de NInfer-all para uso en producción.
- **Sostenibilidad del proyecto:** el autor depende de financiación externa para los alquileres de GPU y solicita patrocinadores; el soporte continuado de NInfer-all no está garantizado.
- **No hay validación independiente:** las únicas medidas de rendimiento son las publicadas por el propio autor.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualización del bloque MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Alternativa QUASAR IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork utilizado): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit requerido: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Documentación de validación (comparación QUASAR): https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#quasar-iq2_s
- Premio y arxiv referenciados en las etiquetas (no detectados): https://arxiv.org/abs/2604.18556 y https://arxiv.org/abs/2605.00649
- Contacto del autor para patrocinio: https://selit.ski/#contact
