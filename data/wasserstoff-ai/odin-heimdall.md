# Wasserstoff-AI/odin-heimdall

## Resumen

Odin-Heimdall es un modelo de IA tabular de código abierto desarrollado por Wasserstoff, diseñado específicamente para clasificación sobre datos relacionales multi-tabla mediante in-context learning. El modelo resuelve un problema concreto: predecir valores faltantes en hojas de cálculo enlazadas (CSV, Excel o Parquet), como qué pedidos serán devueltos o qué clientes cancelarán su suscripción, aprendiendo de las filas ya etiquetadas sin necesidad de entrenamiento adicional. Se ejecuta localmente sin GPU y devuelve predicciones junto con intervalos de confianza del 80 %, marcas de revisión y explicaciones.

Con 67,4 millones de parámetros y un tamaño de descarga de 270 MB, Odin-Heimdall se construye sobre TabICLv2 (modelo fundacional tabular de Inria), añadiendo dos capas que otorgan mayor peso a las filas recientes y un entrenamiento adicional. Su relevancia radica en combinar in-context learning con datos relacionales reales (RelBench) y licencia Apache 2.0 para uso comercial, siendo una alternativa accesible frente a pipelines de ML tradicionales como LightGBM para tareas de clasificación binaria sobre datos tabulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en TabICLv2 (modelo fundacional tabular para in-context learning), con dos capas adicionales que ponderan filas recientes y entrenamiento continuado |
| Parametros totales | 67,4 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo recibe hasta 3.000 filas etiquetadas más recientes en los benchmarks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch), repo de 0,6 GB con directorio `rtj_142m` |

## Arquitectura y entrenamiento

Odin-Heimdall parte de TabICLv2, un modelo fundacional tabular de código abierto entrenado para in-context learning sobre tablas, y le añade dos capas que dan mayor peso a las observaciones recientes, además de un entrenamiento adicional. El modelo procesa tablas relacionales enlazadas (múltiples hojas con relaciones entre ellas) en formato CSV, Excel o Parquet, y realiza predicciones fuera de línea sin reentrenamiento por cada caso de uso: aprende de las filas etiquetadas que se le proporcionan como contexto y predice las filas con valores vacíos.

Según la model card, los benchmarks se evaluaron el 28 de diciembre de 2026 sobre los splits oficiales de test de 12 tareas de RelBench, comparando contra TabICLv2, LightGBM y un modelo lineal, recibiendo todos los modelos los mismos 3.000 filas etiquetadas más recientes y un máximo de 1.500 filas de test. Además, los generadores de datos simulados empleados en los ejemplos de negocio se usaron también (con distintas semillas) en el entrenamiento. No se detalla el número de tokens ni la composición completa del dataset de entrenamiento en la información disponible.

## Capacidades

- Clasificación tabular binaria (sí/no) sobre datos relacionales con múltiples tablas enlazadas.
- Predicción de importes y cantidades, aunque el autor recomienda LightGBM para esta tarea.
- In-context learning: aprende de las filas ya etiquetadas sin reentrenamiento.
- Procesamiento de formato CSV, Excel y Parquet, incluyendo hojas enlazadas entre sí.
- Devuelve una predicción, un intervalo del 80 %, una marca de "necesita revisión" y las principales razones de la predicción.
- Herramienta `inspect()` que resume tablas, enlaces y posibles problemas en los datos.
- Selección automática entre Heimdall, TabICLv2, LightGBM y un modelo lineal, eligiendo el modelo más simple que se acerque al mejor en los propios datos del usuario.
- Salida en forma de nuevo libro de trabajo (workbook) o por consola mediante CLI (`python -m odin_heimdall.cli`).
- No soporta, según la información disponible, vision, audio, generación de texto libre, tool calling de agentes ni razonamiento multi-paso genérico.

## Casos de uso

- Predicción de devoluciones de pedidos: dado un histórico de pedidos con un campo de devolución etiquetado, Heimdall predice qué pedidos nuevos serán devueltos junto con un intervalo del 80 %, usando las 3.000 filas más recientes como contexto.
- Gestión de tickets de soporte: preguntas como "¿qué tickets escalarán?" con el campo `status` y la etiqueta positiva `Escalated`, devolviendo probabilidades y marcas de revisión para los casos ambiguos.
- Renovación y cancelación de suscripciones: sobre hojas enlazadas de clientes y facturación, predecir baja o renovación por cliente sin entrenamiento adicional.
- Detección de retrasos en entregas: sobre datos de pedidos y logística, predecir tardanza de envíos nuevos a partir de los registros recientes etiquetados.
- Priorización de revisión manual: el modelo marca filas como "necesita revisión", lo que permite usarlo como filtro de triaje en procesos operativos donde no todo se puede revisar.
- Evaluación rápida sin infraestructura GPU: al ejecutarse en local sin tarjeta gráfica, es adecuado para prototipos de analistas de datos que trabajan con portátiles o servidores modestos.
- Selección automática de modelo en pipelines internos: la herramienta compara Heimdall con LightGBM y un modelo lineal sobre los datos propios del usuario y elige el más adecuado, útil para inspeccionar si la complejidad del modelo aporta valor.
- Explicación de decisiones tabulares: las "principales razones" devueltas sirven para auditar por qué una fila concreta se clasifica como positiva.

## Benchmarks y rendimiento

Evaluación del 28 de diciembre de 2026 sobre splits oficiales de test de RelBench, con los mismos 3.000 registros etiquetados más recientes para todos los modelos.

Clasificación binaria (AUROC; 50 = azar, 100 = perfecto):

| Tarea | Filas de test | Heimdall | TabICLv2 | LightGBM | Lineal |
|---|---:|---:|---:|---:|---:|
| rel-f1/driver-dnf | 702 | **83,1** | 81,7 | 80,5 | 78,4 |
| rel-f1/driver-top3 | 726 | 90,9 | 90,3 | 89,2 | **91,8** |
| rel-event/user-ignore | 1.500 | **85,6** | 84,2 | 84,4 | 81,8 |
| rel-event/user-repeat | 246 | 78,7 | 77,0 | **80,1** | 77,7 |
| rel-avito/user-visits | 1.500 | **66,9** | 65,3 | 64,3 | 66,4 |
| rel-avito/user-clicks | 1.500 | **65,5** | 61,5 | 53,0 | 63,2 |
| rel-trial/study-outcome | 825 | 65,7 | 68,3 | **69,2** | 63,0 |
| **Media** | | **76,6** | 75,5 | 74,4 | 74,6 |

Predicción de importes/cantidades (error medio, menor es mejor):

| Tarea | Filas de test | Heimdall | TabICLv2 | LightGBM | Lineal | Guion constante |
|---|---:|---:|---:|---:|---:|---:|
| rel-f1/driver-position | 760 | 3,05 | 3,04 | **2,87** | 6,27 | 4,40 |
| rel-event/user-attendance | 1.500 | 0,319 | 0,307 | 0,274 | 0,342 | **0,268** |
| rel-avito/ad-ctr | 1.500 | 0,0352 | 0,0355 | **0,0350** | 0,0461 | 0,0424 |
| rel-trial/site-success | 1.500 | 0,452 | 0,455 | **0,447** | 0,451 | 0,464 |
| rel-trial/study-adverse | 1.500 | 48,6 | 48,0 | **47,4** | 237 | 59,7 |

Notas del autor: Heimdall obtiene la mejor puntuación en 4 de 7 tareas binarias y supera a LightGBM en la media binaria; sin embargo, LightGBM es mejor en las cinco tareas de importes. Los intervalos del 80 % contienen el valor real entre el 86 % y el 97 % de las veces, es decir, son más anchos de lo necesario. Estos resultados no son entradas del ranking oficial de RelBench: son puntuaciones de contexto pequeño y LightGBM no se ajustó por tarea. Los ejemplos de negocio incluidos en `benchmarks/` son datos simulados, no evidencia de precisión en esas industrias.

## Requisitos de hardware

- Ejecución en local sin GPU: el modelo está diseñado para ejecutarse en el propio ordenador sin tarjeta gráfica, según la model card.
- Tamaño de descarga de 270 MB y repo de 0,6 GB; el directorio `rtj_142m` se excluye en la descarga recomendada (`--exclude "rtj_142m/*"`).
- VRAM estimada: no disponible (no se publican cifras de VRAM ni requisitos de GPU concretos).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no se indica; la ejecución de referencia es en CPU.
- Opciones de despliegue: librería Python propia (`odin_heimdall`, clase `HeimdallModel`) y CLI (`python -m odin_heimdall.cli`). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Odin-Heimdall | 67,4 M | No disponible (hasta 3.000 filas etiquetadas en benchmarks) | Clasificación tabular relacional con in-context learning sobre TabICLv2 | Apache 2.0 | Hugging Face, ejecución local sin GPU |
| TabICLv2 | No disponible | No disponible | Modelo fundacional tabular con in-context learning (base de Heimdall) | Open source | GitHub (soda-inria/tabicl), citado en la model card |
| LightGBM | No aplica (gradient boosting) | No aplica | Gradient boosting tabular, requiere entrenamiento y ajuste | Open source (MIT, no indicado en la ficha) | Bibliotecas estándar de ML |
| Modelo lineal | No aplica | No aplica | Regresión logística/lineal como línea base | No aplica | No aplica |

En rendimiento medio de clasificación binaria en los 12 tests de RelBench, Heimdall (76,6) supera ligeramente a TabICLv2 (75,5), LightGBM (74,4) y lineal (74,6). En predicción de importes, LightGBM supera a Heimdall en las cinco tareas. El autor recomienda LightGBM para importes.

## Limitaciones y advertencias

- Para predecir importes o cantidades, LightGBM tuvo menor error en las cinco tareas evaluadas; el autor recomienda explícitamente usar LightGBM para esa clase de problemas.
- Los intervalos de confianza del 80 % son demasiado anchos (cobertura real del 86–97 %), lo que refleja menor precisión en la estimación de incertidumbre.
- Los ejemplos de negocio (crédito, mantenimiento, cadena de suministro, retail, software, salud) son datos simulados por generadores que también se usaron en entrenamiento; no deben tomarse como evidencia de precisión en esas industrias.
- Los benchmarks publicados son de contexto pequeño (3.000 filas etiquetadas, hasta 1.500 filas de test) y no equivalen a resultados del ranking de RelBench; el propio autor advierte que el modelo no siempre es el elegido por la herramienta de selección automática.
- No se dispone de datos sobre idiomas soportados, sesgos, alucinación o restricciones de producción; la tarea es numérica/tabular, no generativa de texto.
- El modelo está orientado a horizontes de cuantificación de dos opciones; con tres o más valores, debe fijarse `positive_label` para plantear una frente al resto.
- Restricción de licencia: Apache 2.0, permite uso comercial; no se indican restricciones adicionales.
- No hay datos de cuantización, VRAM ni latencia, lo que impide dimensionar un despliegue de alta concurrencia sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-heimdall
- Sitio del desarrollador: https://thewasserstoff.com
- Repositorio base TabICLv2: https://github.com/soda-inria/tabicl
- Benchmarks de RelBench: https://relbench.stanford.edu
- Archivo de resultados: `benchmarks/relbench_test.json` (en el repo de Hugging Face)
- Script de verificación: `benchmarks/run_relbench_test.py` (en el repo de Hugging Face)
- Resultado de búsqueda web sin relación con el modelo (NFTs, descartado): https://www.blog.brightcoding.dev/2025/01/15/non-fungible-tokens-nfts-in-2025-the-rise-of-utility-driven-nfts-and-fractionalized-ownership
