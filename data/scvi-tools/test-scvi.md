# scvi-tools/test-scvi

## Resumen

scVI (single-cell Variational Inference) es un modelo de inferencia variacional desarrollado por el equipo de scvi-tools (Yosef Lab, actualmente en la Universidad de California en Berkeley y el Chan Zuckerberg Biohub) para el análisis de datos de secuenciación de ARN de célula única (scRNA-seq). El modelo aprende una representación latente de baja dimensionalidad de la expresión génica, integra lotes tecnicos (batch correction) e imputa los valores perdidos (dropouts) que son endemicos en este tipo de datos. La ficha corresponde al repositorio `scvi-tools/test-scvi`, un modelo de prueba entrenado sobre datos sinteticos IID con 400 celulas y 100 genes, publicado con fines de validacion de la infraestructura de scvi-hub.

A diferencia de los modelos de lenguaje, scVI no procesa texto: su entrada es una matriz de expresion genica con celulas en filas y genes en columnas. La arquitectura es una red neuronal variacional (VAE) con una capa oculta de 128 unidades, un espacio latente de 10 dimensiones y una verosimilitud de expresion zero-inflated negative binomial (ZINB) con dispersion por gen. El modelo es relevante para la comunidad bioinformatica porque establece el estandar de facto para la integracion de datos de celula unica y sirve como base para tecnicas posteriores como scANVI o totalVI.

Este repositorio concreto es un artefacto de prueba, no un modelo listo para produccion: los propios metricos publicados en la model card muestran correlaciones de Pearson negativas o cercanas a cero en la preservacion de la variacion celular y genica, lo que indica que el modelo no captura estructura biologica real. Debe interpretarse como una plantilla de referencia para validar el formato de publicacion de scvi-hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (variational autoencoder) con encoder y decoder de una capa oculta |
| Parametros totales | no disponible (depende del numero de genes; red de 128 unidades ocultas y 10 latentes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la entrada es una matriz de expresion por celula) |
| Tipos de cuantizacion | no disponible (pesos en precision estandar de PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (artefacto de scvi-tools; repositorio de 1,1 GB) |

Parametros de configuracion del modelo (extraidos de la model card):

| Parametro | Valor |
|---|---|
| n_hidden | 128 |
| n_latent | 10 |
| n_layers | 1 |
| dropout_rate | 0.1 |
| dispersion | gene |
| gene_likelihood | zinb |
| use_observed_lib_size | true |
| latent_distribution | normal |

Estadisticas del conjunto de datos de entrenamiento:

| Metrica | Valor |
|---|---|
| n_cells | 400 |
| n_vars (genes) | 100 |
| n_batch | 1 |
| n_labels | 1 |
| Covariables categoricas extra | 0 |
| Covariables continuas extra | 0 |
| Datos minimizados | false |

## Arquitectura y entrenamiento

scVI implementa un autoencoder variacional condicionado por el tamano de libreria (library size) observado de cada celula. El encoder transforma la expresion genica normalizada en los parametros de una distribucion normal de 10 dimensiones; el decoder reconstruye la expresion a partir de muestras del espacio latente y del factor de tamano, modelando la verosimilitud con una distribucion zero-inflated negative binomial con dispersion especifica por gen. Esta eleccion de verosimilitud es adecuada para datos de scRNA-seq, caracterizados por conteos dispersos, sobredispersion y exceso de ceros. El entrenamiento se realiza maximizando la evidencia inferior (ELBO) mediante inferencia variacional.

El modelo de este repositorio se entreno sobre datos sinteticos IID (400 celulas, 100 genes, un unico lote y una unica etiqueta) generados para pruebas internas. No se proporciona informacion sobre el numero de tokens, epocas, composicion del dataset ni si se aplicaron tecnicas de refinamiento posteriores; la model card indica explicitamente que la URL de datos de entrenamiento y la URL del codigo de entrenamiento no fueron facilitadas por el autor. No hay innovaciones destacables mas alla del propio marco scVI; la utilidad practica del repositorio es servir como ejemplo reproducible del formato de publicacion en scvi-hub.

## Capacidades

- Aprendizaje de un espacio latente de baja dimensionalidad (10 dimensiones) a partir de matrices de expresion genica de celula unica.
- Integracion de lotes tecnicos (batch correction) mediante el condicionamiento del modelo en la variable de lote.
- Imputacion de valores de expresion perdidos (dropouts) a traves del decoder generativo.
- Generacion de expresiones sinteticas de celulas para analisis posteriores (con las cautelas que indican los propios metricos del modelo).
- Analisis de expresion diferencial entre tipos celulares o clusters mediante pruebas de Wilcoxon sobre los datos generados.
- Visualizacion y clustering sobre la representacion latente aprendida.
- Ajuste fino (fine-tuning) sobre nuevos datos mediante el marco Arches de scvi-tools.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Validacion de infraestructura de scvi-hub: el modelo sirve como plantilla para comprobar que el pipeline de publicacion, descarga y carga de modelos de scvi-tools funciona correctamente antes de subir modelos reales.
- Docencia y formacion: permite reproducir el flujo completo de entrenamiento, evaluacion y analisis de un modelo scVI con datos sinteticos de pequeno tamano (400 celulas, 100 genes), sin necesidad de acceso a datos biologicos reales.
- Pruebas de integracion en pipelines bioinformaticos: util para verificar que los scripts de preprocesado, normalizacion y carga de AnnData (version 0.14.0) son compatibles con la version 1.5.3 de scvi-tools.
- Desarrollo de herramientas downstream: los desarrolladores pueden usar el espacio latente de 10 dimensiones para probar algoritmos de clustering o visualizacion (UMAP, t-SNE) sin depender de datos sensibles.
- Referencia de configuracion: los hiperparametros publicados (n_hidden=128, n_latent=10, zinb, dispersion por gen) sirven como punto de partida documentado para ajustar modelos scVI en nuevos conjuntos de datos.
- Base para fine-tuning con Arches: el modelo puede adaptarse a nuevos datos mediante el tutorial de Arches, lo que permite experimentar con transferencia de aprendizaje en el contexto de scRNA-seq.

## Benchmarks y rendimiento

La model card publica metricos de evaluacion del propio modelo. Los valores negativos o proximos a cero en las correlaciones indican que este modelo de prueba no preserva la estructura biologica, tal y como cabe esperar de un entrenamiento sobre datos sinteticos IID.

Coeficiente de variacion por celula:

| Metrica | Entrenamiento | Validacion |
|---|---|---|
| Error absoluto medio | 1,01 | 1,01 |
| Correlacion de Pearson | 0,12 | -0,20 |
| Correlacion de Spearman | 0,08 | -0,11 |
| R² | -13,11 | -23,55 |

Coeficiente de variacion por gen:

| Metrica | Entrenamiento |
|---|---|
| Error absoluto medio | 1,07 |
| Correlacion de Pearson | -0,10 |
| Correlacion de Spearman | 0,03 |
| R² | -2,08 |

Expresion diferencial (resumen de los 11 indices publicados):

| Metrica | Rango observado |
|---|---|
| gene_f1 | 0,00 - 0,30 |
| lfc_mae | 0,85 - 1,55 |
| lfc_pearson | -0,18 - 0,05 |
| lfc_spearman | -0,18 - 0,06 |
| roc_auc | 0,44 - 0,57 |
| pr_auc | 0,15 - 0,33 |
| n_cells por indice | 17 - 52 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 100 genes y una red de 128 unidades ocultas, el modelo cabe holgadamente en cualquier GPU consumer; el repositorio de 1,1 GB incluye los datos completos de entrenamiento, no solo los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060 o superior es mas que adecuada. Tambien funciona en CPU para inferencia sobre conjuntos pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: la libreria nativa es scvi-tools (Python, sobre PyTorch); no aplican vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje. El modelo se carga con `scvi.model.SCVI.load()` y se integra en flujos de trabajo con AnnData.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de este tamano la inferencia es del orden de milisegundos por celula en GPU y de decenas de milisegundos en CPU, aunque no se han publicado mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scVI (este repositorio) | VAE para scRNA-seq | red de 128 ocultas, 10 latentes | matriz de 400 celulas x 100 genes | CC-BY-4.0 | Hugging Face (scvi-tools/test-scvi) |
| scANVI | VAE semisupervisado para scRNA-seq | configurable | matriz de expresion + etiquetas | BSD-3-Clause (scvi-tools) | via scvi-tools |
| totalVI | VAE multimodal para CITE-seq | configurable | ARN + proteinas | BSD-3-Clause (scvi-tools) | via scvi-tools |
| scArches | marco de transferencia | depende del modelo base | matriz de expresion | BSD-3-Clause (scvi-tools) | via scvi-tools |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de prueba: entrenado sobre datos sinteticos IID con solo 400 celulas y 100 genes; no debe usarse para analisis biologico real.
- Metricos pobres: las correlaciones de Pearson y Spearman en la preservacion de la variacion celular son negativas o cercanas a cero, y el R² es fuertemente negativo (-13,11 en entrenamiento, -23,55 en validacion). La propia model card recomienda no usar los datos generados para analisis downstream cuando el R² de Pearson es inferior a 0,4.
- Expresion diferencial debil: los F1 por gen oscilan entre 0,00 y 0,30, y los ROC-AUC entre 0,44 y 0,57, proximos al azar.
- Sin datos de entrenamiento ni codigo de entrenamiento publicados por el autor, lo que impide replicar el proceso.
- Sesgos conocidos: no documentados; al ser datos sinteticos, no reflejan sesgos biologicos ni tecnicos reales.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de generar expresiones genicas plausibles pero incorrectas si se usa fuera de su dominio previsto.
- Limitaciones de contexto e idioma: no aplica; el modelo no procesa texto.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el caracter de prueba del modelo desaconseja cualquier uso en produccion.
- Caveat importante: para produccion, usar modelos scVI entrenados sobre datos reales y publicados por el equipo de scvi-tools o por grupos de investigacion con datos verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/scvi-tools/test-scvi
- Guia de usuario de scVI: https://docs.scvi-tools.org/en/stable/user_guide/models/scvi.html
- Articulo original de scVI (Nature Methods, 2018): https://www.nature.com/articles/s41592-018-0229-2
- Articulo de scvi-hub (bioRxiv, 2024): https://www.biorxiv.org/content/10.1101/2024.03.01.582887v2
- Tutorial de Arches para fine-tuning: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/scarches_scvi_tools.html
