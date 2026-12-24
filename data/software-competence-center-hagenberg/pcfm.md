# software-competence-center-hagenberg/PCFM

## Resumen

PCFM (Probabilistic Causal Foundation Model) es un modelo fundacional para series temporales multivariantes desarrollado por Software Competence Center Hagenberg, con autoría principal de Michael Mayr. A diferencia de otros modelos fundacionales de forecasting, acepta en tiempo de inferencia un grafo causal dirigido y anotado con retardos (G(A, T)) que representa la topología física de la planta, y lo utiliza como prompt estructural: un router espacial de tipo GNN restringe el flujo de información entre variables a las aristas del grafo y lee cada variable conductora con su retardo físico causa-efecto.

El modelo tiene 52,85 millones de parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. Sus parámetros son independientes del número de variables de entrada, de modo que un único conjunto de pesos preentrenados sirve para configuraciones arbitrarias de sensores. Se preentrenó con un objetivo unificado de reconstrucción con enmascaramiento sobre un corpus de 103.000 millones de puntos temporales y 12,8 millones de grafos dirigidos dispersos con retardos anotados.

Es relevante porque unifica en un solo modelo tareas que tradicionalmente requieren pipelines ad hoc por caso de uso: forecasting univariante, multivariante y con covariables, imputación temporal y simulación intervencional (what-if), todo en modo zero-shot y con cuantiles probabilísticos mediante una cabeza de nueve niveles. Está orientado a gemelos digitales en la industria de procesos, aunque también se ha aplicado a trading algorítmico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de series temporales con router espacial tipo GNN restringido por grafo causal dirigido anotado con retardos |
| Parametros totales | 52.852.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numérico de series temporales; idiomas no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PCFM es un modelo fundacional any-variate: el número de variables de entrada no está fijado en los pesos. La innovación principal es el condicionamiento estructural en inferencia mediante un grafo dirigido con retardos, G(A, T). Un router espacial de estilo GNN limita la comunicación entre variables a las aristas del grafo y desplaza cada variable conductora según su retardo causa-efecto. El coste espacial es lineal en el número de aristas, lo que permite escalar a plantas con muchos sensores pero interacciones dispersas.

El preentrenamiento utiliza un objetivo unificado de reconstrucción con enmascaramiento sobre un corpus específicamente construido y anotado topológicamente: 103.000 millones de puntos temporales distribuidos en 12,8 millones de grafos dirigidos dispersos con retardos anotados. Las fuentes de datos declaradas son Salesforce/GiftEvalPretrain, autogluon/chronos_datasets y MMayr/TemporalGraphPretrain. El entrenamiento siguió un currículo de cinco etapas; el checkpoint de este repositorio es un preentrenamiento continuado del checkpoint publicado en el artículo original, sobre el mismo corpus y el mismo currículo, con la tasa de aprendizaje máxima reducida a una décima parte. No se menciona RLHF ni DPO.

Un mismo conjunto de pesos ejecuta, en zero-shot y seleccionando la tarea únicamente mediante la máscara de observación, forecasting univariante, multivariante y con covariables, imputación temporal y simulación intervencional what-if. Las predicciones son probabilísticas mediante una cabeza de cuantiles de nueve niveles.

## Capacidades

- Forecasting de series temporales en modo zero-shot, sin ajuste fino.
- Forecasting univariante, multivariante y con covariables con los mismos pesos.
- Imputación temporal de valores ausentes.
- Simulación what-if (intervencional) sobre la estructura causal del sistema.
- Predicción probabilística con intervalos mediante cabeza de cuantiles de nueve niveles.
- Condicionamiento por grafo causal dirigido con retardos como prompt estructural en inferencia.
- Independencia del número de variables: admite configuraciones arbitrarias de sensores.
- Orientación específica a telemetría de procesos industriales y gemelos digitales.
- No se declaran capacidades de generación de texto, código, visión, tool calling ni agentes.

## Casos de uso

- Gemelos digitales de plantas de proceso: se introduce la topología física de la planta como grafo G(A, T) y el modelo predice la evolución de las variables de proceso respetando las relaciones causa-efecto y sus retardos, sin entrenar un modelo por planta.
- Mantenimiento predictivo de sensores: con la máscara de observación se enmascaran lecturas y el modelo imputa los valores ausentes, lo que permite detectar derivas o fallos comparando la lectura real con la reconstruida.
- Simulación what-if de cambios de consigna: antes de modificar una variable de control en producción, se evalúa el efecto sobre el resto del sistema mediante la simulación intervencional, con bandas de incertidumbre por cuantiles.
- Planificación de demanda con covariables: forecasting multivariante con variables exógenas (temperatura, calendario, carga) mediante el modo con covariables en zero-shot.
- Monitorización financiera y trading algorítmico: el autor señala que el problema subyacente es el mismo que el de los sistemas financieros multivariantes con interacciones dispersas y retardadas, por lo que el modelo aplica a forecasting de series de mercado.
- Detección de anomalías en telemetría: la diferencia entre la predicción probabilística y la observación real, comparada con los cuantiles emitidos, sirve como señal de anomalía sin entrenamiento específico.
- Evaluación comparativa de modelos de forecasting: el repositorio incluye los resultados de GIFT-Eval y fev-bench, útiles para seleccionar modelo base en proyectos de series temporales.

## Benchmarks y rendimiento

Los resultados publicados son sin ensamblado en tiempo de test y coinciden con los de la tesis doctoral.

| Benchmark | Metrica | Resultado PCFM | Posicion |
|---|---|---|---|
| GIFT-Eval (97 tareas, zero-shot) | CRPS relativo global (media geométrica frente a Seasonal Naive) | 0,493 | 5.ª del comparativo, por detrás de TiRex-2, Chronos-2, TiRex y TimesFM-2.5 |
| GIFT-Eval, slice multivariante (prompt CP de grafo disperso por defecto) | CRPS relativo | 0,448 | Mejor del comparativo, por delante de Chronos-2, TiRex-2 y TimesFM-2.5 |
| GIFT-Eval, slice multivariante | MAE relativo | 0,671 | Mejor del comparativo |
| fev-bench (100 tareas, 46 con covariables, zero-shot) | Skill score MASE | 30,3 % | 3.º del comparativo, por detrás de Chronos-2 y TiRex-2 |
| fev-bench (100 tareas, 46 con covariables, zero-shot) | Skill score SQL | 37,6 % | 3.º del comparativo, por detrás de Chronos-2 y TiRex-2 |

El repositorio incluye los ficheros con los desgloses completos: Gifteval_CRPS_Results.txt (global, univariante, multivariante y por tipo de variable × horizonte), Fevbench_MASE_Results.csv, Fevbench_SQL_Results.csv y las matrices de skill score por pares en PDF.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 52,85 millones de parámetros, un checkpoint en fp32 ocupa aproximadamente 0,21 GB de pesos, por lo que el modelo cabe con holgura en cualquier GPU consumer; la VRAM real dependerá sobre todo del tamaño del lote y de la longitud de las series de entrada.
- GPU recomendadas: no se especifican. Por tamaño de pesos, el modelo es apto para GPU consumer (por ejemplo, RTX 4090) y también para ejecución en CPU, aunque no hay datos publicados de latencia.
- Opciones de despliegue: la carga requiere el código del modelo del repositorio de GitHub (https://github.com/software-competence-center-hagenberg/pcfm); no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GIFT-Eval (CRPS relativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCFM | 52,85 M | No disponible | 0,493 global; 0,448 en slice multivariante (mejor del comparativo) | Apache-2.0 | Hugging Face y GitHub |
| Chronos-2 | No disponible | No disponible | Por delante de PCFM en global; por detrás en slice multivariante | No disponible | No disponible |
| TiRex-2 | No disponible | No disponible | Por delante de PCFM en global; por detrás en slice multivariante | No disponible | No disponible |
| TimesFM-2.5 | No disponible | No disponible | Por delante de PCFM en global; por detrás en slice multivariante | No disponible | No disponible |
| TiRex | No disponible | No disponible | Por delante de PCFM en global | No disponible | No disponible |

En fev-bench, Chronos-2 y TiRex-2 quedan por delante de PCFM tanto en MASE como en SQL; PCFM es tercero en ambas métricas. Las matrices de comparación por pares están en los PDF del repositorio.

## Limitaciones y advertencias

- El autor indica explícitamente que la documentación está incompleta: faltan ejemplos, supuestos y limitaciones detallados, y una forma más sencilla de cargar y usar el modelo con datos propios.
- El modelo asume que las variables interactúan de forma dispersa y con retardos; si el sistema real no cumple esa hipótesis, el condicionamiento por grafo puede perjudicar el rendimiento.
- Requiere un grafo causal dirigido con retardos anotados como entrada estructural; obtenerlo en un sistema real puede ser costoso y su calidad condiciona los resultados.
- El autor no afirma que PCFM recorra toda la jerarquía causal de Pearl: lo describe como un primer paso desde el forecasting observacional hacia el razonamiento intervencional, por lo que las simulaciones what-if no deben tratarse como inferencia causal completa.
- Los resultados publicados son sin ensamblado en tiempo de test; el ensamblado podría alterar las cifras.
- En el ranking global de GIFT-Eval queda en quinta posición, por detrás de TiRex-2, Chronos-2, TiRex y TimesFM-2.5; su ventaja se concentra en el slice multivariante.
- La carga del checkpoint exige código del repositorio de GitHub; no es un modelo que funcione con cargadores estándar de transformers sin ese código.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No hay información sobre sesgos, comportamiento multilingüe ni riesgos de alucinación en el sentido de modelos de lenguaje; el modelo es numérico y sus riesgos se centran en calibración de cuantiles y en la validez de la estructura causal asumida.

## Enlaces

- Hugging Face: https://huggingface.co/software-competence-center-hagenberg/PCFM
- Repositorio de código: https://github.com/software-competence-center-hagenberg/pcfm
- Demo: https://software-competence-center-hagenberg.github.io/PCFM
- Corpus de preentrenamiento (Google Drive): https://drive.google.com/drive/folders/16f3Z_zU_UgrGPKEJaa2N1BgshHw7V-vm
- Tesis doctoral (Michael Mayr, JKU Linz, 2026): https://resolver.obvsg.at/urn:nbn:at:at-ubl:1-108719
- Artículo de conferencia: Michael Mayr y Georgios C. Chasparis, "Topologically-Constrained Any-Variate Time-Series Foundation Models for Twinning of Continuous Industrial Processes", DaWaK 2026, LNCS 16861, Springer
- Datasets: Salesforce/GiftEvalPretrain, autogluon/chronos_datasets, MMayr/TemporalGraphPretrain
