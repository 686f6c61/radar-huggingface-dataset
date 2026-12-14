# OmniJev/Seligo2-31B-GGUF

## Resumen

Seligo2-31B-GGUF es la versión cuantizada en formato GGUF de Seligo2-31B, un modelo de decisión «System One» desarrollado por OmniJev. A diferencia de los modelos generativos convencionales, Seligo2 no produce texto libre: recibe un estado (un fragmento de texto) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está construido sobre google/gemma-4-31B-it y cuenta con 30.697.345.596 parámetros.

Este repositorio contiene exclusivamente los pesos convertidos a GGUF para su uso con llama.cpp, con tres niveles de cuantización (Q8_0, Q4_K_M e IQ3_M). La relevancia del modelo radica en su enfoque: en lugar de generar decisiones en varios pasos de decodificación autoregresiva, resuelve tareas de clasificación y puntuación calibrada de forma directa, lo que reduce latencia y facilita la integración en pipelines de enrutamiento, triaje y toma de decisiones automatizada.

La licencia es Apache 2.0 y el modelo está pensado para despliegue local mediante llama-server con un parche específico que habilita el endpoint `/v1/systemone`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de google/gemma-4-31B-it (modelo de decisión System One) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ3_M (Q4_K_M e IQ3_M con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Seligo2-31B se define como un modelo de decisión «System One» construido sobre google/gemma-4-31B-it. Su funcionamiento consiste en recibir un estado textual junto con preguntas tipadas (`noul`, `choice`, `score`) y devolver probabilidades calibradas para cada opción en un único forward pass. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible.

La innovación técnica principal es el tipo de inferencia: en lugar de decodificación autoregresiva con generación de texto, el modelo produce directamente distribuciones de probabilidad sobre las opciones definidas por el usuario. Los archivos GGUF se generaron a partir de los pesos liberados con una versión concreta de llama.cpp (commit 436d7e8) y un parche incluido en `patches/`, que habilita el endpoint `/v1/systemone`. Las cuantizaciones Q4_K_M e IQ3_M emplean una importance matrix calculada sobre prompts de entrenamiento de Seligo.

## Capacidades

- Clasificación binaria calibrada mediante preguntas de tipo `noul` (probabilidad de «sí»).
- Clasificación multietiqueta mediante preguntas de tipo `choice`, con una probabilidad por cada opción definida con criterios.
- Puntuación ordinal mediante preguntas de tipo `score`, devolviendo el nivel esperado sobre una escala de criterios.
- Razonamiento de decisión en un único forward pass, sin generación de texto libre.
- Soporte de múltiples preguntas simultáneas sobre un mismo estado.
- Integración con llama.cpp mediante endpoint HTTP `/v1/systemone` y llamadas desde Python vía cualquier cliente HTTP.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como estado y formular preguntas de tipo `choice` para asignar equipo (facturación, técnico, envíos, ventas) y de tipo `score` para estimar urgencia. El modelo devuelve probabilidades por opción en una sola pasada, adecuado para enrutamiento en tiempo real.
- Detección de intención de reembolso: con una pregunta `noul` («el cliente quiere el dinero de vuelta») se obtiene una probabilidad calibrada que puede umbralizarse en un flujo de atención al cliente.
- Moderación y clasificación de contenido: definir criterios de categoría como opciones de una pregunta `choice` y usar las probabilidades para decidir si un texto requiere revisión humana.
- Enrutamiento de correo o mensajes entrantes: clasificar cada mensaje en departamentos o prioridades sin generar texto, reduciendo coste frente a un LLM generativo.
- Puntuación de riesgo o severidad: usar preguntas `score` para asignar niveles (bajo, medio, alto, crítico) a incidencias, quejas o alertas, obteniendo un valor esperado directamente utilizable.
- Clasificación por lotes en local: al ejecutarse con llama.cpp y cuantización IQ3_M (14,4 GB), permite procesar grandes volúmenes en hardware de una sola GPU sin dependencia de API externa.
- Etiquetado de datasets: aplicar preguntas tipadas sobre corpus de texto para generar etiquetas probabilísticas calibradas que alimenten pipelines de entrenamiento posteriores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia de respuesta top con el modelo original (Q8_0) | 99,4% |
| Coincidencia de respuesta top con el modelo original (Q4_K_M) | 98,7% |
| Coincidencia de respuesta top con el modelo original (IQ3_M) | 97,7% |
| Decision Index 0.3 (Q4_K_M, parte pública) | 73,45 |
| Decision Index 0.3 (pesos originales, referencia) | 73,58 |

La comparación de coincidencia se realizó sobre 2.197 preguntas de 1.002 peticiones muestreadas de la parte pública de Decision Index 0.3. El índice se evaluó con 37 benchmarks y 140.178 peticiones. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 33 GB para Q8_0 (32,6 GB de pesos), 19 GB para Q4_K_M (18,7 GB) y 15 GB para IQ3_M (14,4 GB), más overhead de contexto.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0; RTX 4090 (24 GB) o A100 para Q4_K_M; RTX 4090, RTX 3090 (24 GB) o GPUs de 16 GB para IQ3_M con contexto reducido.
- Cabe en GPU de consumo: sí, Q4_K_M e IQ3_M en RTX 4090/3090; IQ3_M podría ajustarse en GPUs de 16 GB con contexto limitado.
- Opciones de despliegue: llama.cpp con el parche `patches/omnijev-onejev.patch` y llama-server (compilación con `-DGGML_CUDA=ON` en GPU, sin esa opción en Mac). El endpoint expuesto es `/v1/systemone`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seligo2-31B-GGUF | 30,7 B | no disponible (ejemplo con 32768) | Decisión System One, probabilidades calibradas | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-31B-it | no disponible | no disponible | LLM generativo instruct | no disponible | Hugging Face |
| Modelos de clasificación tipo encoder (p. ej. DeBERTa) | típicamente < 1 B | corto | Clasificación supervisada | variable | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de decisión calibrada de ~30 B) no está disponible en la información proporcionada. Frente a modelos generativos como gemma-4-31B-it, Seligo2 renuncia a la generación de texto a cambio de resolver decisiones tipadas en un único forward pass.

## Limitaciones y advertencias

- El modelo no genera texto libre; solo responde a preguntas tipadas (`noul`, `choice`, `score`) definidas por el usuario.
- Requiere compilar llama.cpp con un parche específico y una versión concreta (commit 436d7e8); no funciona con llama.cpp estándar sin el parche.
- La model card no documenta sesgos conocidos, composición del dataset ni evaluación de robustez.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de clasificación, el riesgo se traslada a calibración incorrecta de probabilidades en dominios fuera de distribución.
- Idiomas soportados no especificados; no hay garantía de comportamiento multilingüe.
- Aunque la licencia es Apache 2.0, el modelo base es google/gemma-4-31B-it, cuyos términos deberían verificarse antes de uso comercial.
- Las cuantizaciones IQ3_M y Q4_K_M pierden entre un 1,3% y un 2,3% de coincidencia con el modelo original en la respuesta top, lo que puede afectar a decisiones sensibles a umbrales.
- El rendimiento medido (Decision Index 73,45 para Q4_K_M) corresponde a la parte pública del índice; el comportamiento en dominios privados o especializados no está documentado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OmniJev/Seligo2-31B-GGUF
- Modelo base: https://huggingface.co/OmniJev/Seligo2-31B
- Modelo subyacente: https://huggingface.co/google/gemma-4-31B-it
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Licencia en GitHub: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/436d7e81ca593e294761428b4fe3d6cafef6800f
- Decision Index 0.3 (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
