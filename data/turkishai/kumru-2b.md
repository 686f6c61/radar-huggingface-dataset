# turkishai/Kumru-2B

## Resumen

Kumru-2B es un modelo de lenguaje de 2.375 millones de parámetros (2B) desarrollado por VNGRS y entrenado desde cero específicamente para el turco. Esta ficha corresponde a la versión *instruct fine-tuned*, publicada en el espacio `turkishai/Kumru-2B`, que reempaqueta los pesos originales de `vngrs/Kumru-2B` con ejemplos e ilustraciones en turco. El modelo emplea una arquitectura tipo Mistral (transformer decoder con sistema de atención estándar) con una longitud de contexto nativa de 8.192 tokens.

Su relevancia radica en dos aspectos: por un lado, demuestra que un modelo compacto entrenado con un tokenizador nativo para turco puede competir con modelos multilingües mucho más grandes en tareas específicas del idioma (corrección ortográfica, resumen); por otro, su licencia Apache 2.0 facilita su integración en producción sin restricciones de uso comercial. El tokenizador BPE de 50.176 vocabulario representa el turco de forma más eficiente que otros modelos (gasta entre un 38 % y un 98 % menos de tokens), lo que reduce costes de inferencia y aumenta el contexto efectivo.

La ficha está orientada a desarrolladores e investigadores que necesiten un modelo ligero, desplegable en hardware modesto, con buen rendimiento en tareas del turco y postura abierta para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (decoder-only, basada en attention) |
| Parámetros totales | 2.375.138.304 (2,37B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (contexto efectivo estimado entre 1.128 y 1.618 tokens según el autor) |
| Tipos de cuantización | no disponible explícitamente; compatible con GGUF/GGML vía llama.cpp (no verificado en la ficha) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

Kumru-2B se basa en una arquitectura de transformer decoder-only con atención por auto-referencia (similar a Mistral), sin mecanismos MoE. El preentrenamiento se realizó sobre un corpus limpio y deduplicado de 500 GB, procesado durante 300B tokens. Posteriormente se aplicó un ajuste supervisado (SFT) con 1M de ejemplos en turco. El entrenamiento está orientado a tareas conversacionales y de generación de texto, con una plantilla de chat integrada y un tokenizador BPE nativo de 50.176 unidades de vocabulario con regex de pre-tokenización.

Una innovación destacada es el tokenizador propio para turco, que reduce el número de tokens generados por texto en comparación con modelos multilingües. Según la documentación, otros modelos open source gastan entre un 38 % y un 98 % más de tokens para representar el mismo texto, lo que se traduce en una ventana efectiva mayor y menor coste por petición. No se menciona el uso de RLHF o DPO en la información disponible, aunque el ajuste SFT indica una orientación conversacional.

## Capacidades

- Generación de texto en turco con calidad conversacional, incluyendo formato chat con plantilla nativa.
- Razonamiento y comprensión de matices lingüísticos del turco (corrección ortográfica, morfología, resumen).
- Corrección de errores ortográficos y de escritura, incluyendo casos contextuales (por ejemplo, distinguir el sufijo locativo «-de/-da» unido de la partícula «de/da» separada).
- Generación de código y matemáticas (soporte citado en la model card para el tokenizador y las capacidades generales).
- Capacidad multilingüe limitada: el modelo está entrenado para turco y su rendimiento en otros idiomas no está documentado.
- Compatibilidad con plantillas de chat y system prompt, tal como se muestra en el ejemplo de uso.
- No se documentan capacidades de visión, audio ni tool calling/function calling en la información disponible.

## Casos de uso

- **Corrección ortográfica y de estilo en turco**: el modelo destaca en tareas de corrección gramatical y ortográfica contextual, como el ejemplo de la model card con las partículas «de/da». Puede integrarse en editores de texto o plataformas de redacción para corregir textos en producción con contexto suficiente (8.192 tokens).
- **Resumen automático de documentos en turco**: su rendimiento en resumen es destacado según el autor, por lo que es adecuado para condesar artículos, informes o conversaciones largas en una ventana de 8.192 tokens, con coste moderado gracias a su tamaño compacto.
- **Atención al cliente automatizada en turco**: con la plantilla de chat y el system prompt, el modelo puede gestionar conversaciones multi-turno en turco para sectores con gran base de usuarios (banca, e-commerce, telecomunicaciones) con despliegue en una GPU consumer.
- **Asistente conversacional de bajo coste**: para productos que requieran inferencia rápida y barata en turco, el modelo de 2B puede servir en entornos con límites de presupuesto o en despliegues edge/on-premise, dado su reducido tamaño de pesos.
- **Generación de contenido y redacción asistida**: creación de borradores de artículos, publicaciones y correos en turco, con control de estilo mediante prompt de sistema y temperatura ajustable.
- **Preprocesamiento y anonimización de textos**: por su capacidad de comprensión del turco, puede usarse para clasificar, extraer o reescribir textos en pipelines de datos antes de enviarlos a modelos mayores.
- **Evaluación y benchmarking de NLP en turco**: como referencia ligera para comparar con modelos multilingües en tareas de corrección y resumen, con código reproducible mediante transformers y plantilla de chat.

## Benchmarks y rendimiento

El autor indica que Kumru-2B (junto con Kumru-7B) se ha evaluado en el benchmark **Cetvel**, pero en la información proporcionada no aparecen los resultados numéricos concretos de la tabla. La model card menciona que Kumru supera a modelos de mayor tamaño como LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B, especialmente en tareas vinculadas a matices del turco (corrección de errores gramaticales y resumen de textos), pero no se desglosan cifras por tarea.

No se han publicado resultados numéricos de benchmarks (MMLU, HLE, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en fp16 (≈4,75 GB), la inferencia requiere aproximadamente 5-6 GB de VRAM; en cuantización de 8 bits (≈2,4 GB) podría caber en 4 GB; en 4 bits (≈1,2 GB) en torno a 2-3 GB, aunque las cuantizaciones no están documentadas explícitamente para este modelo.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100, H100; el modelo es lo bastante pequeño para la mayoría de GPUs modernas.
- **Cabe en GPU consumer**: sí, especialmente en RTX 3060/4060 con 8-12 GB en fp16 o en GPUs de 4-6 GB con cuantización.
- **Opciones de despliegue**: `transformers` (según el ejemplo de la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; es previsible compatibilidad con llama.cpp/Ollama si existen conversiones a GGUF, aunque no se confirma en la ficha.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Orientación | Disponibilidad |
|---|---|---|---|---|---|
| Kumru-2B | 2,37B | 8.192 | Apache 2.0 | Turco desde cero | Hugging Face (esta ficha y `vngrs/Kumru-2B`) |
| LLaMA-3.3-70B | 70B | no disponible en la ficha | Licencia LLaMA | Multilingüe general | Ampliamente disponible |
| Gemma-3-27B | 27B | no disponible en la ficha | Términos Gemma | Multilingüe general | Ampliamente disponible |
| Qwen-2-72B | 72B | no disponible en la ficha | Licencia Qwen | Multilingüe general | Ampliamente disponible |

La comparación cualitativa del autor sitúa a Kumru por encima de esos modelos en el benchmark Cetvel, pero las cifras no están disponibles en esta información. Frente a otros modelos pequeños específicos del turco no se reportan comparativas en la ficha.

## Limitaciones y advertencias

- **Idioma**: el modelo está entrenado exclusivamente para turco; su rendimiento en castellano o en otros idiomas no está documentado y probablemente sea muy limitado.
- **Contexto efectivo**: aunque la ventana nativa es de 8.192 tokens, el autor advierte que el contexto efectivo se sitúa entre 1.128 y 1.618 tokens, por lo que las tareas que requieran contextos largos pueden degradarse.
- **Riesgo de alucinación**: como todo modelo generativo de 2B, puede producir información inventada o incorrecta, especialmente en dominios especializados o preguntas factuales.
- **Sesgos**: no se documentan análisis de sesgo ni de toxicidad en la información disponible; el entrenamiento sobre corpus web (vngrs-ai/vngrs-web-corpus) puede arrastrar sesgos de Internet.
- **Capacidades no verificadas**: no se documentan capacidades de tool calling, agentes, visión o razonamiento multi-paso; no conviene asumirlas en producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento y mantener la atribución al trabajo original (vngrs/Kumru-2B) según indica la model card.
- **Advertencia de la ficha**: el repositorio `turkishai/Kumru-2B` es una copia de los pesos de `vngrs/Kumru-2B` con material divulgativo adicional; para citas y para la versión canónica conviene referirse al repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/Kumru-2B
- Repositorio original: https://huggingface.co/vngrs/Kumru-2B
- Versión base (preentrenada): https://huggingface.co/vngrs-ai/Kumru-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/vngrs-ai/vngrs-web-corpus
- Benchmark de autocorrección en turco: https://huggingface.co/datasets/ekremcet/turkish-autocorrect-bench
- Demo del modelo 7B: https://kumru.ai/
- Blog y ficha interactiva de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/kumru-2b.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkcede-bir-ek.html
- Otros modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
