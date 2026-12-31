# netprojects/Qwen-Concept-27B-MLX-4bit

## Resumen

Qwen Concept 27B es una variante de Qwen3.8-27B en la que Concept Country ha editado nueve proyecciones descendentes de MLP (capas 32, 34, …, 48) para que el modelo llegue a la respuesta con menos razonamiento interno. Esta ficha corresponde a la conversión a MLX en cuantización 4 bits publicada por NetProjects (Internet Projects Ltd), pensada para ejecutarse en Apple Silicon mediante mlx-lm (texto) y mlx-vlm (texto e imagen). El modelo base tiene 27.000 millones de parámetros y es de tipo vision-language con modo de razonamiento.

La build ocupa 16,1 GB en disco: cuantiza el modelo de lenguaje a 4 bits (afín, grupo 64) y mantiene la torre de visión en bf16. Según el autor, reproduce el siguiente token del bf16 original en el 95,3 % de los casos en una prueba de 12 prompts con 96 tokens forzados cada uno. Es relevante porque permite ejecutar un modelo de 27B multimodal en un Mac con memoria unificada moderada, y porque la edición de pesos reduce de forma medible los tokens de razonamiento en problemas de matemáticas difíciles.

Advertencia: el propio autor marca esta build como superada por `Qwen-Concept-27B-LayerFit-MLX-4bit`, de tamaño similar y con un error KL un 37 % menor que el 4-bit plano en la misma prueba. La 4-bit sigue publicada para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con torre de visión; edición de pesos en 9 proyecciones MLP down_proj |
| Parametros totales | 27B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, grupo 64 (modelo de lenguaje); torre de visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); repo de 16,1 GB |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.8-27B (Alibaba Cloud) y conserva su arquitectura transformer multimodal: un modelo de lenguaje más una torre de visión que procesa imágenes y las integra como entrada de texto-imagen. Sobre ese base, Concept Country aplica una edición de espacio de pesos ("weight-space programming") que modifica exactamente nueve tensores `mlp.down_proj` (capas 32, 34, 36, 38, 40, 42, 44, 46 y 48), cada uno entre un 0,4 % y un 0,6 % en norma. De los 851 tensores del modelo de lenguaje, 842 son idénticos al Qwen3.8-27B original; la especificación de la edición se distribuye como `EDIT_SPEC.json`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La conversión a MLX no reentrena: cuantiza el modelo de lenguaje a 4 bits con cuantización afín de grupo 64 y deja la torre de visión en bf16. El autor verificó que los 33 ficheros del repositorio bf16 de origen coinciden con su `SHA256SUMS` y que las builds 4, 6 y 8 bits describen correctamente una imagen de prueba en mlx-vlm.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con la particularidad de que el modelo tiende a razonar menos tokens que el Qwen3.8-27B sin editar.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripción de escenas, preguntas sobre imágenes y conversación multimodal.
- Razonamiento matemático: en MATH-500 nivel 5 con thinking activado y decodificación greedy, la build 4-bit acierta el 73 % frente al 55 % del Qwen3.8-27B 4-bit, con un 31 % menos de tokens de pensamiento de media.
- Conversación multi-turno (etiqueta conversational en los metadatos).
- Compatibilidad con mlx-lm (solo texto) y mlx-vlm (texto e imagen).
- Servido mediante API compatible con OpenAI a través de `mlx_lm.server` y `mlx_vlm.server`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes ni audio.

## Casos de uso

- Razonamiento matemático local en Mac: ejecutar problemas de MATH-500 con thinking activado en un portátil Apple Silicon; la build 4-bit reduce el tiempo de ejecución (12 min frente a 19 min en el benchmark del autor) y termina dentro del límite de tokens más a menudo (83 % frente a 58 %).
- Descripción y análisis de imágenes en local: usar mlx-vlm para generar descripciones de fotos o responder preguntas sobre ellas sin enviar datos a la nube, con la torre de visión en bf16 para preservar calidad.
- Asistente conversacional multimodal en escritorio: servir el modelo con `mlx_vlm.server` y consumirlo desde una aplicación con API compatible con OpenAI, aprovechando la ventana de contexto (longitud no publicada) para conversaciones multi-turno.
- Prototipado de investigación sobre edición de pesos: comparar el comportamiento de esta build con el Qwen3.8-27B original para estudiar el efecto de la edición en el número de tokens de razonamiento y en la precisión.
- Evaluación de cuantización en Apple Silicon: usar las builds 4, 6 y 8 bits del mismo autor para medir el compromiso entre tamaño (16,1 / 22,8 / 29,5 GB) y fidelidad al bf16 (95,3 % / 98,6 % / 99,0 % de siguiente token idéntico).
- Despliegue offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con MLX, es adecuado para procesar texto e imágenes sensibles sin salida a red.

## Benchmarks y rendimiento

Prueba del autor en MATH-500 nivel 5, 40 problemas, límite de 3.072 tokens, decodificación greedy, thinking activado, MacBook Pro M5 Max (128 GB), 10 de noviembre de 2026, ambas builds en 4 bits:

| Metrica | Qwen3.8-27B 4-bit | Qwen Concept 27B 4-bit |
|---|---|---|
| Tokens de pensamiento, media | 1.746 | 1.202 (31 % menos) |
| Tokens de pensamiento, mediana | 1.477 | 673 |
| Termina el pensamiento dentro del límite | 58 % | 83 % |
| Respuesta final correcta | 55 % | 73 % |
| Tiempo de la ejecución | 19 min | 12 min |

Subconjunto de los 16 primeros problemas con límite de 2.048 tokens, media de tokens de pensamiento: Qwen3.8-27B 4-bit 1.178; Qwen Concept 4-bit 876; 6-bit 801; 8-bit 909. La comparación con el modelo plano usa `mlx-community/Qwen3.8-27B-4bit` y la corrección se evalúa por coincidencia exacta del resultado en caja.

Fidelidad al bf16 (mismo siguiente token en 12 prompts, thinking on y off, 96 tokens forzados cada uno): 4-bit 95,3 %; 6-bit 98,6 %; 8-bit 99,0 %.

## Requisitos de hardware

- Tamaño en disco: 16,1 GB para la build 4-bit (22,8 GB la 6-bit, 29,5 GB la 8-bit).
- VRAM/memoria unificada estimada: no disponible de forma oficial; por tamaño de pesos, se necesita memoria unificada suficiente para 16,1 GB de pesos más la caché KV y el contexto, lo que en la práctica apunta a equipos Apple Silicon con 24 GB o más.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). El autor probó en un MacBook Pro M5 Max con 128 GB. No es ejecutable en GPU NVIDIA/AMD con este formato.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente; no en GPUs de consumo con VRAM dedicada mediante MLX.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (texto e imagen), `mlx_lm.server` y `mlx_vlm.server` con API compatible con OpenAI. Los tags mencionan LM Studio. Probado con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles de forma general; en el benchmark del autor, 40 problemas de MATH-500 con límite de 3.072 tokens tardaron 12 min en un M5 Max de 128 GB.
- Ajustes recomendados para thinking mode (según la model card de Qwen3.8): temperatura 1.0, top-p 0.95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad al bf16 | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| netprojects/Qwen-Concept-27B-MLX-4bit (esta build) | 27B | no disponible | 95,3 % mismo siguiente token | 16,1 GB | Apache-2.0 | MLX, Apple Silicon |
| netprojects/Qwen-Concept-27B-MLX-6bit | 27B | no disponible | 98,6 % | 22,8 GB | Apache-2.0 | MLX, Apple Silicon |
| netprojects/Qwen-Concept-27B-MLX-8bit | 27B | no disponible | 99,0 % | 29,5 GB | Apache-2.0 | MLX, Apple Silicon |
| netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit | 27B | no disponible | error KL 37 % menor que 4-bit plano | similar a 16,1 GB | Apache-2.0 | MLX, Apple Silicon |
| mlx-community/Qwen3.8-27B-4bit | 27B | no disponible | referencia (sin edición) | no disponible | Apache-2.0 | MLX, Apple Silicon |

La build 6-bit es la recomendada por el autor por su compromiso entre tamaño y fidelidad; la LayerFit 4-bit es la que el autor señala como superior en calidad con tamaño equivalente.

## Limitaciones y advertencias

- Build superada: el autor indica que `Qwen-Concept-27B-LayerFit-MLX-4bit` tiene un error KL un 37 % menor que el 4-bit plano en la misma prueba y recomienda usarla en nuevas instalaciones.
- Cuantización agresiva: la build 4-bit solo reproduce el siguiente token del bf16 en el 95,3 % de los casos, frente al 98,6 % de la 6-bit y el 99,0 % de la 8-bit; puede degradar tareas sensibles a precisión.
- Exclusiva de Apple Silicon: el formato MLX no se ejecuta en GPUs NVIDIA/AMD ni en CPU x86 sin conversión adicional.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan tasas específicas para esta build.
- Sesgos conocidos: no se han publicado análisis de sesgos para esta conversión ni para el modelo base en la información disponible.
- Idiomas soportados: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible; condiciona los casos de uso con documentos o conversaciones largas.
- Licencia Apache-2.0: permite uso comercial con atribución; el fichero `NOTICE` describe la conversión y acredita a Concept Country y Alibaba Cloud. NetProjects no está afiliada a ninguna de las dos.
- El benchmark publicado por el autor se basa en 40 problemas de MATH-500 con un único equipo y límite de tokens; los resultados pueden variar con otras configuraciones de decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-4bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build recomendada (6-bit): https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit
- Modelo plano de comparación: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Paper de edición de pesos: https://concept.country/research/weight-space-programming
- Editor de la conversión: https://netprojects.com
