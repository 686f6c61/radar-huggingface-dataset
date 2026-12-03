# thinkingmachines/TML-d24-varloop-research

## Resumen

TML-d24-varloop-research es un modelo multimodal de investigación desarrollado por Thinking Machines Lab, Inc. que acepta entradas de texto e imagen y genera texto. Se trata de la variante de bucle variable (variable-loop) de Inkling 2 Mini: mientras que este último ejecuta sus capas con bucle un número fijo de veces, en TML-d24-varloop-research el número de pasadas por las capas bucleadas puede elegirse en tiempo de inferencia sobre un único conjunto de pesos. Esta característica lo convierte en una herramienta útil para estudiar cómo afecta el cómputo adicional por bucle al comportamiento interno y a las capacidades globales del modelo.

Arquitectónicamente es un transformer decoder-only de 24 capas con capas de feed-forward de tipo Mixture-of-Experts disperso (MoE): las 12 capas centrales se ejecutan un número variable de veces compartiendo pesos, y cada token se enruta a 8 de 128 expertos. El modelo tiene 26.400 millones de parámetros totales y 3.400 millones de parámetros activos por token en una pasada, cifra que crece aproximadamente 1.000 millones por cada pasada adicional. Es nativamente multimodal, con un vision transformer que proyecta imágenes y texto a un espacio oculto compartido, y soporta una ventana de contexto de hasta 1 millón de tokens.

Se distribuye como pesos abiertos bajo licencia Apache 2.0, en un único checkpoint de unos 20 GB con precisión mixta NVFP4 y MXFP8, lo que permite ejecutarlo en una sola máquina con al menos 32 GB de memoria de GPU o unificada. Es relevante ahora porque ofrece a la comunidad de investigación una vía limpia para comparar el efecto del cómputo recurrente sobre un mismo conjunto de pesos, algo que los modelos de bucle fijo no permiten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 24 capas con MoE disperso y 12 capas centrales bucleadas con pesos compartidos; atención híbrida local/global; vision transformer para imágenes |
| Parametros totales | 26.400 millones (26.388.646.440 segun safetensors) |
| Parametros activos | 3.400 millones a 1 pasada; 5.400 millones a 3 pasadas; 7.400 millones a 5 pasadas (aprox. +1.000 millones por pasada) |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | NVFP4 (capas de expertos), MXFP8 (últimas cuatro capas), BF16 (resto); versiones GGUF cuantizadas disponibles via llama.cpp y Unsloth |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de precisión mixta nativa NVFP4/MXFP8/BF16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal con 24 capas decoder-only. Las 12 capas centrales comparten pesos y se ejecutan un número variable de veces elegido en inferencia; el modelo fue entrenado con entre 1 y 5 pasadas. Cada capa enruta cada token a 8 de 128 expertos (MoE disperso). La atención combina capas locales y globales. La multimodalidad es nativa: un vision transformer codifica las imágenes, y las entradas de imagen y texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder. Para imágenes, se recomienda que cada dimensión esté entre 40 px y 4096 px.

En cuanto al entrenamiento, TML-d24-varloop-research comparte el preentrenamiento y la primera etapa de midtraining con Inkling 2 Mini. Durante el resto del midtraining se entrenó con 1 a 5 pasadas por las capas bucleadas, muestreadas en una proporción 1:2:6:2:1, y después se hizo post-entrenamiento con 3 pasadas. Dado que las 3 pasadas dominaron el entrenamiento una vez introducido el bucle, el rendimiento con otros recuentos de pasadas puede infravalorar lo que lograrían modelos entrenados específicamente para esos recuentos. Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas, de terceros, generados internamente y sintéticos, con procesos de limpieza, deduplicación y filtrado. El autor advierte que las etapas posteriores de entrenamiento difieren de las de Inkling 2 Mini, por lo que no conviene comparar ambos modelos directamente.

## Capacidades

- Generación de texto y razonamiento autorregresivo con ventana de contexto de hasta 1 millón de tokens.
- Comprensión de imágenes (image-text-to-text): acepta entradas de imagen y texto de forma conjunta.
- Razonamiento con cómputo ajustable: el número de pasadas por las capas bucleadas (1 a 5) puede fijarse en inferencia para intercambiar cómputo por capacidad.
- Soporte multilingüe general, con inglés como idioma principal.
- Uso conversacional multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y disponibilidad en múltiples frameworks de inferencia.
- Soporte de post-entrenamiento mediante Miles y SkyRL.
- No se especifican en la información disponible capacidades de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Investigación sobre modelos bucleados: permite comparar, con un único conjunto de pesos, cómo afecta el número de pasadas al cómputo interno y a las capacidades, aislando el efecto del cómputo recurrente sin variar los parámetros.
- Análisis de eficiencia cómputo/capacidad: ajustar las pasadas de 1 a 5 en inferencia permite trazar curvas de rendimiento frente a cómputo para estudiar el equilibrio óptimo en despliegues reales.
- Procesamiento de documentos largos con imágenes: con 1 millón de tokens de contexto y entrada de imagen, puede ingerir informes, manuales o expedientes extensos que combinen texto y figuras.
- Experimentos de multimodalidad en investigación: su vision transformer nativo y su espacio oculto compartido lo hacen adecuado para estudiar la fusión de modalidades texto-imagen.
- Prototipado en hardware de consumo: al requerir solo 32 GB de memoria, se puede ejecutar en una RTX 5090, RTX PRO 6000 Blackwell, DGX Spark o un Mac con 32 GB, lo que facilita la experimentación local.
- Post-entrenamiento y ajuste fino: con soporte para Miles y SkyRL, sirve como base para experimentos de RL y post-entrenamiento sobre arquitecturas bucleadas.
- Evaluación comparativa de arquitecturas MoE: sus 8 de 128 expertos por token permiten estudiar enrutamiento y especialización de expertos en un modelo de 26.400 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card menciona una tabla de evaluaciones con puntuaciones para 1 a 5 pasadas frente a Inkling 2 Mini (que siempre ejecuta 3 pasadas), con porcentajes excepto en PMPP-Hard (área bajo la curva), pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria: al menos 32 GB de GPU o memoria unificada para el checkpoint nativo de ~20 GB.
- Configuraciones de ejemplo validadas por el autor: 1x NVIDIA DGX Spark; 1x GPU NVIDIA con 32 GB o más de VRAM (por ejemplo, GeForce RTX 5090 o RTX PRO 6000 Blackwell); Mac con Apple silicon y 32 GB o más de memoria unificada (por ejemplo, Mac mini).
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y en Mac con 32 GB de memoria unificada.
- Precisión nativa: NVFP4 y MXFP8, sin necesidad de cuantización adicional; también hay versiones GGUF cuantizadas.
- Frameworks de despliegue: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth, llama.cpp (GGUF), Llama App, Ollama y Exo Labs (Apple silicon).
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Pasadas bucleadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research | 26,4B / 3,4B (1 pasada) | 1M tokens | 1 a 5 (variable en inferencia) | Apache 2.0 | Pesos abiertos en Hugging Face |
| Inkling 2 Mini | 26,4B / no disponible en detalle | No disponible | Fijas (3) | No disponible | Pesos abiertos |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificado en la información es Inkling 2 Mini, del que TML-d24-varloop-research es la variante de bucle variable. Ambos comparten preentrenamiento y primera etapa de midtraining, pero difieren en las etapas posteriores, por lo que el autor desaconseja compararlos directamente. No se dispone de datos de benchmarks ni de especificaciones detalladas de Inkling 2 Mini en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo publica para apoyar la investigación sobre modelos bucleados, no como producto listo para producción.
- El rendimiento con recuentos de pasadas distintos de 3 puede infravalorarse, ya que el post-entrenamiento se hizo con 3 pasadas.
- No debe compararse directamente con Inkling 2 Mini por diferencias en las etapas posteriores de entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: los datos de entrenamiento provienen de internet y fuentes de terceros; no se detallan análisis de sesgo en la información disponible.
- Idiomas: soporte principal de inglés y multilingüe general, sin lista explícita de idiomas.
- Licencia Apache 2.0 permite uso comercial, pero existe una Model Acceptable Use Policy adicional que debe respetarse.
- No está disponible vía API (incluido Tinker); solo se distribuye como pesos abiertos.
- Requiere al menos 32 GB de memoria, lo que excluye GPU de consumo de gama media-baja.

## Enlaces

- Hugging Face: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Blog de Inkling 2 Mini en Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF: https://huggingface.co/ggml-org/TML-d24-varloop-research-GGUF
- Llama App: https://llama.app/
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
