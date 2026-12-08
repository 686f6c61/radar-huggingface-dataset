# SwahiliBench/Swahili-Guard-0.6B

## Resumen

SwahiliQwen3Guard-0.6B es un modelo de moderacion de seguridad afinado a partir de Qwen3Guard-Gen-0.6B, desarrollado por la organizacion SwahiliBench. Su proposito es clasificar la seguridad de textos en suajili, identificando tanto el nivel de riesgo como las categorias de peligro detectadas en la entrada del usuario. Se trata, por tanto, de un modelo discriminativo de guardarrail orientado a filtrar contenido en una lengua de bajos recursos, donde los modelos de seguridad multilingues genericos suelen rendir por debajo de lo deseable.

El modelo parte de la familia Qwen3Guard, que emplea una arquitectura transformer de tipo decoder-only con aproximadamente 0,6 mil millones de parametros. El ajuste fino sobre datos especificos de suajili busca corregir el sesgo hacia el ingles y otras lenguas mayoritarias que presentan los guardarrailes generalistas. La relevancia actual del modelo radica en que las plataformas que operan en Africa Oriental necesitan filtros de contenido que funcionen en suajili, y este es uno de los pocos artefactos publicos que aborda esa tarea de forma explicita.

Cabe senalar que la model card del autor es incompleta: no documenta la arquitectura exacta, el tokenizador, el formato de entrada ni el esquema de salida, y la propia organizacion indica que estos extremos estan pendientes de confirmacion. La evaluacion publicada se realizo sobre subconjuntos filtrados de cinco conjuntos de datos, no sobre los conjuntos originales completos, lo que limita la interpretacion de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3Guard-Gen-0.6B; no verificada en los ficheros del repositorio) |
| Parametros totales | 0,6 mil millones (aproximadamente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Suajili (sw) |
| Licencia | No disponible |
| Formato de pesos | No disponible (la model card remite a la pagina de ficheros del repositorio, sin verificar) |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la informacion disponible. El modelo deriva de Qwen3Guard-Gen-0.6B, un guardarrail generativo de la familia Qwen3, por lo que se presume una arquitectura transformer decoder-only con aproximadamente 600 millones de parametros. Sin embargo, la propia model card advierte que la configuracion local del modelo y los ficheros del tokenizador no estaban disponibles para inspeccion al redactarse, y que la arquitectura exacta, la configuracion del tokenizador, el formato de entrada, el esquema de salida, las etiquetas de clasificacion y la interfaz de inferencia soportada estan por confirmar.

En cuanto al entrenamiento, solo se conoce la base del ajuste fino (Qwen3Guard-Gen-0.6B). Los datos de entrenamiento y sus tamanos, el procedimiento y objetivo de entrenamiento, el numero de epocas, y la configuracion de hardware y software figuran todos como pendientes de confirmacion. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica del ajuste.

## Capacidades

- Clasificacion de seguridad de textos en suajili: el modelo emite una clasificacion de seguridad y senala las categorias de riesgo detectadas.
- Deteccion de categorias de riesgo: orientado a identificar distintos tipos de contenido danino en la entrada del usuario.
- Moderacion de entradas de usuario: la model card lo describe como herramienta para cribar entradas (screening de inputs).
- Cobertura linguistica limitada al suajili: no se documenta soporte para otras lenguas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion de comentarios en plataformas comunitarias en suajili: el modelo puede clasificar cada comentario entrante y marcar aquellos con riesgo, permitiendo a los equipos de confianza y seguridad priorizar la revision humana sobre los casos senalados.
- Filtrado de entradas en asistentes conversacionales desplegados en Africa Oriental: situado como capa previa al modelo generativo, criba los mensajes del usuario antes de que lleguen al sistema principal, reduciendo la exposicion a contenido abusivo.
- Auditoria de seguridad en servicios financieros moviles: dado el rendimiento reportado en el conjunto East-Africa-Mobile-Money-Safety-Audit-SW (85,71% de exactitud en el modelo afinado), encaja en flujos de revision de mensajes asociados a servicios de dinero movil.
- Revision de contenido generado por usuarios en foros y redes sociales locales: permite clasificar publicaciones y derivar a revision humana las que superen un umbral de riesgo, con etiquetas de categoria que facilitan el enrutamiento.
- Investigacion en seguridad de modelos para lenguas de bajos recursos: sirve como linea base afinada en suajili para comparar con guardarrailes multilingues genericos en experimentos academicos.
- Preprocesado en pipelines de moderacion con clasificacion previa: al ser un modelo de 0,6B, puede integrarse como primer filtro de bajo coste antes de modelos de moderacion mayores o de revision humana.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la exactitud sobre las muestras retenidas tras el filtrado de cada conjunto de datos, no sobre los conjuntos originales completos.

| Dataset | Modelo base (exactitud) | Modelo afinado (exactitud) | Cambio |
|---|---:|---:|---:|
| Ariguard-Task-A-Safety-SW | 59,42% | 86,96% | +27,54 pp |
| East-Africa-Mobile-Money-Safety-Audit-SW | 42,86% | 85,71% | +42,85 pp |
| KHS-2026-SW | 68,53% | 74,74% | +6,21 pp |
| Offensive-Swahili-Text-SW | 44,33% | 49,60% | +5,27 pp |
| Qwen3-Multilingual-Safety-SW | 71,43% | 85,71% | +14,28 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano, un modelo de 0,6B en precision de 16 bits requiere del orden de 1,2 GB solo para los pesos, a lo que hay que sumar la memoria del contexto y del runtime; en cuantizaciones de 8 o 4 bits el requisito de pesos baja aproximadamente a 0,6 GB y 0,3 GB respectivamente. Estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo deberia caber en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,6B, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible. La model card indica que no se proporciona codigo de inferencia hasta verificar los detalles contra los ficheros del modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwahiliQwen3Guard-0.6B | 0,6B | No disponible | Moderacion en suajili | No disponible | Repositorio HF publicado |
| Qwen3Guard-Gen-0.6B (base) | 0,6B | No disponible | Guardarrail generativo multilingue | No disponible | Modelo base de referencia |
| Guardarrailes multilingues genericos | Variable | Variable | Moderacion multilingue | Variable | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos publicados de alternativas especificas para moderacion en suajili. Los resultados de la tabla de evaluacion muestran que el ajuste supera al modelo base en los cinco conjuntos, con la mayor ganancia en el conjunto de auditoria de dinero movil (+42,85 pp).

## Limitaciones y advertencias

- Documentacion incompleta: la arquitectura exacta, el tokenizador, el formato de entrada, el esquema de salida y las etiquetas de clasificacion estan pendientes de confirmacion, lo que impide una integracion fiable en produccion sin inspeccion previa de los ficheros.
- Evaluacion sobre muestras filtradas: las exactitudes publicadas se calculan sobre las muestras retenidas tras el filtrado, no sobre los conjuntos originales completos, por lo que no son directamente comparables con resultados sobre datasets completos.
- Rendimiento modesto en contenido ofensivo: en Offensive-Swahili-Text-SW la exactitud del modelo afinado es del 49,60%, apenas 5,27 puntos por encima del base y por debajo del 50%, lo que sugiere una capacidad limitada para discriminar esta categoria.
- Cobertura linguistica restringida al suajili: no se documenta soporte para otras lenguas, por lo que no debe usarse como guardarrail multilingue.
- Riesgo de alucinacion y falsos positivos/negativos: no hay datos publicados sobre tasas de falsos positivos o negativos, ni sobre calibracion de las clasificaciones.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no puede confirmarse la viabilidad de uso comercial.
- Sin codigo de inferencia: la model card indica explicitamente que no se proporciona codigo de inferencia hasta verificar los detalles contra los ficheros del modelo o la implementacion.
- Popularidad nula en el repositorio: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SwahiliBench/Swahili-Guard-0.6B
- Pagina de ficheros y versiones: https://huggingface.co/SwahiliBench/Swahili-Guard-0.6B/tree/main
- Modelo base Qwen3Guard-Gen-0.6B: no disponible (no se proporciona enlace directo en la informacion)
- Paper, blog o demo: no disponible
