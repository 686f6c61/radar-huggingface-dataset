# pyaging/pastamouse

## Resumen

pastamouse es un reloj transcriptómico de envejecimiento para ratón (Mus musculus) publicado en el ecosistema pyaging. No es un modelo de lenguaje ni un transformer generativo: es un modelo estadístico de regresión logística ridge entrenado sobre datos de expresión génica, transferido desde el reloj humano Pasta mediante mapeo uno a uno de ortólogos, transformación de rangos e imputación por mediana de los genes ausentes. Su salida es una diferencia de edad relativa escalada en años humanos, no la edad cronológica del ratón.

El modelo lo desarrolla el equipo de pyaging (autor de la ficha en Hugging Face: pyaging), con base en el trabajo de Salignon et al. (2026) publicado en Advanced Science, donde se presenta Pasta como un reloj transcriptómico versátil que mapea los determinantes químicos y genéticos del envejecimiento y el rejuvenecimiento. pastamouse es, por tanto, la aplicación en ratón de ese reloj humano, y su interés radica en permitir evaluar intervenciones de envejecimiento en modelos murinos con una métrica calibrada contra el espacio de edad humano.

La relevancia actual es metodológica: los relojes transcriptómicos permiten cuantificar el efecto de fármacos, dietas o manipulaciones genéticas sobre la edad biológica a partir de perfiles de expresión (RNA-seq o microarray), y la transferencia por ortólogos facilita reutilizar un reloj humano validado en un organismo modelo sin reentrenar desde cero. El repositorio es de tamaño mínimo (0.0 GB) y se distribuye con licencia MIT para el software, aunque los pesos conservan los términos de los autores originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística ridge con transferencia por ortólogos (no es una red neuronal) |
| Parámetros totales | no disponible (coeficientes por gen; el número depende del conjunto de genes del reloj) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: vector de expresión génica, no secuencia de texto) |
| Tipos de cuantización | no disponible (no aplica cuantización de pesos en el sentido de LLM) |
| Idiomas soportados | no aplica (modelo biológico, sin procesamiento de lenguaje) |
| Licencia | MIT para el software pyaging; los pesos conservan los términos de los autores originales |
| Formato de pesos | no disponible (empaquetado como recurso de pyaging; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es una regresión logística ridge aplicada sobre datos de transcriptómica. El procedimiento descrito en la model card es una transferencia de dominio: se parte del reloj humano Pasta, se mapean los genes humanos a sus ortólogos uno a uno en ratón, se aplica una transformación de rangos a la expresión y se imputan por mediana los genes que no tienen ortólogo o no están presentes en los datos de destino. Sobre esa representación transformada, el modelo ridge produce una predicción de edad transcriptómica.

No se especifican en la información disponible el número de tokens, la composición del dataset de entrenamiento, el número de muestras murinas utilizadas para el ajuste ni si hubo etapas de validación cruzada o calibración adicional. Tampoco se detalla la innovación técnica más allá de la propia transferencia por ortólogos y la transformación de rangos, que son los elementos que hacen posible reutilizar el reloj humano en ratón. La escala de salida es explícitamente una diferencia de edad relativa en años humanos, lo que implica que el modelo no predice la edad cronológica del animal.

## Capacidades

- Predicción de edad transcriptómica en ratón a partir de perfiles de expresión génica multi-tejido.
- Transferencia de un reloj humano validado al espacio murino mediante mapeo de ortólogos uno a uno.
- Manejo de genes ausentes mediante imputación por mediana, lo que permite aplicar el modelo a datasets con cobertura génica incompleta.
- Robustez a diferencias de escala entre plataformas gracias a la transformación de rangos previa a la predicción.
- Integración directa en el ecosistema pyaging mediante una única llamada (`pya.pred.predict_age`).
- Salida interpretable como diferencia de edad relativa escalada en años humanos, útil para comparar condiciones experimentales.
- No soporta tool calling, agentes, razonamiento multi-step, visión, audio ni capacidades multilingües; no es un modelo generativo.

## Casos de uso

- Evaluación de intervenciones farmacológicas en ratón: aplicar pastamouse a perfiles de expresión de animales tratados y controles para estimar si el compuesto rejuvenece o envejece el transcriptoma, usando la diferencia de edad relativa como métrica de efecto.
- Estudios de restricción calórica y dietas: comparar la edad transcriptómica predicha entre cohortes con distintas dietas para cuantificar el efecto sobre el envejecimiento biológico en tejidos como hígado o músculo.
- Modelos genéticos de envejecimiento acelerado: analizar ratones knockout o mutantes y determinar si su transcriptoma se desvía hacia una edad relativa mayor que la de los controles de la misma edad cronológica.
- Reprogramación celular y rejuvenecimiento: medir el efecto de factores de Yamanaka o tratamientos epigenéticos sobre la edad transcriptómica de tejidos murinos, aprovechando la calibración contra el espacio de edad humano.
- Integración en pipelines de pyaging: incorporar pastamouse junto a otros relojes del catálogo para análisis multi-reloj sobre el mismo objeto AnnData, facilitando comparaciones entre tejidos y especies.
- Farmacología traslacional: usar la escala en años humanos de la salida para comparar el efecto observado en ratón con el esperado en humanos, como paso previo al diseño de ensayos clínicos.
- Control de calidad en biobancos de expresión: detectar muestras murinas con edades transcriptómicas atípicas respecto a su edad cronológica, como indicador de artefactos técnicos o de envejecimiento acelerado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresión ridge sobre un vector de expresión, por lo que la predicción es prácticamente instantánea y no requiere GPU.
- VRAM estimada: no aplica en el sentido de modelos generativos; el consumo depende del tamaño del objeto AnnData de entrada (matriz de expresión), no de los pesos del modelo.
- GPU recomendadas: no necesarias; cualquier GPU disponible puede acelerar el preprocesado de matrices grandes, pero no el modelo en sí.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y los coeficientes de una regresión ridge son de tamaño despreciable.
- Opciones de despliegue: el paquete pyaging (`pya.pred.predict_age(adata, ["pastamouse"])`); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; dominados por el preprocesado de la matriz de expresión (transformación de rangos e imputación) más que por la evaluación del modelo.

## Comparativa con modelos similares

| Modelo | Especie | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pastamouse | Mus musculus | Regresión logística ridge con transferencia por ortólogos | Diferencia de edad relativa en años humanos | MIT (software); pesos con términos de los autores | Hugging Face / pyaging |
| Pasta (modelo humano original) | Homo sapiens | Reloj transcriptómico | Edad transcriptómica humana | Según autores originales | Referenciado en Salignon et al. (2026) |
| Otros relojes del catálogo pyaging | Varias | Relojes de edad (transcriptómicos, epigenéticos) | Edad o diferencia de edad | Variable por reloj | Catálogo pyaging |

No se dispone de datos de rendimiento comparativo entre pastamouse y otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La salida no es la edad cronológica del ratón: es una diferencia de edad relativa escalada en años humanos, y debe interpretarse como tal.
- El modelo depende de la calidad del mapeo de ortólogos uno a uno; los genes sin ortólogo se imputan por mediana, lo que puede introducir sesgo en datasets con baja cobertura.
- La transferencia desde un reloj humano implica que las diferencias fisiológicas entre especies no están modeladas explícitamente; la calibración en ratón puede ser imperfecta.
- No se han publicado métricas de rendimiento (correlación con edad cronológica, error absoluto medio) en la información disponible, por lo que la fiabilidad cuantitativa no puede verificarse.
- La licencia MIT cubre el software pyaging, pero los pesos conservan los términos de los autores originales; es necesario revisar esas condiciones antes de un uso comercial.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Como todo reloj transcriptómico, es sensible al tejido, a la plataforma de medida y al protocolo de preprocesado; los resultados no son directamente comparables entre estudios sin controlar estos factores.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones espurias si la entrada no sigue el preprocesado esperado (transformación de rangos e imputación por mediana).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/pastamouse
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Publicación de referencia: Salignon, J., et al. (2026). Pasta, a versatile transcriptomic clock, maps the chemical and genetic determinants of aging and rejuvenation. Advanced Science, e76740. https://doi.org/10.1002/advs.76740
