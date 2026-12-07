# Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado en formato Basalt (version 2) del checkpoint sin censura de Qwen4-35B-A3B publicado por Kitani. El modelo base es un transformer de mezcla de expertos (MoE) de Qwen, del que se ha eliminado el alineamiento de seguridad mediante la tecnica Heretic 2.1.0 (ablacion ortogonal que preserva la magnitud) aplicada sobre 34 tensores de proyeccion. El autor del empaquetado, Shockem, distribuye los pesos en un unico fichero `.basalt` de 43,582 GiB que combina expertos enrutados en NVFP4, proyecciones densas en int8, tabla n-gram en Q8_0 y un drafter de bloques DFlash 2.

La relevancia de esta ficha radica en su formato de distribucion: no es un repositorio de safetensors ni GGUF al uso, sino un contenedor pensado para el runtime Basalt, que integra decodificacion especulativa (DFlash 2 o MTP) y una tabla n-gram de gran tamano (160.003.584 filas de 128 dimensiones) para acelerar la generacion. Esto lo hace interesante para quienes evaluan despliegues de MoE de ~35B parametros totales con ~3B activos en una sola GPU.

El modelo conserva la torre de vision del checkpoint original y el cabezal MTP, por lo que mantiene capacidades multimodales y de decodificacion especulativa nativa. La licencia es Apache 2.0, heredada del modelo Qwen original a traves del checkpoint de Kitani.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion, GDN y proyecciones de experto compartido; incluye torre de vision y cabezal MTP |
| Parametros totales | 35B (segun denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas, una escala FP32 por fila, amax/127), Q8_0 (tabla n-gram, embeddings de token y cabezal de salida), Q2_0 (blobs de experto del MTP), BF16 (drafter DFlash 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato Basalt version 2), 43,582 GiB / 46.795.561.695 bytes |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos derivado de Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token. La arquitectura incluye proyecciones de atencion, capas GDN (probablemente un mecanismo de atencion lineal o gated) y proyecciones de experto compartido, ademas de una torre de vision (`model.visual.*`) y un cabezal MTP (multi-token prediction) para decodificacion especulativa. El checkpoint de Kitani modifica 34 tensores de proyeccion mediante Heretic 2.1.0, una ablacion ortogonal que preserva la magnitud, manteniendo el layout upstream completo, incluidos vision y MTP.

El empaquetado de Shockem no reentrena el modelo: convierte los pesos. Los expertos enrutados se cuantizan a NVFP4 con la regla de Model Optimizer mediante `convert.py`; las proyecciones densas se almacenan como filas int8 con escala FP32 por fila (amax/127), y son la unica copia de esas capas (no se incluyen los tensores Q6_K). La tabla n-gram se cuantiza a Q8_0 desde los shards BF16 `ngram_embedding` originales (128 shards, 160.003.584 filas de 128). Se anade el drafter de bloques DFlash 2 de RadixArk (5 capas, tamano de bloque 8, lee las capas objetivo 19, 23, 27, 31 y 35, almacenado en BF16, 754 MiB) y se conserva el MTP propio del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidades multimodales: conserva la torre de vision (`model.visual.*`) y el proyector de vision (`vision/mmproj`), por lo que puede procesar imagenes junto a texto.
- Generacion de codigo y matematicas: capacidades tipicas del modelo base, no verificadas con benchmarks en la informacion disponible.
- Decodificacion especulativa integrada: drafter DFlash 2 de bloques (por defecto en una GPU) y cabezal MTP (por defecto con varias GPU o con `--drafter mtp`).
- Tabla n-gram de gran tamano para acelerar la generacion mediante recuperacion de secuencias.
- Modelo sin censura: el alineamiento de seguridad ha sido ablacionado, por lo que no rechaza peticiones por contenido sensible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en una sola GPU: gracias a la cuantizacion NVFP4 de los expertos (16,875 GiB) y al drafter DFlash 2 por defecto en un solo dispositivo, el pack permite servir un modelo de 35B totales en hardware de una sola GPU con memoria suficiente, algo inviable en BF16.
- Generacion acelerada con decodificacion especulativa: el drafter de bloques DFlash 2 y el cabezal MTP permiten reducir la latencia por token en produccion, adecuado para aplicaciones interactivas donde el tiempo de respuesta es critico.
- Investigacion sobre alineamiento y seguridad: al ser una version ablacionada con Heretic 2.1.0, sirve para estudiar el efecto de la ablacion ortogonal sobre el comportamiento del modelo y comparar con el checkpoint original de Qwen.
- Procesamiento de documentos con imagenes: la torre de vision conservada permite tareas de OCR, descripcion de imagenes o respuesta a preguntas visuales dentro de un pipeline multimodal.
- Experimentacion con el runtime Basalt: el formato `.basalt` version 2 y las opciones `--drafter dflash2` / `--drafter mtp` lo convierten en un banco de pruebas para evaluar estrategias de decodificacion especulativa en MoE.
- Evaluacion de cuantizacion mixta: la combinacion de NVFP4, int8, Q8_0 y Q2_0 en un mismo fichero permite medir el impacto de cada esquema de cuantizacion sobre la calidad y el rendimiento en tareas concretas.
- Generacion de contenido sin restricciones de alineamiento: util en entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin filtros de seguridad, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.basalt` ocupa 43,582 GiB, por lo que se necesita al menos esa cantidad de memoria para cargarlo completo; con overhead del runtime, se recomienda 48 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB, o cualquier GPU con 48 GB o mas (por ejemplo, RTX 6000 Ada, L40S). No cabe en GPU de consumo de 24 GB sin particionado adicional no documentado.
- Cabe en consumer GPU: no con el fichero completo; la RTX 4090 (24 GB) no dispone de memoria suficiente para los 43,582 GiB del pack.
- Opciones de despliegue: runtime Basalt (`basalt serve models/Qwen4-35B-A3B-Uncensored-NVFP4.basalt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor indica que en una GPU se usa el drafter DFlash 2 por defecto y con varias GPU el MTP, lo que sugiere que la decodificacion especulativa es parte del rendimiento esperado, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | `.basalt` | Hugging Face (218.466 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| kitaniai/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | Apache 2.0 (heredada) | safetensors BF16 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter (5 capas, BF16, 754 MiB) | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura: la ablacion Heretic elimina el alineamiento de seguridad, por lo que puede generar contenido sensible, ofensivo o ilegal sin rechazo. El uso en produccion requiere filtros externos y revision legal.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks en la informacion disponible; la ablacion puede degradar capacidades respecto al modelo original.
- Limitaciones de contexto e idioma: no se dispone de datos sobre longitud de contexto ni idiomas soportados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen y el checkpoint de Kitani pueden tener terminos adicionales; conviene revisar `LICENSE` y las condiciones del modelo original.
- Dependencia del runtime Basalt: el formato `.basalt` version 2 no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Requisito de memoria elevado: 43,582 GiB de fichero impiden el despliegue en GPU de consumo de 24 GB.
- Cuantizacion agresiva: NVFP4 en expertos y Q2_0 en el MTP pueden introducir perdida de calidad no cuantificada en la informacion disponible.
- Fecha de creacion futura (2026-12-04): la metadata del repositorio indica fechas posteriores a la actualidad, lo que puede indicar un error de registro o un modelo de caracter experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint sin censura de Kitani: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Drafter DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
