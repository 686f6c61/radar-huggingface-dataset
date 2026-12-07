# Shockem/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un empaquetado en formato Basalt (version 2) del checkpoint sin censura de Qwen4-35B-A3B publicado por Kitani. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Qwen, con 35.000 millones de parametros totales y 3.000 millones activos por token, del que Kitani publico una version "abliterated" mediante la tecnica Heretic 2.1.0. Shockem convierte ese checkpoint a un fichero `.basalt` unico que integra cuantizacion NVFP4 en los expertos enrutados, proyecciones densas en int8, tabla n-gram en Q8_0 y un drafter especulativo DFlash 2.

La relevancia de este empaquetado reside en la integracion de tecnicas de decodificacion especulativa (DFlash 2 y MTP) y cuantizacion agresiva en un solo fichero de 43,582 GiB, pensado para servir el modelo en una sola GPU con el runtime Basalt. El modelo hereda la licencia Apache 2.0 del Qwen original.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion y GDN (gated delta net) en proyecciones densas, segun checkpoint base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones densas int8 (escala FP32 por fila, amax/127); tabla n-gram Q8_0; embeddings y cabeza de salida Q8_0; drafter DFlash 2 en BF16; MTP en Q2_0 para expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato version 2 del runtime Basalt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos. La model card menciona proyecciones densas de atencion, GDN (gated delta net) y expertos compartidos, lo que sugiere una arquitectura hibrida con componentes de atencion lineal. El checkpoint de Kitani aplica Heretic 2.1.0, una tecnica de ablacion ortogonal que preserva la magnitud, sobre 34 tensores de proyeccion, manteniendo el layout upstream (vision y MTP incluidos).

El empaquetado Basalt realiza tres operaciones: conversion del checkpoint BF16 a NVFP4 para los expertos enrutados mediante `convert.py` con la regla de Model Optimizer; cuantizacion int8 de las proyecciones densas (unica copia de atencion, GDN y expertos compartidos); y sujecion del drafter DFlash 2 (RadixArk, revision `cb9d9b21`). El fichero final ocupa 43,582 GiB: 16,875 GiB de expertos, 22,027 GiB en la seccion `gguf` (mayoritariamente tabla n-gram), 1,676 GiB de proyecciones densas int8 y el drafter de 754 MiB. La tabla n-gram contiene 160.003.584 filas de 128 dimensiones, proveniente de los shards BF16 `ngram_embedding` del checkpoint (128 shards). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el dataset.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un modelo de lenguaje generalista; la model card no detalla capacidades especificas.
- Vision: el empaquetado incluye el proyector visual del checkpoint (`model.visual.*`, `vision/mmproj`, `vision/text_vocab`), por lo que el modelo conserva capacidad multimodal de entrada de imagen.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan listados en los metadatos.
- Decodificacion especulativa: integra drafter DFlash 2 (5 capas, tamano de bloque 8, lee las capas objetivo 19, 23, 27, 31 y 35) y MTP del checkpoint original.
- Modo sin censura: el checkpoint de Kitani aplica ablacion Heretic 2.1.0 para reducir el rechazo de contenido, lo que constituye una capacidad diferencial respecto al modelo base.
- Etiquetas think: la model card no menciona modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Despliegue en una sola GPU con decodificacion especulativa: el fichero `.basalt` integra DFlash 2 y el runtime lo activa por defecto en una GPU, lo que permite servir el modelo con aceleracion de decodificacion sin configuracion adicional.
- Investigacion sobre ablacion y alineacion: el checkpoint de Kitani permite estudiar el efecto de Heretic 2.1.0 sobre 34 tensores de proyeccion en un MoE de 35B, comparando comportamiento con el modelo base.
- Evaluacion de cuantizacion NVFP4 en MoE: el empaquetado separa expertos enrutados (NVFP4) de proyecciones densas (int8), lo que facilita analisis de degradacion por componente en tareas de generacion.
- Procesamiento de imagenes con modelo local: la inclusion del proyector visual permite tareas de descripcion de imagen o VQA en entornos con una sola GPU, aunque la model card no detalla el rendimiento multimodal.
- Generacion de texto sin restricciones de contenido en entornos controlados: util para investigacion sobre filtros de seguridad y comportamiento del modelo en dominios sensibles, con las advertencias legales correspondientes.
- Servicio con runtime Basalt en produccion: el comando `basalt serve` y el soporte de `--drafter dflash2` o `--drafter mtp` permiten seleccionar la estrategia de decodificacion segun el numero de GPUs disponibles.
- Benchmarking de tablas n-gram: la tabla Q8_0 de 160 millones de filas permite experimentar con recuperacion n-gram en el pipeline de decodificacion del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 43,582 GiB, por lo que se necesita al menos esa cantidad de memoria, mas overhead del runtime. Una GPU de 48 GB (A6000, L40S, A100 80 GB) es el minimo practico para cargar el pack completo.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, A6000 48 GB. El drafter DFlash 2 esta pensado para ejecutarse en una sola GPU.
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090, 3090) sin offload o particionado, dado el tamano del fichero.
- Opciones de despliegue: runtime Basalt (`basalt serve`), con seleccion de drafter (`--drafter dflash2` o `--drafter mtp`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt (este) | 35B totales / 3B activos | no disponible | NVFP4 + int8 + Q8_0 | Apache 2.0 | Hugging Face, runtime Basalt |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| kitaniai/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 (heredada) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter (5 capas) | no disponible | BF16 | no disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Modelo sin censura: la ablacion Heretic 2.1.0 elimina parte de los filtros de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo de lenguaje generalista, el riesgo es el habitual del modelo base.
- Idiomas: no se especifican los idiomas soportados en los metadatos; no se puede garantizar calidad multilingue.
- Contexto: la longitud de contexto no esta documentada en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede infringir normativas locales; el usuario asume la responsabilidad legal.
- Formato propietario: el fichero `.basalt` solo es compatible con el runtime Basalt; no hay pesos en safetensors ni GGUF listos para otros motores de inferencia.
- Dependencia de versiones: los pesos se convirtieron con commits concretos del arbol Basalt (`53aa09a6`, `7981201a`, `c1de4a28`); cambios en el runtime pueden afectar la compatibilidad.
- Cuantizacion agresiva: NVFP4 en expertos enrutados e int8 en proyecciones densas pueden degradar la calidad frente al checkpoint BF16; no se han publicado metricas de degradacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint sin censura de Kitani: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
