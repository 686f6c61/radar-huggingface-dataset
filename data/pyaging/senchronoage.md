# pyaging/senchronoage

## Resumen

senchronoage es un reloj epigenético de envejecimiento cronológico entrenado sobre datos de metilación de ADN en sangre completa humana. Lo desarrolla el equipo de pyaging (Kasamoto, Gibson, Moqri, Smith y Higgins-Chen) y se publicó junto con un artículo en *Aging Cell* en 2026. A diferencia de otros relojes epigenéticos, este modelo restringe su conjunto de CpGs a aquellas posiciones cuya dirección de cambio es concordante entre tres análisis independientes: senescencia in vitro, edad cronológica y mortalidad.

El modelo no es una red neuronal ni un transformer: es una regresión elastic net, el enfoque clásico y dominante en la construcción de relojes epigenéticos. Su relevancia actual radica en la interpretabilidad biológica: al filtrar CpGs por concordancia direccional entre senescencia, edad y mortalidad, el predictor intenta capturar señales de envejecimiento con respaldo mecanístico, no solo correlaciones espurias con la edad.

El modelo se distribuye como un artefacto de la librería pyaging, un ecosistema Python para el cálculo de relojes epigenéticos, y se invoca mediante una única llamada a `pya.pred.predict_age`. El tamaño del repositorio es de 0.0 GB (artefacto ligero de coeficientes), no dispone de pipeline declarado en Hugging Face y cuenta con 64 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión elastic net |
| Parametros totales | no disponible (coeficientes de regresión sobre CpGs seleccionados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: vector de valores beta de metilación) |
| Tipos de cuantizacion | no aplica (coeficientes en precisión nativa) |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | MIT (pesos sujetos a los términos de los autores originales) |
| Formato de pesos | artefacto pyaging (coeficientes de regresión; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es una regresión elastic net, un modelo lineal regularizado que combina penalizaciones L1 (lasso) y L2 (ridge). Este tipo de modelo opera sobre un vector de valores beta de metilación de ADN en posiciones CpG concretas y produce una predicción escalar de edad cronológica. No hay capas de atención, embeddings ni mecanismos de decodificación; la "inferencia" consiste en una combinación lineal de los valores beta seleccionados.

El rasgo distintivo del entrenamiento es la selección de features. El conjunto de CpGs se restringió a aquellas posiciones cuya dirección de cambio fue concordante en tres análisis: senescencia in vitro, asociación con edad cronológica y asociación con mortalidad. Este filtrado direccional busca eliminar CpGs que cambian con la edad pero no reflejan senescencia, o viceversa. La información proporcionada no detalla el número de CpGs finales, el tamaño de la cohorte de entrenamiento, el número de muestras ni los hiperparámetros de la elastic net. No se menciona uso de RLHF, DPO ni técnicas de aprendizaje profundo, lo cual es coherente con el tipo de modelo.

## Capacidades

- Predicción de edad cronológica a partir de datos de metilación de ADN en sangre completa humana.
- Selección de features con respaldo biológico: CpGs concordantes entre senescencia in vitro, edad y mortalidad.
- Integración nativa con el ecosistema pyaging mediante `pya.pred.predict_age`.
- Entrada: matriz de metilación (AnnData con valores beta) procesada por la librería pyaging.
- Salida: estimación escalar de edad cronológica por muestra.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni generación de texto.
- No dispone de modo thinking ni de decodificación especulativa.

## Casos de uso

- Investigación en envejecimiento biológico: estimar la edad cronológica de cohortes con datos de metilación de sangre completa y comparar la edad predicha con la edad real para calcular desviaciones asociadas a fenotipos de envejecimiento acelerado o decelerado.
- Estudios de senescencia celular: al estar entrenado sobre CpGs concordantes con senescencia in vitro, permite explorar si intervenciones senolíticas o senostáticas alteran la señal epigenética de senescencia en muestras de sangre.
- Análisis de mortalidad: la inclusión de CpGs asociados a mortalidad en el filtrado direccional hace que el modelo sea adecuado para estudios que relacionan edad epigenética y riesgo de mortalidad.
- Control de calidad en pipelines epigenéticos: servir como referencia de edad cronológica en cohortes longitudinales para detectar muestras mal procesadas o metadatos inconsistentes.
- Reproducibilidad metodológica: al ser una elastic net con features explícitas, los coeficientes son auditables y permiten replicar el análisis en nuevos conjuntos de datos sin infraestructura de GPU.
- Docencia y formación en bioinformática: ejemplo canónico de reloj epigenético lineal integrado en pyaging, útil para enseñar el flujo completo desde valores beta hasta predicción de edad.
- Comparación de relojes epigenéticos: incluirlo junto a otros relojes del catálogo pyaging para contrastar el efecto del filtrado direccional en la precisión de la predicción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de error (MAE, correlación de Pearson, RMSE) ni comparaciones cuantitativas con otros relojes epigenéticos.

## Requisitos de hardware

- VRAM: no aplica. El modelo es una regresión lineal; la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna. No requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y los coeficientes son un conjunto reducido de valores.
- Despliegue: mediante la librería pyaging en Python (`pya.pred.predict_age`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de una combinación lineal sobre un vector de CpGs, la latencia esperada es de milisegundos por muestra en CPU, aunque no se aporta una cifra oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Especie / tejido | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| senchronoage | Elastic net | Homo sapiens / sangre completa | Metilación de ADN | MIT (pesos con términos de autores) | Hugging Face (pyaging) |
| Relojes epigenéticos clásicos (p. ej. Horvath, Hannum) | Regresión penalizada | Homo sapiens / múltiples tejidos o sangre | Metilación de ADN | Sujeta a términos de cada autor | Distribuciones académicas y librerías como pyaging |
| Relojes de senescencia in vitro | Regresión penalizada | Cultivos celulares | Metilación de ADN | Sujeta a términos de cada autor | Publicaciones y catálogos de relojes |

La información proporcionada no incluye métricas de rendimiento de senchronoage ni de los modelos comparables, por lo que no es posible establecer una comparación cuantitativa. La diferencia conceptual principal es el filtrado direccional de CpGs por concordancia entre senescencia, edad y mortalidad, que no está documentado en los relojes clásicos citados.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado exclusivamente en sangre completa humana; su aplicación a otros tejidos no está validada y probablemente degrade la precisión.
- Alucinación: no aplica en el sentido generativo, pero existe riesgo de predicciones erróneas si los valores beta de entrada no han sido normalizados o procesados según el pipeline esperado por pyaging.
- Limitaciones de contexto e idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: el código de pyaging es MIT, pero los pesos conservan los términos de los autores originales; es necesario revisar la licencia de los pesos antes de un uso comercial.
- Caveat de producción: al ser una regresión lineal sobre CpGs seleccionados, es sensible a la deriva técnica entre plataformas de metilación (arrays 450K, EPIC, EPIC v2) y a diferencias en la normalización; no se documenta en la información disponible la compatibilidad con cada plataforma.
- Cohorte de entrenamiento no documentada: se desconoce el tamaño, la composición demográfica y la diversidad étnica de la cohorte, lo que impide evaluar sesgos poblacionales.
- Sin métricas publicadas: la ausencia de benchmarks en la model card dificulta la comparación objetiva con otros relojes epigenéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/senchronoage
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo de referencia: Kasamoto, K., Gibson, J., Moqri, M., Smith, R. & Higgins-Chen, A.T. DNA methylation signatures of cellular senescence are not reversed by senolytic treatment. *Aging Cell* 25, e70430 (2026). https://doi.org/10.1111/acel.70430
