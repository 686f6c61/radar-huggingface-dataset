# pandabear139/WorldPhyReward

## Resumen

WorldPhyReward es un modelo de recompensa multimodal desarrollado por el autor pandabear139 en el marco del benchmark WorldPhy, orientado a evaluar la plausibilidad física de vídeos generados por modelos de mundo en robótica. Se trata de un fine-tuning completo (no LoRA) del modelo base Qwen/Qwen3.5-9B, con aproximadamente 9.410 millones de parámetros entrenables que incluyen el backbone de visión y el proyector multimodal. Dado un enunciado de tarea, una imagen inicial y un vídeo candidato, el modelo devuelve un objeto JSON con una razón en inglés y una puntuación binaria para cada una de siete dimensiones de evaluación.

El modelo resuelve un problema concreto: la verificación automática de si un vídeo generado por un world model respeta las leyes físicas y la instrucción original. Las dimensiones R1 a R6 cubren consistencia de entidades, plausibilidad geométrica y de materiales, restricciones de conexiones y articulaciones, impenetrabilidad, causalidad de contacto e interacción, y dinámica de soporte y movimiento. La dimensión R7 evalúa el seguimiento de instrucciones. Es relevante porque proporciona una señal de evaluación estructurada y reproducible para pipelines de robótica y generación de vídeo, sin depender de una cabeza escalar de recompensa separada.

La arquitectura subyacente es la del modelo Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text adaptado aquí a video-text-to-text. El checkpoint se distribuye en BF16 con pesos completos, tokenizer y procesador, bajo licencia Apache-2.0. El modelo está pensado para inferencia por lotes en entornos CUDA con paralelismo de tensores, y su protocolo de evaluación fija muestreo a 5 fps, máximo de 128 fotogramas, resolución 640×480 y contexto de 24.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B), image-text-to-text adaptado a video-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 24.576 tokens en el protocolo de evaluación publicado |
| Tipos de cuantizacion | No disponible (el repositorio distribuye pesos completos en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (se retiene la licencia y aviso de copyright de Qwen) |
| Formato de pesos | Safetensors (BF16), con tokenizer y processor incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con backbone de visión y proyector multimodal, y se somete a un fine-tuning completo de todos los parámetros (aproximadamente 9,41 mil millones, incluyendo visión y proyector). El entrenamiento se realizó con LLaMA-Factory durante 4 épocas y 200 pasos sobre 1.569 vídeos anotados que generan 10.983 valoraciones de rúbrica. Se usó BF16, ZeRO-3 solo en GPU y un tamaño de lote global de 32, con tasa de aprendizaje de 3e-6 para el lenguaje y 3e-8 para la visión.

La supervisión cubre el JSON objetivo y el token de fin de secuencia. Los tokens dentro de un span de rúbrica con puntuación humana 0 reciben peso 2, mientras que los de puntuación 1 reciben peso 1; la misma regla se aplica a todas las rúbricas, con pesos iguales para razón y puntuación dentro de cada span. Un span termina en su token de puntuación, y los tokens JSON y EOS finales tienen peso 1. Las pérdidas ponderadas por token se dividen por el número de tokens supervisados (no por la suma de pesos) y luego se promedian entre ejemplos. El modelo genera las puntuaciones directamente, sin cabeza escalar de recompensa separada.

## Capacidades

- Evaluación de plausibilidad física de vídeos generados: devuelve puntuaciones binarias (1 = criterio satisfecho, 0 = violación) para seis dimensiones físicas (R1–R6).
- Evaluación de seguimiento de instrucciones (R7) respecto al enunciado de tarea y la imagen inicial.
- Generación de razones en inglés de hasta 45 palabras, con prefijo `Consistent:` o `Issue:`, para cada dimensión.
- Salida estructurada en JSON con claves R1–R7, cada una con `reason` y `score`.
- Procesamiento multimodal de imagen inicial y vídeo candidato (muestreo de fotogramas, redimensionado bicúbico a 640×480 RGB).
- Modo de razonamiento desactivado en el protocolo publicado (thinking disabled).
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Evaluación automática de vídeos de world models en robótica: el modelo puntúa cada vídeo generado contra las siete rúbricas, permitiendo filtrar candidatos que violan leyes físicas antes de desplegarlos en simulación o planificación.
- Control de calidad en pipelines de generación de vídeo: integrado como etapa de scoring por lotes, descarta secuencias con puntuaciones 0 en R4 (impenetrabilidad) o R6 (dinámica de soporte y movimiento), que suelen indicar artefactos físicos.
- Señal de recompensa para RL o fine-tuning de modelos de mundo: las puntuaciones binarias por dimensión pueden usarse como reward estructurado en entrenamiento por refuerzo de generadores de vídeo robótico.
- Verificación de seguimiento de instrucciones: R7 permite comprobar si el vídeo generado ejecuta la tarea solicitada, útil en sistemas de instrucción en lenguaje natural para robots.
- Auditoría de datasets de vídeo robótico: el modelo puede puntuar corpus existentes para detectar clips físicamente inconsistentes o mal etiquetados antes de usarlos en entrenamiento.
- Investigación en benchmark de plausibilidad física: sirve como evaluador de referencia del benchmark WorldPhy, permitiendo comparar world models de forma reproducible con el protocolo fijo (5 fps, 128 fotogramas, 640×480, temperatura 0).
- Análisis de causalidad de contacto: R5 evalúa si las interacciones entre objetos respetan la causalidad, útil para depurar simuladores de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en BF16 ocupan aproximadamente 18,8 GB; se recomienda al menos 24 GB de VRAM para cargar el modelo con overhead de activaciones, y más si se procesan lotes de vídeo con 128 fotogramas.
- GPU recomendadas: A100 (40/80 GB), H100, o configuraciones multi-GPU con paralelismo de tensores (`--tp 2` en el script de referencia usa dos GPUs).
- GPU de consumo: una RTX 4090 (24 GB) podría alojar los pesos BF16, pero el procesamiento de vídeo con contexto de 24.576 tokens y lotes puede exceder la memoria; no se documenta cuantización oficial.
- Opciones de despliegue: script de inferencia propio del proyecto (`worldphyreward/inference/score.py`) con `transformers` y CUDA; carga directa desde el Hub o desde directorio local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El protocolo usa temperatura 0, top-p 1, 1.024 tokens de salida y BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldPhyReward | 9,41 B | 24.576 tokens | Reward multimodal vídeo-texto para plausibilidad física | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9,4 B | No disponible | Image-text-to-text general | No disponible en la información | Hugging Face |
| Alternativas de reward models para vídeo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros reward models de vídeo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo estima consistencia visible en los vídeos generados; no establece validez física fuera de la evidencia visual.
- El muestreo de fotogramas puede perder eventos cortos, lo que afecta a la detección de violaciones breves.
- El subconjunto de evaluación de 200 vídeos y las repeticiones retenidas se seleccionaron durante el desarrollo; los resultados son descriptivos de ese protocolo y no una estimación ciega independiente.
- Idioma limitado al inglés: las razones y la evaluación están en inglés, lo que puede degradar el rendimiento con instrucciones en otros idiomas.
- Riesgo de alucinación en las razones generadas: el modelo produce texto explicativo que puede no reflejar fielmente la evidencia visual.
- El uso de pipelines genéricos sin las anulaciones del script `score.py` (prompt fijo, logit bias, parser estricto, 5 fps, 128 fotogramas, 640×480) no reproduce el protocolo de evaluación publicado.
- No se documentan capacidades de tool calling ni de agentes; su uso en esos escenarios no está validado.
- Licencia Apache-2.0 permite uso comercial, pero se debe retener el aviso de copyright y licencia de Qwen upstream.
- No se dispone de información sobre sesgos específicos más allá de los inherentes al modelo base y a los datos de anotación.

## Enlaces

- Hugging Face: https://huggingface.co/pandabear139/WorldPhyReward
- Paper: https://arxiv.org/abs/2611.34130
- Página del proyecto: https://chuziyuan139.github.io/WorldPhy/
- Código del proyecto e inferencia: https://github.com/chuziyuan139/WorldPhy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
