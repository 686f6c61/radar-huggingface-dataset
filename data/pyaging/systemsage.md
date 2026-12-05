# pyaging/systemsage

## Resumen

Systems Age es un reloj epigenético compuesto desarrollado por el consorcio liderado por Sehgal, Markov, Qin et al. y publicado en *Nature Aging* en 2025. No es un modelo de lenguaje: es un predictor de edad biológica multisistémica que integra once puntuaciones de sistemas fisiológicos asociados a mortalidad junto con una predicción de edad cronológica basada en metilación de ADN. El resultado se reescala a un valor interpretable como edad.

Técnicamente se implementa como una combinación de análisis de componentes principales (PCA) seguido de una regresión elastic net de Cox, aplicada sobre datos de metilación de ADN de sangre completa en *Homo sapiens*. El modelo se distribuye a través de la librería `pyaging`, que actúa como catálogo y motor de ejecución de relojes epigenéticos.

Su relevancia radica en que cuantifica la heterogeneidad del envejecimiento entre distintos sistemas fisiológicos a partir de una única prueba de metilación sanguínea, en lugar de ofrecer una única estimación global de edad biológica. Esto permite estudiar qué sistema envejece más rápido en un individuo dado, con aplicaciones en investigación epidemiológica y biomarcadores de envejecimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PCA + regresión elastic net de Cox |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular sobre datos de metilación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT para el software; pesos restringidos a uso en investigación según los términos de los autores originales |
| Formato de pesos | no disponible (distribuido vía `pyaging`) |

## Arquitectura y entrenamiento

El modelo combina dos etapas. Primero, un análisis de componentes principales reduce la dimensionalidad de las once puntuaciones de sistemas fisiológicos asociadas a mortalidad, más una predicción de edad cronológica derivada de metilación de ADN. Después, una regresión elastic net con penalización tipo Cox (modelo de riesgos proporcionales) ajusta la combinación de esas componentes. La salida se reescala a una escala de edad interpretable.

Los datos de entrenamiento son perfiles de metilación de ADN de sangre completa en humanos, con las once puntuaciones de sistema derivadas de literatura previa sobre mortalidad. La model card no detalla el número exacto de muestras, la composición del cohorte ni si hubo validación externa más allá de lo reportado en la publicación. El modelo se publicó en 2025 y la referencia principal es el artículo de *Nature Aging*.

## Capacidades

- Predicción de edad biológica multisistémica a partir de metilación de ADN de sangre completa.
- Descomposición del envejecimiento en once sistemas fisiológicos asociados a mortalidad.
- Predicción de edad cronológica a partir de metilación (componente integrada en el pipeline).
- Salida reescalada a una escala tipo edad para facilitar interpretación.
- Integración directa con el ecosistema `pyaging` mediante `pya.pred.predict_age(adata, ["systemsage"])`.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Modo thinking, visión o audio: no aplica.

## Casos de uso

- Estudios epidemiológicos de envejecimiento: aplicar el reloj a cohortes con metilación de sangre completa para analizar la heterogeneidad del envejecimiento entre individuos y entre sistemas fisiológicos.
- Identificación de sistemas envejecidos prematuramente: comparar las once puntuaciones de sistema para detectar qué órgano o sistema muestra una edad biológica desproporcionada respecto a la cronológica.
- Biomarcador en ensayos de intervención: usar la edad biológica multisistémica como variable de resultado en estudios sobre dieta, ejercicio o fármacos con potencial geroprotector.
- Análisis de asociación genética y ambiental: relacionar variantes o exposiciones con la aceleración del envejecimiento en sistemas concretos.
- Reproducción de resultados publicados: ejecutar el modelo con `pyaging` para replicar los hallazgos del artículo original sobre datos propios.
- Investigación traslacional en longevidad: combinar la salida del reloj con otras métricas clínicas para estratificar riesgo en estudios observacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia sobre datos tabulares de metilación; no requiere GPU para el cálculo del modelo en sí.
- El cuello de botella es el preprocesado de los datos de metilación y la carga de los pesos (repositorio de 8,1 GB).
- CPU suficiente para ejecutar la regresión; memoria RAM recomendada en función del tamaño del dataset de metilación (típicamente cientos de MB a varios GB).
- GPU no necesaria; opcional para pipelines de preprocesado a gran escala.
- Despliegue mediante la librería `pyaging` en Python; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Systems Age | PCA + elastic net de Cox | Edad biológica multisistémica (11 sistemas) | MIT (software); pesos restringidos a investigación | Hugging Face vía `pyaging` |
| Relojes epigenéticos de primera generación (p. ej. Horvath, Hannum) | Regresión penalizada sobre CpGs | Edad cronológica estimada | Variable según autor | Múltiples implementaciones |
| Relojes de edad biológica de segunda generación (p. ej. PhenoAge, GrimAge) | Regresión penalizada con variables clínicas | Edad biológica / riesgo de mortalidad | Variable según autor | Múltiples implementaciones |

La comparación cuantitativa con estos relojes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los pesos están restringidos a uso en investigación según los términos de los autores originales; la licencia MIT de `pyaging` no relicencia los pesos.
- Entrenado exclusivamente con metilación de ADN de sangre completa en *Homo sapiens*; no es trasladable a otros tejidos ni especies sin validación.
- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts.
- El rendimiento depende críticamente del preprocesado de los datos de metilación y de la coincidencia de las sondas utilizadas con las esperadas por el modelo.
- No se detallan en la model card los sesgos de composición del cohorte de entrenamiento ni la validación en poblaciones diversas.
- Riesgo de interpretación excesiva: la salida es una estimación estadística, no un diagnóstico clínico.
- No debe usarse en decisiones clínicas sin validación adicional y supervisión profesional.
- El repositorio ocupa 8,1 GB, lo que puede ser relevante para despliegues con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/systemsage
- Catálogo de relojes `pyaging`: https://pyaging.readthedocs.io
- Artículo: Sehgal, R., Markov, Y., Qin, C., et al. (2025). Systems Age: a single blood methylation test to quantify aging heterogeneity across 11 physiological systems. *Nature Aging*, 5, 1880–1896. https://doi.org/10.1038/s43587-025-00958-3
