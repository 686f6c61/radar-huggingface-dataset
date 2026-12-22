# VisualInference/Muse-Glimmer-1.5-30B-MLX-Compact

## Resumen

Muse-Glimmer-1.5-30B-MLX-Compact es una conversión cuantizada en formato MLX del checkpoint BF16 de Meta "Muse-Glimmer-1.5-30B", realizada por VisualInference. Se trata de una cuantización afín de precisión mixta a 4,7 bits por peso (BPW) pensada para ejecutarse en Apple Silicon, con el objetivo de priorizar la velocidad de decodificación y proteger las proyecciones de valor y salida más sensibles. El modelo base es multimodal (image-text-to-text) y está orientado a conversación y tool-calling.

La relevancia de esta ficha radica en que es la variante más pequeña de una familia de tres releases (Compact, Balanced y Select) que ofrece distintos compromisos entre tamaño, fidelidad y velocidad. El checkpoint completo ocupa 20,1 GB en el repositorio, con 16,22 GB de pesos de texto a 4,66 bits por peso efectivos, y mantiene la torre de visión en BF16. Está pensado para despliegues locales en Mac con memoria unificada de 32 GiB o más.

El modelo no incluye los pesos INT4 destilados de Meta ni un drafter especulativo; es una conversión independiente post-entrenamiento que usa activaciones BF16 y los pesos de visión originales. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Configuración upstream: 1.048.576 tokens (no verificada como capacidad real); KV calculado hasta L con fórmula explícita |
| Tipos de cuantizacion | MLX affine mixed-precision, 4,7 BPW (4-bit con overhead); torre de visión en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx / mlx-lm / mlx-vlm |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta, con torre de texto y torre de visión. No se dispone en la información proporcionada de detalles sobre la arquitectura interna (tipo de atención, número de capas, dimensiones), ni sobre el número de tokens de entrenamiento, composición del dataset o si hubo RLHF/DPO. La model card no documenta el entrenamiento del modelo original.

La innovación destacable de esta conversión es el esquema de cuantización de precisión mixta: se asignan distintos niveles de precisión por tensor, protegiendo las proyecciones de valor y salida, con un promedio de 4,66 bits por peso incluyendo overhead. Se usa decodificación greedy con "low reasoning effort" para los benchmarks, y el modelo expone un formato nativo de "recipient" para tool-calling con marcado ATEM. No incluye drafter especulativo ni los pesos INT4 destilados de Meta.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables (la plantilla upstream usa por defecto "xhigh"; el benchmark usa "low").
- Tool calling / function calling mediante marcado ATEM y formato de recipient nativo; requiere parsear argumentos como diccionarios y gestionar tokens de parada (200008, 200001, 200007).
- Capacidad multimodal image-text-to-text: la torre de visión se mantiene en BF16 y se carga con mlx-vlm.
- Capacidades de agente multi-paso: se reportan 35/36 turnos estrictos de agente superados en la evaluación del autor.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think (mencionadas en la plantilla upstream).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo; la configuración upstream admite hasta 1.048.576 tokens, aunque la capacidad real verificada es menor y el KV crece con la longitud, por lo que en la práctica se limita a contextos moderados en 32 GiB.
- Asistente de código con tool calling: puede integrarse en pipelines que invocan herramientas externas (ejecución de tests, búsqueda en documentación) gracias al soporte nativo de recipients y al formato ATEM; la evaluación de agente incluye tareas de migración de Python con búsqueda en índice local.
- Análisis de imágenes en local: la torre de visión en BF16 permite procesar imágenes junto con texto mediante mlx-vlm, adecuado para prototipos de descripción o extracción de información visual en Mac.
- Automatización de tareas de investigación con búsqueda: el modelo elige llamadas, escribe y ejecuta tests aritméticos en sesiones de nueve turnos según la evaluación del autor.
- Despliegue en portátiles Apple Silicon para desarrollo: con 15,75 GiB de pico y 23,77 tok/s de decodificación en un M5 Max de 36 GiB, es viable para uso interactivo local sin GPU dedicada.
- Evaluación de cuantizaciones y fidelidad: útil como referencia para comparar esquemas de cuantización (el autor publica métricas de KL, perplejidad WikiText y acuerdo top-1 frente al BF16).
- Generación de respuestas con razonamiento controlado: el parámetro reasoning_effort permite ajustar el presupuesto de razonamiento según la tarea.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (no son benchmarks estándar tipo MMLU/HumanEval, sino métricas de fidelidad y rendimiento):

| Metrica | Compact (4.7 BPW) | Comparador |
|---|---:|---:|
| Acuerdo top-1 Metal (820 posiciones) | 89,51% | Transformers BF16 (profesor) |
| Cota inferior KL Metal (top 128 + cola) | 0,0652 | Transformers BF16 (profesor) |
| Perplejidad WikiText (8.192 predicciones) | 6,925 | 7,120 BF16 |
| Acuerdo top-1 WikiText | 87,99% | Transformers BF16 (profesor) |
| KL completo corto (MLX CUDA empaquetado) | 0,0747 | 0,1145 uniforme 4-bit grupo 64 |
| KL completo largo (MLX dequantizado) | 0,0972 | 0,1013 uniforme 4-bit grupo 64 |
| Turnos de agente estrictos | 35/36 | 36/36 (Balanced y Select) |

Rendimiento nativo en Apple M5 Max (36 GiB, batch 1, sin draft model, KV BF16):

| Tokens de prompt | Prefill tok/s | Decode tok/s | Primer token | Pico MLX |
|---:|---:|---:|---:|---:|
| 512 | 805 | 23,76 | 0,64 s | 15,61 GiB |
| 4.096 | 711 | 23,77 | 5,78 s | 15,75 GiB |

Nota: la perplejidad WikiText cubre un único extracto contiguo, por lo que pequeñas variaciones no implican mejora general. El KL está en nats (menor es mejor).

## Requisitos de hardware

- Memoria unificada: planificar 32 GiB o más para margen práctico con otras aplicaciones; solo se probó con 36 GiB.
- Pico de memoria MLX medido: 15,61–15,75 GiB para texto; la ruta de imagen carga 3,844 GB adicionales de pesos.
- GPU recomendadas: Apple M5 Max probado; no hay datos de otras GPU. El modelo es específico de MLX/Apple Silicon.
- Cabe en GPU consumer: Apple Silicon con 32 GiB o más; no se reportan pruebas en RTX 4090 ni similares.
- Opciones de despliegue: mlx-lm (texto) y mlx-vlm (imágenes), con Python 3.12, mlx==0.33.0, mlx-lm==0.32.2, transformers==5.27.1, mlx-vlm==0.8.5. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill 711–805 tok/s, decode 23,76–23,77 tok/s, primer token 0,64 s (512 tokens) y 5,78 s (4.096 tokens) en M5 Max.
- KV cache de texto a longitud L: aproximadamente 1024 × (39 × min(L, 2048) + 13 × L) bytes antes de redondeos y buffers temporales.

## Comparativa con modelos similares

| Modelo | Texto GB | Pico GiB | Prefill tok/s | Decode tok/s | Acuerdo Wiki | Turnos agente |
|---|---:|---:|---:|---:|---:|---:|
| 4.7 BPW Compact (este) | 16,22 | 15,75 | 711 | 23,77 | 87,99% | 35/36 |
| 5.0 BPW Balanced | 17,27 | 16,73 | 588 | 22,97 | 93,03% | 36/36 |
| 5.6 BPW Select | 19,58 | 18,89 | 676 | 19,83 | 94,09% | 36/36 |

Los tres releases comparten modelo base, licencia Apache 2.0 y formato MLX; difieren en bits por peso, tamaño y fidelidad. No se dispone de comparación con modelos de otras familias (por ejemplo, cuantizaciones GGUF o modelos de 30B alternativos) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el autor advierte que el endpoint de chat sin procesar puede exponer canales intermedios y que se debe probar el adaptador del cliente antes de conectar herramientas reales.
- Limitaciones de contexto: la configuración upstream de 1.048.576 tokens no es una capacidad probada; el KV crece linealmente y el pico de memoria limita el contexto práctico.
- Limitación multimodal: la calidad visual general y el vídeo no están verificados; solo se superaron 2/2 comprobaciones de humo con colores sólidos.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se indican restricciones adicionales.
- Caveats para producción: el modelo requiere parseo específico del formato de recipient y tokens de parada concretos (200008, 200001, 200007); la plantilla por defecto usa esfuerzo de razonamiento "xhigh", que necesita mayor presupuesto de salida; el rendimiento solo está medido en Apple M5 Max con 36 GiB; la cuantización reduce fidelidad (acuerdo WikiText 87,99% frente al BF16) y el autor señala que la mejora en sondas cortas fue mayor que en formato largo.
- No incluye los pesos INT4 destilados de Meta ni drafter especulativo, por lo que no aprovecha esas optimizaciones upstream.

## Enlaces

- Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-Compact
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Release Compact 4.7 BPW: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact
- Release Balanced 5.0 BPW: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced
- Release Select 5.6 BPW: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select
- Comparación: study/COMPARISON.md (referenciado en la model card)
- Métodos: study/METHODS.md (referenciado en la model card)
- Mapa de precisión: study/results/compact-map.json (referenciado en la model card)
- Ejemplo de visión: study/vision_test.py (referenciado en la model card)
- Resultados nativos: study/results/native-compact.json y study/results/wiki-compact.json (referenciados en la model card)
