# zjh3417/aivc-eval-formal-multi-stage-v2

## Resumen

AIVC-Eval formal-multi-stage-v2 no es un modelo generativo de lenguaje, sino un repositorio de artefactos de evaluacion (benchmark) publicado por el usuario zjh3417 bajo el identificador `zjh3417/aivc-eval-formal-multi-stage-v2`. Contiene exclusivamente ficheros de pesos de clasificadores ligeros en formato PyTorch (`.pt`), concretamente clasificadores de tipo MLP y estados de clasificador orientados a datos de celula unica (single-cell) procedentes de cohortes como BMMC_atac, Pbmc10k_atac, WBC_adt y BMMC_adt. No incluye pesos de un transformer, tokenizador, configuracion de inferencia ni pipeline declarado.

El repositorio se enmarca en el proyecto AIVC-Eval, que segun la model card agrupa representaciones PCA numericas ajustadas al proyecto, estadisticas PCA o clasificadores de tarea identificados por separado, construidos sobre colecciones de datos de SCMMIB benchmark v2 y de Bo Wang Lab/scGPT. Su relevancia es por tanto la de un conjunto de evaluacion reproducible para tareas de clasificacion sobre datos genomicos y epigenomicos, no la de un modelo de IA generativa que pueda desplegarse para texto, codigo o vision.

El tamano total del repositorio es de 0.0 GB (los ficheros individuales oscilan entre aproximadamente 16 KB y 421 KB), con cero descargas y cero likes en el momento de la consulta. La licencia declarada es "other", y la model card especifica que la contribucion del proyecto se libera bajo CC-BY-NC-4.0 solo para uso academico, manteniendo los avisos de las fuentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificadores MLP y estados de clasificador sobre representaciones PCA numericas (no es un transformer ni un modelo de lenguaje) |
| Parametros totales | no disponible (pesos de clasificador de entre 16 KB y 421 KB por fichero; no se declara recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a clasificadores tabulares) |
| Tipos de cuantizacion | no disponible (pesos en coma flotante PyTorch `.pt`; no se declaran variantes GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other; contribucion del proyecto bajo CC-BY-NC-4.0 (solo uso academico), con obligacion de mantener avisos de las fuentes upstream |
| Formato de pesos | PyTorch `.pt` (`mlp_classifier.pt`, `classifier.pt`, `classifier_state.pt`) |

## Arquitectura y entrenamiento

Los artefactos son clasificadores MLP y estados de clasificador entrenados sobre representaciones PCA numericas ajustadas al proyecto, segun describe la model card. No se documenta la profundidad de las capas, el numero de neuronas, la funcion de activacion, la tasa de aprendizaje, el numero de epochs ni el regimen de regularizacion. Tampoco se especifica si hubo ajuste fino, validacion cruzada o seleccion de hiperparametros.

Los datos de origen declarados son la coleccion SCMMIB benchmark data collection v2 (con su estudio subyacente, DOI 10.6084/m9.figshare.27161451.v2) y la coleccion de datos de Bo Wang Lab/scGPT junto con los estudios contribuyentes originales. Las cohortes o activos referenciados en los ficheros son BMMC_atac, Pbmc10k_atac, WBC_adt y BMMC_adt, lo que situa el benchmark en el dominio de datos multiomicos de celula unica (ATAC y ADT). No se aporta informacion sobre numero de muestras de entrenamiento, composicion del dataset, balance de clases ni procesos de RLHF/DPO, que no aplican a este tipo de artefacto.

## Capacidades

- Clasificacion supervisada sobre representaciones PCA de datos de celula unica (cohortes ATAC y ADT).
- Evaluacion reproducible de recetas AIVC-Eval mediante revision de repositorio y SHA-256 verificables.
- Verificacion de integridad de artefactos: cada fichero incluye su hash SHA-256 en la model card.
- Uso como componente de un pipeline de benchmark, no como modelo autonomo de inferencia general.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas (no es un modelo linguistico).
- No dispone de modo thinking ni de decodificacion especulativa.

## Casos de uso

- Reproduccion de resultados de benchmark: un investigador descarga los ficheros con la revision y el SHA-256 indicados para replicar las metricas de clasificacion reportadas en el catalogo AIVC-Eval sobre las cohortes BMMC_atac, Pbmc10k_atac, WBC_adt y BMMC_adt.
- Auditoria de integridad de artefactos: el hash SHA-256 por fichero permite verificar que los pesos no han sido alterados antes de incorporarlos a un estudio comparativo.
- Baseline de clasificacion en datos multiomicos: los clasificadores MLP sirven como referencia sencilla frente a modelos mas complejos (por ejemplo, scGPT) en tareas de asignacion de etiquetas sobre representaciones PCA.
- Validacion de pipelines de preprocesado: al depender de representaciones PCA ajustadas al proyecto, permiten comprobar que la fase de reduccion de dimensionalidad de un pipeline reproduce las estadisticas esperadas.
- Docencia y formacion: el tamano reducido de los ficheros (16-421 KB) facilita su uso en practicas de clasificacion sobre datos genomicos sin requerir infraestructura GPU.
- Comparacion metodologica entre enfoques de clasificador (MLP frente a estados de clasificador) sobre las mismas cohortes, dado que el repositorio incluye ambas variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo lista rutas, cohortes de origen, licencias, tamanos en bytes y hashes SHA-256; no incluye metricas de exactitud, F1, AUROC ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; los ficheros pesan entre 16 KB y 421 KB y corresponden a clasificadores MLP, por lo que caben en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. Una GPU consumer (por ejemplo, RTX 4090) solo aportaria ventaja si se procesan lotes muy grandes de muestras.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIVC-Eval formal-multi-stage-v2 | Clasificadores MLP sobre PCA (benchmark) | no disponible (ficheros de 16-421 KB) | no aplica | other / CC-BY-NC-4.0 (academico) | Hugging Face, 0 descargas |
| scGPT (Bo Wang Lab) | Modelo fundacional de celula unica | no disponible en la informacion | no disponible | segun repositorio upstream | GitHub y pesos publicos |
| SCMMIB benchmark v2 | Coleccion de datos de benchmark | no aplica | no aplica | segun fuente upstream | Figshare (DOI 10.6084/m9.figshare.27161451.v2) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede emplearse para generacion de texto, codigo, razonamiento ni tareas conversacionales.
- La licencia "other" combinada con CC-BY-NC-4.0 restringe la contribucion del proyecto a uso academico; el uso comercial no esta autorizado por la licencia declarada.
- Es obligatorio conservar los avisos de las fuentes upstream (SCMMIB v2 y scGPT) al redistribuir o reutilizar los materiales.
- Los clasificadores estan ajustados a representaciones PCA especificas del proyecto; su uso fuera de ese preprocesado puede degradar el rendimiento de forma no documentada.
- No se documentan sesgos, tasas de alucinacion (no aplica), limitaciones de contexto ni regimen de validacion estadistica.
- El repositorio tiene cero descargas y cero likes, y no se declara pipeline ni idiomas; la trazabilidad depende exclusivamente de la revision y los hashes SHA-256 indicados.
- No se especifican las condiciones de entrenamiento, por lo que no es posible evaluar riesgo de sobreajuste ni generalizacion a nuevas cohortes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjh3417/aivc-eval-formal-multi-stage-v2
- Fuente upstream SCMMIB benchmark data collection v2: https://doi.org/10.6084/m9.figshare.27161451.v2
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Fuente upstream Bo Wang Lab/scGPT (datos): https://github.com/bowang-lab/scGPT/blob/main/data/README.md
