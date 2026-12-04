# zjh3417/aivc-eval-formal-weights-v2-r2

## Resumen

AIVC-Eval formal-weights-v2-r2 es un repositorio de checkpoints y artefactos de evaluacion publicado por el usuario zjh3417 bajo el proyecto AIVC-Eval, orientado a la reproducibilidad academica de estudios de biologia computacional. No se trata de un modelo de lenguaje generativo, sino de una coleccion de pesos derivados de Geneformer-V2-104M (un modelo de transformer entrenado sobre datos transcriptomicos de celulas individuales) junto con clasificadores y cabezas de clasificacion ajustadas sobre representaciones PCA.

El repositorio agrupa el modelo base Geneformer en su variante SCA-R0022 (un unico `model.safetensors` de aproximadamente 417 MB, coherente con los 104 millones de parametros de Geneformer-V2-104M), un clasificador PCA conjunto (`classifier_state.pt`), un par de modelos BERT ajustados para la tarea deeptalk y varios backbones de totalVI con sus cabezas de clasificacion. El tamano total del repo es de 0,5 GB.

Su relevancia es acotada: sirve como material de replicacion para experimentos de evaluacion de representaciones celulares (benchmark SCMMIB v2) y no como modelo desplegable para tareas de NLP, codigo o razonamiento. Cualquier uso en produccion requeriria reconstruir el pipeline de evaluacion original, ya que la model card no documenta una interfaz de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Geneformer-V2-104M) mas clasificadores PCA y backbones totalVI; componentes BERT ajustados |
| Parametros totales | 104 M en el modelo base Geneformer; el resto de artefactos son cabezas y clasificadores de menor tamano |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pt sin cuantizar) |
| Idiomas soportados | no disponible (modelo sobre datos transcriptomicos, no textuales) |
| Licencia | other (Apache-2.0 para el Geneformer upstream; CC-BY-NC-4.0 para la contribucion PCA del proyecto; terminos upstream para el resto) |
| Formato de pesos | safetensors (Geneformer), PyTorch `.pt` y `.model` (clasificadores y backbones) |

## Arquitectura y entrenamiento

El componente principal es Geneformer-V2-104M, un transformer de 104 millones de parametros preentrenado por el equipo de ctheodoris sobre corpus de expresion genica de celulas individuales (single-cell). Sobre esa base, el proyecto AIVC-Eval anade una representacion PCA numerica ajustada al proyecto, estadisticas PCA y un clasificador de tarea identificado por separado, cuyo estado se guarda en `fitted/joint-pca/SCA-R4634/classifier_state.pt`. Tambien incluye backbones de totalVI (un modelo variational autoencoder para datos multiomicos de CITE-seq) con cabezas de clasificacion en varias configuraciones (SCA-R4142, SCA-R4160, SCA-R4172, SCA-R4190).

El entrenamiento especifico de estos artefactos no esta documentado en la model card mas alla de la referencia al benchmark SCMMIB v2 y a los estudios originales citados. No se indican numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, algo esperable al no tratarse de un modelo de lenguaje. La innovacion tecnica del repositorio es la trazabilidad: cada fichero incluye tamano en bytes y hash SHA-256, y se distinguen explicitamente las licencias de los materiales upstream de las del proyecto.

## Capacidades

- Extraccion de embeddings de expresion genica a partir de datos de single-cell mediante Geneformer.
- Clasificacion de tareas sobre representaciones PCA ajustadas al proyecto.
- Modelado de datos multiomicos (CITE-seq) mediante los backbones totalVI incluidos.
- Ajuste fino tipo BERT para la tarea deeptalk (ficheros `bert_49.model` y `finetune_9.model`).
- Reproducibilidad academica de experimentos del benchmark SCMMIB v2.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No dispone de capacidades multilingues ni de modo thinking.

## Casos de uso

- Replicacion de experimentos academicos: cargar los checkpoints con sus hashes SHA-256 para verificar que los resultados de un estudio de evaluacion de representaciones celulares coinciden bit a bit con los publicados.
- Auditoria de linaje de datos: usar la tabla de miembros cientificos exactos para rastrear que version de Geneformer y que revision upstream se emplearon en cada resultado.
- Evaluacion de clasificadores PCA: integrar `classifier_state.pt` en un pipeline de scikit-learn o PyTorch para reproducir la clasificacion de tareas del proyecto sobre nuevas muestras.
- Analisis multiomico con totalVI: emplear los backbones `model.pt` de las configuraciones SCA-R4142 y siguientes para obtener representaciones latentes de datos CITE-seq en estudios comparativos.
- Benchmarking de modelos de single-cell: usar los artefactos como linea base frente a nuevas representaciones al evaluar tareas del benchmark SCMMIB v2.
- Docencia e investigacion: servir como ejemplo de empaquetado reproducible con licencias diferenciadas por componente para cursos de bioinformatica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo Geneformer (417 MB en safetensors) requiere aproximadamente 1-2 GB de VRAM en precision fp32; los backbones totalVI (hasta 42 MB) y los clasificadores (decenas de KB) son practicamente despreciables.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo y Hugging Face Transformers para el componente Geneformer; el resto de artefactos requiere cargar manualmente los `.pt` y `.model` con PyTorch. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIVC-Eval formal-weights-v2-r2 | 104 M (base) | no disponible | Evaluacion de representaciones single-cell | other (mixta) | Hugging Face |
| Geneformer-V2-104M (ctheodoris) | 104 M | no disponible | Embeddings de single-cell | Apache-2.0 | Hugging Face |
| scGPT | no disponible en la informacion | no disponible | Modelo fundacional de single-cell | no disponible | no disponible |
| totalVI (scvi-tools) | no disponible en la informacion | no disponible | Integracion multiomica CITE-seq | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a instrucciones; cualquier expectativa de chatbot o asistente es erronea.
- La licencia "other" combina Apache-2.0 (Geneformer upstream), CC-BY-NC-4.0 (contribucion PCA del proyecto) y terminos upstream sin especificar para los backbones totalVI; el uso comercial requiere revision legal caso por caso.
- La restriccion CC-BY-NC-4.0 afecta solo a la contribucion del proyecto, pero impide usar ese componente en productos comerciales sin permiso.
- La model card no documenta el pipeline de inferencia ni el preprocesado requerido; sin el codigo del proyecto, los pesos son dificiles de reutilizar.
- Riesgo de sobreajuste a la tarea concreta del benchmark SCMMIB v2; no hay evidencia de generalizacion a otros dominios.
- No se documentan sesgos, pero al derivar de datos biologicos pueden heredar sesgos de composicion de los datasets de entrenamiento originales.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validacion por la comunidad.
- Fechas de creacion y actualizacion (diciembre de 2026) posteriores a la fecha actual plantean dudas sobre la verificabilidad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-formal-weights-v2-r2
- Dataset de fuentes: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Geneformer-V2-104M config upstream: https://huggingface.co/ctheodoris/Geneformer/resolve/1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5/Geneformer-V2-104M/config.json
- Geneformer-V2-104M pesos upstream: https://huggingface.co/ctheodoris/Geneformer/resolve/1f7fbae4e469a5f4f1af8c111a529cfe1b3829f5/Geneformer-V2-104M/model.safetensors
- Procedencia upstream (DOI): https://doi.org/10.6084/m9.figshare.27161451.v2
