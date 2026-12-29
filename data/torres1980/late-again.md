# Torres1980/late-again

## Resumen

Late Again es un modelo de clasificación tabular desarrollado por Robert Torres (Arc Intelligence) que predice qué planes de 401(k) pequeños volverán a reportar un depósito tardío de dinero de los trabajadores en el año siguiente. Se entrena a partir de formularios públicos 5500-SF del Departamento de Trabajo de Estados Unidos (DOL) y se distribuye como un pipeline de scikit-learn dentro del ecosistema de Hugging Face.

El modelo aborda un problema de supervisión regulatoria: identificar planes con riesgo de incumplimiento bajo ERISA antes de que se produzca, permitiendo a asesores de planes priorizar qué clientes revisar primero. Se evaluó una única vez sobre 584.775 planes, comparando reglas simples, regresión logística y gradient boosting.

Su relevancia radica en que demuestra que datos públicos gubernamentales pueden generar señales predictivas útiles para la vigilancia financiera, aunque con limitaciones importantes: la precisión en el 1 % de mayor riesgo es del 44,3 %, lejos de ser una herramienta de acusación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient boosting y regresión logística (clasificación tabular con scikit-learn) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular por filas) |
| Tipos de cuantización | No disponible (no requiere cuantización) |
| Idiomas soportados | No disponible (datos tabulares numéricos y categóricos de formularios 5500-SF) |
| Licencia | MIT |
| Formato de pesos | JSON (regresión logística: `logistic.json`); joblib de scikit-learn (gradient boosting, en la rama `results` del repositorio de GitHub) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular clásico. La versión principal de gradient boosting se distribuye como archivo joblib de scikit-learn, mientras que la regresión logística se exporta como JSON con intercepto, medias, escalas y coeficientes legibles en cualquier lenguaje. Las características incluyen variables numéricas y categóricas del formulario 5500-SF: sector, estado y métricas de los depósitos reportados.

El entrenamiento utiliza presentaciones del formulario 5500-SF de 2023 para predecir eventos de tardanza nueva en 2024. Se realizó una sola evaluación sobre 584.775 planes. No se dispone de información sobre número de tokens, composición del dataset detallada ni si se aplicó RLHF o DPO (no aplica a un modelo tabular). La línea base de referencia es una regla simple (tardío el año anterior), con precisión del 29,6 % en el 1 % más riesgoso y average precision de 0,150, frente al 4,2 % de selección aleatoria.

## Capacidades

- Clasificación binaria tabular: predice si un plan 401(k) reportará un nuevo depósito tardío el año siguiente.
- Inferencia sobre features derivadas de formularios 5500-SF (sector, estado, métricas de depósitos).
- Regresión logística exportable como JSON, ejecutable en cualquier lenguaje sin dependencias de scikit-learn.
- Gradient boosting para mayor precisión predictiva dentro de scikit-learn.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Priorización de auditorías por asesores de planes: ordenar a los clientes propios por riesgo de tardanza nueva y revisar primero el 1 % más alto, aprovechando que la precisión en esa franja es del 44,3 % frente al 4,2 % aleatorio.
- Supervisión interna de cumplimiento ERISA en firmas de servicios financieros: el modelo puntúa carteras de planes antes del cierre fiscal para asignar recursos de revisión.
- Investigación académica sobre cumplimiento regulatorio: el JSON de regresión logística permite replicar o auditar los coeficientes en cualquier lenguaje sin dependencias.
- Docencia en ciencia de datos aplicada a finanzas públicas: caso práctico con 584.775 filas y comparativa explícita entre regla simple, regresión logística y gradient boosting.
- Análisis exploratorio de patrones por sector y estado: los coeficientes de regresión logística en JSON exponen directamente la contribución de cada sector y estado al riesgo.
- Evaluación de políticas de vigilancia: los resultados del gradient boosting (AP 0,247) permiten comparar coste-beneficio de intervenciones dirigidas frente a aleatorias.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluados una vez sobre 584.775 planes del formulario 5500-SF (2023 prediciendo 2024):

| Método | Nuevamente tardíos en 2024, 1 % más riesgoso | Nuevamente tardíos en 2024, 5 % más riesgoso | Average precision |
|---|---|---|---|
| Selección aleatoria | 4,2 % | No disponible | No disponible |
| Regla simple: tardío el año anterior | 29,6 % | 29,6 % | 0,150 |
| Regresión logística (`logistic.json`) | 41,2 % | 31,9 % | 0,222 |
| Gradient boosting | 44,3 % | 32,8 % | 0,247 |

Métricas del model-index oficial: average precision 0,247 (gradient boosting) y precisión 0,443 en el 1 % más riesgoso (gradient boosting), ambas marcadas como no verificadas.

## Requisitos de hardware

- VRAM: no aplica (modelo tabular de scikit-learn, sin requisitos de GPU).
- GPU: ninguna necesaria; la inferencia es de CPU. Funciona en equipos sin GPU.
- Consumo: puede ejecutarse en cualquier máquina con Python y scikit-learn, o en cualquier lenguaje para la versión JSON de regresión logística.
- Despliegue: joblib de scikit-learn; JSON autónomo; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Late Again (gradient boosting) | Tabular clasificación | No disponible | No aplica | AP 0,247; precisión 44,3 % top 1 % | MIT |
| Late Again (regresión logística) | Tabular clasificación | No disponible | No aplica | AP 0,222; precisión 41,2 % top 1 % | MIT |
| Regla simple (tardío año anterior) | Regla heurística | 0 | No aplica | AP 0,150; precisión 29,6 % top 1 % | No aplica |
| Selección aleatoria | Línea base | 0 | No aplica | 4,2 % | No aplica |

No se han identificado modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo predice lo que un empleador reportará, no lo que realmente ocurrió: un plan que nunca admite un problema aparece como limpio.
- Incluso en el 1 % más riesgoso, más de la mitad de los planes no resultaron nuevos tardíos.
- La tardanza por primera vez es difícil de predecir: la precisión en el 1 % más riesgoso entre planes con 2023 limpio cae al 15 %.
- El modelo sobrestimó en 2024: en el décimo más riesgoso esperó un 29 % y solo un 22 % resultaron nuevos tardíos. Debe usarse el ranking, no el porcentaje.
- Si un plan repite el importe idéntico, se trata como fallo antiguo arrastrado, no como nuevo.
- No está destinado a nombrar ni acusar empleadores ni a tomar decisiones sobre personas.
- No es asesoramiento legal, fiscal ni de inversión.
- Los archivos joblib pueden ejecutar código al abrirse: cargar solo los de confianza o reentrenar con el código proporcionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Torres1980/late-again
- Código y resultados completos: https://github.com/RTorres1980/late-again
- Rama de resultados (modelo gradient boosting): https://github.com/RTorres1980/late-again/tree/results
- Informe interactivo en Weights & Biases: https://forge.coreweave.com/wandb/rtorres1980-arc-intelligence/late-again/reports/Late-Again--VmlldzoxODQ3Nzk5Mw==
- Notebook en Kaggle: https://www.kaggle.com/code/roberttorres1980/which-401-k-plans-will-pay-workers-late
- Informe "The Seventh Business Day" (DOI): https://doi.org/10.5281/zenodo.25644405
- Plan Health Explorer (Space): https://huggingface.co/spaces/Torres1980/plan-health-explorer
- Arc Intelligence: https://arcintelligence.net/
