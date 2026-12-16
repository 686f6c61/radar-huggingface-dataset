# oteam/alphafold2-ptm

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas que, a partir de secuencias de aminoacidos, alineamientos multiples de secuencias (MSA) y plantillas estructurales opcionales, predice las coordenadas atomicas tridimensionales de la proteina junto con metricas de confianza. Esta ficha corresponde a la variante `oteam/alphafold2-ptm`, una implementacion no oficial publicada por el equipo OFoldX (OTeam-AI4S) en la libreria `ofoldx`, que anade a la prediccion de monomeros las metricas de confianza PAE (predicted aligned error) y pTM (predicted TM-score).

El modelo original fue desarrollado por DeepMind (John Jumper et al., Nature 2021) y supuso un salto cualitativo en biologia estructural computacional. La variante aqui descrita mantiene la arquitectura original: un tronco Evoformer con 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un modulo estructural de atencion invariante a puntos con 8 bloques. El checkpoint contiene 93.323.467 parametros (unos 93,3 millones) y ocupa 0,4 GB en formato safetensors.

Su relevancia actual radica en que permite reproducir predicciones de alta precision sin depender del repositorio oficial de DeepMind, integrarse en pipelines de Python mediante `ofoldx` y disponer de metricas de confianza mas ricas (PAE y pTM) que la variante monomerica basica, lo que facilita el filtrado y la priorizacion de estructuras en flujos de trabajo de biologia estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + modulo estructural de atencion invariante a puntos (8 bloques), con 4 bloques extra-MSA y 4 pasadas de tronco |
| Parametros totales | 93.323.467 (93,323 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de prediccion estructural, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica: entrada de secuencias de aminoacidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AlphaFold 2 es un predictor de estructura condicionado por MSA y plantillas. El tronco Evoformer procesa en paralelo la representacion de MSA (tamano 256) y la representacion de pares de residuos (tamano 128), intercambiando informacion entre ambas mediante atencion y actualizaciones triangulares. La variante `ptm` anade 4 bloques extra-MSA y 4 pasadas de tronco (incluida la inicial), con una representacion single de tamano 384. Tras el tronco, el modulo estructural de atencion invariante a puntos (IPA) genera marcos de backbone, angulos de cadena lateral, coordenadas atomicas y valores de confianza. El modelo se entrena con objetivos estructurales y de MSA enmascarado.

La innovacion clave frente a aproximaciones previas es la actualizacion conjunta de MSA y pares de residuos, que permite razonar sobre coevolucion de residuos y restricciones geometricas de forma iterativa. La variante `ptm` incorpora ademas la cabeza de prediccion de pTM y PAE, que proporciona una estimacion de la calidad global del plegado y del error relativo entre dominios, respectivamente. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Prediccion de estructura tridimensional de proteinas monomericas a partir de secuencia de aminoacidos.
- Uso de alineamientos multiples de secuencias (MSA) como entrada.
- Uso opcional de plantillas estructurales cuando el checkpoint dispone de modulo de plantillas.
- Prediccion de marcos de backbone, angulos de cadena lateral y coordenadas atomicas.
- Estimacion de confianza mediante pLDDT, pTM y PAE.
- Generacion de multiples muestras por semilla y ranking por confianza.
- Soporte de relajacion de Amber para monomeros lineales (requiere OpenMM y PDBFixer).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso conversacional: no es un modelo de lenguaje.
- Capacidades multilingues: no aplica.

## Casos de uso

- Prediccion de estructura de proteinas monomericas en pipelines de investigacion: el modelo recibe una secuencia y un MSA y devuelve coordenadas atomicas con valores de pLDDT, pTM y PAE, lo que permite priorizar estructuras de alta confianza antes de validacion experimental.
- Filtrado de candidatos en diseno de proteinas: al disponer de pTM y PAE, se pueden descartar plegados con baja confianza global o con errores relativos altos entre dominios sin necesidad de inspeccion manual.
- Analisis de dominios y regiones desordenadas: los valores de pLDDT por residuo permiten identificar regiones de baja confianza que suelen corresponder a zonas intrinsecamente desordenadas o a dominios mal modelados.
- Integracion en flujos de trabajo de biologia estructural computacional: la API de `ofoldx` permite invocar el pipeline de plegado desde Python y encadenar la prediccion con relajacion de Amber para obtener geometrias mas realistas.
- Reproduccion de resultados de referencia: la variante `ptm` forma parte de la familia de checkpoints OFoldX que reproduce la configuracion `model_1_ptm` de AlphaFold 2, util para comparar predicciones frente a la implementacion oficial.
- Generacion de conjuntos de datos etiquetados para entrenamiento de modelos downstream: las estructuras predichas con sus metricas de confianza pueden servir como pseudo-etiquetas en tareas de clasificacion funcional o analisis de interacciones.
- Evaluacion comparativa de variantes: al coexistir en OFoldX las variantes monomerica, `ptm` y multimer, se puede seleccionar la adecuada segun se necesite pLDDT simple, PAE/pTM o prediccion de complejos multi-cadena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint ocupa 0,4 GB en safetensors, pero el consumo real depende del tamano del MSA, la longitud de la secuencia y el numero de reciclados.
- GPU recomendadas: no disponible. El pipeline de `ofoldx` permite ejecucion en CPU (`platform="CPU"` en el ejemplo de la model card), aunque no se documentan tiempos ni requisitos de GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: libreria `ofoldx` (instalable via `pip install ofoldx`), con pipeline `ofoldx.pipeline("fold", model=...)`. Para relajacion de Amber se requiere OpenMM y PDBFixer.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-ptm | 93,323 M | no aplica | pLDDT, pTM, PAE | AGPL-3.0 | Hugging Face (oteam) |
| oteam/alphafold2 | 93,315 M | no aplica | pLDDT | AGPL-3.0 | Hugging Face (oteam) |
| oteam/alphafold2-multimer | 93,310 M | no aplica | pLDDT, pTM, PAE (complejos) | AGPL-3.0 | Hugging Face (oteam) |
| AlphaFold 2 oficial (DeepMind) | no disponible en la informacion | no aplica | pLDDT, pTM, PAE | licencia propia de DeepMind | github.com/google-deepmind/alphafold |

La comparativa se limita a las variantes de la misma familia OFoldX y a la implementacion oficial de DeepMind, ya que no se dispone de datos de benchmarks ni de especificaciones de otros predictores de estructura en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de DeepMind no escribio esta ficha ni respalda esta implementacion; el modelo puede diferir de la implementacion oficial en detalles numericos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede ser incompatible con uso comercial propietario sin revision legal; conviene evaluar su compatibilidad con el producto o servicio final.
- Dependencia de la libreria `ofoldx`: el uso directo requiere instalar y mantener esta libreria, no incluida en el ecosistema estandar de Hugging Face Transformers.
- Dependencia de MSA y plantillas: la calidad de la prediccion depende de la calidad del MSA; sin MSA o con MSAs pobres el rendimiento cae.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes; no debe evaluarse con benchmarks de NLP.
- Riesgo de sobreconfianza: los valores de pLDDT, pTM y PAE son estimaciones del propio modelo y no garantizan exactitud estructural; se recomienda validacion independiente.
- Relajacion de Amber limitada a monomeros lineales y requiere OpenMM y PDBFixer, lo que anade dependencias externas.
- No se documentan sesgos, limitaciones de idioma ni restricciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-ptm
- Variante monomerica: https://huggingface.co/oteam/alphafold2
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
