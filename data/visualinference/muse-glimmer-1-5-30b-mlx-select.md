# VisualInference/Muse-Glimmer-1.5-30B-MLX-Select

## Resumen

Muse-Glimmer-1.5-30B-MLX-Select es una conversión cuantizada en MLX affine de precisión mixta del checkpoint BF16 de Meta `meta-models/Muse-Glimmer-1.5-30B`, publicada por VisualInference. Se trata de un modelo multimodal de tipo image-text-to-text (torre de texto más torre de visión) orientado a conversación y uso con herramientas (tool calling), con licencia Apache 2.0. La conversión mantiene la torre de visión en BF16 y comprime los pesos de texto a una media de 5,62 bits por peso (19,58 GB de pesos de texto, 23,42 GB de payload total de tensores).

La relevancia de esta variante es práctica: es una de las tres releases de la familia MLX publicadas por el mismo autor (4,7 BPW Compact, 5,0 BPW Balanced y 5,6 BPW Select), y la Select es la que menor divergencia muestra frente al BF16 original en las pruebas cortas del autor, a costa de consumir más memoria. Está pensada para ejecutarse en Apple silicon con MLX-LM y MLX-VLM, sin código de modelo personalizado.

El modelo base tiene 30.000 millones de parámetros según su nombre, aunque el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o la VRAM a partir de él. La longitud de contexto configurada en el modelo original es de 1.048.576 tokens, pero el autor indica explícitamente que esa cifra no ha sido probada como capacidad real en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de texto + torre de visión); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens en la configuración upstream; capacidad real no probada en esta conversión |
| Tipos de cuantizacion | MLX affine de precisión mixta, 4 bits declarados en tags, media efectiva de 5,62 bits por peso en texto; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 23,5 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un modelo multimodal image-text-to-text con torre de texto y torre de visión separadas. La conversión de VisualInference es un post-entrenamiento independiente: parte del checkpoint BF16 de Meta (commit `4bc2b405`), aplica cuantización afín de precisión mixta en MLX con activaciones BF16 y conserva los pesos de visión originales en BF16. No incluye los pesos INT4 destilados por separado de Meta ni un modelo borrador (drafter) para decodificación especulativa.

El reparto de precisión es selectivo: la variante Select asigna más bits a las proyecciones de atención y MLP de mayor impacto, en lugar de aplicar una cuantización uniforme. El autor publica un mapa de precisión (`study/results/select-map.json`) y compara esta estrategia con un control uniforme de 5 bits con grupo 64, que ocupa 0,43 GB menos y obtiene peor divergencia KL (0,1078 frente a 0,0239 en la prueba larga). No se dispone de datos sobre el dataset de entrenamiento del modelo base, el número de tokens vistos, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat nativa que soporta niveles de esfuerzo de razonamiento (`reasoning_effort`, por defecto `xhigh` en la plantilla upstream).
- Entrada de imágenes (image-text-to-text) mediante MLX-VLM; el autor solo verificó dos pruebas de humo con imágenes de color sólido, que ejercitan preprocesado, proyección y decodificación.
- Tool calling y function calling con marcado ATEM propio: el modelo emite destinatarios y argumentos que deben parsearse y devolverse a la plantilla como diccionarios.
- Comportamiento de agente multi-turno: el autor reporta 36/36 turnos estrictos de agente superados en su batería de pruebas.
- Separación de canales intermedios mediante tokens especiales (200007 separa mensajes intermedios; 200008 y 200001 son tokens de parada).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Vídeo y calidad visual general: no verificadas según el propio autor.

## Casos de uso

- Asistente conversacional local en Apple silicon: el modelo puede cargarse con MLX-LM en un Mac con 32 GiB o más de memoria unificada y gestionar diálogos multi-turno con la plantilla de chat nativa, sin necesidad de GPU dedicada.
- Agente con herramientas en escritorio: gracias al soporte de tool calling con marcado ATEM y a los 36/36 turnos de agente reportados, puede integrarse en flujos donde el modelo elige llamadas, escribe argumentos y consume resultados de herramientas locales.
- Análisis de documentos e imágenes en local: el pipeline image-text-to-text permite pasar capturas o diagramas junto a preguntas de texto; es adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Automatización de tareas de investigación con búsqueda: el autor probó sesiones de nueve turnos con búsqueda sobre un índice local de páginas sintéticas y resúmenes congelados de documentación de Python, un patrón replicable para asistentes de documentación técnica.
- Evaluación y desarrollo de adaptadores de cliente: al exponer canales intermedios y tokens especiales de parada, sirve para probar clientes de chat que deban filtrar razonamiento antes de mostrar la respuesta final.
- Prototipado de razonamiento con presupuesto variable: el parámetro `reasoning_effort` permite alternar entre respuestas rápidas (low) y razonamiento extenso (xhigh) según la tarea, útil para comparar coste y calidad en pipelines propios.
- Migración y refactorización de código asistida: el ejemplo de la model card extrae la respuesta final tras el marcador `to=user` y el autor incluye una sesión de investigación sobre migración de Python, lo que encaja con tareas de análisis de código acompañadas de documentación.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión (no son benchmarks estándar de la comunidad):

| Medición | Select | Comparador |
|---|---:|---:|
| Acuerdo top-1 en Metal, 820 posiciones | 92,93% | Transformers BF16 (profesor) |
| Cota inferior KL en Metal, top 128 + cola | 0,0232 | Transformers BF16 (profesor) |
| Perplejidad WikiText, 8.192 predicciones | 7,061 | 7,120 BF16 |
| Acuerdo top-1 WikiText | 94,09% | Transformers BF16 (profesor) |
| KL completa corta, MLX CUDA empaquetado | 0,0269 | 0,0337 uniforme 5 bits, grupo 64 |
| KL completa larga, MLX dequantizado | 0,0239 | 0,1078 uniforme 5 bits, grupo 64 |

Comparativa entre las tres releases MLX del mismo autor, medidas en un Apple M5 Max de 36 GiB con prompts de 4.096 tokens y batch uno:

| Release | Texto (GB) | Pico (GiB) | Prefill (tok/s) | Decode (tok/s) | Acuerdo Wiki | Turnos de agente |
|---|---:|---:|---:|---:|---:|---:|
| 4,7 BPW Compact | 16,22 | 15,75 | 711 | 23,77 | 87,99% | 35/36 |
| 5,0 BPW Balanced | 17,27 | 16,73 | 588 | 22,97 | 93,03% | 36/36 |
| 5,6 BPW Select | 19,58 | 18,89 | 676 | 19,83 | 94,09% | 36/36 |

Rendimiento nativo de la Select en macOS 26.7.2, batch uno, sin modelo borrador y con caché KV en BF16:

| Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | Primer token | Pico MLX |
|---:|---:|---:|---:|---:|
| 512 | 788 | 20,63 | 0,65 s | 18,75 GiB |
| 4.096 | 676 | 19,83 | 6,06 s | 18,89 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que WikiText cubre un único extracto contiguo y que pequeñas variaciones de perplejidad no implican mejora general.

## Requisitos de hardware

- Memoria unificada: el autor recomienda planificar 32 GiB o más para trabajar con margen junto a otras aplicaciones; solo se probó un equipo de 36 GiB (Apple M5 Max).
- Pico de memoria medido en MLX: 18,75 GiB con prompts de 512 tokens y 18,89 GiB con 4.096 tokens.
- Pesos: 19,58 GB de texto (5,62 bits por peso con sobrecarga) y 23,42 GB de payload total de tensores; la ruta de imagen añade 3,844 GB adicionales de pesos.
- Caché KV de texto: aproximadamente `1024 × (39 × min(L, 2048) + 13 × L)` bytes para longitud de contexto L, antes de redondeos de asignación y búferes temporales.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; esta conversión está orientada a Apple silicon y no se han publicado datos para GPU NVIDIA.
- Despliegue: MLX-LM 0.32.2 para la torre de texto y MLX-VLM 0.8.5 para imágenes, con `mlx==0.33.0`, `transformers==5.27.1` y Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput observado: 676-788 tok/s de prefill y 19,83-20,63 tok/s de decodificación en el M5 Max de 36 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-Select (este) | 30B (no verificado) | 1.048.576 config.; no probado | 94,09% acuerdo WikiText; 36/36 turnos de agente | Apache 2.0 | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact | 30B (no verificado) | 1.048.576 config.; no probado | 87,99% acuerdo WikiText; 35/36 turnos; 23,77 tok/s decode | Apache 2.0 | Hugging Face, formato MLX |
| Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced | 30B (no verificado) | 1.048.576 config.; no probado | 93,03% acuerdo WikiText; 36/36 turnos; 22,97 tok/s decode | Apache 2.0 | Hugging Face, formato MLX |
| meta-models/Muse-Glimmer-1.5-30B (BF16 original) | 30B (no verificado) | 1.048.576 config. | Profesor de referencia; perplejidad WikiText 7,120 | no disponible | Hugging Face, BF16 |

Otros modelos comparables de la misma categoría (multimodales de ~30B con tool calling) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y el autor prohíbe explícitamente inferir tamaño de pesos o VRAM a partir de él.
- La longitud de contexto de 1.048.576 tokens es el límite de configuración upstream, no una capacidad probada en esta conversión; el coste de caché KV crece de forma lineal con L.
- La calidad visual general y el soporte de vídeo no están verificados: solo se superaron dos pruebas de humo con imágenes de color sólido.
- La plantilla upstream usa por defecto `reasoning_effort=xhigh`, lo que exige presupuestos de salida mayores; los benchmarks usaron greedy con esfuerzo bajo por repetibilidad.
- Los endpoints de chat sin procesar pueden exponer canales intermedios de razonamiento; hay que probar el adaptador de cliente antes de conectar herramientas reales.
- El marcado ATEM de tool calling requiere parseo específico de destinatarios y tokens de parada 200008 y 200001; un parseo incorrecto puede romper la cadena de llamadas.
- No incluye los pesos INT4 destilados de Meta ni drafter especulativo, por lo que no se beneficia de esas optimizaciones.
- Los datos de fidelidad se basan en un único extracto de WikiText y en pruebas cortas y largas con profesores y runtimes distintos; no garantizan comportamiento general equivalente al BF16.
- La licencia Apache 2.0 permite uso comercial, pero no se han publicado detalles sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- Solo se ha probado en un Apple M5 Max de 36 GiB con macOS 26.7.2; el rendimiento en otras configuraciones de Apple silicon es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-Select
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Commit del checkpoint BF16 usado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Release 4,7 BPW Compact: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-4.7bpw-Compact
- Release 5,0 BPW Balanced: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.0bpw-Balanced
- Release 5,6 BPW Select: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-5.6bpw-Select
- Comparativa completa: `study/COMPARISON.md` (en el repositorio)
- Metodología: `study/METHODS.md` (en el repositorio)
- Mapa de precisión: `study/results/select-map.json` (en el repositorio)
- Ejemplo de procesador de visión: `study/vision_test.py` (en el repositorio)
- Resultados de rendimiento: `study/results/metal-select.json`, `study/results/repeat-select.json` (en el repositorio)
- Resultados de fidelidad: `study/results/native-select.json`, `study/results/wiki-select.json` (en el repositorio)
