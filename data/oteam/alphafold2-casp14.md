# oteam/alphafold2-casp14

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind (John Jumper, Demis Hassabis y colaboradores) y publicado en *Nature* en 2021. Esta ficha corresponde a `oteam/alphafold2-casp14`, una implementacion **no oficial** de AlphaFold 2 mantenida por el equipo OFoldX dentro de la libreria `ofoldx`, distribuida en formato `safetensors` y con licencia AGPL-3.0.

El modelo predice coordenadas atomicas, marcos de backbone, angulos de cadena lateral y confianza (pLDDT) a partir de secuencias de aminoacidos, alineamientos multiples de secuencias (MSA) y plantillas estructurales opcionales. Su arquitectura combina un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un modulo estructural de *invariant point attention* de 8 bloques. Con 93,3 millones de parametros, la variante monomero ocupa un repositorio de 1,9 GB.

La relevancia actual de esta ficha es limitada pero especifica: permite ejecutar una reimplementacion de AlphaFold 2 con pesos en `safetensors` dentro del ecosistema `ofoldx`, con soporte para monomero, monomero con pTM/PAE, complejos multiméricos y evaluacion con *initial guess* para diseno de binders. No obstante, se trata de un modelo no oficial, con muy poca traccion en la comunidad (28 descargas, 0 likes en el momento de la consulta) y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques extra-MSA + modulo estructural de invariant point attention (8 bloques) |
| Parametros totales | 93,315 M (monomero); 93,323 M (monomero pTM); 93,310 M (multimer) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es MSA + secuencia + plantillas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biologia estructural, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,9 GB |
| Libreria | ofoldx |
| Pipeline | other |
| Variantes | `oteam/alphafold2` (monomero con pLDDT), `oteam/alphafold2-ptm` (monomero con PAE y pTM), `oteam/alphafold2-multimer` (complejos multi-cadena) |
| Trunk passes | 4 (monomero y pTM); 21 (multimer, con parada temprana por convergencia) |
| MSA size / Pair size / Single size | 256 / 128 / 384 |
| FLOPs / MACs (monomero pTM) | 1.654 G FLOPs / 0,823 G MACs (estimacion single-forward sobre entrada sintetica pequena) |

## Arquitectura y entrenamiento

AlphaFold 2 procesa la secuencia de aminoacidos junto con un alineamiento multiple de secuencias (MSA) y plantillas estructurales opcionales. El tronco Evoformer, de 48 bloques, actualiza de forma conjunta dos representaciones: la del MSA (tamano 256) y la de pares de residuos (tamano 128), con 4 bloques adicionales de MSA extra. Sobre esa representacion, el modulo estructural de *invariant point attention* (8 bloques) predice marcos de backbone, angulos de cadena lateral, coordenadas atomicas y valores de confianza pLDDT. La variante multimer extiende el modelo con MSA emparejados y caracteristicas relativas entre cadenas para predecir complejos proteicos, con hasta 21 pasadas del tronco y parada temprana cuando la estructura converge.

La model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo etapas de ajuste fino con senales de recompensa o preferencias. Si se documenta el uso de una perdida especifica de entrenamiento con MSA enmascarado (`AlphaFold2MaskedMsaLoss`), asi como la existencia de una variante de *initial guess* orientada a la evaluacion y al diseno de binders de novo. Las clases de configuracion (`AlphaFold2Config`, `AlphaFold2MultimerConfig`, `AlphaFold2ProcessorConfig`, `AlphaFold2MultimerProcessorConfig`) definen los valores por defecto de arquitectura y preprocesado.

## Capacidades

- Prediccion de estructura de proteinas monoméricas a partir de secuencia, MSA y plantillas opcionales.
- Prediccion de complejos proteicos multi-cadena (variante multimer) con MSA emparejados y caracteristicas relativas entre cadenas.
- Salida de coordenadas atomicas, marcos de backbone y angulos de cadena lateral.
- Estimacion de confianza pLDDT por residuo (variante monomero).
- Estimacion de PAE (predicted aligned error) y pTM (predicted TM-score) en la variante `alphafold2-ptm`.
- Evaluacion con *initial guess* para diseno de proteinas y binders de novo.
- Soporte de parada temprana en multimer cuando la estructura converge.
- No dispone de generacion de texto, razonamiento linguistico, codigo, tool calling, agentes ni capacidades multilingues: es un modelo de biologia estructural.
- No dispone de modo de vision, audio ni etiquetas think.

## Casos de uso

- **Prediccion de estructura de proteinas monoméricas en investigacion academica**: el modelo recibe una secuencia y un MSA generado con herramientas como HHblits o MMseqs2 y devuelve coordenadas atomicas con puntuaciones pLDDT por residuo, utiles para priorizar candidatos antes de cristalografia o crio-EM.
- **Modelado de complejos proteina-proteina**: la variante multimer permite predecir la interfaz de interaccion entre cadenas con MSA emparejados, adecuada para estudios de senalizacion celular o cribado de interacciones.
- **Diseno de binders de novo**: la variante *initial guess* esta pensada para evaluar y refinar disenos de proteinas generados por metodos como RFdiffusion, proporcionando una medida objetiva de la calidad del plegado.
- **Anotacion funcional y priorizacion de variantes**: la prediccion estructural de variantes missense permite estimar si un cambio de aminoacido altera el plegado o la interfaz, apoyando la interpretacion de variantes de significado incierto.
- **Generacion de conjuntos de datos estructurales para entrenamiento**: al estar en `safetensors` y dentro de `ofoldx`, el modelo se puede integrar en pipelines de generacion de estructuras sinteticas para destilar o entrenar modelos mas pequenos.
- **Validacion cruzada de estructuras experimentales**: comparar la prediccion con estructuras depositadas en el PDB permite detectar dominios mal resueltos o conformaciones alternativas.
- **Evaluacion comparativa de implementaciones**: al ser una reimplementacion no oficial, sirve para contrastar resultados frente a la implementacion oficial de DeepMind en terminos de precision y coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estimaciones de coste computacional (FLOPs y MACs) para una entrada sintetica pequena, no metricas de precision como GDT-TS, TM-score o RMSD sobre CASP14.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 1,9 GB en `safetensors`, lo que sugiere que la inferencia en precision completa requiere del orden de 4-8 GB de VRAM solo para pesos, mas memoria para el MSA y las activaciones del Evoformer (que crecen con la longitud de la secuencia y el tamano del MSA).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo (93 M de parametros) y la naturaleza del tronco Evoformer, es razonable esperar que funcione en GPUs de gama alta con suficiente memoria para el MSA, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible. El limite practico vendra determinado por la memoria necesaria para el MSA y las activaciones, no por los pesos.
- Opciones de despliegue: la libreria `ofoldx` expone `AlphaFold2Model`, `AlphaFold2Processor` y `AlphaFold2Pipeline` (y sus equivalentes `Multimer` e `InitialGuess`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica 4 pasadas del tronco para monomero y hasta 21 para multimer, con parada temprana por convergencia, pero no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `oteam/alphafold2-casp14` (esta ficha) | 93,3 M | MSA + secuencia + plantillas | No disponible | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| AlphaFold 2 oficial (DeepMind) | ~93 M (misma arquitectura) | MSA + secuencia + plantillas | CASP14: GDT-TS mediano ~92,4 (paper original) | Licencia propia de DeepMind (no AGPL) | Repositorio `google-deepmind/alphafold` |
| `oteam/alphafold2` | 93,315 M | MSA + secuencia | No disponible | AGPL-3.0 | Hugging Face |
| `oteam/alphafold2-multimer` | 93,310 M | MSA emparejados + cadenas | No disponible | AGPL-3.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo y a la implementacion oficial, ya que la informacion disponible no incluye otros predictores estructurales (ESMFold, RoseTTAFold, OmegaFold) con datos verificables en esta ficha.

## Limitaciones y advertencias

- **Implementacion no oficial**: la model card declara explicitamente que el equipo de DeepMind no escribio esta model card ni respalda esta implementacion. La fidelidad numerica frente a la version oficial no esta verificada en la informacion disponible.
- **Licencia AGPL-3.0**: impone obligaciones de copyleft fuerte. Cualquier uso en produccion o servicio en red requiere evaluar si se activa la clausula de distribucion de codigo fuente. No es apta para integracion en productos propietarios sin revision legal.
- **Sin benchmarks publicados**: no hay metricas de precision (GDT-TS, TM-score, RMSD) en la informacion disponible, por lo que no se puede garantizar su rendimiento frente a la version oficial.
- **Riesgo de alucinacion estructural**: como todo predictor, puede generar plegados plausibles pero incorrectos, especialmente en regiones intrinsecamente desordenadas o en proteinas sin homologos en el MSA.
- **Dependencia del MSA**: la calidad de la prediccion depende criticamente de la profundidad y calidad del alineamiento multiple de secuencias; secuencias huerfanas o con pocos homologos degradan el resultado.
- **Longitud de contexto no especificada**: no se documenta el limite maximo de residuos ni de profundidad de MSA soportado por esta implementacion.
- **Traccion minima**: 28 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de soporte activo.
- **Sin datos de cuantizacion**: no se documentan formatos cuantizados (GGUF, int8, fp16) ni su impacto en precision.
- **Fecha de creacion futura**: el repositorio figura como creado el 2026-12-11, lo que puede indicar un artefacto de migracion o un registro atipico; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-casp14
- Variante monomero: https://huggingface.co/oteam/alphafold2
- Variante monomero con pTM/PAE: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess / binder design: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial AlphaFold 2: https://github.com/google-deepmind/alphafold
