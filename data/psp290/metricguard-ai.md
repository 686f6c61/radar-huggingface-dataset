# psp290/MetricGuard-AI

## Resumen

MetricGuard-AI es un clasificador de texto en inglés desarrollado por el usuario psp290 (proyecto CodeWithPraTech) que identifica qué fórmula matemática o KPI requiere una pregunta de negocio. Se distribuye como un modelo ligero de regresión logística sobre representaciones TF-IDF, implementado con scikit-learn, y se acompaña de un script de auditoría (`audit.py`) que verifica una cifra declarada contra los datos de entrada usando aritmética decimal.

El modelo cubre siete categorías de cálculo: cuota (share), crecimiento en cantidad, crecimiento en una tasa, cambio en puntos porcentuales, tasa agrupada (pooled rate), margen bruto y markup. Su relevancia radica en que aborda un problema frecuente en analítica de negocio: distinguir entre métricas que se confunden con facilidad (por ejemplo, crecimiento del contador frente a crecimiento de la tasa, o margen frente a markup) antes de calcular o validar un KPI.

Es un artefacto muy pequeño y local, sin dependencias de GPU ni de infraestructura de inferencia pesada: los pesos se almacenan en un `weights.json` con coeficientes, vocabulario, IDF, sesgo y orden de etiquetas. El entrenamiento se realizó con 2.016 instrucciones sintéticas en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial sobre características TF-IDF (scikit-learn) |
| Parametros totales | No disponible (el artefacto JSON contiene coeficientes, vocabulario, IDF y sesgo; no se publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador de frase/oración; no se especifica ventana) |
| Tipos de cuantizacion | No aplica (pesos en JSON de precisión completa) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | JSON (`weights.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal de regresión logística entrenado sobre vectores TF-IDF, según la model card y las etiquetas del repositorio (`scikit-learn`, `text-classification`). No emplea una red neuronal ni un transformer: el artefacto exportado (`weights.json`) contiene los coeficientes completos, el vocabulario, los valores IDF, el término de sesgo y el orden de las etiquetas, lo que permite ejecutar la inferencia de forma local con Python 3.10 o superior.

El entrenamiento utilizó 2.016 instrucciones sintéticas en inglés, con 504 ejemplos adicionales para validación y 504 para test. Las familias de plantillas están separadas entre los conjuntos de train, validación y test para evitar fuga de datos. No se menciona el uso de RLHF, DPO ni ajuste por preferencias; el proyecto documenta en GitHub un flujo separado denominado Adaption. La model card indica que herramientas de IA asistieron en la redacción de código y ejemplos.

## Capacidades

- Clasificación de preguntas de negocio en siete fórmulas: share, quantity growth, growth in a rate, percentage-point change, pooled rate, gross margin y markup.
- Verificación de un KPI declarado frente a valores de entrada estructurados mediante aritmética decimal (script `audit.py`).
- Detección de discrepancias entre la métrica reportada y la métrica realmente calculada (por ejemplo, crecimiento del contador frente a crecimiento de la tasa).
- Salida de predicciones y matrices de confusión incluidas en el repositorio para inspección.
- Soporte exclusivo de inglés; no se documentan capacidades multilingües.
- No se documentan tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Validación de informes de KPI: dado un texto como "Calculate relative growth in the conversion rate" y los valores de entrada, el modelo selecciona la fórmula y `audit.py` comprueba si la cifra declarada coincide con el cálculo decimal, útil en revisiones de reporting financiero y de marketing.
- Auditoría de dashboards: integrado en un pipeline que recibe la descripción textual de cada métrica y los datos subyacentes, permite marcar automáticamente métricas mal etiquetadas (por ejemplo, un "crecimiento del 50%" que en realidad describe el contador y no la tasa).
- Control de calidad en analítica de negocio: antes de publicar un informe, el clasificador identifica si la pregunta exige margen bruto o markup, dos conceptos que la model card señala como propensos a confusión.
- Formación y onboarding de analistas: el demo en navegador y el script local sirven como herramienta didáctica para explicar la diferencia entre cambio en puntos porcentuales, crecimiento relativo y tasa agrupada.
- Preprocesado en pipelines de BI: como etapa previa a un motor de cálculo, clasifica la intención de la consulta y enruta a la función aritmética correspondiente, reduciendo errores de denominador.
- Revisión de reclamaciones de rendimiento en campañas: con los valores `old_success`, `old_total`, `new_success` y `new_total`, el flujo detecta si una afirmación de mejora porcentual se refiere a la tasa o al recuento.
- Filtrado de consultas en asistentes internos: al ser un modelo de milisegundos y sin GPU, puede ejecutarse en el borde o en un servicio ligero para preclasificar preguntas antes de invocar herramientas más costosas.

## Benchmarks y rendimiento

| Metrica | MetricGuard-AI | Multinomial Naive Bayes |
|---|---|---|
| Accuracy (504 ejemplos held-out) | 85,52 % | 70,63 % |
| Macro-F1 (504 ejemplos held-out) | 0,8460 | 0,6887 |
| Aciertos en 28 preguntas redactadas aparte | 20 de 28 | No disponible |

Los datos provienen de la model card. El conjunto de test contiene 504 ejemplos sintéticos con familias de plantillas separadas del entrenamiento. En las 28 preguntas escritas manualmente, el modelo seleccionó correctamente la fórmula en 20 casos.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es CPU-only con Python 3.10 o superior.
- GPU recomendadas: no aplica; cualquier CPU es suficiente dado el tamaño del artefacto (un JSON de coeficientes y vocabulario).
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada y entornos tipo Raspberry Pi, siempre que se ejecute Python.
- Opciones de despliegue: ejecución local con `audit.py` y `weights.json` en la misma carpeta; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo (TF-IDF más regresión logística) la inferencia es del orden de milisegundos por consulta en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MetricGuard-AI | TF-IDF + regresión logística | No disponible | No disponible | 85,52 % accuracy / 0,8460 macro-F1 en 504 ejemplos | MIT | Hugging Face y GitHub |
| Multinomial Naive Bayes (referencia de la model card) | TF-IDF + Naive Bayes | No disponible | No disponible | 70,63 % accuracy / 0,6887 macro-F1 | No disponible | Referencia interna del proyecto |
| Clasificadores de intención basados en transformers (p. ej. modelos BERT pequeños) | Transformer encoder | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

La única comparación publicada por el autor es frente a Multinomial Naive Bayes sobre el mismo conjunto de test. No se han publicado comparativas con clasificadores transformer en la información disponible.

## Limitaciones y advertencias

- Los ejemplos de entrenamiento son sintéticos y comparten vocabulario; algunas formulaciones resultan artificiales, lo que puede reducir la generalización a lenguaje real de negocio.
- El clasificador puede confundir margen con markup y crecimiento del contador con crecimiento de la tasa, según advierte la propia model card.
- Solo soporta inglés; no hay evaluación en otros idiomas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea: se recomienda revisar el denominador y los registros de entrada antes de actuar sobre el resultado.
- El conjunto de evaluación manual es muy pequeño (28 preguntas), por lo que las métricas tienen alta incertidumbre.
- La licencia MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; no se documentan restricciones adicionales.
- Para producción, conviene fijar la versión de scikit-learn y del vocabulario, ya que el artefacto JSON depende del orden de etiquetas y del pipeline de vectorización.
- No se documenta calibración de probabilidades ni umbrales de confianza; las decisiones deberían acompañarse de revisión humana en casos ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/psp290/MetricGuard-AI
- Demo en navegador: https://codewithpratech.github.io/metricguard-ai/
- Código y dataset: https://github.com/CodeWithPraTech/metricguard-ai
