# scvi-tools/test-scvi-minified

## Resumen

ScVI (single-cell Variational Inference) es un modelo probabilístico de inferencia variacional diseñado para datos de secuenciación de ARN de célula única (scRNA-seq). Lo desarrolla el equipo de scvi-tools (Berkeley AI Research y colaboradores), y su objetivo es aprender una representación latente de baja dimensión de las células, integrar lotes técnicos (batch correction) e imputar los ceros que aparecen por dropout en los datos de expresión génica. La ficha que nos ocupa, `scvi-tools/test-scvi-minified`, es una instancia de prueba entrenada sobre datos sintéticos IID y publicada con datos "minificados" (un subconjunto de 400 células y 100 genes), pensada fundamentalmente para validar el pipeline de scvi-hub y el flujo de carga de modelos.

Arquitectónicamente es una red neuronal variacional (VAE) con un codificador y un decodificador de una sola capa oculta de 128 unidades, un espacio latente de 10 dimensiones y una verosimilitud de tipo zero-inflated negative binomial (ZINB) por gen. No es un modelo de lenguaje ni un transformer: es un modelo estadístico específico de genómica, y su relevancia actual radica en que estandariza cómo se empaquetan, comparten y reutilizan modelos preentrenados de célula única para tareas de integración, clustering y análisis diferencial.

Este repositorio concreto tiene 0 descargas y 0 likes, y su model card indica explícitamente que no se han proporcionado métricas de rendimiento ni URL de datos de entrenamiento. Debe tratarse, por tanto, como un artefacto de test y no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para scRNA-seq, codificador/decodificador denso |
| Parámetros totales | no disponible (configuración: n_hidden=128, n_latent=10, n_layers=1) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de secuencia; entrada = matriz de expresión células x genes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (empaquetado propio de scvi-tools; repo de 0,5 GB) |

Parámetros adicionales de configuración del modelo: `dropout_rate=0.1`, `dispersion=gene`, `gene_likelihood=zinb`, `use_observed_lib_size=true`, `latent_distribution=normal`. Datos de setup: `n_batch=1`, `n_cells=400`, `n_labels=1`, `n_vars=100`, `n_latent_qzm=10`, `n_latent_qzv=10`.

## Arquitectura y entrenamiento

El modelo sigue la formulación original de scVI: un autoencoder variacional en el que el codificador toma la matriz de expresión génica (células x genes) y produce los parámetros de una distribución normal en un espacio latente de 10 dimensiones; el decodificador reconstruye la expresión a partir de ese vector latente y del tamaño de librería observado. La verosimilitud de reconstrucción es una binomial negativa inflada en ceros (ZINB) con dispersión específica por gen, lo que modela explícitamente el exceso de ceros típico de los datos de célula única. La integración de lotes se realiza condicionando el decodificador en la variable de lote, de modo que el espacio latente queda libre de variación técnica.

En este caso concreto, el modelo se entrenó sobre datos sintéticos IID (no hay URL de datos de entrenamiento ni código de entrenamiento proporcionados por el uploader). No se especifica el número de tokens, la composición del dataset, ni si hubo pasos de ajuste fino adicionales. La innovación técnica relevante del ecosistema scVI (no exclusiva de esta instancia) es la separación entre el espacio latente biológico y los efectos técnicos, junto con la posibilidad de reutilizar el modelo para fine-tuning mediante el framework Arches/ScArches.

## Capacidades

- Aprendizaje de un espacio latente de baja dimensión (10 dimensiones) a partir de matrices de expresión génica.
- Integración de lotes técnicos (batch correction) condicionando el decodificador en la etiqueta de lote.
- Imputación de dropouts mediante la verosimilitud ZINB.
- Generación de expresión sintética a partir del espacio latente (con las cautelas indicadas en la model card).
- Análisis diferencial de expresión entre tipos celulares o clusters.
- Visualización y clustering sobre la representación latente aprendida.
- Fine-tuning sobre nuevos datos mediante el framework Arches.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Integración de lotes en experimentos de scRNA-seq: el modelo condiciona la reconstrucción en la variable de lote, de modo que el espacio latente resultante puede usarse para comparar células de distintos experimentos sin que el efecto técnico domine la estructura.
- Clustering y anotación celular: la representación latente de 10 dimensiones sirve como entrada a algoritmos de clustering (Leiden, Louvain) para identificar poblaciones celulares.
- Análisis de expresión diferencial: la model card describe métricas específicas (F1, correlación de log-fold-changes, AUPRC) para evaluar el análisis diferencial entre tipos celulares.
- Visualización exploratoria: proyección del espacio latente para inspeccionar la estructura de los datos antes de análisis más costosos.
- Imputación de expresión génica: reconstrucción de valores de expresión para genes con dropouts, útil en análisis posteriores que requieran matrices densas.
- Fine-tuning con ScArches: adaptación del modelo preentrenado a nuevos datasets mediante el tutorial de Arches, reduciendo el coste de entrenamiento desde cero.
- Validación de pipelines de scvi-hub: al ser un modelo de test con datos minificados, sirve para verificar el flujo de carga, registro de AnnData y empaquetado de modelos antes de desplegar modelos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Not provided by uploader" para las métricas de coeficiente de variación (cell-wise y gene-wise) y para las métricas de expresión diferencial (F1, Pearson, Spearman, AUPRC). El umbral de referencia que sí menciona la card es que, por debajo de una correlación de Pearson al cuadrado de 0,4 en el coeficiente de variación cell-wise, no se recomienda usar los datos generados para análisis posteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 400 células, 100 genes y una red de una capa de 128 unidades, el modelo es extremadamente pequeño y cabe con holgura en cualquier GPU consumer, e incluso podría ejecutarse en CPU.
- GPU recomendadas: no aplica una recomendación específica; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente para esta instancia. Para modelos scVI a escala real (miles de genes, cientos de miles de células) se recomienda una GPU con al menos 16-24 GB.
- ¿Cabe en consumer GPU? Sí, con margen amplio.
- Opciones de despliegue: la librería scvi-tools (Python) es la vía natural; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Espacio latente | Licencia | Disponibilidad |
|---|---|---|---|---|
| scVI (esta instancia) | VAE con ZINB | 10 dims | cc-by-4.0 | Hugging Face (test) |
| scANVI | VAE con etiquetas | configurable | cc-by-4.0 (ecosistema scvi-tools) | scvi-tools |
| TotalVI | VAE multimodal (ARN + proteína) | configurable | cc-by-4.0 (ecosistema scvi-tools) | scvi-tools |
| Harmony | Integración por corrección lineal | no aplica | open source | CRAN/Bioconductor |

La comparación con alternativas del ecosistema scvi-tools (scANVI, TotalVI) es pertinente porque comparten infraestructura y formato de empaquetado; Harmony es una alternativa no neuronal para integración de lotes. No se dispone de datos de rendimiento comparativo para esta instancia concreta.

## Limitaciones y advertencias

- Modelo de prueba: entrenado sobre datos sintéticos IID con solo 400 células y 100 genes; no debe usarse para inferencia biológica real.
- Sin métricas de calidad publicadas: la model card no aporta coeficientes de variación ni métricas de expresión diferencial, por lo que no es posible evaluar su fidelidad.
- Sin datos ni código de entrenamiento: no se puede replicar ni auditar el proceso de entrenamiento.
- Riesgo de sobreajuste y de generalización nula fuera del dataset sintético.
- La integración de lotes no es verificable con `n_batch=1` (un único lote en los datos de resumen).
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones del ecosistema scvi-tools para modelos derivados.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de categoría.
- Para producción, usar modelos scVI entrenados con datos reales y validados con las métricas que describe la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scvi-tools/test-scvi-minified
- Guía de usuario de scVI: https://docs.scvi-tools.org/en/stable/user_guide/models/scvi.html
- Manuscrito original de scVI: https://www.nature.com/articles/s41592-018-0229-2
- Manuscrito de scvi-hub: https://www.biorxiv.org/content/10.1101/2024.03.01.582887v2
- Tutorial de Arches/ScArches: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/scarches_scvi_tools.html
