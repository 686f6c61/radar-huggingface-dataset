# wrenwar/flint-v1.1-nvfp4-gguf

## Resumen

Flint 1.1 NVFP4 GGUF es una conversión no oficial al formato GGUF del modelo RecursiveSI/flint-v1.1-nvfp4, realizada por el usuario wrenwar para su uso con llama.cpp sobre GPUs NVIDIA con CUDA. El modelo original lo desarrolla RecursiveSI y este repositorio únicamente repaqueta los pesos cuantizados en NVFP4 (W4A16) al layout de bloques de ggml sin recuantizar, de modo que los valores de 4 bits y las escalas de bloque FP8 E4M3 se copian bit a bit. Es relevante porque permite ejecutar un modelo de aproximadamente 39.800 millones de parámetros en GPUs con al menos 48 GB de VRAM manteniendo el esquema de cuantización con el que el autor original entrenó y evaluó los pesos.

El modelo es exclusivamente texto a texto (sin entrada de imagen) y conserva el tokenizador y la plantilla de chat de Flint 1.0. La conversión se realizó con convert_hf_to_gguf.py de llama.cpp en el commit 59b7165 con --outtype auto, y los 47 tensores de enrutador de expertos (ffn_gate_inp) se reescribieron de F32 a BF16, lo cual es exacto porque los enrutadores de origen ya eran BF16. El resultado es que nombres, tipos y formas de tensor coinciden uno a uno con el GGUF NVFP4 oficial de Flint 1.0 de RecursiveSI, por lo que se aplican el mismo runtime y los mismos flags.

La licencia es Apache 2.0, igual que los pesos originales. No se han publicado en la información disponible datos de benchmarks, idiomas soportados ni detalles de arquitectura más allá de la presencia de enrutadores de expertos, que indica una arquitectura de mezcla de expertos (MoE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida por la presencia de 47 tensores de enrutador ffn_gate_inp; detalles completos no disponibles |
| Parametros totales | 39.785.323.896 (aproximadamente 39,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración de ejemplo con -c 262144); contexto máximo oficial no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos de 4 bits, activaciones de 16 bits), escalas de bloque FP8 E4M3 y escalas por tensor separadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero flint-v1.1-nvfp4.gguf, 22,9 GB de repositorio) |

## Arquitectura y entrenamiento

La información disponible confirma una arquitectura de mezcla de expertos: el proceso de conversión menciona 47 tensores de enrutador de expertos (ffn_gate_inp), lo que implica al menos 47 expertos en las capas feed-forward. Los pesos originales proceden de ModelOpt con esquema W4A16_NVFP4, es decir, pesos cuantizados a 4 bits con activaciones en 16 bits, y fueron entrenados y evaluados por RecursiveSI con ese mismo esquema. La conversión a GGUF no recuantiza: repaqueta los valores de 4 bits y las escalas de bloque FP8 E4M3 en el layout de bloques de ggml y almacena las escalas por tensor como tensores separados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. El tokenizador y la plantilla de chat son idénticos a los de Flint 1.0, y la configuración de inferencia recomendada emplea caché KV en BF16 y una caché compacta de ventana deslizante (sliding window) que debe mantenerse activada (sin --swa-full). El uso de --jinja y la preservación de reasoning_content al reproducir el historial de conversación sugieren soporte de un modo de razonamiento con contenido separado.

## Capacidades

- Generación de texto conversacional y de un solo turno (pipeline text-generation, etiqueta conversational).
- Razonamiento multi-turno con historial de conversación, incluyendo la preservación de reasoning_content al reenviar el historial.
- Modo de razonamiento con contenido separado (reasoning_content), compatible con la plantilla de chat Jinja.
- Procesamiento de contexto largo: la configuración de ejemplo admite hasta 262.144 tokens con caché KV en BF16.
- Inferencia local en GPUs NVIDIA mediante llama.cpp con soporte de Flint.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No soporta entrada de imagen: es exclusivamente texto a texto.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multi-turno en local: gracias al contexto de hasta 262.144 tokens y a la preservación de reasoning_content, puede mantener conversaciones largas con historial completo en un servidor llama-server desplegado en una GPU de 48 GB o más.
- Razonamiento con traza separada: el modo de razonamiento con reasoning_content permite separar el proceso interno de la respuesta final, útil en herramientas de análisis que muestran u ocultan la cadena de razonamiento.
- Procesamiento de documentos extensos: con una ventana de 262.144 tokens se pueden ingerir informes, expedientes o bases de código completas en una sola pasada para tareas de resumen y extracción.
- Despliegue en infraestructura propia con CUDA: al ser un GGUF NVFP4 compatible con llama.cpp, encaja en entornos con GPUs NVIDIA de 48 GB o más donde se quiera evitar dependencias de frameworks propietarios.
- Servicio de generación de texto autoalojado: la etiqueta endpoints_compatible y el servidor llama-server con --jinja permiten exponer una API HTTP local para integrarla en aplicaciones existentes.
- Prototipado e investigación sobre cuantización NVFP4: al conservar bit a bit los valores de 4 bits y las escalas FP8 E4M3, sirve para estudiar el comportamiento de W4A16 en inferencia real con llama.cpp.
- Evaluación comparativa frente al GGUF oficial de Flint 1.0: al coincidir nombres, tipos y formas de tensor, se puede alternar entre ambos ficheros con los mismos flags de runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al menos 48 GB de memoria de GPU recomendados para el contexto completo, según la model card.
- Tamaño del fichero de pesos: el repositorio ocupa 22,9 GB, lo que da una referencia del espacio necesario para los pesos NVFP4.
- GPUs recomendadas: NVIDIA con CUDA y 48 GB o más de VRAM (por ejemplo, A100 de 80 GB, H100, o configuraciones multi-GPU); no se especifican modelos concretos más allá del requisito de memoria.
- GPU de consumo: no se confirma que quepa en GPUs de consumo de 24 GB; el requisito indicado de 48 GB para contexto completo lo sitúa fuera del rango de una RTX 4090 de 24 GB en esa configuración.
- Opciones de despliegue: llama.cpp (llama-server) con una release que incluya soporte de Flint; se descargan los pesos con hf download.
- Flags de inferencia recomendados: -ngl all, -c 262144, -np 1, -fa on, -ctk bf16, -ctv bf16, --jinja, --temp 1, --top-p 0.95, --top-k 20, --min-p 0; no establecer --swa-full.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wrenwar/flint-v1.1-nvfp4-gguf | 39,8 mil millones | 262.144 en la config de ejemplo | NVFP4 W4A16 en GGUF | Apache 2.0 | Hugging Face (conversion no oficial) |
| RecursiveSI/flint-v1.1-nvfp4 | 39,8 mil millones (mismo modelo base) | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face (original) |
| RecursiveSI/flint-nvfp4-gguf (Flint 1.0) | no disponible | no disponible | NVFP4 en GGUF | Apache 2.0 | Hugging Face (GGUF oficial de la version 1.0) |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes ni con modelos de otras familias.

## Limitaciones y advertencias

- Conversión no oficial: no es una release de RecursiveSI; para detalles de modelo, benchmarks, convenciones de chat y limitaciones hay que remitirse a la model card de Flint 1.1.
- Solo texto: no acepta entrada de imagen.
- Requisito de memoria elevado: se recomiendan al menos 48 GB de VRAM para el contexto completo, lo que excluye GPUs de consumo de 24 GB en esa configuración.
- Dependencia de una release concreta de llama.cpp con soporte de Flint; versiones sin ese soporte no cargarán el modelo correctamente.
- Configuración delicada de la caché: debe usarse caché KV en BF16 y no desactivar la caché compacta de ventana deslizante (--swa-full), so pena de desviarse de las condiciones con las que se evaluó el modelo.
- Al reproducir el historial hay que preservar reasoning_content y usar --jinja para respetar la plantilla de chat.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe concreto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de una conversión de terceros conviene verificar la licencia y los términos de los pesos originales.
- No se han publicado benchmarks ni métricas de rendimiento para esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrenwar/flint-v1.1-nvfp4-gguf
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1-nvfp4
- Model card de Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- GGUF NVFP4 oficial de Flint 1.0: https://huggingface.co/RecursiveSI/flint-nvfp4-gguf
- Commit de llama.cpp usado en la conversión: https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
