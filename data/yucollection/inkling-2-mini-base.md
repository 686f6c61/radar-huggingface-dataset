# YuCollection/Inkling-2-Mini-Base

## Resumen

Inkling 2 Mini Base es un modelo fundacional multimodal (entrada de texto e imagen, salida de texto) publicado por Thinking Machines Lab, Inc. el 11 de diciembre de 2026 bajo licencia Apache 2.0. Se trata de un checkpoint base, es decir, previo a cualquier fase de post-entrenamiento (SFT, RLHF o elicitación de razonamiento), concebido como material de investigación y punto de partida para fine-tuning, no como asistente listo para producción.

Arquitectónicamente es un transformer decoder-only de 24 capas con capas de feed-forward de tipo Mixture-of-Experts disperso: cada token se enruta a 8 de 128 expertos por capa. Su rasgo distintivo es el bucle ("looped transformer"): las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. La atención combina capas locales y globales, y la modalidad visual se codifica mediante un vision transformer que proyecta las imágenes al mismo espacio oculto que el texto.

El modelo cuenta con 26.4B parámetros totales y 5.4B activos por token (cifra que incluye el efecto del bucle: 3.4B en una sola pasada más aproximadamente 1.0B por cada pasada adicional). Soporta una ventana de contexto de hasta 512K tokens y se distribuye en un único checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8. Su relevancia actual radica en ofrecer pesos abiertos de una arquitectura poco convencional (looping con pesos compartidos y MoE disperso) para experimentación sobre métodos de midtraining y post-entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE disperso y bucle de capas (looped transformer) |
| Parametros totales | 26.4B |
| Parametros activos | 5.4B por token (3.4B en una pasada; ~1.0B por pasada adicional del bucle) |
| Longitud de contexto | Hasta 512K tokens |
| Tipos de cuantizacion | Pesos distribuidos en NVFP4 y MXFP8 mixtos; el repo incluye variante de 8 bits (tag modelopt) |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy adicional) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo multimodal de 24 capas. Las capas de feed-forward son MoE disperso con 128 expertos y enrutamiento top-8 por token. La innovación principal es el esquema de bucle: las 12 capas intermedias se reutilizan tres veces con los mismos pesos, lo que incrementa la profundidad efectiva (48 aplicaciones de capa por token) sin aumentar el recuento de parámetros. La atención es híbrida, alternando capas locales y globales, lo que resulta coherente con una ventana de contexto de 512K tokens. La entrada visual se procesa con un vision transformer y se proyecta a un espacio oculto compartido con el texto, de forma que el decoder procesa conjuntamente ambas modalidades.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet y repositorios accesibles, de terceros, generados internamente y sintéticos o aumentados. El pipeline de curación aplica limpieza, deduplicación y filtrado para eliminar contenido de baja calidad y para objetivos de seguridad. Al ser un checkpoint base, no ha pasado por SFT, RLHF, DPO ni elicitación de razonamiento; se comporta como un predictor de siguiente token. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto autorregresiva y completado de secuencias (raw completion sampling).
- Comprensión conjunta de imagen y texto: acepta imágenes de cualquier tipo basado en píxeles, con dimensiones óptimas entre 40 px y 4096 px por lado.
- Procesamiento de contexto muy largo, hasta 512K tokens.
- Soporte multilingüe general, con inglés como idioma principal.
- Base para fine-tuning con LoRA a través de la plataforma Tinker, con recetas en el Tinker Cookbook.
- Exploración directa del modelo base para investigación de interpretabilidad y de métodos de midtraining y post-entrenamiento.
- No incluye de forma nativa tool calling, function calling, modo de razonamiento explícito ni comportamiento de agente, al no haber recibido post-entrenamiento.

## Casos de uso

- Fine-tuning de personajes y personas no-asistente: el checkpoint base, sin alineamiento conversacional, es adecuado para entrenar con LoRA estilos de personaje o voces concretas mediante el Tinker Cookbook, partiendo de un modelo que no impone un tono de asistente.
- Investigación en métodos de post-entrenamiento: sirve como punto de partida controlado para experimentar con SFT, DPO o RL y comparar el efecto de distintas recetas sobre una arquitectura con bucle y MoE.
- Estudios de interpretabilidad: la reutilización de las 12 capas centrales con pesos compartidos facilita analizar cómo se transforma la representación a lo largo de las pasadas del bucle y qué expertos se activan por token.
- Experimentos de midtraining: permite inyectar datos de dominio (código, ciencia, idiomas) en un modelo de 26.4B con 5.4B activos y evaluar el impacto antes de un post-entrenamiento completo.
- Investigación multimodal texto-imagen: al procesar imágenes y texto en un espacio oculto compartido, es útil para estudiar alineamiento entre modalidades y tareas de descripción o razonamiento sobre imágenes en fase de preentrenamiento.
- Evaluación de arquitecturas eficientes: con 5.4B parámetros activos y contexto de 512K, sirve para medir el equilibrio entre coste computacional, profundidad efectiva y calidad en cargas de trabajo de contexto largo.
- Desarrollo de modelos de completado de texto para dominios especializados: el modo de muestreo de completado sin instrucciones encaja en tareas de continuación de documentos técnicos o literarios tras el fine-tuning adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica una suite de evaluación independiente para Inkling 2 Mini Base, al tratarse de un checkpoint de investigación y fine-tuning y no de un asistente listo para usar. Para evaluaciones del linaje tras el post-entrenamiento, remite a la model card de Inkling 2 Mini.

## Requisitos de hardware

- El checkpoint completo ocupa aproximadamente 20 GB en precisiones mixtas NVFP4 y MXFP8.
- Plataforma oficialmente soportada: 1x NVIDIA DGX Spark.
- Recomendación general del autor: GPU con 32 GB o más de VRAM.
- Cabe en GPUs de consumo de gama alta con 32 GB o más de VRAM; por debajo de ese umbral no está soportado de forma oficial.
- Frameworks de despliegue soportados en NVIDIA: SGLang, vLLM y Hugging Face transformers con sus dependencias.
- Fine-tuning con LoRA disponible en la plataforma Tinker (no en local según la información disponible).
- No se proporcionan datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un checkpoint base sin post-entrenamiento: no ha pasado por SFT, RLHF ni DPO, por lo que no se comporta como asistente y no rechaza peticiones.
- No ha recibido post-entrenamiento de seguridad; continúa cualquier prompt, incluidos los sensibles, dañinos o de contenido adulto o roleplay, siguiendo patrones de sus datos de preentrenamiento.
- Riesgo de alucinación y de generación de contenido inapropiado inherente a un modelo sin alinear.
- No está destinado a despliegue en producción ni a interacción directa con usuarios finales; el autor recomienda Inkling 2 Mini para ese fin.
- El soporte de idiomas se describe de forma genérica (inglés y multilingüe general), sin lista de idiomas verificada.
- La licencia es Apache 2.0, pero se añade una Model Acceptable Use Policy que puede imponer condiciones adicionales al uso.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- El modelo se distribuye en precisiones NVFP4 y MXFP8; la inferencia en otras precisiones puede requerir conversión y no está garantizada.
- No se documentan sesgos específicos más allá de los derivados de los datos públicos de preentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/YuCollection/Inkling-2-Mini-Base
- Modelo de referencia post-entrenado: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Documentación de Tinker: https://tinker-docs.thinkingmachines.ai/
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
