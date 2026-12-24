# yuanfenglyu/openadmet-phare-v2

## Resumen

`yuanfenglyu/openadmet-phare-v2` es la solución presentada por el usuario yuanfenglyu al desafío OpenADMET Phare Bio Antibiotic ADMET Challenge. No se trata de un modelo de lenguaje generativo, sino de un pipeline de aprendizaje automático supervisado orientado a la predicción de propiedades ADMET (absorción, distribución, metabolismo, excreción y toxicidad) sobre 2.789 compuestos antibacterianos ciegos. El objetivo cubre una pista de regresión con cuatro endpoints (HLM_CLint, MDCK-MDR1_Papp, PPB_fu y RPTEC_Cytotoxicity) y una pista de clasificación de cardiotoxicidad hERG en tres niveles (tier 0/1/2).

El sistema se ha construido de forma iterativa entre las versiones v1 y v7, descartando candidatos que no superaban umbrales de doble validación. Combina descriptores clásicos (huellas Morgan de radio 2 y 3, descriptores RDKit), modelos de gradient boosting (HistGradientBoosting y ExtraTrees), ramas de red neuronal multitarea (MLP y ResMLP), correcciones residuales mediante kNN con puerta de similitud, stacking entre endpoints y calibración anidada por endpoint. La versión v7 añade además una rama de red neuronal sobre grafos moleculares para la tarea hERG.

La relevancia actual del modelo radica en su enfoque de ingeniería de características y validación rigurosa (Murcko scaffold GroupKFold más partición por clústeres Butina) sobre un conjunto de entrenamiento oficial de 6.509 moléculas, con resultados documentados en validación de confirmación (MA-RAE de 0,714 en regresión y MCC de 0,522 en hERG en la versión v7). La licencia es MIT y el repositorio no incluye aún resultados de leaderboard para v7, que estaba pendiente en el momento de redactar la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble híbrido: gradient boosting (HistGradientBoosting + ExtraTrees), MLP multitarea, ResMLP multitarea con embeddings ADMET-AI y ChemBERTa, y red neuronal sobre grafos moleculares |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular/molecular, no secuencial) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos cuantizados; el modelo se ejecuta en Python con scikit-learn y frameworks de deep learning) |
| Idiomas soportados | no disponible (la entrada son SMILES y descriptores moleculares, no texto natural) |
| Licencia | MIT |
| Formato de pesos | no disponible (la model card no lista artefactos de pesos; el pipeline se describe por componentes) |

## Arquitectura y entrenamiento

El pipeline parte de representaciones moleculares clásicas: huellas Morgan de radio 2 y 3 combinadas con descriptores RDKit. Sobre esas características se entrenan ensambles por endpoint con HistGradientBoosting y ExtraTrees, aplicando transformación log10 a los objetivos HLM_CLint, MDCK-MDR1_Papp y PPB_fu, y añadiendo características de transferencia externas procedentes de ChEMBL. En la versión v5 se incorporaron predicciones previas de modelos públicos de ADMET-AI (52 columnas no percentiles), características de ionización, una rama MLP multitarea y stacking OOF entre endpoints; el pseudoetiquetado se probó y se descartó porque los 50 candidatos evaluados no superaron los umbrales de validación.

La versión v6 introdujo corrección residual mediante kNN con puerta de similitud y stacking residual sobre v5, además de mezclar la predicción de hERG con un regresor continuo de rango esperado. La versión v7 añade calibración anidada por endpoint (afín para HLM_CLint, de cola para MDCK-MDR1_Papp y con puerta para PPB_fu y RPTEC_Cytotoxicity), seleccionada mediante doble validación anidada. Para hERG, v7 mezcla v6 con una rama ResMLP multitarea (embeddings de ADMET-AI y ChemBERTa, umbrales ordinales CORAL y promedio de 5 semillas) y una rama de red neuronal sobre grafos moleculares con columnas núcleo de ADMET-AI y descriptores fisicoquímicos (promedio de 3 semillas).

El entrenamiento se realizó sobre el conjunto oficial de 6.509 moléculas, validado con Murcko scaffold GroupKFold y partición por clústeres Butina sobre 5.337 moléculas de desarrollo, más un conjunto de confirmación congelado de 1.172 moléculas puntuado solo tras congelar cada receta. Los conjuntos externos de TDC se deduplicaron contra las 9.298 moléculas oficiales (SMILES canónicos, padre neutralizado, capa de conectividad de InChIKey, con cero solapamiento verificado) y finalmente no se retuvieron. No se usan pseudoetiquetas del conjunto ciego en el modelo final.

## Capacidades

- Predicción de regresión de cuatro propiedades ADMET: HLM_CLint, MDCK-MDR1_Papp, PPB_fu y RPTEC_Cytotoxicity.
- Clasificación ordinal de cardiotoxicidad hERG en tres niveles (tier 0/1/2) con umbrales CORAL.
- Procesamiento de moléculas representadas como SMILES canónicos y descriptores fisicoquímicos.
- Uso de predicciones previas de modelos públicos (ADMET-AI) y embeddings de ChemBERTa como características.
- Corrección residual por similitud molecular mediante kNN con puerta.
- Stacking entre endpoints y calibración específica por endpoint.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Cribado temprano de antibióticos candidatos: el pipeline predice simultáneamente HLM_CLint, permeabilidad MDCK-MDR1, unión a proteínas plasmáticas, citotoxicidad en RPTEC y cardiotoxicidad hERG sobre listas de SMILES, permitiendo priorizar compuestos antes de ensayos experimentales.
- Filtrado de riesgo cardiotóxico: la pista hERG con clasificación tier 0/1/2 permite descartar moléculas con alta probabilidad de bloqueo del canal hERG en fases iniciales de descubrimiento.
- Priorización por estabilidad metabólica: la predicción de HLM_CLint (aclaramiento intrínseco en microsomas hepáticos humanos) ayuda a seleccionar candidatos con menor probabilidad de degradación hepática rápida.
- Evaluación de permeabilidad y absorción: MDCK-MDR1_Papp informa sobre transporte pasivo y posible interacción con la glicoproteína P, útil para decidir qué moléculas avanzan a estudios de permeabilidad.
- Estimación de unión a proteínas plasmáticas: PPB_fu predice la fracción libre, dato crítico para el diseño de dosis y para interpretar la exposición sistémica.
- Detección de nefrotoxicidad potencial: RPTEC_Cytotoxicity señala compuestos con riesgo de daño en células epiteliales renales.
- Integración en pipelines de quimioinformática: el pipeline es ejecutable en Python (scikit-learn, RDKit, frameworks de deep learning) y puede llamarse por lotes sobre ficheros de SMILES para cribados virtuales masivos, aunque la model card no documenta una API de despliegue.

## Benchmarks y rendimiento

| Metrica | v1 | v2 | v3 | v5 | v6 | v7 |
|---|---|---|---|---|---|---|
| Regresion MA-RAE (confirmacion) | no disponible | 0,792 (estimado) | no disponible | 0,729 | 0,720 | 0,714 |
| hERG MCC (confirmacion) | no disponible | 0,490 | no disponible | no disponible | 0,509 | 0,522 |
| Regresion MA-RAE (leaderboard) | 0,79 | 0,79 | 0,77 | 0,72 (puesto 14/25) | no disponible | pendiente |
| hERG MCC (leaderboard) | 0,31 | 0,35 | 0,33 | 0,34 | no disponible | pendiente |

La model card indica que v7 se envió al leaderboard el 18 de diciembre de 2026 y el resultado estaba pendiente en el momento de redactarla. No hay comparativas publicadas frente a otros competidores más allá del puesto 14/25 de la versión v5.

## Requisitos de hardware

- VRAM estimada: no disponible. El pipeline combina modelos de gradient boosting (CPU) y ramas de redes neuronales sobre embeddings y grafos moleculares; la model card no publica tamaños de pesos ni periodo de inferencia.
- GPU recomendadas: no especificadas; las ramas ResMLP y de red sobre grafos se benefician de una GPU, pero no hay datos concretos de requisitos.
- Ejecución en consumer GPU: no documentada; al tratarse de modelos tabulares y de grafos de escala moderada (conjunto de entrenamiento de 6.509 moléculas), es plausible su ejecución en GPU de consumer, pero no hay datos verificables.
- Opciones de despliegue: no documentadas en la model card; el repo de Hugging Face no lista pipeline ni artefactos de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| yuanfenglyu/openadmet-phare-v2 (este) | Ensamble híbrido (GBDT + MLP + ResMLP + GNN) con stacking y calibración | 6.509 moléculas oficiales del reto | MIT | Hugging Face (versión v7 del pipeline) |
| ADMET-AI | Modelo público de predicción ADMET usado aquí como feature prior | no auditado completamente contra el reto | no disponible | no disponible en esta ficha |
| ChemBERTa | Modelo de lenguaje de moléculas usado como feature prior | pretraining no auditado completamente | no disponible | no disponible en esta ficha |

No hay datos públicos en la información proporcionada para comparar resultados frente a otros participantes del reto más allá del puesto 14/25 de la versión v5.

## Limitaciones y advertencias

- El conjunto de confirmación de 1.172 moléculas se ha observado repetidamente entre versiones: actúa como puerta de regresión, no como prueba ciega imparcial, por lo que las métricas de confirmación pueden ser optimistas.
- Las versiones de la model card pueden inducir a confusión: el repositorio se llama `v2` pero el método descrito corresponde a v7; no está claro qué artefacto concreto se publica en el Hub.
- Los modelos previos (ADMET-AI y ChemBERTa) usados como características tienen corpus de preentrenamiento no auditados frente al conjunto del reto, lo que introduce riesgo de fuga de datos no medible.
- El pipeline depende de características externas (predictores ADMET-AI, embeddings ChemBERTa, datos de ChEMBL) que deben reproducirse con versiones concretas para obtener los resultados reportados.
- No hay evaluación de dominios moleculares fuera del conjunto del reto antibacteriano; la generalización a fármacos no antibacterianos es incierta.
- Licencia MIT permite uso comercial, pero debe revisarse la licencia de los componentes externos (ADMET-AI, ChemBERTa, ChEMBL) usados en la tubería.
- El modelo no es lingüístico ni soporta texto, visión o audio; cualquier uso fuera de predicción ADMET molecular es inapropiado.
- No existen datos de sesgo ni de robustez frente a compuestos fuera de distribución (sales, mezclas, macromoléculas).

## Enlaces

- Hugging Face: https://huggingface.co/yuanfenglyu/openadmet-phare-v2
- No se han encontrado otros enlaces relevantes (paper, repo, demo) en la información proporcionada.
