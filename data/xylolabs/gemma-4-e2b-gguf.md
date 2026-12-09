# Xylolabs/gemma-4-E2B-GGUF

## Resumen

Gemma 4 E2B es un modelo multimodal de Google DeepMind que forma parte de la familia Gemma 4, publicada con pesos abiertos bajo licencia Apache 2.0. Este repositorio concreto, Xylolabs/gemma-4-E2B-GGUF, es una cuantizacion en formato GGUF del modelo base google/gemma-4-E2B, preparada por Xylolabs para su uso con llama.cpp. La variante E2B es la mas pequena de las cinco tallas de la familia (E2B, E4B, 12B, 26B A4B y 31B) y esta pensada para despliegue en entornos con recursos limitados, desde telefonos de gama alta hasta portatiles y servidores modestos.

El modelo base es multimodal: procesa texto e imagen como entrada y genera texto, con soporte de audio en las variantes E2B, E4B y 12B. La familia Gemma 4 emplea arquitecturas tanto densas como de mezcla de expertos (MoE) y declara una ventana de contexto de hasta 256K tokens con soporte de mas de 140 idiomas. El modelo pesa 4.647.450.147 parametros segun los safetensors del modelo base.

La relevancia de esta ficha reside en que ofrece una version cuantizada y lista para llama.cpp de un modelo pequeno y multimodal, con una tabla de precision publicada por el autor de la cuantizacion (divergencia KL y acuerdo top-1 frente a los pesos BF16) que permite elegir el nivel de cuantizacion segun el hardware. El repositorio omite las torres de vision y audio en los pesos de texto, aunque incluye proyectores multimodales (mmproj) separados para recuperar la entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; densa y MoE segun talla; E2B es la talla pequena) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (modelo base); el autor de la cuantizacion recomienda 32K en la tabla de hardware |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko (segun tags del repo); el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos (MoE) en sus distintas tallas. La variante E2B es la de menor tamano y esta disenada para despliegue en dispositivos con recursos limitados. El modelo es multimodal: acepta texto e imagen (y audio en E2B, E4B y 12B) y genera texto. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card upstream solo indica que hay variantes preentrenadas y ajustadas por instrucciones.

Esta cuantizacion concreta ha sido generada por Xylolabs con llama.cpp (build b8730 o superior) e incluye un fichero imatrix, lo que sugiere el uso de calibracion con importance matrix para las cuantizaciones de baja precision (IQ4_XS y posiblemente otras). Los pesos de texto omiten las torres de vision y audio; para entrada multimodal se proporcionan proyectores separados (mmproj en BF16 y Q8_0) que se pasan a llama-mtmd-cli. El autor publica una evaluacion de precision basada en WikiText-2 y en un conjunto held-out, comparando cada cuantizacion contra los pesos BF16 de referencia.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta orientado a generacion de texto, codigo y razonamiento segun la model card upstream.
- Multimodalidad: entrada de imagen mediante los ficheros mmproj incluidos; entrada de audio en el modelo base E2B (no confirmada en esta cuantizacion, que omite las torres correspondientes en los pesos de texto).
- Multilingue: el modelo base declara soporte de mas de 140 idiomas; los tags de este repositorio solo listan en y ko.
- Contexto largo: hasta 256K tokens en el modelo base; la guia de hardware del autor recomienda configurar 32K.
- Uso con llama.cpp: compatible con llama-completion y llama-mtmd-cli; el repositorio incluye el tag endpoints_compatible.
- No se dispone de informacion sobre soporte de tool calling, function calling ni razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Despliegue en portatiles y estaciones de trabajo con GPU de consumo: con el fichero Q8_0 (5,0 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con contexto de 32K, lo que permite ejecutar un modelo multimodal pequeno en hardware asequible.
- Prototipado rapido de aplicaciones de texto: la cuantizacion Q4_K_M (3,4 GB) permite iterar en local con llama.cpp sin depender de infraestructura en la nube.
- Procesamiento de imagenes con descripcion textual: usando los ficheros mmproj junto con llama-mtmd-cli se puede pasar una imagen y obtener una descripcion o respuesta textual, util para catalogacion o accesibilidad.
- Asistentes conversacionales de contexto medio: con 32K tokens configurados se pueden mantener conversaciones multi-turno con historial extenso en aplicaciones de atencion al cliente o documentacion tecnica.
- Generacion de texto en coreano e ingles: los tags del repositorio declaran soporte para en y ko, adecuado para aplicaciones bilingues en esos idiomas.
- Evaluacion comparativa de cuantizaciones: la tabla de precision publicada (KL y top-1 frente a BF16) permite seleccionar el nivel de cuantizacion segun el compromiso entre tamano y fidelidad, util en pipelines de investigacion sobre cuantizacion.
- Ejecucion en hardware de gran memoria (DGX Spark, Mac Studio con memoria unificada, H100/H200/B200): el autor incluye una tabla de recomendaciones que cubre desde 24 GB hasta 288 GB, lo que facilita el despliegue en servidores y estaciones de trabajo de gama alta.

## Benchmarks y rendimiento

El autor de la cuantizacion publica una tabla de precision frente a los pesos BF16 del modelo, medida con WikiText-2 y un conjunto held-out (KL divergence y acuerdo top-1), ademas de una comprobacion de respuesta (answer check) sobre 7 preguntas.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 0,001667 | 98,167% | 0,002171 | 97,706% | 6/7 |
| Q6_K | 3,840 GB | 0,004696 | 96,990% | 0,005515 | 95,745% | 6/7 |
| Q5_K_M | 3,627 GB | 0,011240 | 95,147% | 0,012424 | 93,961% | 6/7 |
| Q4_K_M | 3,427 GB | 0,040073 | 91,225% | 0,043000 | 88,922% | 6/7 |
| Q4_K_S | 3,365 GB | 0,043101 | 90,696% | 0,048305 | 88,216% | 7/7 |
| IQ4_XS | 3,303 GB | 0,048299 | 90,480% | 0,057354 | 88,000% | 6/7 |
| Q3_K_M | 3,200 GB | 0,177145 | 82,275% | 0,191855 | 78,745% | 6/7 |
| Q2_K | 2,987 GB | 0,526959 | 69,039% | 0,675012 | 62,902% | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparacion completa con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,99 GB (Q2_K) y 4,96 GB (Q8_0) para los pesos de texto; anadir 0,56 GB (mmproj Q8_0) o 0,99 GB (mmproj BF16) si se usa entrada multimodal.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); DGX Spark (128 GB unificada); Mac Studio M5 Max (128 GB unificada); H200 (141 GB); B200 (192 GB); Mac Studio M5 Ultra (256 GB y 512 GB unificada); B300 (288 GB).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 5 GB de VRAM para los pesos Q8_0, aunque el autor recomienda 24 GB para contexto de 32K.
- Opciones de despliegue: llama.cpp (build b8730 o superior), llama-completion y llama-mtmd-cli para multimodal; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|
| Gemma 4 E2B (esta cuantizacion) | 4,65 B | hasta 256K (32K recomendado) | Apache 2.0 | GGUF | Hugging Face (Xylolabs y google) |
| Gemma 4 E4B | no disponible | hasta 256K | Apache 2.0 | safetensors, GGUF | Hugging Face (google) |
| Gemma 4 12B | no disponible | hasta 256K | Apache 2.0 | safetensors, GGUF | Hugging Face (google) |

La informacion disponible solo permite comparar dentro de la familia Gemma 4; no se proporcionan datos de modelos de otros desarrolladores con los que contrastar parametros, contexto o rendimiento. Las tallas E4B y 12B son las alternativas naturales dentro de la misma familia, con mayor capacidad pero tambien mayores requisitos de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el modelo base hereda los sesgos de sus datos de entrenamiento, no detallados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de texto, es susceptible de producir contenido incorrecto.
- Limitaciones de contexto: aunque el modelo base soporta hasta 256K tokens, la guia de hardware del autor recomienda 32K; usar contextos mayores puede degradar el rendimiento o exceder la memoria disponible.
- Limitaciones de idioma: los tags del repositorio solo declaran en y ko, pese a que el modelo base afirma soporte de mas de 140 idiomas; no se ha verificado el rendimiento en otros idiomas.
- Multimodalidad parcial: los pesos de texto omiten las torres de vision y audio; para imagen es necesario usar los ficheros mmproj y llama-mtmd-cli. No se confirma el soporte de audio en esta cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE y la licencia del modelo base de Google.
- Cuantizaciones de baja precision: Q3_K_M y Q2_K muestran una degradacion notable (top-1 de 82,3% y 69,0% frente a BF16), por lo que no se recomiendan para produccion donde la fidelidad sea critica.
- Fecha de creacion del repositorio (2026-11-27) y actualizacion (2026-12-07): verificar la vigencia de los ficheros y de la build de llama.cpp recomendada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Model card upstream (version fijada): https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- BENCHMARKS.md (comparacion completa): https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF/blob/main/BENCHMARKS.md
