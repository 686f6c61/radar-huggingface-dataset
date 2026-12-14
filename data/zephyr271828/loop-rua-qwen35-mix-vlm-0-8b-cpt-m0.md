# Zephyr271828/loop-rua-qwen35-mix-vlm-0.8b-cpt-m0

## Resumen

loop-rua-qwen35-mix-vlm-0.8b-cpt-m0 es un checkpoint de entrenamiento continuado del modelo base Qwen/Qwen3.5-0.8B-Base, desarrollado por el usuario Zephyr271828 dentro del proyecto loop-rua. El modelo parte de la arquitectura Qwen3.5 (vision-language) y se ha sometido a un continued pre-training sobre una mezcla de datos multimodal con proporciones definidas (broad 0,32; spatial 0,20; reasoning 0,20; text 0,28). El resultado es un modelo de 852.985.920 parámetros orientado a tareas image-text-to-text, con licencia Apache 2.0.

El checkpoint corresponde al paso 4071 de un job de entrenamiento que consumió aproximadamente 2,00B de tokens de entrenamiento. La torre de visión permaneció congelada salvo el módulo merger, lo que indica que el ajuste se centró en la alineación multimodal y las capacidades de razonamiento más que en reentrenar el codificador visual. Su relevancia radica en ser un ejemplo de adaptación eficiente de un modelo pequeño (sub-1B) a tareas de visión-lenguaje y razonamiento espacial, con benchmarks publicados que permiten evaluar su rendimiento real en tareas como CV-Bench, MathVista o GSM8K.

El modelo se publica con muy poca tracción en el Hub (0 descargas, 0 likes en el momento de la consulta) y sin información sobre idiomas soportados, por lo que debe considerarse un artefacto de investigación experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (vision-language, transformer multimodal) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Modelo base | Qwen/Qwen3.5-0.8B-Base |
| Pipeline | image-text-to-text |
| Checkpoint | paso 4071, ~2,00B tokens de entrenamiento |

## Arquitectura y entrenamiento

El modelo mantiene sin cambios la arquitectura Qwen3.5 del modelo base, que es un transformer multimodal con torre de visión y pipeline image-text-to-text. El entrenamiento continuado se realizó con una mezcla de datos denominada `m0` con las siguientes proporciones de tokens: `broad=0,32`, `spatial=0,20`, `reasoning=0,20`, `text=0,28`. Esto indica que aproximadamente un 52% del entrenamiento se dedicó a datos de visión y razonamiento espacial (broad + spatial), un 20% a razonamiento y un 28% a texto puro.

La receta de entrenamiento empleó un learning rate de 3e-5 con decaimiento coseno hasta el 10% tras un 3% de warmup, optimizador AdamW con betas (0,9; 0,95), weight decay de 0,01, gradient clipping de 1, aproximadamente 524k tokens con padding por paso y precisión bf16. La torre de visión se mantuvo congelada excepto el módulo merger, lo que confirma que el ajuste se concentró en la proyección de características visuales al espacio del lenguaje y en las capas del modelo de lenguaje. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes y texto (pipeline image-text-to-text).
- Razonamiento espacial y comprensión de escenas, evidenciado por los benchmarks CV-Bench (79,8), EmbSpatial (63,2) y RefSpatial (38,5).
- Razonamiento matemático multimodal (MathVista 52,0) y matemáticas de texto (GSM8K 72,7).
- Generación de código (HumanEval+ 34,8).
- Tool calling / function calling, medido con BFCL (39,2 en modalidad non-live AST).
- Seguimiento de instrucciones (IFEval 30,1).
- Capacidades incipientes de agentes y control de interfaz (ScreenSpot-v2 1,8; Mind2Web 1,6; AndroidControl 10,4), aunque con rendimiento muy bajo.
- Capacidades multilingües: no disponible (no se especifican idiomas en la model card).

## Casos de uso

- Análisis de imágenes con razonamiento espacial: el modelo puede describir relaciones espaciales entre objetos en una escena, útil en aplicaciones de robótica o inspección visual, gracias a su entrenamiento con un 20% de datos spatial y su puntuación de 63,2 en EmbSpatial.
- Preguntas y respuestas sobre documentos con imágenes: integrable en pipelines de extracción de información de capturas, gráficos o diagramas, aprovechando el pipeline image-text-to-text y el entrenamiento mixto con datos broad.
- Asistente de razonamiento matemático con entrada visual: para resolver problemas de geometría o gráficos, dado su MathVista de 52,0 y GSM8K de 72,7.
- Generación asistida de código en entornos con contexto visual: puede integrarse en herramientas que reciben capturas de interfaces o diagramas y generan fragmentos de código, aunque con HumanEval+ de 34,8 su uso debe limitarse a sugerencias y no a código crítico.
- Prototipado de agentes con tool calling: el BFCL de 39,2 permite experimentar con llamadas a funciones en flujos sencillos, siempre con validación humana.
- Investigación en adaptación eficiente de modelos pequeños: como checkpoint de referencia para estudiar el efecto de mezclas de datos multimodales en modelos sub-1B con torre de visión congelada.
- Evaluación comparativa de técnicas de continued pre-training: el modelo publica receta completa (lr, optimizador, warmup, mezcla de datos) y resultados por benchmark, lo que lo hace útil como línea base reproducible en experimentos de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card (protocolo de evaluación v4, decodificación greedy, checkpoint 2B; scoring basado en reglas y con submuestreo en algunos casos, según indica el autor, por lo que no son comparables con números de leaderboards publicados):

| Benchmark | Score | Stderr |
|---|---|---|
| CV-Bench | 79,8 | 0,8 |
| EmbSpatial | 63,2 | 1,5 |
| ERQA | 34,8 | 2,4 |
| RefSpatial | 38,5 | 3,4 |
| MMMU-Pro (CoT) | 23,2 | 1,0 |
| MathVista | 52,0 | 1,6 |
| GSM8K | 72,7 | 1,2 |
| IFEval | 30,1 | 2,0 |
| HumanEval+ | 34,8 | 3,7 |
| BFCL (non-live AST) | 39,2 | 1,4 |
| ScreenSpot-v2 | 1,8 | 0,4 |
| Mind2Web (step SR) | 1,6 | 0,6 |
| AndroidControl (step SR) | 10,4 | 1,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parámetros, en bf16 el modelo ocupa aproximadamente 1,7 GB de pesos; en cuantización de 8 bits rondaría 0,9 GB y en 4 bits unos 0,5 GB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo en cuantización; para bf16 se recomienda una GPU con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090). En entornos de servidor, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, especialmente con cuantización.
- Opciones de despliegue: no disponible en la model card; por formato safetensors es compatible con frameworks estándar de Hugging Face (transformers), aunque no se confirman soportes específicos de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, y el autor advierte que sus números no son comparables con leaderboards publicados. Se indica la comparación cualitativa con el modelo base y alternativas de tamaño similar:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| loop-rua-qwen35-mix-vlm-0.8b-cpt-m0 | 852.985.920 | no disponible | Apache 2.0 | Checkpoint multimodal con benchmarks propios (CV-Bench 79,8, GSM8K 72,7) |
| Qwen/Qwen3.5-0.8B-Base | ~0,8B | no disponible | no disponible en la informacion | Modelo base sin ajuste multimodal específico |
| Alternativas sub-1B multimodales | no disponible | no disponible | no disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo en la model card.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; los resultados bajos en MMMU-Pro (23,2), IFEval (30,1) y HumanEval+ (34,8) sugieren fiabilidad limitada en tareas complejas de razonamiento, seguimiento de instrucciones y código.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; no debe asumirse soporte multilingüe.
- Rendimiento muy bajo en tareas de agentes e interfaz (ScreenSpot-v2 1,8; Mind2Web 1,6; AndroidControl 10,4), lo que desaconseja su uso en automatización de UI o agentes autónomos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B-Base tiene su propia licencia que debe verificarse antes de producción.
- Caveat de evaluación: el autor indica que el scoring es rule-based, con submuestreo y no comparable con leaderboards; los números deben interpretarse solo como referencia interna del proyecto.
- Tracción nula en el Hub (0 descargas, 0 likes) y fecha de creación reciente; no hay evidencia de validación comunitaria ni mantenimiento.
- El checkpoint corresponde a un paso intermedio (4071, ~2,00B tokens) de un job de entrenamiento; puede no ser la versión final del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Zephyr271828/loop-rua-qwen35-mix-vlm-0.8b-cpt-m0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
