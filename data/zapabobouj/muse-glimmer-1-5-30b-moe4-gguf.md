# zapabobouj/Muse-Glimmer-1.5-30B-MoE4-GGUF

## Resumen

Muse-Glimmer 1.5 30B MoE4 es una conversión "expertificada" del modelo denso Muse-Glimmer 1.5 30B en cuantización Q4_K, publicada por el usuario zapabobouj en Hugging Face bajo licencia Apache 2.0. No es un modelo entrenado desde cero ni un MoE disperso real: cada bloque feed-forward del transformer denso original se ha dividido en 4 porciones contiguas de su dimensión intermedia, con un router uniforme y un escalado de las matrices down por 4, de modo que la combinación convexa 1/E del motor reproduce exactamente la función del modelo denso.

El propósito declarado es habilitar la colocación jerárquica de pesos (VRAM, RAM fijada, RAM y NVMe) en el motor Strata, permitiendo servir un modelo de 30B en una GPU de 16 GB mediante streaming de expertos. Al tratarse de una transformación mecánica sin entrenamiento adicional, las capacidades, el rendimiento y el comportamiento del modelo son los del checkpoint denso de origen; la model card indica que los números de benchmark se añadirán cuando finalice la ejecución con colocación por niveles. La ficha se limita a los datos disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso convertido mecánicamente a MoE de 4 expertos (router uniforme); no es un MoE disperso entrenado |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | No disponible (el router es uniforme; no hay selección dispersa real) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Muse-Glimmer-1.5-30B-INT4-Q4_K-uncensored`, un checkpoint denso en Q4_K. La conversión, realizada con la herramienta `tools/evolution/dense_to_moe_gguf.py` del proyecto Strata, divide la dimensión intermedia de cada bloque feed-forward en 4 slices contiguos que actúan como expertos, añade un router uniforme y multiplica por 4 la matriz down de cada experto para que la combinación convexa 1/E del motor reproduzca la salida del feed-forward denso. La model card afirma que la equivalencia matemática está demostrada por los tests de la herramienta.

No se ha realizado entrenamiento adicional, ajuste fino ni RLHF/DPO en esta conversión: es un cambio de representación de pesos, no un modelo nuevo. La innovación técnica es de despliegue, no de aprendizaje: la partición en expertos permite al motor Strata distribuir los pesos por niveles de memoria (VRAM, RAM fijada, RAM y NVMe) y hacer streaming de un modelo de 30B en una tarjeta de 16 GB. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo denso Muse-Glimmer 1.5 30B; no se detallan capacidades específicas en la información disponible.
- Código y matemáticas: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidad diferencial: partición en 4 expertos con router uniforme que permite colocación jerárquica y streaming de pesos en el motor Strata, con matemática idéntica al modelo denso.

## Casos de uso

- Despliegue de un modelo de 30B en GPU de 16 GB: mediante la colocación por niveles del motor Strata, los expertos se reparten entre VRAM, RAM fijada, RAM y NVMe, permitiendo servir el modelo en hardware consumer de gama alta donde un denso de 30B en Q4_K no cabría íntegro en VRAM.
- Inferencia en estaciones de trabajo con memoria heterogénea: equipos con GPU de 16 GB y abundante RAM o NVMe pueden ejecutar el modelo aprovechando el streaming de expertos, útil para prototipado y evaluación local.
- Evaluación de técnicas de expertificación: sirve como banco de pruebas para validar que la conversión denso-a-MoE con router uniforme preserva la salida del modelo original antes de abordar MoE dispersos entrenados.
- Investigación sobre colocación jerárquica de pesos: el modelo permite medir latencia y throughput según la distribución de expertos entre niveles de memoria en el motor Strata.
- Sustitución directa del checkpoint denso en pipelines existentes: al reproducir la misma función, puede usarse donde ya se empleara el Muse-Glimmer 1.5 30B Q4_K si el runtime soporta GGUF con partición de expertos.
- Pruebas de cuantización y formatos GGUF: útil para comparar el comportamiento de Q4_K particionado frente al denso en tareas de generación de texto, siempre que el runtime objetivo implemente la combinación 1/E.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los números se añadirán cuando finalice la ejecución con colocación por niveles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el objetivo declarado es ejecutar el modelo de 30B en una GPU de 16 GB mediante colocación jerárquica con streaming de expertos.
- GPU recomendadas: no disponible; el caso de uso citado es una tarjeta de 16 GB (por ejemplo, RTX 4080/4090 o A4000) combinada con RAM y NVMe.
- Cabe en GPU consumer: sí, según la model card, en una GPU de 16 GB con el motor Strata y colocación por niveles.
- Opciones de despliegue: motor Strata (requerido para la colocación jerárquica y la combinación 1/E); otros runtimes GGUF (llama.cpp, Ollama, vLLM, TGI) no están mencionados en la información disponible y podrían no soportar la partición de expertos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B MoE4 (este) | 30B (4 expertos, router uniforme) | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer 1.5 30B denso (Q4_K) | 30B | No disponible | No disponible | No disponible | Checkpoint de origen citado en la model card |
| Alternativas de 30B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- No es un MoE disperso: el router es uniforme y todos los expertos participan en cada paso; no hay ahorro computacional por activación selectiva, solo una partición de pesos para colocación en memoria.
- La equivalencia funcional con el modelo denso depende de que el runtime implemente correctamente la combinación convexa 1/E y el escalado por 4 de las matrices down; un runtime GGUF genérico podría no reproducirla.
- Requiere el motor Strata para aprovechar la colocación jerárquica; fuera de ese entorno, el beneficio de la conversión no está demostrado.
- Sin benchmarks publicados: no hay evidencia numérica de calidad, latencia ni throughput en la información disponible.
- Modelo base descrito como "uncensored": puede generar contenido sin filtros de seguridad, lo que supone un riesgo en producción y requiere moderación externa.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados y longitud de contexto no informados, lo que impide garantizar cobertura multilingüe o ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint base y de los pesos derivados.
- Publicación con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/zapabobouj/Muse-Glimmer-1.5-30B-MoE4-GGUF
- Modelo base citado: Muse-Glimmer-1.5-30B (sin enlace disponible en la información proporcionada)
- Herramienta de conversión: `tools/evolution/dense_to_moe_gguf.py` (proyecto Strata; sin enlace disponible)
