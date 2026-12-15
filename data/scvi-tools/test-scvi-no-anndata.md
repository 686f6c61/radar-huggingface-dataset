# scvi-tools/test-scvi-no-anndata

## Resumen

scVI (single-cell Variational Inference) es un modelo de inferencia variacional para datos de RNA-seq de celula unica que aprende una representacion latente de baja dimension, integra lotes tecnicos e imputa ceros tecnicos (dropouts). Lo desarrolla el proyecto scvi-tools (Yosef Lab, Universidad de California en Berkeley) y se distribuye como modelo entrenado dentro del ecosistema scvi-tools.

La ficha corresponde al repositorio `scvi-tools/test-scvi-no-anndata`, un artefacto de prueba entrenado sobre datos sinteticos IID y subido sin AnnData asociado. No es un modelo de lenguaje ni un modelo fundacional de proposito general: es un modelo estadistico probabilistico de expresion genica con arquitectura de autoencoder variacional (VAE), con 10 dimensiones latentes y una capa oculta de 128 unidades. Su relevancia es practica para el ecosistema scvi-tools: sirve como caso de referencia para cargar modelos sin datos anexos y para validar flujos de trabajo de scvi-hub.

El repositorio ocupa 0,4 GB, tiene 0 descargas y 0 likes, y se publico en enero de 2024 con actualizacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional (VAE) con distribucion latente normal |
| Parametros totales | no disponible (configuracion: n_hidden=128, n_latent=10, n_layers=1) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de expresion genica, no de texto) |
| Tipos de cuantizacion | no aplica (pesos en precision de entrenamiento; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (artefacto scvi-tools; tamano de repo 0,4 GB) |

## Arquitectura y entrenamiento

scVI emplea un autoencoder variacional con un codificador y un decodificador de una sola capa oculta de 128 unidades y una dimension latente de 10. La distribucion latente es normal y la verosimilitud de los genes es zero-inflated negative binomial (ZINB), con dispersion estimada por gen y uso de la libreria observada (`use_observed_lib_size: true`). El dropout rate es de 0,1. El modelo se entrena maximizando el ELBO sobre la matriz de expresion celulas x genes.

El modelo de este repositorio se entreno sobre datos sinteticos IID con 400 celulas y 100 genes, con un unico lote y una unica etiqueta. No se proporcionan argumentos de covariables categoricas ni continuas en `setup_anndata` (`batch_key`, `labels_key`, `size_factor_key` y covariables son null), lo que confirma que no se realizo integracion por lotes ni modelado de etiquetas. No se indica el numero de tokens ni de pasos de entrenamiento, ni si se aplico RLHF o DPO (no aplica a este tipo de modelo).

## Capacidades

- Aprendizaje de un espacio latente de baja dimension a partir de matrices de expresion de RNA de celula unica.
- Integracion de lotes tecnicos (en la arquitectura general de scVI; en esta instancia con `batch_key` nulo no se ejercita).
- Imputacion de dropouts mediante la verosimilitud ZINB.
- Generacion de expresion sintetica condicionada al espacio latente.
- Visualizacion y agrupamiento (clustering) sobre la representacion latente aprendida.
- Ajuste fino sobre nuevos datos mediante el framework Arches de scvi-tools.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Validacion de la carga de modelos scvi-tools sin AnnData: este repositorio permite comprobar que el flujo de carga de un modelo minificado o sin datos funciona correctamente antes de desplegar modelos reales en produccion.
- Pruebas de integracion en pipelines de scvi-hub: sirve como fixture ligero (400 celulas, 100 genes) para tests automatizados de descarga, carga e inferencia del espacio latente.
- Tutoriales y documentacion: al ser un modelo sintetico y pequeno, es adecuado para ejemplos reproducibles de `SCVI.load` y de extraccion de representaciones latentes.
- Imputacion de dropouts en experimentos piloto: con 100 genes y 400 celulas, se puede usar para demostrar el flujo de imputacion ZINB en datos de laboratorio a pequena escala.
- Clustering exploratorio de celulas: la representacion de 10 dimensiones latentes permite probar tecnicas de agrupamiento (KMeans, Leiden) sobre datos sinteticos antes de aplicar el mismo pipeline a datos reales.
- Ajuste fino con Arches: el modelo puede servir de punto de partida para experimentar con transferencia a nuevos conjuntos mediante el tutorial de scArches.
- Evaluacion de metricas de calidad: permite ejercitar el calculo de coeficiente de variacion celular y por gen, y de metricas de expresion diferencial, aunque el uploader no haya proporcionado valores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de coeficiente de variacion (celular y por gen) y las metricas de expresion diferencial (F1, PCC de log-fold change, SCC y AUPRC) no fueron proporcionadas por el uploader.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es muy pequeno (n_hidden=128, n_latent=10) y cabe holgadamente en cualquier GPU consumer, aunque no se documenta una cifra concreta.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con unos pocos GB de VRAM es suficiente. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el modelo se carga con la libreria `scvi-tools` (version 1.5.3) y `anndata` (version 0.14.0); no se documentan opciones de servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scvi-tools/test-scvi-no-anndata | n_hidden=128, n_latent=10, 1 capa | no aplica | metricas no proporcionadas | cc-by-4.0 | Hugging Face (scvi-tools) |
| scVI estandar (scvi-tools) | configurable (por defecto n_hidden=128, n_latent=10) | no aplica | depende de los datos | BSD-3-Clause (libreria) | PyPI, GitHub |
| scANVI (scvi-tools) | configurable | no aplica | depende de los datos | BSD-3-Clause (libreria) | PyPI, GitHub |
| TotalVI (scvi-tools) | configurable | no aplica | depende de los datos | BSD-3-Clause (libreria) | PyPI, GitHub |

La comparativa se limita a variantes del propio ecosistema scvi-tools porque no se dispone de datos de rendimiento de este repositorio ni de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entreno sobre datos sinteticos IID (400 celulas, 100 genes), por lo que sus representaciones no reflejan biologia real ni son utiles para analisis cientifico.
- No se proporcionan metricas de calidad (coeficiente de variacion, expresion diferencial), por lo que no es posible evaluar si el espacio latente o la expresion generada son fiables.
- No se proporciona la URL de los datos de entrenamiento ni el codigo de entrenamiento, lo que impide replicar el proceso.
- `batch_key`, `labels_key` y covariables son nulos: el modelo no realiza integracion de lotes ni modelado de etiquetas en esta instancia.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero el modelo no tiene valor productivo por su naturaleza sintetica.
- Riesgo de alucinacion: no aplica en el sentido linguistico; sin embargo, la imputacion de expresion puede generar valores plausibles pero no reales si se usa fuera del dominio de entrenamiento.
- No es un modelo de lenguaje: no soporta texto, codigo, vision ni audio.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un artefacto de prueba y no un modelo mantenido para uso general.

## Enlaces

- Hugging Face: https://huggingface.co/scvi-tools/test-scvi-no-anndata
- Guia de usuario de scVI: https://docs.scvi-tools.org/en/stable/user_guide/models/scvi.html
- Manuscrito original de scVI: https://www.nature.com/articles/s41592-018-0229-2
- Manuscrito de scvi-hub: https://www.biorxiv.org/content/10.1101/2024.03.01.582887v2
- Tutorial de Arches: https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/scarches_scvi_tools.html
