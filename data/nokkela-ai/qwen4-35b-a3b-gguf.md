# nokkela-ai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), publicado como parte de la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales de los cuales solo 3.000 millones se activan por token, lo que lo sitúa en la gama de modelos eficientes para inferencia local y autohospedaje. La ficha que nos ocupa es la cuantización GGUF publicada por el usuario nokkela-ai, derivada del modelo base Qwen/Qwen4-35B-A3B y generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs).

La relevancia del modelo reside en su arquitectura híbrida: combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché y permite una ventana de contexto nativa de 1.048.576 tokens. Además incorpora embeddings de n-gramas (20.000 millones de parámetros adicionales) y un módulo MTP (Multi-Token Prediction) de 2.000 millones para decodificación especulativa. El resultado es un modelo orientado a tareas agénticas de largo horizonte, con especial énfasis en código, desarrollo frontend y flujos de trabajo profesionales.

La publicación en GGUF facilita el despliegue en hardware de consumo mediante llama.cpp o Unsloth Desktop, con la posibilidad de descargar los embeddings de n-gramas a SSD para reducir el uso de RAM/VRAM. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión |
| Parametros totales | 35B en el LM + 20B de embeddings n-grama + 2B de MTP; 56.376.690.560 en safetensors del repo |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente un GGUF de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es 248320 (con padding) y el embedding de n-gramas alcanza 10.000.000 de bigramas/trigramas en la capa 2. El MoE cuenta con 256 expertos, 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El residual con compuerta tiene 4 ramas y rango de cuello de botella 256. El módulo MTP consta de 1 capa entrenada con múltiples pasos.

El entrenamiento se realizó en dos fases: preentrenamiento y postentrenamiento. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica principal es la combinación de atención lineal y dispersa para reducir el coste de caché en secuencias largas, junto con los embeddings de n-gramas (que mejoran la calidad sin coste adicional de cómputo o memoria de acelerador) y el MTP para decodificación especulativa. La model card menciona además que la arquitectura Qwen4 se ha desplegado en la serie Qwen4-Max, un modelo ultra-disperso para aplicaciones agénticas de largo horizonte.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text, con codificador de visión).
- Capacidades de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (según la model card).
- Razonamiento agéntico de largo horizonte: tareas sostenidas con múltiples pasos e interacción con herramientas.
- Soporte de tool calling / function calling (implícito en el enfoque agéntico descrito).
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda, con niveles de esfuerzo claramente separados.
- Decodificación especulativa mediante MTP integrado en cada cuantización.
- Capacidades multilingües: no disponible (la model card no especifica idiomas).

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz, hojas de estilo y lógica de cliente en conversaciones largas, aprovechando el contexto de 1M de tokens para mantener el estado de un proyecto completo.
- Agentes de automatización de conocimiento: tareas de investigación, extracción y síntesis documental que requieren decenas de pasos encadenados, donde la ventana de contexto larga evita la pérdida de información entre turnos.
- Análisis de documentos extensos con visión: al combinar codificador de visión y contexto de 1M de tokens, puede procesar informes, capturas de pantalla o diagramas junto con texto largo en una sola pasada.
- Asistente de programación en pipelines de CI/CD: integrable mediante tool calling para interpretar errores de compilación, proponer parches y validar resultados, con la ventaja de que la cuantización GGUF permite ejecutarlo en infraestructura propia sin GPU de datacenter.
- Modelado 3D y prototipado de videojuegos: la model card destaca capacidades para generar código de herramientas profesionales de modelado y motores de juego, útil en estudios pequeños que quieran automatizar tareas repetitivas.
- Despliegue local en estaciones de trabajo: gracias a la cuantización de 3 bits y a la descarga de n-gramas a SSD, puede ejecutarse en equipos con 18 GB de RAM, lo que habilita prototipado y pruebas sin depender de la nube.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y capacidad de consultar herramientas externas (CRM, bases de conocimiento) mediante function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de Qwen4-35B-A3B «se están finalizando y se actualizarán en esta sección».

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica que un GGUF de 3 bits puede ejecutarse con 18 GB de RAM si se descargan los embeddings de n-gramas (20B) a SSD mediante Unsloth Desktop. Sin ese offload, el requisito de memoria aumenta considerablemente por los 20B adicionales de n-gramas y los 2B de MTP.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo base (35B activando 3B), es razonable esperar que quepa en GPUs de consumo con cuantización agresiva, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? La model card sugiere que sí con cuantización de 3 bits y offload de n-gramas, aunque no especifica modelos concretos.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente). vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible. La model card afirma que el MTP integrado acelera la inferencia y que la arquitectura híbrida reduce la huella de caché, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el propio ecosistema Qwen4 incluye Qwen4-Max (modelo ultra-disperso para aplicaciones agénticas), pero no se dispone de sus especificaciones detalladas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos específicos.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es susceptible de producir contenido factualmente incorrecto, especialmente en tareas de largo horizonte.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se especifica el rendimiento en los extremos de esa ventana ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: los benchmarks no están publicados, por lo que no es posible validar el rendimiento frente a alternativas. La cuantización GGUF de 3 bits puede degradar la calidad respecto al modelo base en safetensors. El offload de n-gramas a SSD introduce dependencia de almacenamiento y puede afectar a la latencia. El repo es una cuantización de terceros (nokkela-ai) con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El tamaño del repo (743,7 GB) refleja múltiples variantes de cuantización; conviene seleccionar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/nokkela-ai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guía de Engram (n-gramas): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
