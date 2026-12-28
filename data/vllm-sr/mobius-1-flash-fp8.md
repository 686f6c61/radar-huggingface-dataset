# vllm-sr/mobius-1-flash-FP8

## Resumen

MOBIUS-1 Flash es un modelo de decisión multimodal de la familia MOBIUS, desarrollado por el equipo vllm-sr (vinculado al proyecto vLLM Semantic Router). Su propósito no es la generación libre de texto, sino producir decisiones estructuradas con un nivel de confianza asociado a partir de entradas de texto, imagen, vídeo o PDF. El modelo responde a tipos de pregunta predefinidos: elección entre opciones (choice), sí/no, puntuación (score), extracción, span, verificación, relación, caja (box) y seguimiento (track), lo que lo sitúa en tareas de zero-shot classification, extracción de información, token classification y detección de objetos.

La arquitectura declarada es un "loop transformer" con tres bucles de cuatro capas que se ejecutan dos veces reutilizando los mismos pesos, seguido de una lectura de estado y una rama específica por tipo de pregunta, con seis extensiones que se acoplan sobre un núcleo congelado. Esta variante FP8 ocupa 9,2 GiB de pesos (tamaño del repositorio: 10,8 GB) y está cuantizada con compressed-tensors.

Su relevancia actual radica en el enfoque: un modelo pequeño y rápido orientado a enrutamiento y clasificación dentro de pipelines de inferencia. El autor reporta 222 ms para 64 respuestas sobre un mismo texto en una AMD Instinct MI325X, y una tasa de acierto del 92,8% (994 de 1.071) en su "Decision Bench" interno, con una coincidencia del 99% frente a la versión BF16 sobre 49.971 preguntas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Loop transformer (tres bucles de cuatro capas ejecutados dos veces con los mismos pesos, más ramas por tipo de pregunta y seis extensiones sobre núcleo congelado); etiqueta de familia `qwen3_5` en los tags |
| Parámetros totales | No disponible (el autor indica que el recuento de parámetros no está verificado; no debe inferirse del tamaño de pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (este repositorio, vía compressed-tensors); existe versión INT4 del mismo modelo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con código personalizado (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se presenta como un *loop transformer*: tres bucles de cuatro capas que se recorren dos veces empleando los mismos pesos, lo que reduce el número de parámetros únicos respecto a un apilamiento convencional, seguido de una única lectura del estado y de una rama dedicada a cada tipo de pregunta. Sobre ese núcleo, descrito como congelado, se acoplan seis extensiones que habilitan las distintas modalidades y tareas (clasificación por elección, sí/no, puntuación, extracción, span, verificación, relación, caja y seguimiento). La model card menciona el uso de la librería `fla-core` en el entorno de servicio, lo que sugiere componentes de atención lineal del ecosistema FLA.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describe el procedimiento de cuantización más allá de la referencia a compressed-tensors y a FP8. Los datos de rendimiento publicados por el autor (92,8% en Decision Bench sobre 1.071 preguntas, y coincidencia del 99% con BF16 en 49.971 preguntas) son evaluaciones propias, no benchmarks académicos estándar.

## Capacidades

- Decisiones estructuradas con confianza asociada sobre entradas multimodal: texto, imagen, vídeo y PDF.
- Tipos de pregunta soportados: elección (`choice`), sí/no, puntuación (`score`), extracción, span, verificación, relación, caja (`box`) y seguimiento (`track`).
- Clasificación zero-shot mediante criterios definidos en la propia llamada (por ejemplo, asignar un equipo de soporte a partir de descripciones textuales de cada categoría).
- Extracción de información y token classification.
- Detección de objetos y seguimiento en imagen y vídeo (etiquetas `object-detection`, `video`).
- Procesamiento de documentos PDF.
- Modo de decisión múltiple sobre un mismo estado: 64 respuestas en una sola pasada (222 ms en MI325X según el autor).
- No es un modelo de generación conversacional: la interfaz principal es `model.decide(estado, preguntas)` y el endpoint `/v1/decisions`, no una API de chat.

## Casos de uso

- Enrutamiento de peticiones en atención al cliente: el modelo clasifica un mensaje entrante en categorías como "returns" o "billing" con cero ejemplos, devolviendo la opción elegida y su confianza para derivar el ticket al equipo correcto.
- Detección de urgencia o sentimiento en tickets: la pregunta de tipo `noul` (sí/no) sobre "¿está molesto el cliente?" permite etiquetar conversaciones en una sola llamada, con menor coste que un LLM generativo.
- Extracción de campos en documentos y PDF: las preguntas de tipo extract y span recuperan valores concretos (fechas, importes, identificadores) de facturas o contratos sin necesidad de fine-tuning.
- Verificación de afirmaciones frente a texto: la pregunta de tipo verify compara una hipótesis con el estado proporcionado, útil en pipelines de control de calidad documental.
- Clasificación de imágenes y vídeo en catálogos: las preguntas de tipo `box` y `track` permiten localizar y seguir objetos en fotogramas, por ejemplo para inventario o vigilancia.
- Enrutamiento semántico en una pasarela de modelos: integrado en vLLM Semantic Router, decide qué modelo o herramienta debe atender cada consulta antes de invocar un LLM grande, reduciendo latencia y coste.
- Tamizado de grandes volúmenes de texto: al evaluar 64 preguntas sobre el mismo estado en una pasada, es adecuado para anotar corpus con múltiples etiquetas simultáneas.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones internas del autor, no benchmarks estándar:

| Evaluación | Resultado | Condiciones |
|---|---|---|
| Decision Bench (interna) | 92,8% de acierto (994 de 1.071) | Ejecución propia del autor |
| Coincidencia con BF16 | 99 de cada 100 respuestas | 49.971 preguntas propias |
| Latencia | 222 ms para 64 respuestas sobre un mismo texto | AMD Instinct MI325X, servido con vLLM Semantic Router |
| Latencia de decisión individual | 70 ms (dato de la cabecera de la model card) | No especificado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks académicos comparables en la información disponible.

## Requisitos de hardware

- Pesos en FP8: 9,2 GiB según el autor (repositorio de 10,8 GB).
- Con las seis extensiones cargadas, el autor indica que cabe en una GPU de 16 GB y que el conjunto ocupa 11,8 GiB.
- GPU probada por el autor: AMD Instinct MI325X, con PyTorch ROCm 7.2.
- No se indica compatibilidad ni rendimiento en GPU de consumo (RTX 4090, etc.) más allá de la afirmación de que entra en 16 GB; el requisito de VRAM total con overhead de runtime no se detalla.
- Despliegue: el autor recomienda el runtime del modelo de vLLM Semantic Router (`vllm-srun serve`), que expone `/v1/decisions` por HTTP. También es cargable con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`).
- No se menciona soporte de llama.cpp, Ollama ni TGI.
- Throughput y latencia: 222 ms para 64 respuestas sobre un mismo texto y 70 ms por decisión (cifras del autor en MI325X, sin detallar lote ni longitud de entrada).

## Comparativa con modelos similares

No se dispone de modelos comparables directamente en la información proporcionada. Las alternativas más cercanas dentro de la misma familia son las otras cuantizaciones del propio MOBIUS-1 Flash:

| Modelo | Cuantización | Tamaño de pesos | Licencia | Notas |
|---|---|---|---|---|
| mobius-1-flash-FP8 | FP8 | 9,2 GiB | Apache-2.0 | Esta ficha; 222 ms para 64 respuestas en MI325X |
| mobius-1-flash (BF16) | BF16 | No disponible | Apache-2.0 | Referencia de calidad; coincidencia del 99% con FP8 |
| mobius-1-flash-INT4 | INT4 | No disponible | Apache-2.0 | Menor huella, precisión no publicada |

Comparativa frente a clasificadores zero-shot genéricos o LLM de propósito general: no disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un generador de texto libre: solo responde a los tipos de pregunta predefinidos. Usarlo como chatbot o para generación abierta no es su caso de uso.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica ejecutar código del repositorio en el entorno de inferencia; conviene revisar el código antes de desplegarlo en producción.
- Los resultados de Decision Bench y de coincidencia con BF16 son evaluaciones internas del autor, sin conjunto público ni protocolo verificable; no deben tratarse como comparables a benchmarks académicos.
- No se especifican los idiomas soportados. La model card está en inglés y el ejemplo de uso también; el rendimiento en castellano no está verificado.
- No se publica la longitud de contexto, dato crítico para documentos PDF o vídeos largos.
- No se publican parámetros totales ni activos verificados; el tamaño de pesos no debe usarse para inferirlos.
- El modelo tiene 33 descargas y 0 likes en el momento de la consulta, y se creó el 26 de diciembre de 2026: es un artefacto muy reciente y poco validado por la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las obligaciones de LICENSE y NOTICE del repositorio.
- Riesgo de alucinación en las etiquetas de decisión: al no ser un modelo generativo, el fallo típico es una clasificación incorrecta con confianza alta, por lo que conviene calibrar umbrales sobre datos propios.
- El despliegue recomendado depende de vLLM Semantic Router y de `fla-core==0.5.2`, lo que añade dependencias específicas y reduce la portabilidad.

## Enlaces

- Repositorio Hugging Face (FP8): https://huggingface.co/vllm-sr/mobius-1-flash-FP8
- Model card completa / versión BF16: https://huggingface.co/vllm-sr/mobius-1-flash
- Versión INT4: https://huggingface.co/vllm-sr/mobius-1-flash-INT4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/vllm-sr/mobius-1-flash
- Colección MOBIUS: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- vLLM Semantic Router (repositorio): https://github.com/vllm-project/semantic-router
- Imagen de portada: https://huggingface.co/vllm-sr/mobius-1-flash-FP8/resolve/main/assets/social.jpg
