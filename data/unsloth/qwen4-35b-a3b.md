# unsloth/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, distribuido en el repositorio de Unsloth en Hugging Face. Emplea la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema híbrido de 40 capas, e incorpora un Mixture of Experts con 256 expertos (8 enrutados + 1 compartido activos por token). El modelo declara 35B parámetros con 3B activos, más 20B de embeddings n-gram y 2B de MTP; el recuento real de safetensors asciende a 56.823.261.843 parámetros.

Su rasgo más diferencial es la ventana de contexto nativa de 1.048.576 tokens, habilitada por el diseño de atención híbrida que reduce drásticamente la huella de caché KV. Está orientado a tareas agénticas de largo horizonte, flujos de trabajo profesionales y generación de código con entregables visuales (frontend, modelado 3D, desarrollo de juegos). Se publica bajo licencia Apache 2.0, lo que facilita su adopción comercial.

El modelo se distribuye en formato Transformers (safetensors) y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed. El repositorio, de 258,4 GB, corresponde a la versión post-entrenada y sirve como base para el trabajo de cuantización y ajuste fino que Unsloth publica habitualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 56.823.261.843 (safetensors); la model card declara 35B + 20B n-gram + 2B MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |
| Capas | 40 (10 × [3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)]) |
| Dimension oculta | 2048 |
| Embedding de tokens | 248.320 (con padding) |
| Embedding n-gram | 10.000.000 (bigramas/trigramas en capa 2) |
| Expertos MoE | 256 totales; 8 enrutados + 1 compartido activos; dimensión intermedia 512 |
| Cabezas de atención lineal | 32 para V, 16 para QK; dimensión 128 |
| Cabezas de atención dispersa | 16 para Q, 2 para KV; dimensión 256; RoPE 64; presupuesto 512 bloques / 2048 tokens |
| MTP | 1 capa, entrenada con múltiples pasos |
| Modalidad | Texto e imagen (image-text-to-text) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido poco convencional. Cada bloque de 4 capas intercala tres capas con Gated DeltaNet (una forma de atención lineal con estado recurrente) y una capa con Qwen Sparse Attention, que aplica un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida) para seleccionar un presupuesto de 512 bloques o 2048 tokens. Esta combinación persigue un doble objetivo: reducir el coste computacional en secuencias largas y disminuir la memoria de la caché KV, lo que hace viable el contexto de un millón de tokens sin un crecimiento lineal prohibitivo.

Sobre esa columna vertebral se monta un MoE de 256 expertos con dimensión intermedia 512, del que se activan 8 enrutados más uno compartido por token. La dimensión oculta es de 2048 y el modelo incorpora un mecanismo de embedding n-gram (10 millones de bigramas y trigramas inyectados en la capa 2) que, según la model card, mejora la calidad sin coste adicional de cómputo ni de memoria del acelerador. También incluye un bloque MTP (multi-token prediction) de una capa entrenado con múltiples pasos, útil para decodificación especulativa.

La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, y menciona mejoras en eficiencia de tokens y en separación de los niveles de esfuerzo de razonamiento, pero no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Esos datos figuran como no disponibles.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo causal con codificador de visión.
- Comprensión de imágenes y respuestas image-text-to-text (pipeline declarado en Hugging Face).
- Razonamiento agéntico de largo horizonte: la model card destaca su rendimiento en flujos de trabajo sostenidos y tareas de múltiples pasos.
- Generación de código, con énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Gestión de contexto extremadamente largo (1M tokens) para documentos extensos, repositorios completos o sesiones agénticas prolongadas.
- Niveles de esfuerzo de razonamiento diferenciados (la model card menciona que los niveles están "claramente mejor separados"), con un modo de pensamiento más conciso.
- Decodificación multi-token mediante el bloque MTP, que acelera la generación.
- Compatibilidad con tool calling y function calling: la model card remite a la API oficial de Qwen Cloud con herramientas integradas, pero no detalla el soporte nativo de herramientas en los pesos abiertos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener sesiones agénticas de muchas horas sobre un mismo hilo gracias a su contexto de 1M tokens y a la reducción de la caché KV, lo que permite conservar historial, documentos y estado de tareas sin truncar.
- Análisis de repositorios completos: con 1M tokens de ventana se puede cargar un proyecto de código extenso y pedir refactorizaciones, auditorías de seguridad o generación de tests que requieran ver múltiples ficheros a la vez.
- Desarrollo frontend asistido: la model card subraya su rendimiento en entregables visuales; encaja en flujos donde se genera HTML/CSS/JS a partir de una imagen de diseño o de una descripción, con iteración sobre el resultado.
- Automatización de flujos profesionales (Work360): tareas de oficina, ofimática y procesos industriales que exigen varios pasos, uso de herramientas y entrega de resultados verificables.
- Modelado 3D y desarrollo de juegos: generación de scripts para herramientas de creación (Blender, motores de juego) y asistencia en pipelines creativos donde se combinan texto e imagen de referencia.
- Procesamiento de documentos largos con imagen: informes escaneados, planos o capturas combinados con texto extenso, aprovechando la entrada multimodal y el contexto de un millón de tokens.
- Atención al cliente técnica multi-turno: conversaciones largas con acceso a manuales y capturas de pantalla, donde el modelo mantiene el contexto y puede razonar sobre imágenes del producto.
- Despliegue self-hosted con vLLM, SGLang o TokenSpeed: al ser Apache 2.0 y estar disponible en safetensors, encaja en infraestructuras propias que requieran soberanía de datos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están disponibles en formato textual en la información proporcionada. Los benchmarks citados son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (evaluado con min_pixels de 4096×32×32).

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo en safetensors ocupa 258,4 GB, lo que implica que la inferencia en precisión completa (BF16) requiere del orden de 110-115 GB de VRAM para pesos, más caché KV y activaciones.
- Aunque solo se activan 3B parámetros por token, todos los pesos deben residir en memoria: no cabe en una GPU de consumo de 24 GB en BF16.
- GPU recomendadas para servicio en BF16: H100 80 GB (posible con tensor parallelism de 2), H200 141 GB, A100 80 GB (2 unidades), o GPUs con 96 GB o más para una sola tarjeta.
- En consumer GPU solo sería viable con cuantizaciones agresivas (4 bits o inferiores) que redujeran el peso por debajo de 24-32 GB; no se dispone de datos de cuantizaciones publicadas para este modelo concreto en la información proporcionada.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados por el autor para producción). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La arquitectura híbrida y el MTP están diseñados para mejorar la eficiencia en secuencias largas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Modalidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (safetensors) | 3B | 1.048.576 | Apache 2.0 | Texto + imagen |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona Qwen4-Max (modelo insignia ultra-disperso para aplicaciones agénticas de largo horizonte) y Qwen3.8-Flash-Next (generación anterior de la arquitectura), pero no aporta sus especificaciones. No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; cabe esperar los sesgos habituales de los corpus web a gran escala.
- Riesgo de alucinación: no cuantificado; como modelo generativo de gran tamaño, puede producir contenido plausible pero incorrecto, especialmente en tareas de código y datos factuales.
- Idiomas soportados: no declarados; no se puede garantizar un rendimiento uniforme fuera del inglés y el chino.
- Contexto: aunque la ventana es de 1M tokens, el rendimiento efectivo en el extremo superior no está verificado con datos públicos.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento y de los componentes de terceros.
- El repositorio pertenece a Unsloth, no al equipo Qwen; es una redistribución del modelo base `Qwen/Qwen4-35B-A3B`. Para producción conviene contrastar con el repositorio oficial.
- El tamaño del repo (258,4 GB) y el recuento de parámetros (56,8B) difieren de la cifra "35B" de la model card, que excluye embeddings n-gram y MTP; hay que dimensionar el hardware sobre el total real.
- No se dispone de información sobre cuantizaciones publicadas, por lo que el despliegue en hardware limitado requiere validación propia.
- La mención a herramientas integradas se refiere a la API de Qwen Cloud; el soporte de tool calling en los pesos abiertos no está detallado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Unsloth: https://unsloth.ai/
- GitHub de Unsloth: https://github.com/unslothai/unsloth
- Documentación de Unsloth Desktop: https://unsloth.ai/docs/desktop
