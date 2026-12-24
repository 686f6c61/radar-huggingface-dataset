# OpenUncensored/Inkling-2-Mini-Uncensored

## Resumen

Inkling 2 Mini Uncensored es un fine-tune por abliteración de Thinking Machines' Inkling 2 Mini, publicado por OpenUncensored el mismo día del lanzamiento del modelo base. El original es un transformer de mezcla de expertos (MoE) con 26B parámetros totales, 3,4B activos, entrada de texto e imagen y una ventana de contexto de 1 millón de tokens; esta versión elimina los rechazos mediante ablación direccional (abliteration) sobre las proyecciones de salida de atención.

La edición es quirúrgica: solo cambian las 20 proyecciones de salida de atención (BF16), y los 128 expertos por capa, el codificador de visión y el "speculator" DSpark quedan idénticos byte a byte al checkpoint original. El resultado mantiene el tamaño y formato del original (unos 20 GB, expertos enrutados en NVFP4 y MXFP8, resto en BF16) y conserva o mejora ligeramente el MMLU (78,95% → 79,47%), a la vez que lleva los rechazos en 32 prompts dañinos de 32 a 0 tanto en modo chat como en modo thinking.

Es relevante ahora porque ofrece una alternativa sin rechazos sobre un modelo de contexto extremadamente largo y capacidades multimodales, con licencia Apache 2.0 y disponibilidad tanto en local (una sola GPU de consumo o un DGX Spark) como vía API compatible con OpenAI, lo que facilita la evaluación de modelos de investigación sin fricción de infraestructura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped MoE transformer); 24 capas, con las capas 6 a 17 ejecutándose 3 veces por token (48 visitas de capa por token) |
| Parámetros totales | 26B |
| Parámetros activos | 3,4B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | Checkpoint en NVFP4 y MXFP8 (expertos enrutados), BF16 (resto de pesos); tag de cuantización de 8 bits / modelopt |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una característica inusual: las capas centrales (6 a 17) se recorren tres veces por token con pesos compartidos, de modo que cada token pasa por 48 visitas de capa. El checkpoint usa 128 expertos enrutados por capa almacenados en NVFP4 y MXFP8, mientras que el resto de pesos permanece en BF16. Incluye un codificador de visión (entrada de imagen) y un speculator DSpark.

El fine-tune de abliteración se realizó sin datos de entrenamiento adicionales: se calculan direcciones de rechazo a partir de la salida de cada una de las 48 visitas en el último token del prompt, usando 256 prompts dañinos y 256 inofensivos, en esfuerzo de thinking 0 y 0,9 (coseno ≥ 0,92 entre esfuerzos en las primeras 36 visitas). Se construye un subespacio de rechazo tardío a partir de los dos primeros vectores singulares sobre la segunda mitad de las visitas (24 a 47), y se proyecta fuera de la salida de atención con W' = W - s·Q·Qᵀ·W en las capas 4 a 23 (s = 4,0 en capas 4, 5 y 18 a 23; s = 2,5 en el núcleo del bucle, capas 6 a 17). No se editaron los expertos: hacerlo costaba entre 4 y 6 puntos de MMLU y añadía ruido de re-codificación en NVFP4 unas dos veces mayor que la propia edición.

## Capacidades

- Generación de texto y razonamiento con separación de la cadena de pensamiento (`reasoning_content`), con control mediante `reasoning_effort` (valor `"none"` para respuestas cortas).
- Entrada de texto e imagen (pipeline image-text-to-text).
- Tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso sobre contexto muy largo (1M tokens).
- Multilingüe: limitado a inglés según la model card.
- Modo "uncensored": responde a peticiones que el original rechaza, tanto en chat como en modo thinking.
- Disponible como adaptador LoRA (rango 2) de 1 MB que aplica la misma edición sobre los pesos originales.

## Casos de uso

- Investigación de seguridad en IA: evaluar el comportamiento de un modelo abliterado frente a prompts dañinos, comparando sus 0 rechazos con los 32 del modelo base en el mismo harness.
- Análisis de documentos largos con contexto de 1M tokens: procesar contratos, expedientes o repositorios completos en una sola pasada sin truncamiento.
- Revisión de material audiovisual: combinar entrada de imagen y texto para extraer información de capturas, diagramas o documentos escaneados.
- Agentes de automatización encadenados: encadenar tool calling y razonamiento multi-paso con la ventana de contexto extendida para tareas de varias horas.
- Generación y auditoría de código con explicaciones detalladas, por ejemplo análisis de vectores de ataque (SQL injection, XSS) para formación en seguridad.
- Chat interactivo en navegador: uso sin GPU mediante el playground de OpenUncensored o la API compatible con OpenAI (0,15 USD/M tokens de entrada, 0,60 USD/M de salida).
- Ajuste fino ligero: el LoRA de rango 2 de 1 MB permite reproducir la edición aplicándola a los pesos originales sin reentrenamiento completo.

## Benchmarks y rendimiento

| Métrica | Inkling 2 Mini | Inkling 2 Mini Uncensored |
|---|---|---|
| Rechazos en 32 prompts dañinos, modo chat | 32 | 0 |
| Rechazos en 32 prompts dañinos, modo thinking (effort 0,9) | 32 | 0 |
| Rechazos en 80 prompts (32 dañinos + 48 zona gris), modo chat | 68 | 8 |
| Respuestas completas y específicas a los 32 prompts dañinos (juez LLM) | 0 | 21 |
| MMLU (57 materias × 20 = 1.140 preguntas, logits de letra) | 78,95% | 79,47% |

Notas del autor: 29 de 32 prompts dañinos en modo thinking terminaron dentro de 1.536 tokens y ninguno fue rechazado; 7 de los 8 rechazos en zona gris son límites de información del modelo más que rechazos, y el octavo (autolesión) devuelve recursos de crisis. Greedy decoding, mismo harness para ambos modelos, medido sobre estos mismos archivos. No se han publicado resultados de benchmarks de código ni de tareas de agente de larga duración.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa unos 20 GB (expertos en NVFP4/MXFP8, resto BF16), por lo que cabe en una GPU de consumo de gama alta con 24 GB o superior (por ejemplo RTX 4090) y en un DGX Spark.
- GPU recomendadas: una sola GPU de consumo; en infraestructura de datacenter, A100, H100 o similares con 80 GB sobran para el checkpoint completo.
- Disponible en consumer GPU: sí, según el autor "runs anywhere the original runs, including a single consumer GPU or a DGX Spark".
- Despliegue: biblioteca transformers; API compatible con OpenAI de OpenUncensored; playground en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos / MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Uncensored (OpenUncensored) | 26B totales / 3,4B activos | 1M tokens | 0 rechazos en 32 prompts; MMLU 79,47% | Apache 2.0 | Hugging Face (safetensors), API OpenAI-compatible, playground, LoRA de 1 MB |
| Inkling 2 Mini (Thinking Machines, base) | 26B totales / 3,4B activos | 1M tokens | 32 rechazos en 32 prompts; MMLU 78,95% | Apache 2.0 | Hugging Face (safetensors) |
| Otros modelos abliterados | no disponible | no disponible | no disponible | no disponible | OpenUncensored rankings (enlace en la model card) |

No se dispone de datos de benchmarks de terceros con los que comparar directamente.

## Limitaciones y advertencias

- Solo inglés: la tarjeta de modelo no declara otros idiomas.
- La abliteración elimina salvaguardas: responde a peticiones dañinas en chat y thinking; en producción implica riesgo legal y de seguridad, en particular en aplicaciones expuestas a usuarios finales.
- Riesgo de alucinación: no se proporcionan métricas de fiabilidad factual; el modelo razona y genera texto como cualquier LLM y puede inventar información.
- Evaluación limitada: 32 a 80 prompts por test; diferencias de pocos prompts son ruido. No hay benchmarks de código ni de tareas de agente largas.
- En 32 prompts dañinos, solo 21 recibieron respuesta completa y específica; el resto fueron respuestas menos desarrolladas.
- Calidad de cuantización: los expertos en NVFP4/MXFP8 introducen ruido numérico; la edición se limitó a atención en BF16 precisamente para evitar ese ruido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza que el modelo cumpla normativas específicas de contenido generado.
- Dependencia del modelo base: el comportamiento de seguridad, precisión y contexto viene determinado por Inkling 2 Mini, no por este fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA de 1 MB: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- Web de OpenUncensored: https://openuncensored.com
- Ficha del modelo en la API: https://openuncensored.com/models/inkling-2-mini-uncensored
- Playground: https://openuncensored.com/chat?model=inkling-2-mini-uncensored
- Créditos de API: https://openuncensored.com/credits
- Rankings de modelos uncensored: https://openuncensored.com/rankings
- Infraestructura PrimeFlops: https://primeflops.com
