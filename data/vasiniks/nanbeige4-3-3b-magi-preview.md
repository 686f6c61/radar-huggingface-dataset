# Vasiniks/nanbeige4.3-3b-magi-preview

## Resumen

Nanbeige4.3-3B Magi-quant preview es una cuantizacion experimental del modelo denso Nanbeige/Nanbeige4.3-3B, publicada por el usuario Vasiniks dentro del ecosistema del proyecto GEHIRNS. No se trata de un modelo entrenado desde cero ni de un ajuste fino: es una unica pasada de `llama-quantize` sobre el GGUF en BF16 del modelo base, aplicando una asignacion de tipos de tensor por capas conocida como Magi 1.0. El resultado es un fichero GGUF de 1.958.239.040 bytes (aproximadamente 1,82 GiB) con un promedio de 3,7494 bits por peso.

El modelo base es un transformer denso con arquitectura "looped" (22 capas), 3B de parametros no de embedding y cabecera de salida no atada, lo que eleva el total a unos 4.169.800.704 parametros segun los safetensors del repositorio. La relevancia de esta publicacion es acotada y muy concreta: sirve como banco de pruebas de la estrategia de cuantizacion Magi sobre un modelo pequeno, con el objetivo declarado por el autor de reconstruir mas adelante con una importance matrix propia antes de cualquier version no-preview.

Conviene subrayar que el autor etiqueta explicitamente el repositorio como preview no evaluado. No hay benchmarks publicados, no hay trazas de entrenamiento propias en la matriz de importancia y el propio autor advierte de que no debe citarse como una version final de MAGI. Es, por tanto, material de experimentacion para quien quiera probar el GGUF en llama.cpp u Ollama, no una release de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso "looped" (22 capas), cabecera de salida no atada |
| Parametros totales | 4.169.800.704 (incluye embedding y cabecera no atada); ~3B no de embedding |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion; el autor recomienda `num_ctx` de 8192 o superior |
| Tipos de cuantizacion | GGUF con asignacion por tensor: Q4_K (embedding, cabecera, atencion), IQ3_XXS (FFN), F32 (norms); promedio 3,7494 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (fichero `Nanbeige4.3-3B-magi.gguf`, 1.958.239.040 bytes); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer denso con 22 capas y una peculiaridad estructural: la cabecera de salida no esta atada a los embeddings de entrada, lo que explica que el recuento total de parametros (~4,17B) supere el "3B" que da nombre al modelo (parametros no de embedding). La model card del preview no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base y no se incluye en la informacion disponible.

Lo relevante en terminos de entrenamiento de este repositorio es que no hay ninguno: el autor declara que no se entreno ningun peso y que el proceso consistio en una sola llamada a `llama-quantize` con `--pure` (desactivando los ajustes por tensor propios de llama.cpp), una importance matrix y un fichero de overrides de tipo de tensor. La asignacion Magi 1.0 reparte Q4_K (4,50 bpw) para embedding, cabecera y las 88 matrices de atencion q/k/v/output; IQ3_XXS (3,06 bpw) para las 66 matrices FFN gate/up/down; y deja las 45 normas en F32. En total, 201 tensores y 1863,74 MiB de datos cuantizados. La desviacion conocida es que la importance matrix se calculo en CPU con `-ngl 0 --device none` sobre un corpus generico de prosa y codigo, no sobre trazas del propio Nanbeige, por lo que el autor anticipa una diferencia de calidad menor frente a una reconstruccion con trazas propias.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y el modelo base es un LLM de proposito general.
- Razonamiento y codigo: herencia del modelo base Nanbeige4.3-3B; no hay evaluacion especifica en este preview.
- Cuantizacion agresiva con preservacion selectiva: la atencion y el embedding se mantienen en Q4_K mientras el FFN baja a IQ3_XXS, lo que busca conservar calidad en las partes mas sensibles.
- Compatibilidad con llama.cpp y Ollama: el GGUF se sirve como cualquier otro fichero GGUF de llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion.

## Casos de uso

- Pruebas de la estrategia de cuantizacion Magi en local: cargar el GGUF en llama.cpp u Ollama para comparar cualitativamente la salida frente al BF16 del modelo base y validar si la asignacion Q4_K/IQ3_XXS es adecuada para modelos de ~3B.
- Despliegue en hardware de gama baja: con 1,82 GiB de pesos cuantizados, el modelo cabe holgadamente en GPUs consumer con 4-8 GB de VRAM o incluso en CPU, lo que permite experimentar con un LLM de 3B en portatiles y mini-PCs.
- Generacion de texto conversacional en prototipos: al estar etiquetado como `conversational`, puede usarse para validar interfaces de chat y pipelines de inferencia antes de invertir en un modelo mayor.
- Evaluacion de la importance matrix generica: el autor incluye `nanbeige.imatrix.gguf` en el repositorio, de modo que un tercero puede reproducir la cuantizacion o comparar matrices propias frente a la generica.
- Base para reconstrucciones con trazas propias: el fichero de overrides y el comando de cuantizacion quedan documentados, lo que permite a otro usuario repetir el proceso con una matriz calculada sobre trazas del modelo base.
- Docencia y experimentacion con formatos GGUF: sirve como ejemplo practico de cuantizacion por tensor con `--pure` y `--tensor-type-file`, util para quien quiera entender como se reparte el presupuesto de bits entre atencion, FFN y normas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio es un preview "not yet benchmarked" y que las puntuaciones se publicaran cuando se midan.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 1863,74 MiB (1,82 GiB); con overhead de contexto y cache KV, un presupuesto de 3-6 GB de VRAM es realista para `num_ctx` de 8192.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para carga completa en GPU; RTX 3050/3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema por tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU pura.
- Opciones de despliegue: llama.cpp y Ollama (los mencionados por el autor); vLLM y TGI no estan confirmados para este GGUF concreto en la informacion disponible.
- Latencia y throughput estimados: no disponible; depende del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B Magi-quant preview (este) | ~4,17B totales (~3B no embedding) | No disponible (recomendado 8192+) | GGUF 3,7494 bpw (Q4_K + IQ3_XXS) | Apache-2.0 | Hugging Face, preview no evaluado |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B totales | No disponible en la informacion | BF16 (safetensors) | Apache-2.0 | Hugging Face |
| Alternativas de ~3B con GGUF (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3-4B | 128K en varios casos | Multiples tipos GGUF | Licencias variables | Amplia disponibilidad |

La comparacion con alternativas de ~3B es orientativa: no hay datos de rendimiento de este preview que permitan situarlo frente a otros modelos de su categoria, y la informacion proporcionada no incluye benchmarks del modelo base Nanbeige4.3-3B.

## Limitaciones y advertencias

- Preview no evaluado: el autor advierte explicitamente de que no debe citarse como una version final de MAGI y de que no hay benchmarks medidos.
- Importance matrix generica: la matriz se calculo en CPU sobre prosa y codigo genericos, no sobre trazas del modelo base, por lo que cabe esperar una diferencia de calidad frente a una reconstruccion con trazas propias.
- Cuantizacion agresiva en FFN: IQ3_XXS a 3,06 bpw en las 66 matrices FFN puede degradar el rendimiento en tareas sensibles a la precision, especialmente razonamiento y matematicas.
- Riesgo de alucinacion: inherente a los LLM de ~3B; sin evaluacion publicada no puede acotarse.
- Sesgos conocidos: no documentados en la informacion disponible; dependen del dataset del modelo base.
- Limitaciones de contexto e idioma: no disponibles; el autor solo recomienda `num_ctx` de 8192 o superior.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza la calidad del preview para produccion.
- Detalle de herramienta: el fichero de overrides de tipos de tensor no debe contener lineas de comentario con `#`, porque el parser de la build de llama.cpp usada las rechaza.
- Recuento de parametros: el "3B" del nombre se refiere a parametros no de embedding; el total real ronda los 4,17B, lo que conviene tener en cuenta al estimar memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vasiniks/nanbeige4.3-3b-magi-preview
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Organizacion GEHIRNS: https://huggingface.co/GEHIRNS
- Repositorio GitHub del proyecto Magi: https://github.com/GEHIRNS/magi
- Perfil del autor: https://huggingface.co/Vasiniks
