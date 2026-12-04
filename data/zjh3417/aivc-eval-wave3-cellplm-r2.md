# zjh3417/aivc-eval-wave3-cellplm-r2

## Resumen

aivc-eval-wave3-cellplm-r2 es un repositorio de checkpoints de evaluacion publicado por el usuario zjh3417 en Hugging Face, no un modelo fundacional al uso. Contiene un conjunto de pesos entrenados (ficheros `best_model.pt` en formato PyTorch) para varias particiones identificadas como SCA-R3126, SCA-R3127, SCA-R3128, SCA-R3129, SCA-R3130, SCA-R4235, SCA-R4241, SCA-R4248, SCA-R4254 y SCA-R4265, junto con estados de pipeline y ficheros de referencia genomica (`expand_gene_info.csv`, `updated_hgcn.tsv`). El paquete esta pensado para reproducibilidad academica dentro del proyecto AIVC-Eval.

La procedencia cientifica declarada remite a CellPLM (OmicsML), un modelo de lenguaje de celulas orientado a datos de expresion genica de celula unica. Cada checkpoint pesa aproximadamente 261 MB, lo que sugiere una red de tamano moderado, coherente con un modelo especializado en dominios biologicos y no con un LLM generativo de proposito general. El repositorio ocupa 2,6 GB en total.

Su relevancia es acotada: no es un modelo para produccion ni para tareas de texto, sino un artefacto de evaluacion que permite a investigadores reproducir resultados sobre particiones concretas de un benchmark interno. La model card es minima y delega los terminos de uso a las fuentes originales citadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (procedencia declarada: CellPLM, OmicsML) |
| Parametros totales | no disponible (cada checkpoint pesa ~261 MB) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio biologico, no linguistico) |
| Licencia | other (terminos originales del upstream) |
| Formato de pesos | PyTorch (`.pt`), mas JSON de estado y CSV/TSV de referencia |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna de los checkpoints. La unica atribucion tecnica es la procedencia a CellPLM, un modelo de lenguaje de celulas que opera sobre datos de expresion genica de celula unica. Por el tamano de cada fichero (unos 261 MB) y la presencia de estados de pipeline, cabe inferir un modelo de escala contenida, pero no se confirma numero de parametros, capas, dimension de embeddings ni mecanismo de atencion.

Tampoco se documentan los datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO. Los ficheros `references/expand_gene_info.csv` y `references/updated_hgcn.tsv` parecen ser recursos auxiliares de anotacion genica y de red, no datos de entrenamiento en sentido estricto. Las particiones SCA-R* corresponden presumiblemente a divisiones de evaluacion del benchmark AIVC-Eval, sin que se especifique su construccion.

## Capacidades

- Modelado de datos de celula unica: por herencia de CellPLM, el artefacto esta orientado a tareas de representacion y prediccion sobre expresion genica.
- Reproducibilidad de evaluacion: los checkpoints permiten replicar particiones concretas del benchmark AIVC-Eval.
- Generacion de texto: no disponible; no se declara como modelo linguistico.
- Razonamiento, codigo y matematicas: no disponibles.
- Tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reproduccion de resultados academicos: cargar los checkpoints `fitted/SCA-R*/best_model.pt` y ejecutar la evaluacion sobre las particiones correspondientes para verificar cifras publicadas.
- Comparacion de metodos en bioinformatica computacional: usar estos pesos como linea base frente a nuevas propuestas de modelado de celula unica.
- Auditoria de pipelines: los ficheros `pipeline_state.json` permiten reconstruir el estado de preprocesado y entrenamiento de cada particion.
- Analisis de anotacion genica: emplear `expand_gene_info.csv` y `updated_hgcn.tsv` como recursos de referencia en experimentos de representacion de genes.
- Docencia e investigacion: material de partida para cursos o trabajos sobre modelos de lenguaje de celulas.
- Verificacion de integridad: los hashes SHA-256 publicados sirven para validar la descarga y detectar corrupcion de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; cada checkpoint pesa unos 261 MB, por lo que la inferencia cabria previsiblemente en GPUs consumer de 8-16 GB, aunque no se confirma.
- GPUs recomendadas: no disponible; por tamano, una RTX 3060 o superior seria suficiente en principio.
- Cabe en GPU consumer: probablemente si, dado el tamano de los ficheros, sin datos oficiales.
- Opciones de despliegue: no disponible; al ser pesos PyTorch (`.pt`), requeriria el codigo del upstream CellPLM para cargarlos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aivc-eval-wave3-cellplm-r2 | no disponible (~261 MB por checkpoint) | no disponible | other | Hugging Face (zjh3417) |
| CellPLM (OmicsML) | no disponible en esta ficha | no disponible | segun repositorio upstream | GitHub OmicsML/CellPLM |
| Alternativas de modelado de celula unica | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de proposito general: no debe usarse para generacion de texto, codigo ni tareas linguisticas.
- La licencia "other" remite a los terminos del upstream CellPLM; es imprescindible revisarlos antes de cualquier uso, especialmente comercial.
- La model card es minima y no documenta sesgos, datos de entrenamiento ni metricas; el riesgo de malinterpretar el artefacto es alto.
- Procedencia y atribucion: cualquier publicacion derivada debe citar los estudios y el software originales segun indique el dataset de fuentes.
- Sin garantias de soporte ni mantenimiento; el repositorio registra cero descargas y cero likes en el momento de la consulta.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de extrapolar capacidades no documentadas.
- Verificar siempre la integridad de los ficheros mediante los hashes SHA-256 publicados antes de usarlos en experimentos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjh3417/aivc-eval-wave3-cellplm-r2
- Dataset de fuentes y atribuciones: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Repositorio upstream CellPLM: https://github.com/OmicsML/CellPLM
