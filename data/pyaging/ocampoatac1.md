# pyaging/ocampoatac1

## Resumen

ocampoatac1 es un reloj epigenético (aging clock) basado en accesibilidad de cromatina, publicado por el equipo de ATAC-clock y empaquetado para su uso dentro de la librería pyaging. No es un modelo de lenguaje ni una red neuronal profunda: es una tabla de coeficientes de regresión elastic net que predice la edad cronológica de una persona a partir de la accesibilidad de 228 regiones de cromatina abierta, seleccionadas de un conjunto de entrada de 80.400 picos. El modelo se aplica sobre datos de ATAC-seq de células mononucleares de sangre periférica (PBMC) en Homo sapiens.

La relevancia de esta ficha es acotada y conviene ser explícito: se trata de un artefacto científico reproducible (coeficientes publicados en 2023, artículo en GeroScience 2024) distribuido con licencia MIT para el empaquetado, pero cuyos pesos conservan los términos de los autores originales. No debe confundirse con un modelo generativo: no procesa texto, no tiene ventana de contexto en el sentido habitual y no soporta tool calling ni razonamiento multi-paso.

El repositorio es de tamaño 0.0 GB (solo coeficientes y metadatos), registra 32 descargas y 0 likes en el momento de la consulta, y su uso previsto es el cálculo de edad biológica estimada en estudios de envejecimiento dentro del ecosistema pyaging.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión elastic net (modelo lineal regularizado con penalización L1/L2) |
| Parámetros totales | 228 coeficientes de región más término de intercepción (no disponible el recuento exacto) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular de 228 regiones de cromatina) |
| Tipos de cuantización | No aplica (coeficientes en precisión nativa; no se documentan variantes) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje); especie: Homo sapiens |
| Licencia | MIT para el paquete; los pesos conservan los términos de los autores originales |
| Formato de pesos | Tabla de coeficientes consumida por la librería pyaging (no disponible el formato de fichero exacto) |

## Arquitectura y entrenamiento

El modelo es una regresión elastic net, es decir, una regresión lineal con regularización combinada L1 y L2, ajustada sobre una matriz de accesibilidad de cromatina derivada de ATAC-seq. La entrada original constaba de 80.400 regiones (picos), de las cuales el procedimiento de selección retuvo 228 regiones de cromatina abierta que constituyen la implementación final publicada del ATAC-clock. La variable objetivo es la edad cronológica y la muestra corresponde a células mononucleares de sangre periférica humanas.

No se dispone en la información proporcionada de detalles sobre el número de muestras de entrenamiento, la composición del cohorte, el esquema de validación ni el proceso de selección de hiperparámetros. Tampoco se documentan técnicas de aumento de datos, ajuste por lotes ni validación cruzada. La innovación metodológica no reside en la arquitectura (deliberadamente simple e interpretable) sino en el uso de accesibilidad de cromatina como modalidad para construir un reloj de envejecimiento, complementaria a los relojes de metilación de ADN.

## Capacidades

- Predicción de edad cronológica a partir de perfiles de accesibilidad de cromatina en PBMC humanos.
- Selección implícita de 228 regiones de cromatina abierta con valor predictivo, lo que permite reducir el coste de perfilar el genoma completo.
- Integración nativa con pyaging mediante `pya.pred.predict_age(adata, ["ocampoatac1"])` sobre objetos AnnData.
- Coeficientes publicados e inspeccionables, lo que facilita la auditoría y la reproducibilidad del cálculo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No procesa visión, audio ni texto.

## Casos de uso

- Estudios de envejecimiento en cohortes humanas: aplicar el reloj sobre datos de ATAC-seq de PBMC para obtener una estimación de edad biológica y compararla con la edad cronológica en análisis de envejecimiento acelerado o decelerado.
- Investigación sobre biomarcadores de cromatina: usar las 228 regiones seleccionadas como firma reducida en nuevos experimentos, abaratando la secuenciación frente al panel completo de 80.400 picos.
- Reproducción de resultados publicados: replicar el ATAC-clock de Morandini et al. (2024) dentro de un pipeline de análisis ya basado en pyaging, sin reimplementar los coeficientes.
- Análisis secundario de datos públicos: aplicar el modelo a matrices de accesibilidad ya depositadas en repositorios, siempre que correspondan a PBMC humanos y a las regiones requeridas.
- Comparación entre modalidades de relojes: contrastar predicciones de este reloj de cromatina con relojes de metilación disponibles en el catálogo de pyaging sobre muestras emparejadas.
- Docencia y formación metodológica: ilustrar el flujo completo de un reloj molecular (selección de features, ajuste elastic net, evaluación de error) con un modelo pequeño y auditable.
- Control de calidad en biobancos: usar la desviación entre edad predicha y edad cronológica como señal exploratoria en la caracterización de muestras, con las cautelas propias de un modelo no validado para uso clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de error (MAE, RMSE ni correlación) ni comparaciones numéricas con otros relojes; el artículo de GeroScience referenciado podría contenerlas, pero no forman parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo es una tabla de 228 coeficientes aplicada mediante operaciones matriciales, ejecutable en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente; una GPU solo aportaría ventajas si el cuello de botella está en el preprocesado de los datos de ATAC-seq.
- Cabe en cualquier GPU de consumo, incluida una RTX 3060 o inferior, e incluso en entornos sin GPU.
- Opciones de despliegue: la vía prevista es la librería pyaging sobre AnnData en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza lineal del cálculo, se espera que sean despreciables frente al coste de generar la matriz de accesibilidad.

## Comparativa con modelos similares

| Modelo | Modalidad | Tipo | Nº de features | Especie/tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ocampoatac1 | Accesibilidad de cromatina (ATAC-seq) | Elastic net | 228 | Homo sapiens / PBMC | MIT (paquete); pesos con términos de los autores | Hugging Face, vía pyaging |
| Relojes de metilación de ADN (familia Horvath, Hannum y derivados) | Metilación de ADN | Regresión regularizada y variantes | Cientos a miles de CpGs | Homo sapiens / múltiples tejidos | Variable según implementación | Implementaciones en pyaging y otras librerías |
| Relojes transcriptómicos | Expresión génica | Modelos lineales y de machine learning | Variable | Homo sapiens / tejido específico | Variable | Repositorios académicos |

No se dispone de datos numéricos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación anterior es estructural (modalidad, tipo de modelo, número de features y licencia), no de precisión.

## Limitaciones y advertencias

- Modelo específico de especie y tejido: validado para Homo sapiens y células mononucleares de sangre periférica; su aplicación a otros tejidos u organismos no está respaldada por la documentación.
- Dependencia estricta del conjunto de 228 regiones: si los datos de entrada no cubren esas regiones o usan otra anotación genómica, las predicciones no son válidas.
- Naturaleza lineal: un elastic net no captura interacciones no lineales entre regiones, lo que limita su techo predictivo frente a enfoques más complejos.
- Ausencia de métricas publicadas en la model card: no se documentan MAE, RMSE ni correlación, lo que impide evaluar su precisión sin acudir al artículo original.
- Riesgo de sobreajuste a la cohorte de entrenamiento no cuantificado en la información disponible; la transferibilidad a poblaciones distintas no está documentada.
- Sesgos poblacionales desconocidos: no se especifica la composición demográfica del conjunto de entrenamiento, por lo que no puede descartarse un sesgo por edad, sexo o ancestría.
- Licencia: el paquete es MIT, pero los pesos conservan los términos de los autores originales; antes de un uso comercial debe verificarse la licencia de los coeficientes originales.
- No apto para uso clínico ni diagnóstico: es una herramienta de investigación sobre envejecimiento, no un dispositivo médico.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Repositorio con actividad mínima (32 descargas, 0 likes): no hay evidencia de mantenimiento comunitario ni de soporte más allá del propio proyecto pyaging.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/ocampoatac1
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Artículo de referencia: Morandini, F., Rechsteiner, C., Perez, K., et al. «ATAC-clock: An aging clock based on chromatin accessibility». GeroScience 46(2), 1789-1806 (2024). https://doi.org/10.1007/s11357-023-00986-0
