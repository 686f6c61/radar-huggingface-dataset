# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

Xylolabs/gemma-4-12B-it-GGUF es una coleccion de cuantizaciones GGUF del modelo google/gemma-4-12B-it, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer denso de 11.907.350.576 parametros (aproximadamente 12B) desarrollado por Google, e incluye en su version original codificadores de vision y audio que esta conversion GGUF elimina deliberadamente, dejando unicamente el decodificador de texto.

El paquete es relevante porque permite ejecutar un modelo de 12B con ventana de contexto de hasta 256K tokens en hardware de consumo, algo impensable con los pesos en BF16. Xylolabs publica cuatro niveles de cuantizacion (Q5_K_M, IQ4_XS, IQ4_XS-imat y Q3_K_M-imat) junto con la matriz de importancia (imatrix) empleada para optimizar los niveles de 4 y 3 bits. La model card incluye una tabla de precision frente a BF16 medida en divergencia KL media y acuerdo top-1 sobre ocho conversaciones en ingles y coreano.

La licencia declarada es Apache 2.0, heredada del modelo original de Google, lo que facilita su uso comercial. El repositorio tiene 28 GB y acumula 8.861 descargas, con soporte declarado para ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de texto; vision y audio eliminados en esta conversion) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q5_K_M, IQ4_XS, IQ4_XS-imat, Q3_K_M-imat |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere llama.cpp b8753 o superior |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer denso de aproximadamente 12B parametros. La model card de esta conversion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia al informe tecnico de Gemma 4 referenciado por el autor, que no se incluye en la informacion disponible. La variante "Unified" del modelo original integra codificadores de vision y audio, pero esta conversion GGUF los descarta explicitamente y solo conserva el decodificador de texto.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: Xylolabs genera una matriz de importancia (`gemma-4-12B-it.imatrix`, 14,97 MB) y la aplica a los niveles IQ4_XS y Q3_K_M, lo que mejora la fidelidad frente a BF16 respecto a las versiones sin imatrix. Segun los datos del autor, IQ4_XS-imat alcanza un acuerdo top-1 del 90,386 % frente al 85,396 % de IQ4_XS sin imatrix, con un tamano practicamente identico. El modelo soporta un modo de razonamiento (`enable_thinking`) configurable mediante `--chat-template-kwargs` en llama.cpp, y su plantilla de chat se aplica con `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y coreano.
- Modo de razonamiento (thinking) activable o desactivable por plantilla de chat.
- Plantilla de chat compatible con llama.cpp mediante `--jinja` y `--chat-template-kwargs`.
- Inferencia en CUDA, Metal y CPU a traves de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- Capacidades de vision y audio: no disponibles en esta conversion GGUF (los codificadores fueron eliminados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con el archivo Q5_K_M (8,55 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB y permite contextos de hasta 256K tokens, lo que lo hace adecuado para asistentes personales o prototipos sin depender de la nube.
- Procesamiento de documentos largos en ingles o coreano: la ventana de 256K tokens permite ingerir contratos, informes o transcripciones extensas en una sola pasada, util para resumen y extraccion de entidades.
- Atencion al cliente automatizada bilingue (en/ko): el modelo puede mantener conversaciones multi-turno con contexto largo, y su licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de atribucion adicionales.
- Inferencia en Apple Silicon: la tabla de hardware del autor confirma compatibilidad con Mac Studio M5 Max y M5 Ultra (memoria unificada de 128 a 512 GB) usando Metal, lo que permite ejecutar el modelo en equipos de sobremesa de Apple sin GPU dedicada.
- Entornos con CPU o GPUs de gama media: las cuantizaciones IQ4_XS-imat (6,64 GB) y Q3_K_M-imat (6,09 GB) reducen el requisito de memoria y permiten ejecucion en llama.cpp sobre CPU, adecuado para prototipado y pruebas de integracion.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que facilita elegir el nivel de cuantizacion segun el equilibrio precision/memoria requerido en produccion.
- Fine-tuning o destilacion posteriores: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para experimentos de adaptacion o como referencia de calidad frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de cuantizacion frente a BF16, medidas en divergencia KL media y acuerdo top-1 sobre ocho conversaciones de chat en ingles y coreano:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q3_K_M-imat | 6,087 GB | 0,220635 | 84,198 % |
| IQ4_XS-imat | 6,635 GB | 0,081309 | 90,386 % |
| IQ4_XS | 6,691 GB | 0,153501 | 85,396 % |
| Q5_K_M | 8,547 GB | 0,044045 | 92,661 % |

No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 6,09 GB (Q3_K_M-imat) y 8,55 GB (Q5_K_M) solo para los pesos; el contexto adicional consume memoria proporcionalmente.
- GPU recomendadas segun el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, H200, B200, B300 y RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 (24 GB) con el archivo Q5_K_M y contexto de hasta 256K tokens.
- Configuraciones multi-GPU: dos tarjetas de 24 GB (48 GB totales) requieren repartir las capas entre ambas.
- Memoria unificada: compatible con DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 o 512 GB).
- Opciones de despliegue: llama.cpp (version b8753 o superior) sobre CUDA, Metal o CPU; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-GGUF | ~12B | 256K | Apache 2.0 | GGUF | Cuantizaciones con imatrix; solo texto (sin vision ni audio) |
| google/gemma-4-12B-it (base) | ~12B | no disponible | Apache 2.0 | safetensors | Modelo original con vision y audio; requiere BF16 |
| Otras cuantizaciones GGUF del mismo base (AtomicChat, Mungert, SoAIHQ, Unsloth, axteam) | ~12B | 256K | Apache 2.0 | GGUF | Mencionadas en las actualizaciones del repositorio; sin datos de precision publicados en esta ficha |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento frente a alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion elimina los codificadores de vision y audio del modelo original: no es posible procesar imagenes ni audio con estos archivos GGUF.
- Solo se declaran idiomas en y ko; el rendimiento en castellano u otros idiomas no esta documentado y podria degradarse.
- Las metricas de fidelidad se calcularon sobre solo ocho conversaciones, una muestra pequena que puede no representar todos los dominios de uso.
- Las cuantizaciones de 3 y 4 bits introducen divergencia medible frente a BF16 (KL de 0,22 en Q3_K_M-imat); para tareas sensibles a la precision conviene usar Q5_K_M.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en esta ficha.
- Requiere llama.cpp b8753 o superior; versiones anteriores pueden no cargar correctamente la plantilla de chat o el modo thinking.
- El modo thinking debe desactivarse explicitamente con `--chat-template-kwargs '{"enable_thinking":false}'` en casos de uso que requieran respuestas directas.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo original de Google y el archivo NOTICE incluido en el repositorio antes de un despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia del modelo base (Google): https://ai.google.dev/gemma/apache_2
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Release de llama.cpp requerida (b8753): https://github.com/ggml-org/llama.cpp/releases/tag/b8753
