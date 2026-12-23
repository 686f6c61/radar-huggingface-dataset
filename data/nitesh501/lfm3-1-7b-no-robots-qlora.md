# nitesh501/LFM3-1.7B-no-robots-QLoRA

## Resumen
LFM3-1.7B-no-robots-QLoRA es un ajuste fino independiente del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario nitesh501 y publicado en Hugging Face. No es una versión oficial de Liquid AI: se trata de un adaptador QLoRA entrenado sobre el conjunto de datos HuggingFaceH4/no_robots para mejorar el seguimiento de instrucciones en inglés con fines de investigación no comercial.

El modelo se distribuye en tres formatos: un adaptador PEFT LoRA (64,46 MB), una versión fusionada en GGUF Q4_K_M (1,10 GB) y otra en GGUF F16 (3,47 GB). El repositorio ocupa 4,6 GB. La arquitectura subyacente corresponde al modelo base LFM3-1.7B de LiquidAI, con aproximadamente 1.700 millones de parámetros, y el ajuste se realizó con QLoRA de doble cuantización NF4 sobre una GPU NVIDIA Tesla T4, lo que demuestra que el proceso es viable con hardware de gama media.

Su relevancia radica en que permite adaptar un modelo de 1,7B a tareas de instrucciones en inglés con recursos muy limitados, ofreciendo además versiones GGUF listas para inferencia local con llama.cpp sin necesidad de aplicar el adaptador por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base LiquidAI/LFM3-1.7B (arquitectura no detallada en la información disponible); ajuste mediante adaptador LoRA/QLoRA |
| Parámetros totales | Aproximadamente 1.700 millones (modelo base LFM3-1.7B); adaptador LoRA con 16.105.472 parámetros entrenables |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento y de pruebas con llama.cpp) |
| Tipos de cuantización | Q4_K_M (GGUF), F16 (GGUF), NF4 de doble cuantización para el adaptador en carga con bitsandbytes |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other"); restricción de investigación no comercial según tags |
| Formato de pesos | safetensors (adaptador PEFT LoRA), GGUF (Q4_K_M y F16) |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM3-1.7B y se ajusta mediante QLoRA con cuantización NF4 de doble cuantización, cómputo en FP16 y parámetros LoRA en FP32, usando atención SDPA. El adaptador tiene rango 16, alpha 32 y dropout 0,05, y se aplica sobre 142 módulos objetivo, con 16.105.472 parámetros entrenables. El entrenamiento se realizó con la librería PEFT y TRL sobre el dataset HuggingFaceH4/no_robots, con 9.499 ejemplos de entrenamiento y 500 ejemplos de test reservados.

Se entrenó durante 1 época y 594 pasos de optimizador, con AdamW, tasa de aprendizaje máxima de 2e-4, decaimiento coseno, calentamiento del 5%, microbatch 1, acumulación de gradiente 16 y semilla 42. La longitud máxima de secuencia fue de 4.096 tokens; se excluyó una conversación de 6.013 tokens por exceder ese límite y no se truncó ninguna muestra. Se utilizó la plantilla de chat multiturno nativa con supervisión únicamente en los turnos del asistente. El entrenamiento se llevó a cabo en una NVIDIA Tesla T4 durante 6.740,71 segundos, con una pérdida final de 2,113499. Las versiones fijadas fueron: base `f72dfe953f534820b0cbbbff63b003fd2d43ced5` y dataset `e6f9a4ac5c37faeb744ba9ecf0473184d7f8105b`.

## Capacidades
- Generación de texto y seguimiento de instrucciones en inglés, ajustado específicamente con el dataset no_robots.
- Conversación multiturno mediante la plantilla de chat nativa del modelo base.
- Modo de plantilla de chat con etiquetas think desactivables (`enable_thinking=False` en el ejemplo de uso).
- Reescritura y reformulación de texto (la model card indica que la reescritura resultó más directa tras el ajuste).
- Inferencia local mediante llama.cpp con los GGUF fusionados, sin adaptador adicional.
- Aplicación del adaptador sobre el modelo base con Transformers y PEFT.
- Capacidades de tool calling, agentes, visión, audio o matemáticas: no disponibles en la información proporcionada.

## Casos de uso
- Reescritura profesional de textos: el ajuste mejora la reformulación directa de frases, como se muestra en el ejemplo de la model card ("Rewrite this professionally: Send me the report."), adecuado para normalizar comunicaciones internas.
- Asistentes conversacionales en inglés de bajo coste: el GGUF Q4_K_M de 1,10 GB permite desplegar un chatbot local en equipos con recursos limitados usando llama.cpp.
- Investigación académica sobre ajuste fino eficiente: el repositorio documenta de forma completa hiperparámetros, revisiones fijadas y métricas, lo que lo convierte en una referencia reproducible para experimentos QLoRA con hardware modesta (Tesla T4).
- Evaluación de adaptadores LoRA sobre modelos pequeños: el adaptador de 64,46 MB permite comparar el modelo base frente al ajustado con la misma configuración NF4, como se hizo en la evaluación con 500 conversaciones reservadas.
- Prototipado de pipelines de instrucciones en inglés: la integración con Transformers y PEFT permite cargar el adaptador sobre el base en NF4 y generar con decodificación greedy para pruebas deterministas.
- Generación de texto en entornos sin GPU dedicada: la versión GGUF Q4_K_M está pensada para inferencia local compacta, y la F16 para mayor precisión o cuantización posterior.
- Clasificación o generación de respuestas en flujos de datos en inglés: el modelo puede integrarse en scripts de procesamiento por lotes con llama.cpp o Transformers para tareas de reformulación y respuesta a instrucciones.

## Benchmarks y rendimiento
La model card publica métricas de evaluación sobre 500 conversaciones reservadas (151.105 tokens de entrada y 96.771 tokens supervisados del asistente), comparando el modelo base sin modificar con el adaptador ajustado bajo la misma configuración NF4:

| Métrica | Modelo base | Adaptador ajustado |
|---|---:|---:|
| NLL ponderada por token | 2,618473 | 2,140179 |
| Perplejidad | 13,714762 | 8,500962 |
| NLL media por conversación | 2,844051 | 2,014117 |
| NLL mediana por conversación | 2,801901 | 2,098502 |
| NLL p95 por conversación | 4,373287 | 3,155616 |

La perplejidad se redujo aproximadamente un 38,02% en esta partición reservada. La model card indica que las pruebas de generación fijas fueron mixtas: la reescritura resultó más directa, pero el adaptador introdujo al menos un error factual (el texto disponible se corta en ese punto). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada: el GGUF Q4_K_M ocupa 1,10 GB en disco, por lo que la inferencia cabe en GPUs consumer con 4 GB o más de VRAM; el GGUF F16 ocupa 3,47 GB y requiere aproximadamente 4-6 GB de VRAM.
- El adaptador PEFT se cargó en el ejemplo sobre el modelo base en NF4, lo que reduce el consumo de memoria respecto a FP16.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA Tesla T4; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060 o superiores; no se especifican requisitos para A100 o H100.
- Cabe en GPU consumer: sí, especialmente con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (probado con las builds b11960 y b13665 a 4.096 tokens de contexto), Transformers con PEFT y bitsandbytes, y compatibilidad con endpoints según los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-no-robots-QLoRA | ~1,7B (base) + adaptador LoRA | 4.096 tokens | Perplejidad 8,50 en test reservado (adaptador) frente a 13,71 del base | lfm-open-license-v1.0 (uso no comercial según tags) | Hugging Face, GGUF y PEFT |
| LiquidAI/LFM3-1.7B (base) | ~1,7B | No disponible en la información proporcionada | Perplejidad 13,71 en la misma evaluación | lfm-open-license-v1.0 | Hugging Face |
| Otros modelos de ~1,7B ajustados con no_robots | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos disponibles es frente al modelo base LiquidAI/LFM3-1.7B, que sirve de referencia directa. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- El modelo está ajustado únicamente en inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- La licencia lfm-open-license-v1.0 y la etiqueta "noncommercial-research" restringen el uso comercial; es necesario revisar los términos completos antes de cualquier despliegue productivo.
- No es una versión oficial de Liquid AI; el autor del ajuste es un tercero (nitesh501), lo que implica que no hay soporte oficial ni garantías de calidad.
- La model card reconoce que las pruebas de generación fijas fueron mixtas y que el adaptador introdujo al menos un error factual, por lo que existe riesgo de alucinación.
- El contexto máximo verificado es de 4.096 tokens; secuencias más largas no están soportadas en el entrenamiento y pueden degradar la calidad.
- El conjunto de datos no_robots es relativamente pequeño (9.499 ejemplos), lo que puede limitar la generalización a dominios especializados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Las métricas de evaluación se basan en perplejidad y NLL, no en benchmarks de tareas; el rendimiento en tareas concretas no está cuantificado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/nitesh501/LFM3-1.7B-no-robots-QLoRA
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/f72dfe953f534820b0cbbbff63b003fd2d43ced5/LICENSE
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- GGUF Q4_K_M: https://huggingface.co/nitesh501/LFM3-1.7B-no-robots-QLoRA/blob/main/LFM3-1.7B-no-robots-Q4_K_M.gguf
- GGUF F16: https://huggingface.co/nitesh501/LFM3-1.7B-no-robots-QLoRA/blob/main/LFM3-1.7B-no-robots-F16.gguf
- Adaptador PEFT LoRA: https://huggingface.co/nitesh501/LFM3-1.7B-no-robots-QLoRA/blob/main/adapter_model.safetensors
- Métricas de evaluación: https://huggingface.co/nitesh501/LFM3-1.7B-no-robots-QLoRA/blob/main/evaluation_metrics.json
