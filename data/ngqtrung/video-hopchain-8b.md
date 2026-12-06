# ngqtrung/Video-HopChain-8B

## Resumen

Video-HopChain-8B es un modelo multimodal de vídeo y texto desarrollado por Nguyen Quang Trung y colaboradores, construido a partir de Qwen3-VL-8B-Instruct mediante un ajuste fino con aprendizaje por refuerzo (GRPO) en dos etapas. La primera etapa aplica GRPO sobre una mezcla general de 105.993 filas de pregunta-respuesta de vídeo a 24 fotogramas; la segunda entrena sobre el conjunto Video-HopChain (22.550 filas, 140 fotogramas) incorporando Confidence-Gated Exploration (CGE), una técnica que recupera la varianza de recompensa en grupos colapsados de GRPO. El resultado es un modelo especializado en razonamiento multi-salto sobre vídeo, es decir, preguntas cuya respuesta exige encadenar varias observaciones a lo largo del metraje.

El modelo resuelve el problema del razonamiento temporal complejo en vídeo, donde los modelos generalistas rinden muy por debajo de su capacidad en texto. Sobre el split retenido de 1.000 preguntas de Video-HopChain, el modelo base obtiene un 13,4 % de acierto, mientras que esta versión alcanza el 23,2 %, y la media de ocho benchmarks de vídeo sube de 52,3 a 59,3 puntos. La relevancia actual reside en que demuestra que el RL con recompensas verificables (RLVR) y una estrategia de exploración bien diseñada mejora el razonamiento de vídeo sin aumentar el número de rollouts por pregunta.

Arquitectura transformer multimodal de Qwen3-VL con 8.767 millones de parámetros, licencia Apache 2.0 y pesos en BF16. El modelo razona dentro de etiquetas think y emite la respuesta final en un bloque de respuesta con formato matemático, por lo que requiere el mismo system prompt usado en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL: vision encoder + LLM decoder) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, y conserva su arquitectura sin modificaciones estructurales; el cambio es exclusivamente de ajuste por refuerzo. El entrenamiento se ejecutó en 4 nodos de 8 GPU H100 de 80 GB con el entrenador asíncrono verl, en dos etapas secuenciales: GRPO sobre 105.993 filas de una mezcla general de QA de vídeo con 24 fotogramas, y después GRPO con CGE sobre las 22.550 filas de Video-HopChain con 140 fotogramas. La recompensa combina coincidencia exacta sobre la suma entera más un término de formato.

La innovación principal es Confidence-Gated Exploration (CGE). Con 8 rollouts por pregunta, los 4 primeros se muestrean de forma normal; si esos 4 son todos correctos o todos incorrectos, el grupo no tiene varianza de recompensa y no genera gradiente (advantage collapse). En ese caso, CGE muestrea los 4 restantes enmascarando el token de mayor probabilidad de la política cuando esta supera tau = 0,95, únicamente dentro del tramo de razonamiento. Todas las posiciones permanecen en la pérdida: una posición enmascarada conserva un peso pequeño derivado de su ratio de importancia si su rollout supera al grupo, y no recibe gradiente en caso contrario. Los 8 rollouts entran en el advantage del grupo, de modo que el método no consume rollouts adicionales. El modelo se inicializa desde la etapa de RL estándar (ngqtrung/Video-HopChain-8B-Standard-RL).

## Capacidades

- Razonamiento multi-salto sobre vídeo: encadena observaciones distribuidas a lo largo del metraje para responder preguntas compuestas.
- Comprensión de vídeo de largo recorrido: entrenado con 140 fotogramas por muestra y evaluado a 100 fotogramas por vídeo.
- Generación de texto y respuesta a preguntas visuales (image-text-to-text y video-text-to-text).
- Modo de razonamiento explícito: produce su cadena de pensamiento dentro de etiquetas think y la respuesta final en un bloque de respuesta con formato matemático.
- Razonamiento aritmético verificable: la recompensa de entrenamiento exige la suma entera exacta, lo que refuerza la precisión numérica en las respuestas.
- Capacidades heredadas de Qwen3-VL-8B-Instruct en percepción visual, OCR y comprensión de imágenes, aunque no se documentan explícitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso genérico: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de vídeo de vigilancia: el modelo puede responder preguntas que requieren correlacionar eventos separados en el tiempo (por ejemplo, qué persona entró antes de un incidente) gracias a su entrenamiento con 140 fotogramas y razonamiento encadenado.
- Revisión de material docente en vídeo: extracción de conclusiones que dependen de varios fragmentos de una clase grabada, con la cadena de razonamiento auditable en las etiquetas think.
- Moderación de contenido audiovisual: detección de secuencias que solo resultan problemáticas al combinar varios planos, aprovechando la ventana de 140 fotogramas del entrenamiento.
- Análisis de retransmisiones deportivas: respuesta a preguntas sobre jugadas que exigen relacionar el marcador, el tiempo y la acción, con salida numérica exacta validada durante el entrenamiento.
- Investigación en razonamiento multimodal: banco de pruebas para estudiar RLVR y estrategias de exploración en vídeo, dado que el código, el dataset y los hiperparámetros están publicados.
- Automatización de informes a partir de grabaciones: generación de resúmenes con pasos intermedios explícitos para auditoría humana en dominios donde la trazabilidad del razonamiento es un requisito.
- Evaluación de sistemas de vídeo en producción: comparación contra el modelo base Qwen3-VL-8B-Instruct con la misma configuración de lmms-eval a 100 fotogramas para medir la ganancia del ajuste.

## Benchmarks y rendimiento

Precisión en porcentaje, evaluada con lmms-eval a 100 fotogramas por vídeo bajo una única configuración para todas las filas. "In-domain" corresponde al split retenido de 1.000 preguntas de Video-HopChain. VCRBench se reporta en su subconjunto de opción múltiple.

| Modelo | Video-MME | PerceptionComp | Video-MMMU | Video-Holmes | VCRBench | MMR-V | LongVideo-Reason | VRBench | media | in-domain |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct | 64,0 | 28,1 | 63,5 | 40,7 | 32,0 | 42,7 | 72,6 | 74,7 | 52,3 | 13,4 |
| + RL estándar | 65,8 | 34,3 | 63,0 | 47,4 | 35,9 | 43,4 | 76,1 | 77,6 | 55,4 | 13,4 |
| + RL estándar + CGE | 67,9 | 34,4 | 62,5 | 48,5 | 35,1 | 46,4 | 78,8 | 79,5 | 56,6 | 16,4 |
| + RL estándar + Video-HopChain | 68,6 | 36,2 | 64,7 | 48,6 | 42,1 | 45,9 | 77,8 | 79,4 | 57,9 | 21,2 |
| **este modelo** | **69,2** | **37,4** | **67,5** | **48,6** | **44,9** | **46,6** | **78,9** | **81,0** | **59,3** | **23,2** |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB solo para los pesos (tamaño del repositorio), más el coste del codificador visual y de la caché KV, que depende del número de fotogramas y de la longitud de contexto; con 140 fotogramas la memoria de activaciones crece de forma notable.
- GPU recomendadas: H100 80 GB o A100 80 GB para inferencia cómoda con muchos fotogramas; una RTX 4090 de 24 GB resulta ajustada en BF16 y requiere cuantización para dejar margen a la caché.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 de 24 GB con cuantización (por ejemplo, 8 bits o 4 bits), aunque el número de fotogramas procesables se reduce.
- Opciones de despliegue: transformers con Qwen3VLForConditionalGeneration y AutoProcessor, tal como indica la model card; el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en 8 benchmarks de vídeo | In-domain Video-HopChain | Licencia |
|---|---|---|---|---|---|
| Video-HopChain-8B (este modelo) | 8,77 B | no disponible | 59,3 | 23,2 | Apache 2.0 |
| Qwen3-VL-8B-Instruct (base) | 8 B (clase) | no disponible | 52,3 | 13,4 | Apache 2.0 |
| Video-HopChain-8B-Standard-RL | 8,77 B | no disponible | 55,4 | 13,4 | Apache 2.0 |
| Video-HopChain-8B (RL + Video-HopChain) | 8,77 B | no disponible | 57,9 | 21,2 | Apache 2.0 |

Las tres variantes intermedias proceden de la Tabla 1 del artículo y comparten arquitectura y licencia con el modelo final; la comparación con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Escala única evaluada: el artículo solo reporta resultados a 8B, sin verificar si las ganancias se mantienen en modelos mayores o menores.
- Etiquetas generadas automáticamente: el dataset se construyó y verificó contra descripciones textuales (captions) y no contra los fotogramas, por lo que un error de caption puede propagarse a la etiqueta y sesgar el entrenamiento.
- Exploración no ablacionada: el artículo reconoce que no se ablacionaron todos los ajustes de exploración de CGE, de modo que no se conoce la contribución aislada de cada hiperparámetro.
- Dependencia del formato: el modelo espera razonar dentro de etiquetas think y responder en un bloque de respuesta con formato matemático; usar otro system prompt puede degradar la calidad de forma significativa.
- Idioma: soporte declarado únicamente en inglés, lo que limita su uso en castellano sin evaluación adicional.
- Riesgo de alucinación: no se documentan tasas de alucinación específicas; como modelo generativo multimodal, puede producir respuestas plausibles pero incorrectas sobre eventos no visibles en el vídeo.
- Sesgos: no se documenta ningún análisis de sesgos en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Qwen3-VL-8B-Instruct.
- Coste de inferencia: procesar 100-140 fotogramas por vídeo implica una carga computacional alta en comparación con modelos de imagen única.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/Video-HopChain-8B
- Dataset: https://huggingface.co/datasets/ngqtrung/Video-HopChain
- Artículo: https://arxiv.org/abs/2609.25773
- Página del proyecto: https://ngquangtrung57.github.io/video-hopchain-page/
- Código: https://github.com/ngquangtrung57/video-hopchain
- Colección: https://huggingface.co/collections/ngqtrung/video-hopchain
- Inicialización (RL estándar): https://huggingface.co/ngqtrung/Video-HopChain-8B-Standard-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
