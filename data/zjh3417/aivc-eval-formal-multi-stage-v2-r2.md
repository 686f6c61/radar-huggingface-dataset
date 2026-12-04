# zjh3417/aivc-eval-formal-multi-stage-v2-r2

## Resumen

AIVC-Eval formal-multi-stage-v2-r2 es un repositorio de artefactos de evaluacion cientifica publicado por el usuario zjh3417 en Hugging Face, no un modelo de lenguaje generativo. Contiene checkpoints parciales, vectores congelados (frozen vectors), estados de PCA conjunta y ficheros de configuracion asociados a la suite de evaluacion AIVC-Eval, orientada a la reproducibilidad academica de estudios de biologia computacional de celula unica.

El contenido del repositorio se compone de ficheros `.npz` y `.json` con tamanos que van desde los 660 KB hasta los 89 MB, sumando aproximadamente 0,2 GB. Segun la model card, estos artefactos se construyeron sobre metodos de scCLIP (Xiong, Chen y Kellis) y SCARF (JiekaiLab), y se apoyan en cohortes BMMC, COVID-19, WBC y 10x PBMC Multiome procedentes de la linea SCMMIB. No se trata, por tanto, de pesos de un transformer entrenado, sino de material de evaluacion reproducible.

Su relevancia es limitada fuera del ambito de investigacion concreto para el que fue creado: no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y la licencia figura como "other". Resulta util unicamente como referencia de reproducibilidad para quienes trabajen con los metodos y cohortes citados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal con arquitectura declarada; son artefactos de evaluacion: vectores congelados, estado Joint PCA, configuraciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica a un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos por artefacto; se remite a las fuentes enlazadas) |
| Formato de pesos | `.npz` (NumPy) y `.json`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

No se declara ninguna arquitectura de red neuronal ni proceso de entrenamiento propio. El repositorio agrupa artefactos derivados de metodos existentes: scCLIP y SCARF, citados como base metodologica para la preparacion de vectores congelados y del estado de PCA conjunta. Los ficheros se organizan por identificadores (SCA-R0366, SCA-R0374, SCA-R4234, SCA-R4581, SCA-R4624, SCA-R4625, SCA-R4630, SCA-R4634, SCA-R4636) y cada uno incluye su tamano en bytes y su hash SHA-256 para verificacion de integridad.

Los datos de origen citados son las cohortes BMMC, COVID-19 y WBC de la linea SCMMIB (Figshare v2, ficheros 49589406, 49589367 y 49589412, con licencia CC BY 4.0 para el deposito) y la fuente independiente 10x PBMC Multiome (CC BY 4.0). No se especifica numero de tokens, composicion del dataset de entrenamiento ni fases de RLHF o DPO, porque no se trata de un modelo entrenado con ese paradigma.

## Capacidades

- No genera texto, codigo ni respuestas: no es un modelo de lenguaje.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues.
- Proporciona artefactos numericos reproducibles (vectores congelados, estado Joint PCA, ejes de linaje) para evaluar metodos de integracion y analisis de datos de celula unica.
- Incluye hashes SHA-256 por fichero para verificar integridad de los artefactos.
- Sirve como material de atribucion y trazabilidad de fuentes para estudios academicos.

## Casos de uso

- Reproduccion de experimentos academicos: permite reconstruir las entradas del evaluador AIVC-Eval (vectores congelados y estado Joint PCA) y verificar que los resultados publicados se obtienen con los mismos artefactos, gracias a los hashes SHA-256 incluidos.
- Auditoria de procedencia de datos: los enlaces a SCMMIB y 10x PBMC Multiome y las atribuciones a scCLIP y SCARF permiten rastrear el origen y los terminos de cada cohorte utilizada.
- Verificacion de integridad en pipelines de investigacion: los ficheros `.npz` con hash documentado se pueden validar en un paso de CI antes de alimentar un evaluador, evitando usar artefactos corruptos o alterados.
- Comparacion de metodos de integracion de celula unica: los vectores congelados actuan como referencia fija para comparar variantes de embedding sin reentrenar el evaluador.
- Docencia y formacion en bioinformatica: el repositorio sirve como ejemplo de buenas practicas de atribucion, licenciamiento por artefacto y trazabilidad en publicaciones cientificas.
- Base para reanalisis de cohortes BMMC, COVID-19 y WBC: los estados de PCA conjunta permiten proyectar nuevas muestras en el mismo espacio latente definido por el estudio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay inferencia de red neuronal, solo carga de arrays NumPy.
- GPU recomendadas: no aplica; el procesamiento es de CPU.
- Cabida en GPU de consumo: irrelevante; el repositorio completo ocupa unos 0,2 GB, por lo que cabe en memoria RAM de cualquier equipo convencional.
- Opciones de despliegue: carga directa con NumPy (`numpy.load`) para los `.npz` y lectura estandar de JSON; no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del codigo de evaluacion del usuario, no del repositorio.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Tamano | Licencia | Uso previsto |
|---|---|---|---|---|
| zjh3417/aivc-eval-formal-multi-stage-v2-r2 | Artefactos de evaluacion (`.npz`, `.json`) | ~0,2 GB | other (por artefacto) | Reproducibilidad academica |
| Repositorios de pesos de modelos de lenguaje en Hugging Face | Pesos de transformers (safetensors, GGUF) | GB a cientos de GB | variables | Inferencia generativa |
| Depositos de datos de celula unica (p. ej. Figshare SCMMIB v2) | Matrices de expresion y metadatos | variable | CC BY 4.0 en el deposito citado | Analisis de datos |

No se identifican en la informacion disponible otros repositorios directamente comparables de la misma suite AIVC-Eval.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K ni desplegarse como servicio de generacion.
- La licencia figura como "other" y los terminos se aplican artefacto a artefacto, no al repositorio completo; es obligatorio revisar la licencia de cada fuente enlazada antes de cualquier uso, incluido el comercial.
- Varias cohortes dependen de terceros (SCMMIB, 10x Genomics) con sus propios terminos; la licencia CC BY 4.0 citada aplica al deposito concreto, no a los derivados de este repositorio.
- El repositorio no declara pipeline, idiomas ni parametros, y presenta cero descargas y cero likes, lo que indica ausencia de validacion por parte de la comunidad.
- No hay garantia de mantenimiento ni de soporte por parte del autor.
- El uso de estos artefactos sin citar scCLIP, SCARF y las fuentes de datos originales incumpliria las condiciones de atribucion indicadas en la model card.
- Los hashes SHA-256 deben verificarse antes de usar los ficheros; cualquier discrepancia invalida la reproducibilidad del estudio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjh3417/aivc-eval-formal-multi-stage-v2-r2
- Fuentes de datos y modelos AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- scCLIP (Xiong, Chen y Kellis): https://github.com/jsxlei/scCLIP
- SCARF (JiekaiLab): https://github.com/JiekaiLab/scarf
- Deposito SCMMIB v2 en Figshare: https://doi.org/10.6084/m9.figshare.27161451.v2
- 10x PBMC Multiome (donante sano, granulocitos eliminados por sorting, 10k, 1.0.0): https://www.10xgenomics.com/datasets/pbmc-from-a-healthy-donor-granulocytes-removed-through-cell-sorting-10-k-1-standard-1-0-0
