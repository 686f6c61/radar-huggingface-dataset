# synthetic-minds/Inkling-2-Mini-Infall_TT-GGUF

## Resumen

Inkling-2-Mini-Infall_TT-GGUF es una cuantización comunitaria en formato GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario synthetic-minds bajo el esquema Prism Dynamic 2.0 de PrismMLX. El modelo original, desarrollado por Thinking Machines Lab y publicado el 20 de noviembre de 2026, es un transformer autorregresivo con arquitectura de bucle (looped transformer) y capas de mezcla de expertos (MoE) dispersas: 24 capas de decodificador con las 12 centrales reutilizadas tres veces, lo que resulta en 48 aplicaciones de capa por token generado.

El modelo cuenta con 26.070.385.152 parámetros totales (aproximadamente 26,4 mil millones) y un camino activo de unos 3,4 mil millones de parámetros, que ascienden a unos 5,4 mil millones efectivos debido al bucle. Cada capa enruta cada token a 8 de sus 128 expertos. La ventana de contexto configurada alcanza 1.048.576 tokens, con atención híbrida local/global y ventana deslizante de 1.024 tokens.

Esta publicación es relevante porque ofrece siete recetas de cuantización GGUF (desde Q4_K_M de 17,38 GiB hasta Q8_0 de 25,91 GiB) optimizadas para Apple Silicon con aceleración Metal a través de llama.cpp, permitiendo ejecutar un modelo MoE de 26,4B en equipos con memoria unificada relativamente ajustada. Los archivos son solo de generación de texto: no incluyen el proyector de visión del modelo multimodal original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer autorregresivo con bucle y MoE disperso |
| Parametros totales | 26.070.385.152 (~26,4B) |
| Parametros activos | ~3,4B (~5,4B efectivos con bucle) |
| Longitud de contexto | 1.048.576 tokens configurados; ventana deslizante de 1.024 |
| Tipos de cuantizacion | Q4_K_M, Q5_K_S, Q5_K_M, Q6_K_S, Q6_K, Q6_K_L, Q8_0 (Prism Dynamic 2.0, precisión mixta) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El backbone lingüístico es un transformer autorregresivo con bucle (`inkling2_loop`). Define 24 capas de decodificador; las 12 centrales comparten pesos y se ejecutan tres veces, lo que da 48 aplicaciones de capa por token generado. Cada capa enruta cada token a 8 de sus 128 expertos, con un ancho de feed-forward por experto de 1.152 y un tamaño oculto de 2.304. La atención es híbrida local/global con ventana deslizante de 1.024 tokens, y el vocabulario del tokenizador tiene 201.024 entradas. El modelo original es multimodal (incluye un vision transformer para entrada de imagen), pero estos GGUF contienen únicamente el decodificador de lenguaje, sin tensores de visión ni proyector.

La cuantización Prism Dynamic 2.0 de PrismMLX emplea diseños de tensores de precisión mixta: mantiene las matrices de atención y salida en Q8_0 mientras reduce las proyecciones de expertos enrutados, que concentran el peso de almacenamiento. El repositorio incluye mediciones de calidad frente a Q8_0 (divergencia KL, acuerdo top-1 y perplejidad). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional (checkpoints etiquetados como conversational y text-generation).
- Razonamiento y generación de código y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el modelo declara soporte de inglés y multilingüe.
- Capacidades especiales: el modelo base es multimodal con entrada de imagen, pero estos GGUF no incluyen el proyector de visión.
- Contexto largo: configuración de hasta 1.048.576 tokens, sujeto a la gestión de KV cache en llama.cpp mediante el parámetro `-c`.

## Casos de uso

- Asistente conversacional local en Apple Silicon: ejecución mediante llama.cpp con Metal sobre memoria unificada, usando Q4_K_M (17,38 GiB) o Q5_K_S (17,85 GiB) para presupuestos ajustados y Q8_0 (25,91 GiB) como referencia de fidelidad.
- Procesamiento de documentos extensos: la configuración admite hasta 1M de tokens de contexto, adecuada para resúmenes y preguntas sobre corpus largos, aunque el KV cache crece con el contexto y consume memoria adicional más allá del archivo del modelo.
- Generación de texto en pipelines de CI/CD o herramientas de línea de comandos: los GGUF son compatibles con llama.cpp, lo que permite integrarlos en scripts y flujos automatizados sin depender de APIs externas.
- Prototipado de aplicaciones de texto sin GPU dedicada: el tamaño reducido del Q4_K_M permite probar un MoE de 26,4B en equipos con memoria unificada limitada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de calidad (divergencia KL, acuerdo top-1, perplejidad) frente a Q8_0, útil para elegir el nivel de precisión según el presupuesto de memoria.
- Despliegue de inferencia en entornos con backend Metal: los comandos del repositorio apuntan a aceleración Metal a través de llama.cpp, orientados específicamente a Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio sí incluye mediciones de calidad de la cuantización (divergencia KL, acuerdo top-1 y perplejidad frente a Q8_0), pero los valores concretos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 17,38 GiB (Q4_K_M) y 25,91 GiB (Q8_0) solo para los pesos; hay que añadir buffers de Metal/runtime, KV cache, sobrecarga de macOS y otras aplicaciones en memoria unificada.
- GPU recomendadas: Apple Silicon con Metal (objetivo declarado del repositorio). No se especifican modelos concretos de GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (al menos ~18 GiB para Q4_K_M y ~26 GiB para Q8_0, más margen para KV cache y sistema).
- Opciones de despliegue: llama.cpp (runtime declarado), con backend Metal; el repositorio no incluye llama.cpp y requiere una build reciente con soporte para Inkling-2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Esta publicación es una cuantización comunitaria de PrismMLX (usuario Tudor Iustin), no una versión oficial de Thinking Machines Lab.
- Los archivos GGUF son solo de generación de texto: no incluyen el proyector de visión del modelo multimodal original, por lo que no admiten entrada de imagen.
- El contexto de 1M de tokens es el límite de configuración del modelo; en llama.cpp la sesión práctica se controla con `-c` y el KV cache crece con el contexto, consumiendo memoria adicional.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, siguiendo la licencia del modelo base.
- Requiere una build reciente de llama.cpp con soporte para Inkling-2 y Metal; el repositorio no incluye el runtime.
- Descargar todos los GGUF es innecesario: cada archivo es una alternativa de precisión del mismo decodificador; basta con elegir uno.

## Enlaces

- Hugging Face: https://huggingface.co/synthetic-minds/Inkling-2-Mini-Infall_TT-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del cuantizador: https://huggingface.co/tudor-iustin22
- PrismMLX: https://github.com/tudor-22/PrismMLX
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ggml: https://github.com/ggml-org/ggml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
