# Xylolabs/GLM-5.4-GGUF

## Resumen

GLM-5.4-GGUF es una cuantización en formato GGUF de GLM-5.4, el modelo insignia de Z.ai (zai-org) construido sobre la arquitectura Loop Transformer. El modelo original cuenta con 754 000 millones de parámetros totales y ejecuta 28 de sus 78 capas dos veces por token, lo que le permite alcanzar niveles de capacidad comparables a modelos de 2-3 billones de parámetros. Esta versión, publicada por Xylolabs, cuantiza los pesos BF16 del modelo de texto (sin el codificador de visión ni la capa MTP) para su uso con llama.cpp.

La relevancia de esta ficha reside en que permite ejecutar localmente un modelo de escala frontera mediante cuantización Q4_K_M (427,6 GB) con pérdida de fidelidad medida y documentada: divergencia KL de 0,0386 en WikiText-2, 0,0354 en texto reservado (coreano y código) y una tasa de coincidencia Top-1 del 93,64 % frente al modelo BF16. El modelo está orientado a razonamiento, generación de código y tareas agénticas, con modo de pensamiento activado por defecto y controlable mediante el parámetro `reasoning_effort`.

Es importante señalar que, en la fecha de publicación, ninguna versión oficial de llama.cpp carga este modelo: es necesario compilar una rama específica del proyecto (PR 35707 más una corrección). El repo tiene 0 descargas y 0 likes, y fue creado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (MoE, con 28 de 78 capas ejecutadas dos veces por token) |
| Parametros totales | 743 377 032 194 (metadatos del Hub); 754 000 millones según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en metadatos; el ejemplo de ejecución usa 32 768 tokens |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado en este repo) |
| Idiomas soportados | en, zh (la evaluación de precisión incluye además coreano y código) |
| Licencia | glm-5.4 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizado desde BF16) |

## Arquitectura y entrenamiento

GLM-5.4 se basa en la arquitectura Loop Transformer, una variante de transformer con capas que se ejecutan de forma iterativa: 28 de las 78 capas se procesan dos veces por token. El modelo es de tipo Mixture of Experts (MoE), según las etiquetas del repo, y el modelo base declarado es zai-org/GLM-5.4-BF16 (revisión `a546af7b52`). Esta cuantización GGUF contiene únicamente el modelo de texto: se excluyen el codificador de visión y la capa MTP (multi-token prediction) del modelo original.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El modelo incorpora un modo de pensamiento (etiquetas think) activado por defecto en su nivel de esfuerzo máximo, configurable mediante `reasoning_effort` con valores `low`, `high` (intermedio) y el nivel por defecto. La cuantización se realizó con iMatrix (según las etiquetas del repo) y se documenta con métricas de divergencia KL y coincidencia Top-1 frente al BF16.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think) activado por defecto y controlable mediante `reasoning_effort`.
- Generación de código, orientado a "Generalized Coding" según la documentación de Z.ai.
- Capacidades agénticas y de ingeniería agéntica (el informe técnico se titula "from Vibe Coding to Agentic Engineering").
- Evaluación documentada en coreano y código, además de inglés.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No incluye capacidades de visión en esta cuantización (el codificador de visión fue excluido).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo de escala frontera: con Q4_K_M (427,6 GB) y unos 6 GB adicionales para 32 768 tokens de contexto, equipos con múltiples GPU de gran memoria (o descarga de expertos a RAM con `--n-cpu-moe`) pueden ejecutar el modelo sin depender de una API externa.
- Asistente de programación en local: el modelo está orientado a generación de código y razonamiento con modo de pensamiento, adecuado para completar código, explicar errores y proponer refactorizaciones en entornos sin conexión o con requisitos de privacidad.
- Flujos agénticos de múltiples pasos: el modo de pensamiento configurable (`reasoning_effort` en `low`, `high` o máximo) permite ajustar el coste computacional según la complejidad de la tarea, útil en pipelines de agentes donde algunas tareas requieren razonamiento profundo y otras respuestas rápidas.
- Atención al cliente en inglés y chino: el soporte nativo de ambos idiomas y la ventana de contexto de 32 768 tokens (en el ejemplo de ejecución) permiten conversaciones multi-turno con historial extenso.
- Evaluación e investigación de cuantizaciones: el repo incluye métricas de divergencia KL, coincidencia Top-1 y un conjunto de 27 respuestas de control, lo que lo convierte en un caso de estudio para medir el impacto de Q4_K_M en modelos MoE de gran escala.
- Despliegue con llama-server: el ejemplo incluido (`llama-server -hf Xylolabs/GLM-5.4-GGUF:Q4_K_M -c 32768 --jinja`) permite exponer el modelo como servidor HTTP compatible con plantillas de chat Jinja.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente al modelo BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.), que no están disponibles en la información proporcionada.

| Metrica | Q4_K_M |
|---|---:|
| Tamano | 427,6 GB |
| KL, WikiText-2 | 0,0386 |
| KL, texto reservado (coreano y codigo) | 0,0354 |
| Top-1 (coincidencia con BF16) | 93,64 % |
| Answers (9 preguntas x 3 intentos) | 27/27 |

Nota de la model card: en texto de chat la KL es mucho mayor (0,26 para Q4_K_M) porque las respuestas siguen a un bloque de pensamiento vacío, forma en la que el propio modelo BF16 predice mal a menudo; esa KL tampoco cubre pensamientos largos.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 427,6 GB; hay que prever aproximadamente 6 GB adicionales para un contexto de 32 768 tokens.
- GPU recomendadas: no disponible de forma explícita; por el tamaño, se requiere un conjunto de GPU de gran memoria (clase H100/A100 de 80 GB en número suficiente) o descarga de expertos a memoria principal con `--n-cpu-moe`.
- GPU de consumo: no cabe en GPU de consumo individual (RTX 4090, etc.) por el tamaño del archivo; solo sería posible con descarga masiva de expertos a RAM y rendimiento muy limitado.
- Opciones de despliegue: llama.cpp únicamente mediante la rama `glm-5.4` de XylolabsInc (PR 35707 más una corrección, commit `2c99178bca4cea18d93fe6f509610fae5c062775`); para el modelo original BF16, la documentación de Z.ai menciona SGLang, vLLM, TokenSpeed y Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (escala de ~750 000 millones de parámetros, MoE con arquitectura de capas iterativas) para establecer una comparativa cuantitativa. La propia model card sitúa a GLM-5.4 en niveles de capacidad comparables a modelos de 2-3 billones de parámetros, pero sin cifras de benchmarks que permitan verificación.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-GGUF (Q4_K_M) | 743 377 032 194 | no disponible (ejemplo: 32 768) | glm-5.4 | GGUF en Hugging Face |
| GLM-5.4-BF16 (base) | 754 000 millones | no disponible | glm-5.4 | BF16 en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere una rama no oficial de llama.cpp: ninguna versión publicada carga el modelo; hay que compilar el PR 35707 con la corrección de Xylolabs. Riesgo de incompatibilidades futuras cuando se integre en upstream.
- El repo tiene 0 descargas y 0 likes y fue creado el mismo día de la consulta: no hay validación comunitaria del artefacto.
- La cuantización excluye el codificador de visión y la capa MTP: no hay capacidades multimodales ni decodificación especulativa por MTP.
- Solo se publica Q4_K_M en este repo; no hay otras cuantizaciones disponibles en la información proporcionada.
- La divergencia KL en texto de chat es alta (0,26) y no cubre pensamientos largos: el comportamiento en conversación con modo de pensamiento extenso puede degradarse respecto al BF16.
- Idiomas: solo inglés y chino declarados; la evaluación incluye coreano y código, pero no hay garantía de buen rendimiento en castellano.
- Riesgo de alucinación: no evaluado en la información proporcionada; se recomienda validación en producción.
- Licencia "glm-5.4" (etiquetada como "other"): es necesario revisar el archivo LICENSE del repo para conocer las restricciones de uso comercial; no se detallan en la información disponible.
- Tamaño de 427,6 GB: inviable en infraestructura de consumo; requiere clúster de GPU o configuración híbrida con `--n-cpu-moe`, con la penalización de rendimiento correspondiente.
- El modo de pensamiento está activado por defecto en el nivel máximo, lo que incrementa el coste de tokens de salida si no se ajusta con `reasoning_effort`.

## Enlaces

- Repo GGUF: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Rama de llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/glm-5.4
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35707
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe técnico (arXiv): https://arxiv.org/abs/2602.15763
- API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- SGLang cookbook: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Recetas de vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentación de Transformers (glm_loop): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- BENCHMARKS.md: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/main/NOTICE
- Discord de GLM-5: https://discord.gg/QR7SARHRxK
