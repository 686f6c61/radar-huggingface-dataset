# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo mixture of experts (MoE) desarrollado por Qwen, con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Este repositorio, publicado por el usuario WaveCut, no contiene el modelo original sino un artefacto cuantizado de tipo GGUF en formato NInfer v3 derivado de la cuantizacion dinamica UD-IQ1_S de Unsloth, pensado para ejecutarse exclusivamente en NInfer-all, un fork del motor de inferencia NInfer.

El artefacto combina pesos cuantizados de forma agresiva (IQ1_S, IQ1_M, IQ2_XXS y IQ2_XS en los expertos enrutados; Q4_K y Q8_0 en atencion y Gated DeltaNet) para reducir la huella de memoria hasta unos 10,9 GB, lo que permite ejecutar un modelo MoE de 35B en GPU de consumo como la RTX 3090 o la RTX A6000. Incluye ademas el tower de vision en BF16 y el bloque MTP (multi-token prediction) actualizado el 7 de diciembre de 2026, lo que habilita decodificacion especulativa con borradores de prediccion de tokens.

Su relevancia radica en que demuestra hasta donde se puede comprimir un MoE multimodal moderno sin abandonar la precision dinamica por tensor, a costa de depender de un motor de inferencia no oficial y no compatible con builds estandar de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion sparse QSA), 256 expertos enrutados por capa |
| Parametros totales | 35.000 millones (aproximado, segun denominacion del modelo) |
| Parametros activos | unos 3.000 millones (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, IQ4_NL, BF16, FP32 (por tensor) |
| Idiomas soportados | no disponible (el head de propuestas incluye 1.024 tokens rusos frecuentes en su corpus de ranking) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3), vision tower en mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con mezcla de expertos: 40 capas de las cuales 30 usan Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 usan atencion sparse (QSA). Cada capa contiene 256 expertos enrutados, de los que se activan 8 mas un experto compartido por token, lo que da un ratio de activacion cercano al 9 % y explica el coste computacional reducido frente a un denso de 35B. Ademas incorpora un hashed n-gram embedding, un tower de vision para entrada image-text-to-text y un bloque MTP (multi-token prediction) con su propia proposal head.

El artefacto de WaveCut no reentrena nada: preserva byte a byte los bloques ggml de la cuantizacion UD-IQ1_S de Unsloth, con una unica excepcion: las matrices de hyper-connection que el GGUF original almacena como Q4_K se recuantizan a Q8_0. Los expertos se almacenan en order expert-major (un experto es un rango contiguo de bytes), lo que facilita el offloading selectivo. Los routers se guardan en BF16 (los valores F32 del GGUF original son exactamente representables) y los controles de Gated DeltaNet, normas y convoluciones en BF16/FP32. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia, manteniendo el resto de pesos identicos.

## Capacidades

- Generacion de texto y razonamiento multi-turno con modelo MoE de 35B (3B activos).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el tower de vision en BF16.
- Decodificacion especulativa nativa mediante el bloque MTP y su proposal head de 131.072 filas del output head.
- Capacidad multilingue: no documentada explicitamente; el head de propuestas incluye 1.024 tokens rusos frecuentes, lo que sugiere soporte de ruso ademas de ingles.
- Razonamiento de multiples pasos y uso como modelo base para agentes (capacidad heredada del modelo Qwen4-35B-A3B original).
- Compatibilidad con el ecosistema GGUF de llama.cpp en cuanto al formato de bloques, aunque la ejecucion requiere NInfer-all.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto de 10,9 GB cabe en una RTX 3090 (24 GB) o RTX A6000 (48 GB), permitiendo ejecutar un MoE multimodal de 35B en estaciones de trabajo sin GPU de datacenter.
- Asistentes multimodales en el borde: el tower de vision en BF16 permite tareas de image-text-to-text combinadas con el razonamiento del modelo sin depender de APIs externas.
- Prototipado de decodificacion especulativa: el bloque MTP con proposal head de 131.072 filas permite medir aceleraciones de decodificacion respecto a generacion autoregresiva pura.
- Investigacion sobre cuantizacion extrema de MoE: las mezclas IQ1_S, IQ1_M, IQ2_XXS e IQ2_XS por tensor sirven para estudiar el compromiso entre calidad y huella de memoria en modelos con 256 expertos por capa.
- Evaluacion de atencion hibrida (Gated DeltaNet + sparse attention): el modelo permite medir el comportamiento de capas recurrentes frente a atencion sparse en tareas de contexto largo.
- Despliegue en entornos aislados con GPU unica: al no requerir multi-GPU, encaja en escenarios de investigacion con presupuesto de memoria limitado que necesitan un modelo de calidad 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 10,9 GB, por lo que se necesita aproximadamente 11-13 GB de VRAM considerando cache de contexto y overhead del motor; no se especifica el consumo exacto por el autor.
- GPU recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB), ambas citadas en los tags del repositorio. No se mencionan A100, H100 ni consumer de gama media.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y superiores; no se confirma compatibilidad con GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, commit `e626020593` o posterior), con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). Los builds estandar de NInfer rechazan el archivo porque la familia de modelo y los formatos `gguf_*` solo existen en NInfer-all. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, solo NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF estandar |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos originales |

El artefacto de WaveCut es una refactorizacion del GGUF de Unsloth para un motor especifico; la diferencia principal frente al original es el formato de ejecucion y la actualizacion del bloque MTP, no la capacidades del modelo subyacente. No se han documentado comparativas de calidad frente a los pesos BF16 originales.

## Limitaciones y advertencias

- Dependencia fuerte de un fork no oficial: los builds estandar de NInfer rechazan el archivo; sin NInfer-all el artefacto no es utilizable.
- La cuantizacion IQ1_S en 24 de las 40 capas de expertos enrutados es extremadamente agresiva y previsiblemente degrada la calidad frente al modelo BF16; no se publican evaluaciones que lo cuantifiquen.
- El head de propuestas esta sesgado hacia un corpus de ranking con 1.024 tokens rusos frecuentes; esto puede afectar a la distribucion de borradores en decodificacion especulativa para otros idiomas.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinacion no evaluado en este artefacto.
- Los pesos del bloque MTP se actualizaron el 7 de diciembre de 2026; descargas anteriores contienen la version antigua y los caches de contexto o perfiles de expertos previos no son reutilizables.
- Licencia Apache-2.0, por lo que no hay restricciones de uso comercial derivadas de la licencia del artefacto, pero el modelo base debe verificarse por separado.
- El autor solicita financiacion para mantener las instancias de GPU con las que prueba el artefacto; no hay garantia de soporte continuo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Commit e626020593 de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
