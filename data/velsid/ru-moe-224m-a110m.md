# Velsid/ru-moe-224m-a110m

## Resumen

MoE-24 es un modelo de lenguaje pequeño en ruso, desarrollado por Velsid y entrenado desde cero, con 223,6 millones de parámetros totales y unos 110,3 millones activos por token. Forma parte de un experimento controlado de comparación entre arquitecturas densas y MoE (mixture of experts) con el mismo presupuesto de cómputo por token, el mismo tokenizador, corpus, profundidad y ancho, variando únicamente el bloque MLP. El objetivo es medir de forma aislada el efecto de la esparsidad en modelos de escala reducida.

El modelo se distribuye en dos variantes: `base/` (preentrenado sin ajuste de instrucciones) y `chat/` (tras SFT v3 y DPO). Usa una arquitectura transformer de 12 capas con dimensión 768, 12 cabezas, RoPE, QK-norm, activación ReLU² y embeddings atados, con 24 expertos y top-8 por token. Su contexto es de 1024 tokens y está orientado exclusivamente al ruso. Es relevante como referencia reproducible para investigar MoE a pequeña escala, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 12 capas, d=768, 12 cabezas, RoPE, QK-norm, ReLU², embeddings atados; MoE con 24 expertos, top-8, hidden por experto 384 (8 × 384 = 3072) |
| Parametros totales | 223.568.929 |
| Parametros activos | 110.322.721 por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en bf16 para capas lineales y fp32 para embeddings) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 (pesos) |
| Formato de pesos | safetensors / PyTorch (módulo PyTorch propio, no `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 12 capas y dimensión 768 con 12 cabezas de atención, RoPE, QK-norm, activación ReLU² y embeddings atados entre entrada y cabeza de salida. El bloque MLP se sustituye por una capa MoE con 24 expertos, selección top-8 y dimensión oculta por experto de 384, de modo que el ancho efectivo del MLP activo (8 × 384 = 3072) coincide con el del modelo denso de control. Las capas MoE usan un kernel Triton de grouped-GEMM en GPU y una ruta en PyTorch puro en CPU. El tokenizador es un BPE propio de 32k con tokens de chat `<|user|>`, `<|assistant|>` y `<|endoftext|>`.

El preentrenamiento consume 3.000 millones de tokens de Wikipedia en ruso y FineWeb-2 (rus_Cyrl), en una versión filtrada por clústeres (`ru110_clean`, con 178.710 documentos de FineWeb-2 eliminados por pertenecer a clústeres temáticos excluidos). El ajuste de instrucciones (SFT v3) usa 110.488 ejemplos de d0rj/alpaca-cleaned-ru y t-tech/T-Wix (respuestas ≤ 700 tokens), más 20.497 pares de preguntas factuales cortas destiladas de la API de DeepSeek, excluyendo las 500 preguntas de evaluación. El DPO se aplica sobre 4.281 pares de preferencia con β=0,1, lr=3e-06, NLL sobre la respuesta elegida con α=0,2, 267 pasos y router congelado; la respuesta elegida es la referencia corta de DeepSeek y la rechazada es una respuesta incorrecta del propio modelo identificada por comprobación de palabras clave.

## Capacidades

- Generación de texto en ruso, con modo base (continuación) y modo chat con roles `<|user|>` / `<|assistant|>`.
- Finalización de frases tipo cloze y respuesta a preguntas factuales cortas en ruso.
- Ajuste de instrucciones mediante SFT y alineación mediante DPO sobre pares de preferencia.
- Razonamiento de un solo paso: no hay modo de pensamiento explícito ni cadena de razonamiento entrenada.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de visión, audio ni multimodalidad.
- Multilingüismo limitado al ruso; inglés y código están fuera de distribución según el autor.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo sirve como punto de control reproducible para comparar esparsidad frente a densidad con idéntico presupuesto de cómputo, gracias a su diseño experimental controlado y al código público del repositorio.
- Evaluación de kernels Triton: las capas MoE con grouped-GEMM permiten validar y medir el rendimiento de kernels de expertos agrupados en GPU frente a la ruta en PyTorch puro en CPU.
- Generación de texto ruso experimental: continuación de frases y completado de texto corto en aplicaciones de demostración o notebooks de investigación, dado el contexto de 1024 tokens.
- Respuesta a preguntas factuales cortas en ruso: el modo chat responde preguntas simples de conocimiento general con respuestas de hasta 48 o 200 tokens, útil como banco de pruebas de evaluación por palabras clave.
- Estudio de alineación con DPO: los pares de preferencia y el pipeline de entrenamiento documentado permiten reproducir experimentos de DPO en modelos pequeños.
- Prototipado de tokenizadores y pipelines de datos en ruso: el tokenizador BPE de 32k y los scripts de preprocesado de FineWeb-2 y Wikipedia rusa son reutilizables en otros proyectos.
- Docencia y divulgación: como ejemplo didáctico de implementación completa de MoE desde cero en PyTorch, con receta de entrenamiento y comparativa densa/MoE publicadas.

## Benchmarks y rendimiento

Resultados sobre 500 preguntas factuales en ruso con puntuación por palabra clave exacta. `cloze` = el modelo preentrenado completa una frase; `t48`/`t200` = respuesta de chat, decodificación greedy, hasta 48/200 tokens.

| Modelo | Params | Val loss (orig) | Val loss (clean) | Pretrain cloze | SFT v3 t48 | Chat t48 | Chat t200 |
|---|---|---|---|---|---|---|---|
| Dense 110M | 110M | 2,8201 | 2,7972 | 89 | 104 | 113 | 113 |
| MoE-24 (224M total, ~110M activos) | 224M | 2,7898 | 2,7450 | 118 | 127 | 129 | 129 |
| MoE-64 (507M total, ~110M activos) | 507M | 2,7765 | 2,7308 | 118 | 114 | 121 | — |
| MoE-64, segundo epoch de preentrenamiento | 507M | 2,6945 | 2,6487 | 137 | 134 | 157 | 157 |

Notas del autor: una sola semilla por modelo; la puntuación por palabras clave tiene falsos positivos y negativos; el ruido de generación es de aproximadamente ±5 respuestas entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,0 GB; con pesos en bf16 (capas lineales) y fp32 (embeddings) la inferencia completa cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte bf16; el autor menciona el uso de un kernel Triton para GPU, sin especificar modelos concretos. Para la ruta CPU existe un camino en PyTorch puro.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) dado el tamaño reducido de los pesos.
- Opciones de despliegue: no es una arquitectura `transformers`, por lo que no es compatible directamente con vLLM, TGI, llama.cpp u Ollama. El despliegue se realiza mediante el código del repositorio `vel5id/ru-moe-vs-dense` (`python generate.py models/ru-moe-224m-a110m/chat "..."`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params totales | Params activos | Contexto | Val loss (clean) | Chat t48 | Licencia |
|---|---|---|---|---|---|---|
| Dense 110M (control del mismo estudio) | 110M | 110M | 1024 | 2,7972 | 113 | Apache-2.0 |
| MoE-24 (este modelo) | 224M | ~110M | 1024 | 2,7450 | 129 | Apache-2.0 |
| MoE-64 | 507M | ~110M | 1024 | 2,7308 | 121 | Apache-2.0 |

La comparación relevante es interna al estudio: con el mismo cómputo activo por token, MoE-24 obtiene mejor pérdida de validación y más respuestas correctas que el modelo denso de 110M, mientras que MoE-64 con un solo epoch no supera a MoE-24 en la tarea de chat. No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación pequeño: el autor advierte explícitamente de que alucina hechos con confianza y no es seguro para ningún uso en producción.
- Solo ruso: el inglés y el código están fuera de distribución.
- Contexto muy limitado (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Evaluación con una sola semilla por modelo y puntuación por palabras clave con falsos positivos y negativos; el ruido de generación es de ±5 respuestas.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- No es compatible con `transformers`, vLLM, llama.cpp ni Ollama; requiere el código propio del repositorio.
- Licencia de pesos Apache-2.0, pero los datos de entrenamiento conservan sus propias licencias (FineWeb-2 y T-Wix: ODC-By; alpaca-cleaned-ru: CC BY 4.0; Wikipedia: CC BY-SA) y parte de los datos de SFT se generaron con la API de DeepSeek, lo que puede condicionar el uso comercial.
- Sin datos publicados de cuantización ni de rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Velsid/ru-moe-224m-a110m
- Repositorio de código: https://github.com/vel5id/ru-moe-vs-dense
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
- Dataset T-Wix: https://huggingface.co/datasets/t-tech/T-Wix
- Dataset Wikipedia RU: https://huggingface.co/datasets/danasone/wikipedia_ru
