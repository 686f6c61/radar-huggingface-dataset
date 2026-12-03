# ukisai/Swift-Inkling-2-GSQ-RCO-GGUF

## Resumen

Swift-Inkling-2-GSQ-RCO-GGUF es una distribución de cuantizaciones GGUF en precisión mixta del modelo Swift Inkling 2 Mini, publicada por el usuario ukisai en Hugging Face. Swift Inkling 2 Mini es, a su vez, una variante de razonamiento eficiente desarrollada por UkisAI sobre Inkling 2 Mini de Thinking Machines, entrenada para reducir el número de tokens de pensamiento en un 58,6 % manteniendo una pérdida de rendimiento inferior al 1 %, lo que se traduce en aceleraciones de hasta 2,4x en varias tareas.

Este repositorio concreto no contiene los pesos en precisión completa, sino una receta de cuantización mixta denominada GSQ-RCO, construida sobre las asignaciones por tensor y los tensores GSQ-RCO del release de ISTA-DASLab. El objetivo es ofrecer una versión compacta y ejecutable en llama.cpp con la mayor fidelidad posible respecto al modelo original en BF16.

El modelo cuenta con aproximadamente 26.070 millones de parámetros totales (según los datos de safetensors del modelo base) y está orientado a generación de texto conversacional y razonamiento token-efficient. La licencia es Apache 2.0 y el repositorio ocupa 106,5 GB, lo que refleja que incluye múltiples variantes de cuantización en un mismo espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Inkling 2 Mini; detalles internos no disponibles) |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en precisión mixta (GSQ-RCO, asignaciones por tensor); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Inkling 2 Mini de Thinking Machines, un transformer del que no se detallan en la información disponible ni la composición del dataset ni el número de tokens de entrenamiento. Swift Inkling 2 Mini se obtiene mediante un proceso de ajuste centrado en identificar los tokens asociados a "sobrepensamiento patológico" y penalizarlos sin recompensar directamente la brevedad del razonamiento; posteriormente se emplea ese modelo como profesor en una destilación on-policy contextual, lo que produce trazas de razonamiento más cortas con precisión prácticamente idéntica.

La innovación principal de esta distribución es la cuantización GSQ-RCO: una asignación de precisión mixta por tensor que reutiliza los tensores GSQ-RCO publicados por ISTA-DASLab para Inkling 2 Mini. Esto permite reducir el tamaño del modelo manteniendo la fidelidad respecto al BF16, algo relevante dado el enfoque del modelo en eficiencia de tokens y velocidad de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con trazas de pensamiento comprimidas (menos tokens de "thinking" que el modelo base).
- Reducción de errores de sobrepensamiento, como bucles de razonamiento sin salida.
- Mayor velocidad efectiva en tareas de razonamiento gracias a la menor longitud de las trazas (hasta 2,4x en varias tareas según el autor).
- Ejecución en llama.cpp mediante formato GGUF.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Razonamiento en producción con coste por token reducido: al generar trazas de pensamiento un 58,6 % más cortas, el modelo es adecuado para pipelines donde el coste de inferencia por consulta es crítico, manteniendo una precisión casi idéntica al modelo base.
- Despliegue en llama.cpp sobre hardware modesto: la cuantización GGUF en precisión mixta permite ejecutar un modelo de ~26 mil millones de parámetros en entornos con VRAM limitada, usando los niveles de cuantización incluidos en el repositorio.
- Asistentes conversacionales de larga duración: el formato GGUF y la orientación conversacional lo hacen apto para servicios de chat multi-turno servidos con llama.cpp u Ollama.
- Evaluación comparativa de recetas de cuantización: investigadores pueden usar este release para medir la degradación de GSQ-RCO frente a BF16 en tareas de razonamiento, dado que el autor publica protocolos de evaluación reproducibles.
- Generación de código asistida con razonamiento acotado: la demo del autor usa una muestra de LiveCodeBench v6, lo que sugiere uso en tareas de programación donde interesa limitar la verbosidad del razonamiento.
- Sustitución directa del modelo base en despliegues existentes: al compartir linaje con Inkling 2 Mini y mantener la licencia Apache 2.0, puede integrarse en infraestructuras ya preparadas para el modelo original con menor huella de memoria.
- Prototipado rápido en estaciones de trabajo: el tamaño del repositorio (106,5 GB) permite descargar varias variantes y elegir el compromiso tamaño/calidad adecuado para cada máquina.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre Inkling 2 Mini (base) y Swift Inkling 2 Mini con métricas de score, tokens medios y tokens medianos, promediadas sobre cinco semillas (0–4). Sin embargo, los valores numéricos concretos de esa tabla no están disponibles en la información proporcionada, por lo que no se reproducen aquí.

| Benchmark | Modelo base | Swift Inkling 2 Mini | Variación |
|---|---|---|---|
| Resultados por benchmark | no disponible | no disponible | no disponible |
| Tokens medios de razonamiento | no disponible | no disponible | −58,6 % (dato del autor) |
| Pérdida de rendimiento | — | — | <1 % (dato del autor) |
| Aceleración en varias tareas | — | — | hasta 2,4x (dato del autor) |

No se han publicado en la información disponible resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización concreta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, un modelo de ~26,1 mil millones de parámetros en GGUF requiere del orden de 15–17 GB en cuantización de 4–5 bits, 20–26 GB en 6–8 bits y ~52 GB en FP16; estas cifras son estimaciones genéricas y no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? Con cuantizaciones bajas (4–5 bits) es plausible en GPUs de 24 GB como la RTX 4090, aunque el autor no lo confirma; en 8 bits requeriría GPUs profesionales tipo A100 40 GB o H100.
- Opciones de despliegue: llama.cpp (formato nativo), y por extensión herramientas compatibles como Ollama o servidores basados en llama.cpp; el tag `endpoints_compatible` sugiere uso en endpoints de inferencia.
- Latencia y throughput: no disponibles; el autor reporta aceleraciones de hasta 2,4x frente al modelo base en varias tareas, atribuibles a la menor longitud de las trazas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-GSQ-RCO-GGUF (este) | ~26,1 B | no disponible | GGUF mixto | Apache 2.0 | Cuantización GSQ-RCO del derivado eficiente de UkisAI |
| Inkling 2 Mini (thinkingmachines) | ~26,1 B (mismo linaje) | no disponible | safetensors | no disponible | Modelo original; razonamiento más verboso |
| Swift-Inkling-2-Mini (ukisai) | ~26,1 B | no disponible | safetensors | Apache 2.0 | Versión BF16 del derivado eficiente, sin cuantizar |
| Inkling-2-Mini-GSQ-RCO-GGUF (ISTA-DASLab) | ~26,1 B | no disponible | GGUF mixto | no disponible | Cuantización GSQ-RCO del modelo original |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al no indicarse los idiomas soportados ni la composición del dataset, no es posible evaluar sesgos lingüísticos o culturales.
- Riesgo de alucinación: inherente a los modelos de razonamiento; el autor afirma que se reducen los errores de sobrepensamiento (bucles sin salida), pero no se cuantifica la tasa de alucinación.
- Idiomas: la cobertura lingüística no está declarada, lo que impide garantizar calidad fuera del idioma o idiomas de entrenamiento.
- Contexto: la longitud de contexto no está disponible, un dato crítico para planificar despliegues con documentos largos.
- Cuantización: al ser una versión GGUF en precisión mixta, existe degradación respecto al BF16; el autor remite a la sección "Quantized models" de la model card para los resultados cuantizados, no disponibles aquí.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Inkling 2 Mini de Thinking Machines, ya que la información sobre su licencia no está disponible.
- Madurez: el repositorio es reciente (creado el 30 de noviembre de 2026) y tiene muy pocas descargas (8), por lo que la validación por la comunidad es aún escasa.
- Trazas comprimidas: la reducción de tokens de razonamiento puede afectar a tareas que se benefician de cadenas de pensamiento extensas; el autor reporta menos del 1 % de pérdida, pero sobre su propio conjunto de evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Release GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web del autor: https://ukisai.com
- Página de producto Swift: https://ukisai.com/products/swift
- Protocolos de evaluación: https://github.com/UkisAI/Benchmark_configs
- Demo en vídeo: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/resolve/main/swift-inkling-2-demo.mp4
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF/blob/main/LICENSE
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
