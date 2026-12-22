# VisualInference/Muse-Glimmer-1.5-30B-MLX-Balanced

## Resumen

Muse-Glimmer-1.5-30B-MLX-Balanced es una cuantización mixta en formato MLX del checkpoint BF16 de Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text de 30.000 millones de parámetros desarrollado por Meta. La conversión la firma VisualInference y está pensada para ejecutarse en Apple Silicon mediante la librería MLX, con un presupuesto de precisión medio de 5,0 bits por peso (BPW).

El modelo resuelve el problema de servir un modelo de 30B con capacidades de visión, razonamiento y tool calling en equipos de consumo con memoria unificada de 32-36 GiB, algo inviable en BF16. Para ello protege la tabla de embeddings y la cabeza de salida a 6 bits y mantiene la torre de visión en BF16, logrando 17,27 GB de pesos de texto y un pico de 16,73 GiB en inferencia.

Es relevante ahora porque los modelos multimodales con modo de razonamiento y soporte de agentes están pasando a flujos de trabajo locales, y esta variante ofrece un equilibrio documentado entre fidelidad (93,03 % de acuerdo top-1 en WikiText frente al BF16 original) y velocidad (22,97 tok/s de decodificación en un M5 Max). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto + torre de visión), detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens según la configuración upstream; capacidad probada no disponible |
| Tipos de cuantizacion | MLX affine mixed precision a 5,0 BPW (embeddings y output head a 6 bits); torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 21,1 GB; payload completo de tensores de 21,11 GB) |
| Pipeline | image-text-to-text |
| Librería | mlx (mlx-lm 0.32.2, mlx-vlm 0.8.5, mlx 0.33.0) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (checkpoint BF16 en la revisión 4bc2b405) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base: solo se confirma que es un modelo multimodal image-text-to-text con torre de texto y torre de visión separadas, y que la conversión mantiene la torre de visión en BF16 mientras cuantiza el texto con precisión mixta afín de MLX. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta ficha es la propia cuantización: VisualInference convierte el checkpoint BF16 original a MLX con precisión mixta, protegiendo la tabla de embeddings y la cabeza de salida a 6 bits y usando menos bytes que una cuantización uniforme de 4 bits con grupos de 32. No incluye los pesos INT4 destilados por separado de Meta ni un modelo drafter para decodificación especulativa. La conversión es un post-entrenamiento independiente con activaciones en BF16. El modelo base usa por defecto un esfuerzo de razonamiento xhigh en su plantilla de chat, y la benchmark de la model card utiliza esfuerzo bajo y decodificación greedy por reproducibilidad.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento configurable (reasoning_effort: low, xhigh, etc.).
- Comprensión de imágenes en pipeline image-text-to-text (la torre de visión se mantiene en BF16).
- Tool calling y function calling nativos, con marcado ATEM y formato de destinatarios (recipients) que el cliente debe parsear.
- Comportamiento de agente multi-paso: la model card reporta 36/36 turnos estrictos de agente superados en su batería de pruebas.
- Razonamiento matemático y tareas de investigación con búsqueda (la sesión de prueba incluye migración de Python y búsqueda sobre un índice local).
- Capacidades multilingües: no disponible.
- Capacidades de vídeo y calidad visual general: no verificadas según el autor.

## Casos de uso

- Asistente de código y tool use en local: el modelo está optimizado para coding y uso de herramientas, con 36/36 turnos de agente en las pruebas del autor, por lo que encaja en flujos de edición de código con llamadas a herramientas invocadas desde un cliente que parsee los recipients del formato ATEM.
- Atención al cliente automatizada con contexto largo: la configuración upstream admite hasta 1.048.576 tokens de contexto (aunque la capacidad real probada no está documentada), lo que permite conversaciones multi-turno con historial extenso; la KV cache de texto ocupa aproximadamente 1024 × (39 × min(L, 2048) + 13 × L) bytes.
- Análisis de documentos con imágenes en estaciones de trabajo Apple: la torre de visión en BF16 permite procesar capturas, diagramas o páginas escaneadas junto a texto, con un coste adicional de 3,844 GB de pesos para la ruta de imagen.
- Agentes de investigación con búsqueda: la sesión de prueba del autor incluye búsqueda sobre un índice local de páginas sintéticas y resúmenes congelados de la documentación de Python, un patrón replicable para agentes de documentación técnica.
- Prototipado offline en portátiles con 32-36 GiB de memoria unificada: con 16,73 GiB de pico en MLX, el modelo deja margen para el sistema operativo y otras aplicaciones, útil para desarrollo sin conexión ni costes de API.
- Evaluación de cuantizaciones y reproducibilidad: al publicar mapas de precisión, resultados de KL y comparativas entre variantes (4.7, 5.0 y 5.6 BPW), sirve como caso de estudio para equipos que diseñan sus propias cuantizaciones mixtas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (M5 Max de 36 GiB, batch 1, KV cache en BF16, prompts de 4.096 tokens salvo indicación):

| Metrica | Balanced (5.0 BPW) | Comparador |
|---|---:|---:|
| Acuerdo top-1 en Metal, 820 posiciones | 89,88 % | Transformers BF16 (profesor) |
| Cota inferior de KL en Metal, top 128 + cola | 0,0456 | Transformers BF16 (profesor) |
| Perplejidad WikiText, 8.192 predicciones | 7,186 | 7,120 BF16 |
| Acuerdo top-1 WikiText | 93,03 % | Transformers BF16 (profesor) |
| KL completa corta, MLX CUDA empaquetado | 0,0514 | 0,0857 uniforme 4-bit grupo 32 |
| KL completa larga, MLX dequantizado | 0,0311 | 0,0900 uniforme 4-bit grupo 32 |

Rendimiento nativo (mediana de tres pruebas de 512 tokens y seis de 4.096 tokens, dos cargas, chunks de 512 tokens):

| Tokens de prompt | Prefill tok/s | Decode tok/s | Primer token | Pico MLX |
|---:|---:|---:|---:|---:|
| 512 | 815 | 23,57 | 0,63 s | 16,59 GiB |
| 4.096 | 588 | 22,97 | 6,97 s | 16,73 GiB |

Comparativa entre variantes del mismo autor (M5 Max, batch 1):

| Release | Texto GB | Pico GiB | Prefill tok/s | Decode tok/s | Acuerdo Wiki | Turnos de agente |
|---|---:|---:|---:|---:|---:|---:|
| 4.7 BPW Compact | 16,22 | 15,75 | 711 | 23,77 | 87,99 % | 35/36 |
| 5.0 BPW Balanced | 17,27 | 16,73 | 588 | 22,97 | 93,03 % | 36/36 |
| 5.6 BPW Select | 19,58 | 18,89 | 676 | 19,83 | 94,09 % | 36/36 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: el autor recomienda 32 GiB o más para margen práctico con otras aplicaciones; solo se probó con 36 GiB (Apple M5 Max).
- Pico de memoria en inferencia de texto: 16,59 GiB con prompts de 512 tokens y 16,73 GiB con 4.096 tokens.
- Ruta de imagen: añade 3,844 GB adicionales de pesos.
- KV cache de texto: aproximadamente 1024 × (39 × min(L, 2048) + 13 × L) bytes para longitud de contexto L, antes de redondeos y buffers temporales.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GiB o más (M5 Max probado). No hay datos de ejecución en GPU NVIDIA o AMD en la información disponible.
- Despliegue: librería MLX (mlx==0.33.0, mlx-lm==0.32.2, transformers==5.27.1) para texto; mlx-vlm==0.8.5 para imágenes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 23,57 tok/s de decodificación y 815 tok/s de prefill con prompts de 512 tokens; 22,97 tok/s y 588 tok/s con 4.096 tokens, sin modelo drafter.
- Entorno medido: macOS 26.7.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-Balanced (5.0 BPW) | 30B | 1.048.576 config. upstream (no probado) | 93,03 % acuerdo WikiText; 22,97 tok/s decode en M5 Max | Apache 2.0 | Hugging Face, 245 descargas |
| Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact | 30B | igual | 87,99 % acuerdo WikiText; 23,77 tok/s decode | Apache 2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select | 30B | igual | 94,09 % acuerdo WikiText; 19,83 tok/s decode | Apache 2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B (BF16 de Meta) | 30B | 1.048.576 config. upstream | Perplejidad WikiText 7,120 (profesor) | no disponible en la información | Hugging Face (meta-models) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la perplejidad WikiText de 7,186 frente a 7,120 en BF16 indica una degradación pequeña pero medible.
- Las pruebas de visión se limitan a dos comprobaciones de humo con colores sólidos (2/2); la calidad visual general y el vídeo no están verificadas.
- El límite de contexto de 1.048.576 tokens es la configuración upstream, no una capacidad probada; la KV cache crece linealmente y puede agotar la memoria mucho antes.
- La plantilla upstream usa esfuerzo de razonamiento xhigh por defecto; con presupuestos de salida pequeños puede no emitir la respuesta final (el ejemplo del autor lanza error si no encuentra el marcador de respuesta).
- Para tool calls hay que preservar el marcado ATEM, parsear los recipients del asistente y devolver los argumentos como diccionarios; un endpoint de chat crudo puede exponer canales intermedios, por lo que conviene probar el adaptador del cliente antes de conectar herramientas reales.
- Los tokens de parada son 200008 y 200001; el token 200007 separa mensajes intermedios.
- La cuantización es una conversión post-entrenamiento independiente: no incluye los pesos INT4 destilados de Meta ni drafter especulativo.
- Solo se ha probado en Apple Silicon (M5 Max de 36 GiB); no hay datos de rendimiento en otras plataformas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base de Meta por si imponen condiciones adicionales (no disponibles en la información).
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-Balanced
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Variante 4.7 BPW Compact: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact
- Variante 5.6 BPW Select: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select
- Comparativa completa: study/COMPARISON.md (relativo al repositorio)
- Metodología: study/METHODS.md (relativo al repositorio)
- Mapa de precisión: study/results/balanced-map.json (relativo al repositorio)
- Resultados nativos: study/results/native-balanced.json (relativo al repositorio)
- WikiText por bloques de 2.048 tokens: study/results/wiki-balanced.json (relativo al repositorio)
- Primera tanda de rendimiento: study/results/metal-balanced.json (relativo al repositorio)
- Segunda tanda de rendimiento: study/results/repeat-balanced.json (relativo al repositorio)
- Ejemplo de procesador de visión: study/vision_test.py (relativo al repositorio)
