# tudor-iustin22/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es una cuantización comunitaria en formato GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario tudor-iustin22 bajo el nombre de receta Prism Dynamic 2.0 Quant, generada con la herramienta PrismMLX. El modelo base, desarrollado por Thinking Machines Lab y publicado el 20 de noviembre de 2026, es un transformer autorregresivo con arquitectura de bucle (looped transformer) y capas feed-forward de mezcla dispersa de expertos (MoE). Cuenta con 26.400 millones de parámetros totales, unos 3.400 millones activos y aproximadamente 5.400 millones efectivos gracias al bucle de capas.

La relevancia de esta ficha radica en que ofrece el modelo en siete recetas GGUF de precisión mixta (desde Q4_K_M de 17,38 GiB hasta Q8_0 de 25,91 GiB), pensadas para ejecutarse en Apple silicon con aceleración Metal a través de llama.cpp. El modelo base es multimodal (admite entrada de imagen mediante un vision transformer), pero estos GGUF contienen únicamente el decodificador de lenguaje: no incluyen tensores de visión ni proyector separado.

La ficha describe tanto las características del modelo base como las particularidades de esta cuantización comunitaria, que no es una publicación oficial de Thinking Machines Lab. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con bucle (looped transformer) y MoE disperso; tipo `inkling2_loop` |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B); ~5.400 millones efectivos con el bucle |
| Longitud de contexto | 1.048.576 tokens configurados; ventana deslizante de 1.024 tokens en atención híbrida local/global |
| Tipos de cuantizacion | Q4_K_M, Q5_K_S, Q5_K_M, Q6_K_S, Q6_K, Q6_K_L, Q8_0 (precisión mixta Prism Dynamic 2.0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales de arquitectura: 24 capas de decodificador, de las cuales las 12 centrales comparten pesos y se ejecutan tres veces (48 aplicaciones de capa por token generado); tamaño oculto de 2.304; 128 expertos enrutados por capa con top-8 por token; anchura feed-forward de experto de 1.152; vocabulario del tokenizador de 201.024 entradas.

## Arquitectura y entrenamiento

El backbone de lenguaje es un transformer autorregresivo con bucle: define 24 capas de decodificador y las 12 capas centrales comparten pesos, ejecutándose tres veces, lo que resulta en 48 aplicaciones de capa por cada token generado. Cada capa enruta cada token a 8 de sus 128 expertos (top-8), con una anchura feed-forward de experto de 1.152. Este diseño incrementa el cómputo por token sin aumentar proporcionalmente el número de matrices de pesos activas, de forma análoga a un modelo denso convencional. La atención es híbrida local/global con una ventana deslizante de 1.024 tokens, y el contexto configurado alcanza 1.048.576 tokens.

El modelo base incluye además un vision transformer que permite entrada de imagen, aunque los GGUF de este repositorio contienen solo el decodificador de lenguaje. Los detalles sobre datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización Prism Dynamic 2.0 emplea diseños de tensores de precisión mixta que mantienen las matrices de atención y salida en Q8_0 mientras reducen las proyecciones de expertos enrutados, que son las de mayor peso en almacenamiento. Se incluyen mediciones de calidad (divergencia KL, acuerdo top-1 y perplejidad frente a Q8_0), aunque los valores concretos no aparecen en la información disponible.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento y generación de código y matemáticas: capacidades propias de un modelo de lenguaje generalista, aunque no hay benchmarks publicados en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad multimodal (visión): el modelo base la soporta mediante vision transformer, pero estos GGUF no incluyen el proyector de visión ni tensores de imagen; son exclusivamente de generación de texto.
- Contexto largo: hasta 1.048.576 tokens configurados, con atención híbrida local/global y ventana deslizante de 1.024 tokens.
- Etiquetas think: la model card no menciona modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Ejecución local en Apple silicon: los GGUF están optimizados para llama.cpp con Metal en Mac con memoria unificada; un Mac con 32 GB de memoria unificada puede ejecutar la variante Q4_K_M (17,38 GiB) o Q5_K_S (17,85 GiB) dejando margen para el KV cache y el sistema operativo.
- Asistente conversacional de contexto largo: con hasta 1M de tokens configurados, el modelo puede mantener conversaciones o procesar documentos extensos; en la práctica el límite se controla con el parámetro `-c` de llama.cpp, ya que el KV cache crece con el contexto y consume memoria adicional.
- Prototipado y evaluación de modelos MoE con bucle: investigadores que quieran estudiar el comportamiento de un transformer con capas compartidas y ejecución repetida pueden desplegar estas cuantizaciones en hardware de consumo sin necesidad de GPUs de datacenter.
- Generación de texto en entornos con presupuesto de memoria ajustado: la variante Q4_K_M (17,38 GiB) es la más pequeña y está pensada para presupuestos de memoria unificada estrechos.
- Integración en pipelines de texto con llama.cpp: el formato GGUF y la compatibilidad con endpoints permiten servir el modelo mediante servidores compatibles con la API de llama.cpp en infraestructura local.
- Referencia de calidad para cuantizaciones: la variante Q8_0 (25,91 GiB) sirve como referencia completa de Q8 para comparar la degradación de las variantes Q4, Q5 y Q6 mediante las métricas de divergencia KL, acuerdo top-1 y perplejidad incluidas en la model card.
- Aplicaciones de solo texto donde no se necesita visión: al no incluir proyector de visión, estos GGUF son adecuados para tareas puramente textuales y evitan la sobrecarga de los tensores multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que se incluyen mediciones de calidad (divergencia KL, acuerdo top-1 y perplejidad frente a Q8_0) para las distintas recetas de cuantización, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el peso en disco de cada GGUF es el siguiente: Q4_K_M 17,38 GiB; Q5_K_S 17,85 GiB; Q5_K_M 19,76 GiB; Q6_K_S 22,39 GiB; Q6_K 23,00 GiB; Q6_K_L 23,62 GiB; Q8_0 25,91 GiB. A esto hay que sumar los buffers de Metal/runtime, el KV cache (que crece con el contexto), la sobrecarga de macOS y otras aplicaciones.
- GPU recomendadas: el repositorio está orientado a Apple silicon con aceleración Metal a través de llama.cpp. No se especifican GPUs NVIDIA o AMD en la información disponible.
- ¿Cabe en GPU de consumo? En Apple silicon, sí: las variantes Q4_K_M y Q5_K_S caben en equipos con 32 GB de memoria unificada; las variantes Q6 y Q8 requieren más memoria (aproximadamente 24-32 GB o más, considerando el KV cache y el sistema). No hay datos sobre GPUs de consumo NVIDIA/AMD.
- Opciones de despliegue: llama.cpp (runtime recomendado, con una build reciente que incluya Metal y soporte para Inkling-2); el repositorio no incluye llama.cpp. Los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoría (MoE con bucle de ~26B parámetros totales y ~3,4B activos).

## Limitaciones y advertencias

- Es una cuantización comunitaria de Tudor Iustin (PrismMLX), no una publicación oficial de Thinking Machines Lab; la calidad y el soporte dependen del autor de la cuantización.
- Los GGUF son solo de texto: no incluyen el proyector de visión ni tensores de imagen del modelo base multimodal, por lo que no pueden procesar imágenes.
- El contexto de 1.048.576 tokens es el límite de configuración del modelo; en llama.cpp el contexto práctico se controla con `-c` y el KV cache consume memoria adicional más allá del archivo del modelo.
- La precisión mixta de Prism Dynamic 2.0 reduce las proyecciones de expertos enrutados, lo que puede introducir degradación de calidad frente a Q8_0; las métricas concretas no están disponibles en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales.
- El repositorio tiene un tamaño total de 161,0 GB porque contiene las siete variantes; descargar todas es innecesario, basta con elegir un archivo.
- Se requiere una build reciente de llama.cpp con soporte para Inkling-2 y Metal; versiones antiguas pueden no cargar la arquitectura `inkling2_loop`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tudor-iustin22/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/ggml
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- PrismMLX (cuantizador): https://github.com/tudor-22/PrismMLX
- Soporte Apple silicon: https://support.apple.com/mac
- Metal (Apple): https://developer.apple.com/metal/
