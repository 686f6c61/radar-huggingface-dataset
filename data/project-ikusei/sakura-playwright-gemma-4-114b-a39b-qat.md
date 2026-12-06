# Project-Ikusei/Sakura-Playwright-Gemma-4-114B-A39B-QAT

## Resumen

Sakura-Playwright-Gemma-4-114B-A39B-QAT es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Project Ikusei, un proyecto independiente centrado en la creación de modelos derivados de la familia Gemma de Google. El modelo parte de `google/gemma-4-31B-it` y se construye mediante un proceso de sparse upcycling: el backbone denso original se conserva como experto compartido de ancho completo y se le añaden 32 expertos enrutados de grano fino, dando como resultado 113,95 mil millones de parámetros totales con 38,51 mil millones activos por token.

La especialidad del modelo es la escritura creativa de formato largo, el roleplay de personajes y la narrativa interactiva sin censura. Para ello se aplica una ablación ortogonalizada de la dirección de rechazo (denominada "Heretic" en la model card) sobre el modelo base, seguida de un entrenamiento de dominio sobre el dataset Playwright-Mix. Incluye cabezas de Multi-Token Prediction (MTP) y ha pasado por un proceso de Quantization-Aware Training (QAT) para formatos de 4 bits.

Es relevante ahora porque combina tres tendencias técnicas actuales en el ecosistema open source: el upcycling de modelos densos a MoE para aumentar capacidad sin disparar el coste de inferencia, la predicción multi-token para acelerar la decodificación, y el entrenamiento consciente de cuantización para que el modelo funcione bien en 4 bits sobre hardware de consumo. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso upcycled a MoE de grano fino (32 expertos enrutados + 1 experto compartido de ancho completo), con cabezas de Multi-Token Prediction (MTP) |
| Parametros totales | 113,95 mil millones |
| Parametros activos | 38,51 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, AWQ, EXL2 (entrenamiento QAT para 4 bits); otros formatos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y otros derivados de la cuantización no confirmados |
| Modalidad | image-text-to-text (visión + texto) |
| Modelo base | google/gemma-4-31B-it; Project-Ikusei/Sakura-Heretic-Gemma-4-31B |
| Dataset de entrenamiento | Project-Ikusei/Project-Ikusei-Playwright-Mix (v1.0) |
| Tokens de entrenamiento | 60M (dominio y router) + 15M (QAT) + 10M (verificación) |

## Arquitectura y entrenamiento

El modelo se construye en cuatro fases documentadas en la model card. Primero, se aplica una ablación ortogonalizada de la dirección de rechazo sobre `google/gemma-4-31B-it`, lo que produce el rootstock `Sakura-Heretic-Gemma-4-31B` sin degradar la inteligencia base según el autor. Segundo, se realiza el sparse upcycling: el backbone denso se mantiene intacto como un único experto compartido de ancho completo y se añaden 32 expertos enrutados de grano fino, cada uno con 1/8 del ancho de la FFN, además de las cabezas MTP.

Tercero, se entrena el router, los expertos y las cabezas MTP sobre 60 millones de tokens de datos intercalados de múltiples fuentes provenientes de Playwright-Mix v1.0. Cuarto, se aplica Quantization-Aware Training con 15 millones de tokens para formatos de 4 bits (Q4_K_M, AWQ, EXL2), seguido de una pasada de verificación de 10 millones de tokens. La innovación principal es la combinación de upcycling MoE con MTP y QAT en un mismo pipeline, orientado a mantener calidad en cuantización agresiva.

## Capacidades

- Generación de texto narrativo de formato largo: ficción, diálogo, guiones y descripciones de escenarios detalladas.
- Roleplay con consistencia de personaje: mantiene voces distintas, lorebooks y estado de persona a lo largo de contextos extensos.
- Narrativa interactiva sin rechazos moralizantes ni clichés repetitivos, gracias a la ablación de la dirección de rechazo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Predicción multi-token (MTP) para acelerar la decodificación en inferencia.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Escritura creativa asistida: el modelo puede generar borradores de narrativa, diálogos y descripciones de mundo con coherencia estilística, aprovechando su entrenamiento específico en Playwright-Mix para ficción de formato largo.
- Roleplay de personajes en aplicaciones de entretenimiento: mantiene personas distintas y estado de lorebook a lo largo de conversaciones extensas, adecuado para plataformas de chat con personajes.
- Narrativa interactiva tipo libro-juego: genera ramificaciones argumentales y respuestas a elecciones del usuario sin rechazos ni moralizaciones, gracias a la ablación Heretic.
- Coautoría de guiones y ficción serializada: útil para equipos que necesitan continuidad de trama y consistencia de personajes entre capítulos.
- Prototipado de videojuegos narrativos: integración en motores de diálogo para generar contenido dinámico de PNJ y misiones, con la ventaja de la cuantización 4 bits para despliegue en hardware limitado.
- Generación de descripciones de escenarios a partir de imágenes: al ser image-text-to-text, puede recibir una imagen y producir texto narrativo o ambientación coherente con ella.
- Despliegue en producción con QAT: los formatos Q4_K_M, AWQ y EXL2 permiten servir el modelo en GPUs de consumo o servidores modestos manteniendo la calidad entrenada para 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño (113,95B totales, 38,51B activos), en 4 bits los pesos ocuparían del orden de 57 GB, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño total y la VRAM estimada en 4 bits sugieren que no cabría en una única GPU de consumo de 24 GB sin técnicas adicionales de offloading.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la información disponible. Los formatos Q4_K_M, AWQ y EXL2 sugieren soporte para llama.cpp, vLLM/AutoAWQ y ExLlamaV2 respectivamente, pero no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sakura-Playwright-Gemma-4-114B-A39B-QAT | 113,95B / 38,51B | no disponible | Apache 2.0 | MoE upcycled con MTP y QAT, especializado en escritura creativa y roleplay |
| google/gemma-4-31B-it | 31B (denso) | no disponible | Gemma license | Modelo base multimodal; sin ablación ni especialización creativa |
| Project-Ikusei/Sakura-Heretic-Gemma-4-31B | 31B (denso) | no disponible | no disponible | Rootstock del modelo; misma ablación Heretic pero sin upcycling MoE ni MTP |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La ablación de la dirección de rechazo elimina las respuestas de negativa del modelo base; esto puede producir contenido inapropiado, ofensivo o inseguro en producción y requiere filtros externos si se despliega en aplicaciones públicas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el entrenamiento se centra en ficción, lo que puede aumentar la propensión a inventar datos en usos no narrativos.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma de Google puede imponer condiciones adicionales que conviene revisar antes de explotarlo comercialmente.
- El proceso de upcycling y QAT se documenta con recuentos de tokens relativamente pequeños (60M + 15M + 10M); la calidad fuera del dominio creativo puede degradarse respecto al modelo base.
- No hay datos de benchmarks, latencia ni throughput publicados; la idoneidad para producción no está validada de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Ikusei/Sakura-Playwright-Gemma-4-114B-A39B-QAT
- Hub de Project Ikusei: https://huggingface.co/Project-Ikusei
- Dataset Playwright-Mix: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-Playwright-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Sakura-Heretic-Gemma-4-31B
- Modelo base upstream: https://huggingface.co/google/gemma-4-31B-it
