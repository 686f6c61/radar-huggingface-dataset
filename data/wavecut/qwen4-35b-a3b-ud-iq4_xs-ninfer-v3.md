# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 es un artefacto cuantizado en formato GGUF de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, publicado por el usuario WaveCut para su motor de inferencia NInfer-all (un fork de NInfer). El modelo base es la version Unsloth Dynamic UD-IQ4_XS de Qwen4-35B-A3B, con pesos mixtos por tensor: IQ4_XS y Q4_K en los expertos enrutados, Q8_0 en expertos compartidos y proyecciones de atencion dispersa, Q5_K en las capas Gated DeltaNet, y BF16/FP32 en routers, normas y controles.

El artefacto incluye la torre de vision en BF16 (0.9 GB), un bloque MTP (multi-token prediction) actualizado el 7 de diciembre de 2026 con pesos de Qwen, y una cabeza de propuesta de 131.072 filas que acelera la decodificacion especulativa. Es relevante porque permite ejecutar un MoE de 35B con vision y decodificacion especulativa en GPUs de consumo como la RTX 3090, aunque con la restriccion importante de que solo funciona en NInfer-all (las builds estandar de NInfer rechazan el archivo).

El repositorio ocupa 43,3 GB, tiene licencia Apache 2.0 y acumula 114.376 descargas y 14 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, torre de vision, bloque MTP, embedding de n-gramas con hash |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q5_K (QKV y gate de GDN, token table, matrices MTP), Q6_K (output head, token table), Q8_0 (expertos compartidos, proyecciones QSA, salida GDN, hiperconexiones), BF16 (routers, indexer, torre de vision), FP32 (controles GDN) |
| Idiomas soportados | no disponible (la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere soporte multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, con bloques ggml preservados byte a byte) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas: 30 capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 capas de atencion dispersa QSA (Query Sparse Attention). Cada capa contiene 256 expertos enrutados, de los cuales 8 mas un experto compartido se activan por token, lo que da unos 3.000 millones de parametros activos sobre 35.000 millones totales. Incluye un embedding de n-gramas con hash, una torre de vision para entrada image-text-to-text y un bloque MTP (multi-token prediction) que actua como cabeza de borrador para decodificacion especulativa.

El artefacto de WaveCut no reentrena el modelo: preserva los bloques ggml del GGUF de Unsloth byte a byte, con la excepcion de las 80 matrices de hiperconexion "up" (atencion y MLP de las 40 capas), que se recuantizan de Q6_K a Q8_0 con el redondeo de referencia de ggml. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia (commit e45bb952), tomados del GGUF de Unsloth en la revision 400b9113. La cabeza de propuesta contiene 131.072 filas de la output head en bloques Q6_K, seleccionadas por frecuencia en el corpus de ranking del repositorio. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B activos, lo que reduce el coste computacional por token.
- Entrada multimodal image-text-to-text mediante la torre de vision incluida en BF16 (0.9 GB), con preprocesadores de imagen y video.
- Decodificacion especulativa nativa mediante el bloque MTP y la cabeza de propuesta de 131.072 filas, que verifica cada borrador contra la output head completa.
- Capacidades multilingues: la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que indica cobertura al menos de ingles y ruso; el resto de idiomas no esta documentado.
- Arquitectura hibrida con atencion lineal (Gated DeltaNet) que reduce el coste de contexto largo frente a atencion cuadratica pura.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en RTX 3090: el artefacto esta etiquetado explicitamente para RTX 3090 y usa cuantizacion IQ4_XS/Q4_K en los expertos para reducir el peso a ~20 GB, permitiendo ejecutar un MoE de 35B en una GPU de 24 GB con el motor NInfer-all.
- Asistente multimodal de escritorio: la torre de vision en BF16 permite procesar imagenes y video junto con texto en un flujo image-text-to-text, adecuado para herramientas de analisis de capturas, documentos escaneados o fotogramas de video.
- Generacion de texto acelerada con decodificacion especulativa: el bloque MTP y la cabeza de propuesta de 131.072 filas permiten generar varios tokens por paso de verificacion, reduciendo la latencia en tareas de generacion larga como resumenes o redaccion.
- Procesamiento de contexto largo con atencion lineal: las 30 capas Gated DeltaNet mantienen un estado recurrente que evita el coste cuadratico de la atencion completa, util para conversaciones multi-turno extensas o analisis de documentos largos (la longitud exacta de contexto no esta documentada).
- Experimentacion con MoE y cuantizacion mixta: el artefacto preserva bloques ggml por tensor y documenta la recuantizacion de hiperconexiones, lo que lo convierte en una referencia para investigadores que estudian el impacto de la precision mixta en MoE.
- Despliegue en contenedor Docker: la imagen ghcr.io/iamwavecut/ninfer-all permite ejecutar el modelo en entornos reproducibles sin compilar el motor, adecuado para pipelines de evaluacion o demos internas.
- Evaluacion de decodificacion especulativa: la documentacion detalla que la output head completa verifica cada borrador del MTP, lo que permite medir tasas de aceptacion y throughput en distintas cargas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 43,3 GB, pero la cuantizacion mixta (IQ4_XS/Q4_K en expertos, Q8_0/Q5_K en el resto) sugiere un peso en memoria de aproximadamente 20-25 GB para los pesos del modelo, mas la torre de vision (0.9 GB) y la cache de contexto. La cifra exacta no esta disponible.
- GPU recomendadas: RTX 3090 (etiqueta explicita del autor, 24 GB de VRAM); GPUs de 24 GB o mas en general. No se documentan recomendaciones para A100, H100 u otras.
- Cabe en consumer GPU: si, en RTX 3090 y GPUs con 24 GB o mas, segun la etiqueta rtx-3090 del repositorio.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), desde el commit e626020593 o posterior, o mediante la imagen Docker ghcr.io/iamwavecut/ninfer-all. Las builds estandar de NInfer rechazan el archivo porque la familia de modelos y los formatos gguf_* solo existen en NInfer-all. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El bloque MTP y la cabeza de propuesta estan disenados para acelerar la decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Motor soportado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 (este) | 35B MoE | ~3B | no disponible | Apache 2.0 | NInfer-all exclusivamente |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B MoE | ~3B | no disponible | Apache 2.0 | llama.cpp y derivados |
| Qwen/Qwen4-35B-A3B (original) | 35B MoE | ~3B | no disponible | Apache 2.0 | Transformers, vLLM, TGI |

La diferencia clave frente al GGUF de Unsloth es el formato de artefacto NInfer v3 con bloques ggml preservados y el bloque MTP actualizado, a cambio de perder compatibilidad con llama.cpp y otros motores. Frente al modelo original de Qwen, este artefacto anade la cuantizacion mixta y la cabeza de propuesta reducida. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all (fork de iamwavecut/ninfer). Las builds estandar de NInfer lo rechazan y no hay soporte para llama.cpp, vLLM, Ollama ni TGI.
- Requiere una revision concreta del motor: NInfer-all desde el commit e626020593 o posterior. Versiones anteriores no cargaran el modelo.
- El bloque MTP se actualizo el 7 de diciembre de 2026; los archivos descargados antes contienen el bloque antiguo y deben volver a descargarse. El identificador del artefacto es nuevo, por lo que las cache de contexto en disco y los perfiles de expertos grabados con el archivo anterior se invalidan.
- La recuantizacion de las 80 matrices de hiperconexion "up" de Q6_K a Q8_0 introduce una diferencia respecto al GGUF original, aunque el autor indica que el texto sin borradores es identico.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben conservar los avisos de licencia correspondientes.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un modelo de lenguaje generativo, aplica el riesgo habitual.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Longitud de contexto e idiomas soportados: no documentados en la ficha; solo se confirma cobertura de ingles y ruso parcial via la cabeza de propuesta.
- El autor solicita patrocinio para costear alquileres de GPU, lo que puede afectar a la continuidad del mantenimiento del motor NInfer-all.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Motor NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit requerido de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
