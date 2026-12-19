# qiongli0705/cfREF

## Resumen

cfREF es un clasificador de ADN libre circulante (cfDNA) basado en fragmentómica, desarrollado por el usuario qiongli0705, que aborda un problema concreto: los clasificadores entrenados en una cohorte mantienen su capacidad de ranking (AUC) al aplicarse a una cohorte nueva, pero el umbral de decisión derivado de la cohorte de origen produce demasiados falsos positivos o demasiados cánceres no detectados. cfREF resuelve esto condicionando cada predicción a un pequeño conjunto de muestras de referencia no cancerosas de la cohorte objetivo, sin actualizar los parámetros de la red.

El modelo es una red neuronal de tipo perceptrón multicapa que codifica la consulta y los controles de referencia con un MLP compartido, y cuya cabeza de predicción recibe el embedding de la consulta, su diferencia respecto a la media de los embeddings de referencia y esa misma diferencia escalada por la desviación estándar de referencia. El paquete se distribuye como librería Python instalable (`cfref`) con estimador `CFREF`, flujo de evaluación `nested_lopo` y scripts de análisis. La versión 0.2.2 acompaña al manuscrito "cfREF: a reference-conditioned neural network for cross-cohort cancer detection using cell-free DNA fragmentomics".

La relevancia actual radica en que la adaptación de umbrales entre cohortes es un cuello de botella práctico en detección temprana de cáncer con biopsia líquida, y cfREF ofrece una alternativa medible frente a recalibración por cuantiles y estandarización por momentos, con validación emparejada leave-one-cohort-out sobre 361 muestras de plasma de cuatro cohortes publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de perceptrón multicapa (MLP) compartido con cabeza de predicción condicionada por referencias; dimensión oculta 128, dimensión de embedding 48 |
| Parametros totales | No disponible (no se publica el recuento de parámetros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; las entradas son matrices de muestras por características, con matrices de recuento de fragmentos de 5 Mb) |
| Tipos de cuantizacion | No disponible (no procede para este tipo de modelo) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Formato propietario del estimador `.cfref` (guardado y carga mediante `CFREF.save` / `CFREF.load`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

cfREF es una red neuronal de tipo MLP con codificación compartida entre la muestra consulta y el conjunto de controles de referencia de la cohorte objetivo. La cabeza de predicción recibe tres entradas: el embedding de la consulta `e`, la diferencia respecto a la media de los embeddings de referencia `e − μR`, y esa misma diferencia normalizada por la desviación estándar de referencia `(e − μR)/σR`. De este modo, el conjunto de referencias condiciona cada predicción en inferencia sin ningún ajuste de parámetros. La salida es un logit sin calibrar que se compara con un umbral estimado a partir de controles de la cohorte de origen.

El entrenamiento utiliza episodios por cohorte de origen en los que se muestrean controles de referencia y consultas disjuntas de la misma cohorte. La configuración por defecto es entropía cruzada binaria con logits, optimizador AdamW con tasa de aprendizaje 0,001 y decaimiento de peso 0,0001, 3.000 episodios, lotes de consulta de hasta 32 muestras, dimensión oculta 128 y dimensión de embedding 48. En la evaluación anidada, la capacidad de la red se selecciona mediante particiones internas de las cohortes de origen. La construcción por defecto del umbral requiere al menos una cohorte de origen con 23 muestras no cancerosas.

La evaluación del manuscrito empleó 361 muestras de plasma de cuatro cohortes publicadas (Cristiano, Jiang, Snyder y Sun) obtenidas a través de FinaleDB, con diez semillas y 60 extracciones de referencia por tamaño de conjunto de referencia. Se compararon cinco estrategias de decisión sobre las mismas muestras de consulta: regresión logística (LR) con umbral fijo de origen, LR con recalibración por cuantiles, LR con estandarización de momentos a nivel de puntuación, LR con estandarización de momentos a nivel de característica y cfREF.

## Capacidades

- Clasificación binaria tabular de muestras de cfDNA (cáncer frente a no cáncer) a partir de matrices de recuento de fragmentos por bins de 5 Mb.
- Adaptación al dominio de la cohorte objetivo mediante condicionamiento por referencias no cancerosas, sin reentrenamiento de parámetros.
- Evaluación emparejada leave-one-cohort-out anidada (`nested_lopo`) para comparar estrategias de adaptación sobre las mismas consultas.
- Serialización del estimador entrenado (guardado y carga del modelo con su escalado ajustado en origen).
- Funciona en CPU; no requiere GPU.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es un modelo estrictamente tabular de clasificación.

## Casos de uso

- Detección temprana de cáncer en biopsia líquida multicéntrica: el modelo permite aplicar un clasificador entrenado en una cohorte a un hospital o estudio nuevo disponiendo solo de un puñado de muestras de control no cancerosas de ese centro, evitando el desplome de especificidad que provoca el umbral de origen.
- Validación externa de clasificadores fragmentómicos: el flujo `nested_lopo` permite medir de forma emparejada cómo se comportan cinco reglas de decisión distintas sobre las mismas consultas, lo que resulta útil para decidir qué estrategia de adaptación adoptar antes de desplegar un modelo.
- Monitorización de poblaciones con controles benignos: en la cohorte Jiang, cfREF alcanzó una especificidad de 0,916 en cirrosis y 0,949 en hepatitis B, por lo que es adecuado en entornos donde los controles presentan patología hepática benigna que confunde a clasificadores con umbral fijo.
- Investigación en fragmentómica: el paquete incluye las matrices de recuento de fragmentos de 5 Mb y los metadatos de muestra usados en el manuscrito, lo que permite reproducir figuras y tablas suplementarias y reutilizar los datos para nuevos métodos.
- Selección de estrategia de adaptación en nuevos estudios: dado que cada estrategia muestra fortalezas distintas (LR con mejor ranking en Cristiano, estandarización por momentos con mayor especificidad entre las estrategias de referencia en esa cohorte, cfREF con el punto de operación más estable), el software sirve para cuantificar estos compromisos antes de fijar una regla de decisión.
- Análisis de ablación del valor de las referencias objetivo: sustituir las referencias de la cohorte objetivo por controles de la cohorte de origen reduce la especificidad de cfREF en todos los objetivos, lo que permite aislar la contribución de la información de referencia en un estudio propio.
- Integración en pipelines de análisis bioinformático: al ser una librería Python instalable con dependencias estándar (NumPy, pandas, scikit-learn, PyTorch) y ejecución en CPU, puede incorporarse como paso de clasificación en flujos existentes de procesamiento de cfDNA.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a métricas de clasificación sobre las cohortes evaluadas, no a benchmarks de propósito general:

| Metrica | cfREF | LR (umbral de origen) | Otras estrategias |
|---|---|---|---|
| AUC externo (rango entre cohortes objetivo) | No disponible de forma agregada | 0,690 a 1,000 | No disponible |
| Especificidad con umbral de origen (objetivo 95%) | No aplica | 0,333 a 1,000 | No disponible |
| Rango interdecílico (p10-p90) de especificidad por extracción, Cristiano y Jiang con 5 controles | 0,13 | No disponible | 0,37 (recalibración por cuantiles), 0,35 (otra estrategia de cuantiles) |
| Especificidad en cirrosis (cohorte Jiang) | 0,916 | No disponible | No disponible |
| Especificidad en hepatitis B (cohorte Jiang) | 0,949 | No disponible | No disponible |
| AUC en Jiang (muestras adicionales) | 0,831 | 0,653 | No disponible |

La estabilidad del punto de operación de cfREF se reprodujo en 173 muestras adicionales de FinaleDB y en un conjunto curado con una muestra naive a tratamiento por participante. En Cristiano, cuyos controles eran individuos sanos, la puntuación de LR dio el mejor ranking y la LR con estandarización de momentos de la cohorte objetivo logró la mayor especificidad entre las estrategias con referencias objetivo.

## Requisitos de hardware

- VRAM: no aplica; el estimador se ejecuta en CPU según la documentación del repositorio.
- GPU recomendadas: no se requiere GPU; no se documentan GPU específicas.
- GPU de consumo: no procede.
- Despliegue: instalación mediante `python -m pip install .` desde la raíz del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Dependencias: Python 3.10 o superior, NumPy 1.23 o superior, pandas 1.5 o superior, scikit-learn 1.2 o superior y PyTorch 2.0 o superior.
- Latencia y throughput: no disponibles. El entrenamiento por defecto ejecuta 3.000 episodios con lotes de consulta de hasta 32 muestras y dimensión oculta 128, lo que sugiere una carga computacional moderada en CPU, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cfREF | MLP condicionado por referencias para clasificación tabular de cfDNA | No disponible | No aplica | Especificidad estable (rango p10-p90 de 0,13 con 5 controles); AUC 0,831 en Jiang | MIT | Repositorio Hugging Face y archivo Zenodo |
| LR con umbral de origen | Regresión logística con umbral fijo | No disponible | No aplica | AUC externo 0,690-1,000; especificidad 0,333-1,000 con umbral al 95% | No disponible | Implementada en el mismo paquete |
| LR con recalibración por cuantiles | Regresión logística con umbral recalibrado | No disponible | No aplica | Rango p10-p90 de especificidad de 0,37 en Cristiano y Jiang | No disponible | Implementada en el mismo paquete |
| LR con estandarización de momentos | Regresión logística con estandarización por características | No disponible | No aplica | Mayor especificidad entre las estrategias de referencia en Cristiano | No disponible | Implementada en el mismo paquete |

No se dispone de comparación con otros modelos externos de detección de cáncer basada en fragmentómica en la información proporcionada.

## Limitaciones y advertencias

- El umbral por defecto requiere al menos una cohorte de origen con 23 muestras no cancerosas; con menos muestras no puede construirse el umbral.
- Las muestras de referencia de la cohorte objetivo deben mantenerse fuera de las consultas de evaluación; mezclarlas invalida la estimación de rendimiento.
- El estimador almacena su escalado ajustado en origen, por lo que las entradas de predicción deben suministrarse sin escalar.
- La salida es un logit sin calibrar; la interpretación como probabilidad no está garantizada.
- La adaptación depende de la disponibilidad de controles no cancerosos de la cohorte objetivo; sustituirlos por controles de origen reduce la especificidad en todos los objetivos evaluados.
- El rendimiento varía según la naturaleza de los controles: en cohortes con controles sanos (Cristiano) la regresión logística ofreció mejor ranking, mientras que cfREF destacó en cohortes con controles con patología benigna (Jiang).
- La evaluación se limita a 361 muestras de plasma de cuatro cohortes publicadas más 173 muestras adicionales; no se documenta validación prospectiva ni en poblaciones clínicas independientes.
- No se publican datos de sesgo, robustez frente a lotes de secuenciación distintos ni comportamiento en poblaciones no representadas en las cohortes de entrenamiento.
- La licencia MIT permite uso comercial y modificación, pero no se documentan garantías clínicas ni aprobaciones regulatorias; el modelo no debe usarse como herramienta diagnóstica sin validación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repositorio se indica como 0.0 GB, lo que puede reflejar que los datos de análisis no están incluidos en el repositorio de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/qiongli0705/cfREF
- Archivo Zenodo de la versión 0.2.2: https://doi.org/10.5281/zenodo.24960383
- Manuscrito de referencia: "cfREF: a reference-conditioned neural network for cross-cohort cancer detection using cell-free DNA fragmentomics" (citado en la model card; no se proporciona URL directa)
- FinaleDB (fuente de las cohortes de cfDNA): mencionado en la model card; no se proporciona URL directa
