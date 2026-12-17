# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all

## Resumen

Artefacto cuantizado en formato GGUF del modelo Qwen4-35B-A3B, un mixture of experts de 35.000 millones de parametros totales y unos 3.000 millones activos por token, publicado por el autor WaveCut sobre el GGUF de ISTA-DASLab. La cuantizacion combina GSQ (quantizacion por tensor) y RCO (asignacion del tipo ggml a cada tensor bajo un presupuesto de tamano), con un peso medio de 2,75 bits por parametro en el tipo IQ2_S.

El modelo base emplea una arquitectura hibrida: 40 capas, de las cuales 30 son Gated DeltaNet y 10 son atencion dispersa (QSA), con 256 expertos enrutados por capa (8 activos mas un experto compartido), un tower de vision, un bloque MTP y un embedding de n-gramas con hash. El artefacto esta disenado para ejecutarse exclusivamente en NInfer-all, el fork de NInfer mantenido por el propio autor, e incluye el tower de vision, el bloque MTP con su cabeza de propuesta y el drafter DFlash2 de RadixArk.

Su relevancia practica reside en que permite ejecutar un MoE de 35B con capacidades multimodales y decodificacion especulativa en una GPU consumer de 24 GB (el autor cita RTX 3090 en las etiquetas), a costa de una dependencia fuerte de un runtime no estandar y de una cuantizacion muy agresiva (IQ1_S a IQ3_S en los expertos) que degrada la precision numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 40 capas (30 Gated DeltaNet, 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, bloque MTP, tower de vision, embedding de n-gramas (PLE) con hash |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Peso medio de 2,75 bits; expertos enrutados en IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S; expertos compartidos Q8_0; atencion QSA: query IQ4_XS/Q4_K/Q5_K, output IQ4_XS/Q4_K/Q5_K/Q6_K, key/value BF16; Gated DeltaNet: query-key-value-gate IQ4_XS/Q4_K/Q5_K, output IQ4_XS/Q4_K/Q5_K, proyecciones a/b BF16; cabeza de salida Q5_K; tabla de tokens BF16; routers BF16; proyecciones de hiperconexion Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `ninfer`, artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture of experts de 35B parametros repartidos en 40 capas. Treinta de ellas usan Gated DeltaNet (una arquitectura de atencion lineal con estado recurrente) y diez usan atencion dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token junto a un experto compartido, lo que reduce el coste de inferencia a unos 3B parametros activos. Ademas, el modelo incorpora un embedding de n-gramas con hash (PLE), un tower de vision para entrada imagen-texto y un bloque MTP (multi-token prediction) con cabeza de propuesta, que habilita decodificacion especulativa.

La cuantizacion GSQ-RCO asigna a cada tensor un tipo ggml concreto bajo un presupuesto de tamano, y el artefacto conserva los bloques ggml byte a byte (salvo las matrices de hiperconexion, recomputadas a Q8_0). Los expertos se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes. Los routers se conservan en BF16 (los valores F32 del GGUF original son exactos en BF16). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento con unos 3B parametros activos por token.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias al tower de vision incluido en el artefacto.
- Decodificacion especulativa mediante el bloque MTP y su cabeza de propuesta (131.072 filas de la cabeza de salida en Q5_K) junto al drafter DFlash2 de RadixArk.
- Capacidad de atencion de largo alcance parcialmente cubierta por las 30 capas Gated DeltaNet, de estado recurrente.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU consumer: el artefacto esta pensado para ejecutarse en una RTX 3090 (24 GB), lo que permite desplegar un MoE de 35B con vision en un equipo de escritorio mediante NInfer-all.
- Generacion de codigo asistida en local: con unos 3B parametros activos por token y decodificacion especulativa via MTP, el coste por token es bajo para un modelo de esta familia, adecuado para autocompletado y refactorizacion en entornos sin acceso a la nube.
- Analisis de imagenes y documentos tecnicos: el tower de vision permite pasar capturas, diagramas o paginas escaneadas junto a una pregunta en texto, algo util para soporte tecnico o extraccion de informacion.
- Prototipado de agentes con decodificacion especulativa: el bloque MTP y el drafter DFlash2 permiten generar varios tokens por paso, reduciendo la latencia en bucles de razonamiento multi-paso.
- Evaluacion de cuantizaciones extremas: el artefacto sirve como referencia para medir la perdida de calidad de IQ1_S/IQ2_XXS/IQ2_S frente a cuantizaciones mayores en un MoE con expertos enrutados.
- Servicio de chat multimodal en un unico nodo: al caber en 24 GB, puede desplegarse como backend de un asistente con entrada de imagen y contexto conversacional sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 44,4 GB en disco, pero el peso medio de 2,75 bits por parametro sobre 35B situa el modelo en torno a 12 GB de pesos; con overhead de contexto y vision, encaja en 24 GB.
- GPU recomendadas: RTX 3090 (etiqueta explicita del autor); no se indican otras.
- GPU consumer: si, en tarjetas de 24 GB o superiores.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde sus releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el archivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face, GGUF |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face, solo NInfer-all |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime: el archivo solo funciona en NInfer-all; las builds estandar de NInfer lo rechazan y no hay soporte en llama.cpp, vLLM, Ollama ni TGI segun la model card.
- Cuantizacion muy agresiva: los expertos enrutados usan tipos IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S, con un peso medio de 2,75 bits, lo que previsiblemente degrada la calidad frente al modelo original.
- Actualizacion del bloque MTP: el 7 de diciembre de 2026 se sustituyeron los pesos del bloque MTP; las descargas anteriores contienen la version antigua y deben repetirse. Ademas, el identificador del artefacto cambio, por lo que las caches de contexto en disco y los perfiles de expertos previos dejan de ser validos.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el artefacto cuantizado deben verificarse por separado.
- El autor solicita patrocinio para costear las GPU de pruebas, lo que indica un mantenimiento dependiente de financiacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de soporte: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit del bloque MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
