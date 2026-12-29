# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje denso de 1.700 millones de parametros (2.031.739.904 pesos en los metadatos del Hub) publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC. Parte de una destilacion de conocimiento desde el modelo MoE Qwen3-30B-A3B-Instruct-2507 (30.000 millones de parametros totales, unos 3.000 millones activos por token) hacia un estudiante Qwen3-1.7B, seguida de un ajuste supervisado (SFT) sobre datos de instrucciones legales. El objetivo es dotar a un modelo pequeno, apto para entornos edge, de una cadena de razonamiento estructurada para dominios STEM.

La propuesta metodologica destaca por invertir el orden habitual: primero se ensena al modelo a razonar (destilacion con perdida ponderada por la derivacion) y despues se le ensena sobre que razonar (SFT). El modelo base fue destilado con 6.122 muestras de chain-of-thought STEM repartidas en 12 dominios (fisica, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica, biologia molecular, entre otros) y posteriormente ajustado con el dataset Lawyer-Instruct. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors, con un tamano de repositorio de 4,1 GB.

El modelo es relevante para quien busque un modelo compacto, desplegable en GPU de consumo, con capacidades de razonamiento paso a paso entrenadas de forma explicita en fisica y matematicas, y sin sobrecoste de enrutamiento MoE en inferencia. No obstante, la informacion publicada es escasa en cuanto a evaluacion cuantitativa y soporte multilingue, por lo que debe tratarse como un experimento de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-1.7B (destilado desde un MoE Qwen3-30B-A3B-Instruct-2507) |
| Parametros totales | 2.031.739.904 (~1,7B) |
| Parametros activos | No aplica: el estudiante es denso, sin enrutamiento MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 4,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se somete a un pipeline de dos etapas. La primera es una destilacion de conocimiento desde Qwen3-30B-A3B-Instruct-2507, un Mixture-of-Experts de 30B totales y ~3B activos por token. El estudiante hereda el conocimiento del profesor pero se despliega como modelo denso, eliminando el coste de enrutamiento. La funcion de perdida combina dos terminos: entropia cruzada ponderada por prueba (55%), con peso amplificado 2,5x que decae linealmente hasta 1,5x sobre los tokens dentro de la region de derivacion (`Proof:` a `Final Answer:`), y divergencia KL de destilacion (45%) frente a las distribuciones softmax del profesor con temperatura T=2,0, escalada por T al cuadrado. Segun el autor, esta combinacion penaliza mas los errores en la derivacion que en la respuesta final y transfiere la estructura de incertidumbre del profesor.

El ajuste se realizo con bf16, AdamW (weight decay 0,01), learning rate 1,5e-5 a 1e-6 con decaimiento coseno y 30 pasos de warmup, clipping de gradiente 1,0, batch efectivo de 8 y una epoca sobre 5.815 muestras de entrenamiento y 307 de evaluacion (split 95/5, semilla 42). El formato de entrenamiento es de tres bloques: problema, derivacion (`Proof:`) y respuesta final. La segunda etapa es un SFT con TRL SFTTrainer sobre el dataset Alignment-Lab-AI/Lawyer-Instruct (pares instruccion/respuesta legales), tambien a una epoca, batch efectivo de 8 (2 x 4 con acumulacion de gradientes). La model card describe la hipotesis de que razonar primero y aplicar despues transfiere la estructura logica del razonamiento matematico al analisis legal, pero no desglosa los hiperparametros completos de esta segunda etapa.

## Capacidades

- Generacion de razonamiento paso a paso (chain-of-thought) en dominios STEM: fisica, matematicas, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica clasica y teorica, ingenieria, calculo avanzado, fisica moderna, fisiologia y biologia molecular.
- Resolucion de problemas matematicos y derivaciones estructuradas con formato de derivacion y respuesta final.
- Razonamiento logico e inferencia formal, reforzado con el dataset KK04/LogicInference_OA.
- Instrucciones y analisis en dominio legal tras el SFT sobre Lawyer-Instruct (conceptos legales, analisis de casos, interpretacion estatutaria).
- Seguimiento de instrucciones en formato de tres bloques (instruccion, derivacion, respuesta).
- Soporte multilingue: no disponible; la model card solo declara ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso complejo: no disponible (el entrenamiento es de CoT de un solo turno; no se documenta uso agentico).
- Vision, audio y modo thinking explicito con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria de fisica y matematicas en aplicaciones educativas: el modelo esta entrenado explicitamente para producir derivaciones paso a paso con formato `Problem / Proof / Final Answer`, lo que permite mostrar el razonamiento de forma estructurada al estudiante.
- Verificacion de derivaciones academicas: su perdida ponderada por prueba favorece cadenas de razonamiento coherentes en algebra lineal, ecuaciones diferenciales y electromagnetismo, util para autoevaluar ejercicios con el procedimiento detallado.
- Asistencia en calculo para ingenieria: al cubrir datasets de ingenieria, mecanica clasica y teorica, puede usarse como borrador de derivaciones para problemas de mecanica de materiales o dinamica, siempre con revision humana.
- Primer filtro en respuestas al estilo de examen: para preguntas de tipo test en ciencias, el modelo genera explicaciones intermedias que un ponente puede revisar, aunque la exactitud de la respuesta final no esta documentada por benchmarks.
- Ordenacion y resumen de conceptos legales basicos: tras el SFT sobre Lawyer-Instruct, sirve como borrador de explicaciones de conceptos, analisis de casos y ecos de interpretacion estatutaria en entornos de formacion legal en ingles.
- Despliegue en edge o portatil sin GPU dedicada: al ser un modelo denso de ~1,7B en safetensors (4,1 GB), puede ejecutarse en entornos con pocos recursos, ideal para prototipos de razonamiento local en demostraciones educativas.
- Experimentacion en investigacion de destilacion: el pipeline y las recetas de perdida documentadas (CE ponderada + KL a T=2,0) lo convierten en un caso de estudio reproducible para quienes investigan la transferencia MoE a denso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por el tamano de ~1,7B parametros, el modelo en bf16 ocuparia alrededor de 3,5 GB; en cuantizacion de 8 bits, en torno a 2 GB; en 4 bits, alrededor de 1 GB. Estas cifras son estimaciones derivadas del numero de parametros; no se publican requisitos oficiales.
- GPU recomendadas: NVIDIA A100, H100 o L40S sobran para este tamano; una RTX 4090 o RTX 3090 lo ejecuta con margen amplio incluso en bf16.
- GPU de consumo: cabe en practicamente cualquier GPU consumer moderna con 6-8 GB o mas, y en GPUs de 4 GB con cuantizacion agresiva.
- Opciones de despliegue: no documentadas por el autor. Por arquitectura y formato, deberia ser compatible con vLLM, Text Generation Inference, llama.cpp y Ollama una vez convertido a GGUF, pero no hay confirmacion en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT | ~1,7B (denso) | No disponible | Apache 2.0 | Destilado de Qwen3-30B-A3B-Instruct-2507 + SFT legal; solo ingles |
| Qwen3-1.7B (base) | ~1,7B (denso) | No disponible en esta ficha | Apache 2.0 | Modelo origen sin destilacion ni SFT; multilingue segun la familia Qwen3, pero no confirmado aqui |
| Qwen3-30B-A3B-Instruct-2507 | 30B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | Profesor de la destilacion; mayor capacidad a costa de ~10x mas VRAM y enrutamiento MoE |
| Qwen3-1.7B-STEM-Proof-Distilled | ~1,7B (denso) | No disponible | Apache 2.0 | Salida intermedia de la etapa 1 (solo STEM), sin la capa legal del SFT |

## Limitaciones y advertencias

- Entrenamiento muy acotado en volumen: 6.122 muestras STEM para destilacion y una epoca de SFT legal; la model card no reporta evaluaciones, por lo que no hay evidencia cuantitativa de ganancias frente al modelo base.
- Riesgo de alucinacion en derivaciones y en derecho: aunque la perdida pondera la derivacion, un modelo de 1,7B puede generar pasos plausibles pero incorrectos, y el SFT legal es de un solo dominio sobre un dataset de instrucciones sin verificacion.
- Idioma: solo ingles segun la model card. El rendimiento en castellano u otros idiomas no esta documentado y probablemente sera inferior al de la familia Qwen3 original.
- Contexto y tool calling: la longitud de contexto no esta disponible y no se documenta soporte de function calling ni uso agentico; no esta claro que la configuracion del tokenizador y del prompt sobreviva a contextos largos.
- Dependencia del profesor: el techo de calidad del estudiante esta limitado por las 6.122 muestras con las que se muestra al profesor; no se describe la generacion de muestras por dominio ni su distribucion de dificultad.
- Licencia Apache 2.0 permite uso comercial, pero las fuentes de datos (0xZee, KK04 y Alignment-Lab-AI) tienen licencias propias que el autor no detalla; conviene revisar sus terminos antes de produccion.
- Receta de la etapa 2 incompleta en la model card: faltan hiperparametros (LR, epocas, temperatura) y metricas, lo que dificulta la reproducibilidad del SFT legal.
- Modelo de investigacion de una organizacion pequena con validacion publica minima (855 descargas, 0 likes); no se recomienda como unica fuente en tareas criticas sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Salida etapa 1 (STEM Proof Distilled): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Profesor (MoE 30B-A3B): https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset legal de la etapa 2: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Datasets STEM de 0xZee: https://huggingface.co/0xZee
- Dataset de logica: https://huggingface.co/datasets/KK04/LogicInference_OA
- Documentacion de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
- Paper/index de Qwen3: no disponible en la informacion proporcionada.
