# oteam/alphafold2-model-2

## Resumen

AlphaFold 2 es un modelo de predicción de estructura de proteínas desarrollado originalmente por DeepMind (John Jumper et al., 2021) que predice coordenadas atómicas, ángulos de cadena lateral y métricas de confianza a partir de secuencias de aminoácidos, alineamientos múltiples de secuencias (MSA) y plantillas estructurales opcionales. La ficha corresponde a `oteam/alphafold2-model-2`, una implementación **no oficial** publicada por el equipo OFoldX dentro de la librería `ofoldx`, que reproduce la variante `model_1` del modelo original.

El modelo combina un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos con un módulo estructural de atención de puntos invariante (invariant point attention) de 8 bloques. Con 93.315.211 parámetros (93,3 M) y un repositorio de 0,4 GB en formato safetensors, es un modelo especializado de tamaño moderado cuyo interés radica en la precisión de predicción estructural, no en la generación de texto.

Es relevante ahora porque permite ejecutar predicción de estructura de proteínas en infraestructura propia mediante una librería Python (`ofoldx`), sin depender del repositorio original de DeepMind, aunque con la advertencia de que no es la implementación oficial y de que la licencia AGPL-3.0 impone obligaciones copyleft en uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques Extra-MSA + modulo estructural de invariant point attention (8 bloques) |
| Parametros totales | 93.315.211 (93,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada es MSA + secuencia + plantillas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tamano del repositorio | 0,4 GB |
| Pipeline | other (prediccion de estructura de proteinas) |
| Variante | Monomer (`model_1`): 48 bloques Evoformer, 4 Extra-MSA, 8 Structure, MSA size 256, Pair size 128, Single size 384, 4 trunk passes |

## Arquitectura y entrenamiento

AlphaFold 2 es un predictor de estructura de proteínas condicionado por MSA y plantillas. El tronco Evoformer procesa en paralelo la representación del alineamiento múltiple de secuencias y la representación de pares de residuos, intercambiando información entre ambas mediante atención y operaciones triangulares. Sobre esa representación, el módulo estructural de invariant point attention predice marcos de cadena principal (backbone frames), ángulos de cadena lateral, coordenadas atómicas y valores de confianza (pLDDT, y pTM/PAE en la variante correspondiente).

La variante `model_1` aquí publicada usa 48 bloques Evoformer, 4 bloques Extra-MSA, 8 bloques estructurales, MSA size 256, Pair size 128 y Single size 384, con 4 pasadas de tronco (incluida la pasada inicial). El entrenamiento original emplea objetivos estructurales y de MSA enmascarado; la model card de esta implementación no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplica a un modelo de este tipo). AlphaFold-Multimer extiende el modelo con MSAs emparejados y características relativas entre cadenas para complejos proteicos, y puede detener el reciclado antes de tiempo cuando la estructura predicha converge.

## Capacidades

- Predicción de estructura de proteínas monoméricas a partir de secuencia de aminoácidos y MSA.
- Predicción de coordenadas atómicas, marcos de backbone y ángulos de cadena lateral.
- Estimación de confianza mediante pLDDT; las variantes `-ptm` añaden PAE y pTM.
- Condicionamiento por plantillas estructurales opcionales (requiere checkpoint con módulo de plantillas).
- Variantes para complejos multi-cadena (AlphaFold-Multimer) con MSAs emparejados y características relativas entre cadenas.
- Evaluación con coordenadas existentes como "initial guess" para complejos target-binder.
- Ensamblaje CASP14 de cinco modelos con ranking por pLDDT medio y relajación Amber opcional.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo biológico especializado.

## Casos de uso

- **Predicción de estructura de proteínas monoméricas en investigación académica**: usar `oteam/alphafold2` con `ofoldx.pipeline("fold", ...)` sobre una secuencia y su MSA para obtener coordenadas y pLDDT, útil en laboratorios que quieren ejecutar el pipeline en local sin depender del repositorio oficial.
- **Priorización de dianas terapéuticas**: predecir estructuras de proteínas candidatas y ordenarlas por pLDDT medio para descartar las de baja confianza antes de invertir en cristalografía o cryo-EM.
- **Diseño de binders con evaluación por initial guess**: usar `oteam/alphafold2-initial-guess` sobre un complejo target-binder ya posicionado para evaluar la calidad de la interfaz con `num_recycles=4`, integrándolo en bucles de diseño de proteínas de novo.
- **Modelado de complejos proteicos**: emplear la variante multimer con MSAs emparejados para predecir la arquitectura de complejos multi-cadena y estudiar interacciones proteína-proteína.
- **Validación de variantes y mutaciones**: comparar la estructura predicha de una proteína wild-type frente a una mutante para detectar cambios en pLDDT o pTM que sugieran desestabilización.
- **Reproducción de resultados CASP14**: ejecutar el ensamblaje de cinco modelos con ranking por pLDDT y relajación Amber para replicar experimentos de evaluación publicados y comparar con la implementación oficial.
- **Generación de estructuras para anotación funcional**: producir modelos estructurales de proteínas sin estructura experimental para alimentar pipelines de anotación de sitios activos o dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de GDT-TS, RMSD, pLDDT medio ni comparativas numéricas con la implementación oficial de DeepMind.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 93,3 M de parámetros y pesos en safetensors (repositorio de 0,4 GB), el modelo es pequeño en términos de memoria de pesos, pero el consumo real depende del tamaño del MSA y de la longitud de la secuencia, no solo de los parámetros.
- GPU recomendadas: no disponible. La model card menciona explícitamente `platform="CPU"` como opción en el pipeline CASP14, lo que indica que la inferencia en CPU está soportada.
- Cabe en GPU consumer: no disponible; no se especifican requisitos mínimos.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`), con pipeline `fold`. La relajación Amber requiere OpenMM y PDBFixer. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `oteam/alphafold2-model-2` (esta ficha) | 93,3 M | MSA + secuencia + plantillas opcionales | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| `oteam/alphafold2` | 93,315 M | Monomero con pLDDT | AGPL-3.0 | Hugging Face |
| `oteam/alphafold2-ptm` | 93,323 M | Monomero con PAE y pTM | AGPL-3.0 | Hugging Face |
| `oteam/alphafold2-multimer` | 93,310 M | Complejos multi-cadena, 21 trunk passes | AGPL-3.0 | Hugging Face |
| AlphaFold 2 oficial (DeepMind) | No disponible en la informacion | MSA + plantillas | No disponible en la informacion | `google-deepmind/alphafold` |

Las tres variantes de OFoldX comparten arquitectura y tamaño (93,3 M) y difieren en las cabezas de confianza y en el número de pasadas de tronco (4 en monómero, 21 en multimer). No se dispone de datos de rendimiento comparativo entre ellas ni frente a la implementación oficial.

## Limitaciones y advertencias

- **Implementación no oficial**: la model card declara explícitamente que es una implementación no oficial de AlphaFold 2 y que el equipo de DeepMind no escribió la ficha. No debe asumirse equivalencia exacta con el repositorio oficial.
- **Licencia AGPL-3.0**: impone obligaciones copyleft; el uso comercial o la distribución de servicios basados en el modelo requiere revisión legal, ya que puede obligar a liberar el código derivado.
- **Dependencia de la librería `ofoldx`**: los pesos no son utilizables sin esa librería, lo que limita la portabilidad frente a formatos estándar.
- **Riesgo de alucinación estructural**: como todo predictor, puede generar estructuras plausibles pero incorrectas en regiones de baja confianza; es imprescindible filtrar por pLDDT y, en su caso, pTM/PAE.
- **Requisitos de entrada**: necesita MSA de calidad y, para plantillas, un checkpoint con módulo de plantillas; la calidad de la predicción depende críticamente de estas entradas.
- **Relajación Amber restringida**: solo aplica a monómeros proteicos lineales estándar y requiere OpenMM y PDBFixer.
- **Sin datos de benchmarks ni de cuantización**: no hay evidencia publicada en la ficha sobre precisión numérica frente al modelo original ni sobre soporte de cuantización.
- **Idiomas y contexto**: no aplica; no es un modelo lingüístico y no tiene ventana de contexto en el sentido habitual.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-model-2
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Librería ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess (binder design): https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial DeepMind: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
