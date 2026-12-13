# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Gemma 4 26B A4B es un modelo de lenguaje de gran tamano desarrollado por Google, publicado originalmente bajo el identificador `google/gemma-4-26B-A4B`. La ficha que nos ocupa es una cuantizacion GGUF producida por Xylolabs a partir de ese modelo base, pensada para su ejecucion en llama.cpp sobre CUDA, Metal o CPU. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 25.233.142.046 parametros totales y, segun la nomenclatura "A4B", aproximadamente 4.000 millones de parametros activos por token, lo que permite un coste de inferencia cercano al de un modelo de 4B pese a disponer de la capacidad de uno de 26B.

La relevancia de esta publicacion concreta reside en la cuantizacion: Xylolabs ofrece un fichero Q4_K_M de 16,78 GB con una divergencia KL de 0,007356 frente al BF16 y un top-1 del 96,735 % en WikiText-2, lo que hace viable desplegar un modelo de 26B en GPU de consumo como la RTX 4090 o la RTX 3090 (24 GB) manteniendo una ventana de contexto de 64K, y de hasta 256K en GPUs de 32 GB o mas. El repositorio incluye ademas proyectores multimodales (mmproj) en BF16 y Q8_0, lo que confirma soporte de entrada de vision a traves de `llama-mtmd-cli`.

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado para los idiomas ingles y coreano, y cuenta con un articulo tecnico de referencia (arXiv:2607.02770). Con 4778 descargas en el momento de la consulta, es una opcion practica para quienes necesitan un modelo grande con contexto largo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura A4B del modelo base |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4B (inferido de la nomenclatura "A4B"; no confirmado en la informacion disponible) |
| Longitud de contexto | Hasta 256K tokens (64K en GPUs de 24 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: de los 25.233 millones de parametros totales, solo un subconjunto de aproximadamente 4.000 millones se activa por token, lo que reduce el coste computacional de la inferencia sin renunciar a la capacidad de representacion de un modelo grande. El repositorio incluye proyectores multimodales independientes, lo que indica que la arquitectura incorpora un codificador visual para entrada de imagenes. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el articulo tecnico de referencia es "Gemma 4 Technical Report" (arXiv:2607.02770).

La aportacion tecnica de esta ficha es la cuantizacion: Xylolabs aplica un esquema mixto Q4_K_M con una matriz de importancia (imatrix) de 55,66 MB para mejorar la calidad de la cuantizacion, y publica graficos de divergencia KL y top-1 frente al BF16 para verificar la fidelidad. Los ficheros marcados como "pending" son variantes cuyos tipos de tensor se han ajustado al tamano de cuantizaciones publicas equivalentes, por lo que deben tratarse con cautela hasta su validacion.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Gemma 4.
- Procesamiento multimodal de imagenes mediante los proyectores mmproj (BF16 o Q8_0) y `llama-mtmd-cli`.
- Soporte de contexto largo: hasta 256K tokens en hardware con memoria suficiente, 64K en GPUs de 24 GB.
- Capacidades multilingues limitadas a ingles y coreano segun las etiquetas del repositorio.
- Ejecucion en CPU, CUDA y Metal a traves de llama.cpp (version b8730 o superior).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se confirma en la informacion disponible soporte de tool calling, function calling ni modos de razonamiento extendido con etiquetas think.

## Casos de uso

- Analisis de documentos largos: con hasta 256K tokens de contexto, el modelo puede procesar contratos, informes o expedientes completos en una sola pasada sin fragmentacion, algo inviable en modelos de contexto corto.
- Procesamiento de imagenes en local: gracias a los proyectores mmproj, se puede extraer texto de capturas, describir diagramas o responder preguntas sobre imagenes usando `llama-mtmd-cli` en una estacion de trabajo con RTX 4090.
- Despliegue en estaciones de trabajo con GPU de consumo: el fichero Q4_K_M de 16,78 GB cabe en 24 GB de VRAM con 64K de contexto, lo que permite ejecutar un modelo de 26B en una RTX 3090 o 4090 sin infraestructura de datacenter.
- Generacion de codigo y asistencia tecnica en ingles: el modelo base hereda capacidades de generacion de codigo, utilizables en editores o pipelines locales donde la privacidad impide enviar datos a la nube.
- Traduccion y atencion al cliente en ingles y coreano: los dos idiomas etiquetados permiten construir asistentes conversacionales multi-turno para esos mercados con contexto amplio.
- Investigacion y evaluacion de cuantizaciones: los graficos de KL y top-1 publicados permiten estudiar el impacto de la cuantizacion Q4_K_M en un modelo MoE, util para trabajos academicos sobre compresion de modelos.
- Prototipado offline en Mac: con Metal y memoria unificada (Mac Studio M5 Max o Ultra), se puede ejecutar el modelo sin GPU dedicada, adecuado para entornos de desarrollo sin acceso a CUDA.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al BF16, no benchmarks de tareas:

| Metrica | Q4_K_M | Referencia |
|---|---:|---|
| Tamano | 16,783 GB | BF16 del modelo base |
| WikiText-2 KL | 0,007356 | BF16 |
| WikiText-2 top-1 | 96,735 % | BF16 |
| Chat KL | 0,003755 | BF16 |
| Chat top-1 | 97,761 % | BF16 |
| Held-out KL | 0,009609 | BF16 |
| Held-out top-1 | 96,480 % | BF16 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,78 GB para Q4_K_M; 26,77 GB para Q8_0; 14,44 GB para IQ4_NL; 12,39 GB para IQ3_M; 10,58 GB para Q2_K. Anadir aproximadamente 0,8-1,2 GB si se usa el proyector multimodal.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) con contexto de 64K; RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), B200 (192 GB) y B300 (288 GB) con contexto de 256K.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con Q4_K_M y 64K de contexto; en RTX 5090 con 256K.
- Opciones de despliegue: llama.cpp (b8730 o superior) con `llama-completion` y `llama-mtmd-cli` para multimodal; soporte de CUDA, Metal y CPU.
- Memoria unificada: Mac Studio M5 Max (128 GB) y M5 Ultra (256-512 GB) y DGX Spark (128 GB) con contexto de 256K.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables, por lo que la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---:|---|---|---|
| Gemma 4 26B A4B (esta ficha, Q4_K_M) | 25,2B (MoE, ~4B activos) | 256K | Apache 2.0 | GGUF |
| Modelo base google/gemma-4-26B-A4B | 25,2B (MoE) | no disponible | Apache 2.0 | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Idiomas limitados: solo ingles y coreano segun las etiquetas del repositorio; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de veracidad para esta cuantizacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el modelo base hereda los de sus datos de entrenamiento.
- Cuantizacion: los ficheros marcados como "pending" no han sido validados con metricas de fidelidad y sus tipos de tensor se han ajustado al tamano de cuantizaciones publicas, por lo que su calidad es incierta.
- Licencia: Apache 2.0 permite uso comercial, pero el autor indica que el modelo base es una "pinned Google release" y que el repositorio no incluye un fichero legal raiz; conviene revisar los terminos del modelo base de Google antes de un despliegue comercial.
- Version de llama.cpp: requiere b8730 o superior; versiones anteriores pueden no cargar correctamente el modelo.
- Contexto en hardware limitado: en GPUs de 24 GB el contexto se reduce a 64K, no a los 256K maximos.
- No se confirma soporte de tool calling ni de modos de razonamiento extendido, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Articulo tecnico: https://arxiv.org/abs/2607.02770
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF/resolve/main/accuracy-top1-dark.png
