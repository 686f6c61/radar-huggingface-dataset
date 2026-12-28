# samaddmirzaa/upheld-story-modernbert

## Resumen

Upheld-story-modernbert es un modelo de clasificación de texto desarrollado por el usuario samaddmirzaa, especializado en predecir la probabilidad de cada posible resolución del Housing Ombudsman británico (no estimado, fallo de servicio, mala administración o mala administración grave) a partir de la descripción de un problema escrita por el propio inquilino y del nombre de una incidencia concreta. Se trata de un ajuste fino del modelo base samaddmirzaa/upheld-modernbert, entrenado durante dos épocas adicionales sobre 3.000 casos reescritos con el vocabulario de un inquilino, manteniendo como etiquetas las resoluciones reales del Ombudsman.

El modelo emplea la arquitectura ModernBERT, de tipo transformer con mecanismos de atención de tipo encoder, y cuenta con aproximadamente 149 millones de parámetros en sus pesos. Su pipeline es text-classification, admite únicamente inglés y se distribuye bajo licencia Apache 2.0 en formato safetensors y joblib.

Su relevancia reside en que aborda un problema práctico y poco cubierto por modelos generalistas: evaluar cómo se resolvería una queja de vivienda ante el organismo regulador británico cuando el texto proviene de un inquilino y no de un informe oficial. La model card reporta mejoras sustanciales frente al modelo base en la calibración de las probabilidades sobre historias escritas por inquilinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, basado en la familia ModernBERT) |
| Parametros totales | 149.017.348 |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, joblib |

## Arquitectura y entrenamiento

El modelo parte de samaddmirzaa/upheld-modernbert, un encoder ModernBERT ajustado sobre informes del Housing Ombudsman británico. Sobre esa base se realizaron dos épocas adicionales de entrenamiento usando 3.000 casos reescritos en primera persona por un inquilino, generados a partir de los informes oficiales mediante un LLM (Amazon Nova 2 Lite). Las etiquetas empleadas son las resoluciones reales registradas por el Ombudsman.

La motivación del segundo ajuste es corregir el comportamiento sobre textos breves en primera persona: el modelo base obtenía un AUC de 0,64 sobre historias de inquilinos frente a 0,72 sobre informes oficiales, y asignaba una probabilidad media del 34% a la clase "severe" cuando en datos reales esta clase representa aproximadamente el 1% de las incidencias. Tras el nuevo entrenamiento, el AUC sobre historias subió a 0,69 y las probabilidades medias se sitúan a menos de 2 puntos de la frecuencia real. Además, se aplicó una corrección de calibración aprendida sobre el conjunto de validación.

No se detallan en la información disponible datos como el número de tokens de entrenamiento, la composición completa del dataset, ni si se usaron técnicas de RLHF o DPO, algo previsible en un modelo de clasificación de encoder.

## Capacidades

- Clasificación de texto en inglés orientada a un dominio legal y de vivienda muy concreto: resoluciones del Housing Ombudsman británico.
- Predicción de probabilidades por clase: no estimado, fallo de servicio, mala administración y mala administración grave.
- Salida probabilística calibrada, con frecuencias medias dentro de 6 puntos respecto a la realidad en el conjunto de test.
- Manejo de historias redactadas en primera persona por el inquilino, con al menos 50 palabras.
- Procesamiento de textos hasta el límite de contexto de ModernBERT (no especificado en la información disponible).
- No dispone de capacidades de generación abierta, tool calling, agentes, visión ni audio; es un clasificador de secuencias.

## Casos de uso

- Evaluación preliminar de quejas de vivienda para inquilinos: una persona describe su problema y el modelo devuelve la probabilidad de que el Ombudsman estime el caso o determine un fallo de servicio, útil como orientación antes de presentar una reclamación formal.
- Triage en servicios de asesoramiento legal: colectivos que atienden a inquilinos pueden usar el modelo para priorizar expedientes según la probabilidad de éxito y concentrar recursos en los casos más viables.
- Herramientas de autodiagnóstico para portales de vivienda o asociaciones de inquilinos: el modelo permite clasificar automáticamente una descripción textual y enriquecer la ficha del caso con un pronóstico probabilístico.
- Investigación sobre sesgos y calidad en resoluciones de quejas: al estar entrenado sobre resoluciones reales del organismo, puede usarse para estudiar patrones de decisión en función del tipo de incidencia descrita.
- Detección de incidencias con probable mala administración grave: dado el desequilibrio de clases (la clase grave ronda el 1% de los casos), el modelo puede apoyar procesos de revisión interna aunque no debe usarse como decisión única.
- Análisis comparativo de textos oficiales frente a relatos de inquilinos: el par de modelos (base y ajustado con historias) permite investigar diferencias de comprensión entre lenguaje administrativo y lenguaje ciudadano.

## Benchmarks y rendimiento

Datos reportados en la model card sobre un conjunto de test de 681 incidencias de 300 casos decididos desde marzo de 2026, con intervalos de confianza al 95% calculados remuestreando casos completos:

| Metrica | Valor |
|---|---|
| QWK | 0,272 (0,200 a 0,342) |
| Macro-F1 | 0,336 |
| AUC (estimado o no) | 0,651 (0,609 a 0,695) |

Comparativa qualitativa reportada por el autor:

| Modelo | AUC en historias de inquilinos |
|---|---|
| uphed-story-modernbert (este modelo) | 0,686 (validación) |
| TF-IDF + regresión logística | 0,651 (validación) |
| uphed-modernbert (base) | 0,64 |

El autor señala que la diferencia de 0,035 frente a TF-IDF + regresión logística tiene un intervalo de -0,001 a 0,068, por lo que la ventaja es probable pero no demostrada.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 149 millones de parámetros, cabe con holgura en cualquier GPU con al menos 2–4 GB para inferencia en fp16 o bf16; en CPU es viable para lotes reducidos.
- GPU recomendadas: RTX 3060, RTX 4090, A10, A100 o H100, sin que el tamaño del modelo exija GPUs de alto rango.
- Cabe en GPU de consumo sin problemas por tamaño, aunque el throughput real depende del hardware y del procesamiento por lotes del pipeline.
- Opciones de despliegue: pipeline de inferencia de Transformers, vLLM o TGI para clasificación en producción a bajo coste. No se ofrecen GGUF ni pesos cuantizados listos para llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Rendimiento |
|---|---|---|---|---|---|
| uphed-story-modernbert | 149 M | No disponible | Inglés | Apache 2.0 | AUC 0,651 en test; 0,686 en validación |
| uphed-modernbert (base) | No disponible | No disponible | Inglés | No disponible | AUC 0,64 en historias de inquilinos |
| TF-IDF + regresión logística | No aplica (modelo clásico) | No aplica | Inglés | No disponible | AUC 0,651 en validación |

No se han encontrado en la información proporcionada otros modelos comparables de clasificación de resoluciones del Housing Ombudsman británico.

## Limitaciones y advertencias

- No es asesoramiento legal: muchas predicciones individuales son incorrectas; las probabilidades deben interpretarse solo como orientación.
- Los textos de entrenamiento fueron generados por un LLM (Amazon Nova 2 Lite) a partir de informes oficiales; las historias reales de inquilinos pueden resultar más difíciles de interpretar.
- Los resultados reportados emplean los nombres oficiales de las incidencias; cuando el nombre lo escribe un LLM (como en la demo), el AUC cae aproximadamente 0,04.
- Entrenado con historias de 50 palabras o más; no debe aplicarse a textos más cortos.
- El modelo aprendió únicamente de casos que llegaron al Ombudsman; la mayoría de las quejas no llegan a esa fase y pueden comportarse de otra forma.
- Aunque calibrado, sigue sobrestimando la clase "severe": asigna en torno al 3% de media cuando ocurre en aproximadamente el 1% de las incidencias.
- Los años mencionados en el texto deben desplazarse de tal forma que el último evento quede en 2025, tal como en el entrenamiento (función `shift_years` del código del proyecto).
- Licencia Apache 2.0: permite uso comercial con atribución y las obligaciones habituales; sin embargo, las restricciones éticas derivadas del dominio (decisiones sobre vivienda) requieren supervisión humana en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samaddmirzaa/upheld-story-modernbert
- Modelo base: https://huggingface.co/samaddmirzaa/upheld-modernbert
- Código del proyecto (menciona la función `shift_years`, sin URL en la información disponible)
