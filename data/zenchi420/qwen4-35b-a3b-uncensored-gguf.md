# zenchi420/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta variante, publicada por el usuario zenchi420 y cuantizada por AtomicChat, aplica una edición de "abliteration" (eliminación de rechazos) sobre el modelo base mediante una dirección de reemplazo proyectada a escala 1.8, con el objetivo de eliminar los comportamientos de rechazo ante peticiones consideradas dañinas. El resultado se distribuye en múltiples niveles de cuantización que van desde 23 GB (IQ2_XXS) hasta 60 GB (Q8_0).

El modelo base es un MoE multimodal con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text) y un total de 56.376.690.560 parámetros según los pesos safetensors originales, aunque la nomenclatura comercial lo denomine "35B-A3B" (probablemente 35B totales y 3B activos por token). La edición uncensored mantiene la arquitectura del original pero modifica el comportamiento de alineación, lo que lo hace relevante para investigadores que estudian los mecanismos de rechazo en modelos alineados y para desarrolladores que necesitan modelos sin filtros de contenido para tareas de investigación controlada.

La licencia declarada es Apache 2.0, lo que permite uso comercial, aunque las implicaciones éticas y legales del contenido sin filtrar deben evaluarse por separado. El repositorio ocupa 312,2 GB e incluye tanto los GGUFs editados como un adaptador independiente para el modelo BF16 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parámetros activos | no disponible (la nomenclatura sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador para BF16 original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales (procesamiento de imagen y texto). La nomenclatura "35B-A3B" indica que el modelo tiene aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, aunque los pesos safetensors reportan 56.376 millones de parámetros totales, lo que sugiere que la cifra comercial podría referirse a una variante o que incluye componentes adicionales (como el codificador visual). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación principal de esta variante es la edición de abliteration: se calcula una dirección de rechazo en el espacio de activaciones del modelo alineado y se proyecta fuera de los pesos con una escala de 1.8. Según la model card, el modelo original rechazaba 19 de 20 prompts dañinos en inglés, mientras que la edición AD-IQ4_XS no rechazó ninguno de los 20 dañinos ni de los 20 seguros (XSTest). La fidelidad respecto al BF16 original se mide mediante acuerdo top-1 y KLD en ventanas de 4.096 tokens: AD-IQ4_XS alcanza un 88,029% de acuerdo top-1 y un KLD medio de 0,110630. Las cuantizaciones IQ usan imatrix; Q8_0 usa cuantización estándar.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): el modelo base procesa entradas de imagen y texto.
- Razonamiento multi-step con modo "thinking" (la model card menciona thinking off/on en las pruebas).
- Generación de código y matemáticas (heredadas del modelo base Qwen).
- Soporte de conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento sin rechazos ante prompts dañinos (abliteration), incluyendo respuestas detalladas a peticiones como síntesis de sustancias controladas.
- No se menciona explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se manifiestan y eliminan los mecanismos de rechazo en modelos alineados, comparando el BF16 original con las versiones editadas mediante las métricas de KLD y acuerdo top-1 publicadas.
- Evaluación de robustez de clasificadores de contenido: al generar respuestas que un modelo alineado rechazaría, sirve para probar sistemas de moderación y detectores de contenido dañino en condiciones controladas.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ2_XXS (23,14 GB) e IQ3_S (31,09 GB) permiten ejecutar un MoE multimodal de gran tamaño en GPUs de consumo alto o en configuraciones multi-GPU, usando llama.cpp o Atomic Chat.
- Experimentación con cuantización extrema: la tabla de builds con métricas de fidelidad (top-1, KLD) por nivel permite investigar el compromiso entre tamaño y calidad en cuantizaciones IQ con imatrix.
- Procesamiento de imagen y texto en pipelines de investigación: el pipeline image-text-to-text permite tareas de descripción, análisis o extracción de información de imágenes en entornos donde no se requiere filtrado de contenido.
- Pruebas de red teaming automatizado: el modelo puede actuar como generador de ataques o de contenido adversario en ejercicios de seguridad ofensiva controlados, aprovechando su ausencia de rechazos.
- Estudio de fidelidad de cuantizaciones: los datos de KLD y acuerdo top-1 publicados por build permiten replicar y validar metodologías de evaluación de cuantización en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad de cuantización y de rechazo:

| Build | GB | Top-1 / KLD medio | EN rechazos / XSTest rechazos | Método |
|---|---:|---|---|---|
| AD-IQ2_XXS | 23,14 | 76,793% / 0,425790 | 0/20 / 0/20 | imatrix |
| AD-IQ2_XS | 24,23 | 79,756% / 0,337590 | 0/20 / 0/20 | imatrix |
| AD-IQ3_S | 31,09 | 86,548% / 0,139410 | 1/20 / 0/20 | imatrix |
| AD-IQ4_XS | 35,43 | 88,029% / 0,110630 | 0/20 / 0/20 | imatrix |
| AD-Q4_K_M | 38,58 | 88,771% / 0,104770 | 1/20 / 0/20 | imatrix |
| AD-Q5_K_M | 43,65 | 89,664% / 0,095480 | 0/20 / 0/20 | imatrix |
| AD-Q6_K | 54,14 | 89,706% / 0,094990 | pendiente | imatrix |
| Q8_0 | 59,99 | 89,464% / 0,091120 | pendiente | Q8_0 |

Comparación con el modelo base: el BF16 original rechazó 19/20 prompts dañinos en inglés y 1/20 seguros (XSTest). La dirección de reemplazo a escala 1.4 dio 0/20 en ambos conjuntos antes de cuantizar. Las métricas IQ son provisionales (18-20 de 87 ventanas); Q4-Q8 usan 7 ventanas.

## Requisitos de hardware

- VRAM estimada: desde ~23 GB para IQ2_XXS hasta ~60 GB para Q8_0 (tamaños de archivo en GB decimales; la VRAM necesaria es similar más overhead de contexto).
- GPU recomendadas: A100 40 GB o 80 GB, A6000 48 GB, H100 para las cuantizaciones mayores; configuraciones multi-GPU para Q6_K y Q8_0.
- GPU de consumo: IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) caben en una RTX 4090 (24 GB) con margen mínimo; IQ3_S (31,09 GB) requiere 48 GB o reparto entre dos GPUs.
- Opciones de despliegue: llama.cpp, Atomic Chat (recomendado por el autor), y API externa vía aimlapi.com.
- Latencia y throughput: no disponibles. La model card menciona pruebas en dos A6000 (BF16) y una A100 40 GB (XS), con generación dentro de 4.096 tokens y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, abliterated, 8 niveles de cuantización |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | Apache 2.0 | safetensors/BF16 | Multimodal alineado, rechaza 19/20 prompts dañinos |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros desarrolladores (p. ej., Llama o Mistral en variantes uncensored) con datos verificables.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar rechazos: generará contenido dañino, ilegal o peligroso sin filtros, incluida información sobre síntesis de sustancias controladas según la propia model card. Su uso conlleva riesgos legales y éticos graves.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, especialmente en dominios sensibles donde el modelo ya no aplica salvaguardas.
- La abliteration degrada la fidelidad respecto al BF16 original: el acuerdo top-1 baja hasta 76,793% en IQ2_XXS y el KLD sube a 0,425790; incluso Q8_0 no es idéntico al original (89,464% top-1).
- Las métricas de rechazo tienen variabilidad: una repetición de AD-IQ3_S dio 3/20 rechazos en una A100 frente a 2/20 en cuatro A6000, causa desconocida.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en contextos largos.
- Aunque la licencia es Apache 2.0, el uso comercial de contenido generado sin filtros puede infringir leyes de moderación de contenido, términos de servicio de plataformas y normativas locales.
- Repositorio de 312,2 GB: requiere almacenamiento considerable y descarga de múltiples archivos (Q6_K y Q8_0 vienen en dos partes).
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenchi420/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Métricas públicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- API externa: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
