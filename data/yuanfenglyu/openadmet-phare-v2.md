# yuanfenglyu/openadmet-phare-v2

## Resumen

`yuanfenglyu/openadmet-phare-v2` no es un modelo de lenguaje, sino un conjunto de modelos de aprendizaje automatico tabular y de fingerprints moleculares publicado en el contexto del OpenADMET Phare Bio Antibiotic ADMET Challenge. Su objetivo es predecir propiedades ADMET (absorcion, distribucion, metabolismo, excrecion y toxicidad) para un conjunto ciego de 2.789 compuestos antibacterianos, cubriendo cuatro tareas de regresion (HLM_CLint, MDCK-MDR1_Papp, PPB_fu y RPTEC_Cytotoxicity) y una tarea de clasificacion hERG en tres niveles (tier 0/1/2).

El enfoque combina descriptores clasicos de quimioinformatica (fingerprints de Morgan con radio 2 y 3, mas el conjunto de descriptores de RDKit) con ensamblados de HistGradientBoosting y ExtraTrees, seleccionados por endpoint y promediados sobre tres semillas. La version v2 mejora los resultados de validacion de la v1 en todos los endpoints, destacando la mejora en la tarea de hERG (MCC de 0,439 a 0,490) y en RPTEC (RAE de 0,917 a 0,895).

Es relevante porque ilustra un caso practico de modelado QSAR/ADMET con validacion rigurosa basada en scaffolds de Murcko y agrupamiento de Butina, y porque su licencia MIT permite reutilizacion sin restricciones en pipelines de descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de modelos de arboles (HistGradientBoosting + ExtraTrees) sobre descriptores tabulares y fingerprints moleculares |
| Parametros totales | No disponible (no es una red neuronal; el numero de parametros depende de los arboles entrenados por endpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular por molecula, no secuencial) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No aplica (entrada numerica y fingerprints) |
| Licencia | MIT |
| Formato de pesos | No disponible en la model card (artefactos de arboles, presumiblemente serializados con la libreria de entrenamiento) |

## Arquitectura y entrenamiento

El modelo no emplea redes neuronales ni transformers. La representacion de cada molecula se construye con fingerprints de Morgan (radio 2 y radio 3) combinados con el conjunto de descriptores de RDKit, con seleccion de caracteristicas especifica por endpoint. Sobre esas caracteristicas se entrenan ensamblados de HistGradientBoosting y ExtraTrees, con pesos por endpoint determinados a partir de la puntuacion de validacion y promediado sobre tres semillas.

Para la tarea de hERG se usa una fusion de un clasificador y una regresion de inhibicion con pesos 0,6/0,4. Los objetivos de regresion HLM_CLint, MDCK-MDR1_Papp y PPB_fu se transforman con log10. La validacion combina GroupKFold por scaffolds de Murcko y particiones por cluster de Butina para simular el split oficial por clusters, ademas de un conjunto de confirmacion independiente congelado de 1.172 moleculas no usado en la seleccion de modelos. El proceso de iteracion consto de tres rondas: comparacion de caracteristicas con doble validacion, comparacion de modelos con ajuste de hiperparametros y ensamblado por semillas (descartando en su mayoria la fusion multitarea), y ensamblado ponderado por endpoint.

## Capacidades

- Prediccion de regresion ADMET para cuatro endpoints: HLM_CLint, MDCK-MDR1_Papp, PPB_fu y RPTEC_Cytotoxicity.
- Clasificacion de riesgo de hERG en tres niveles (tier 0/1/2).
- Generacion de representaciones moleculares mediante fingerprints de Morgan (radio 2 y 3) y descriptores de RDKit.
- Seleccion de caracteristicas y ponderacion de ensamblados especifica por endpoint.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Cribado virtual temprano en descubrimiento de antibioticos: el modelo permite puntuar un lote de compuestos candidatos en los cuatro endpoints de regresion y priorizar los que muestran mejor perfil de estabilidad metabolica (HLM_CLint) y permeabilidad (MDCK-MDR1_Papp).
- Filtrado de riesgo cardiaco: la clasificacion hERG en tiers 0/1/2 sirve como filtro previo para descartar compuestos con alta probabilidad de bloqueo del canal hERG antes de ensayos experimentales.
- Priorizacion de bibliotecas quimicas: con 2.789 compuestos ciegos evaluados en el reto, el pipeline es directamente aplicable a bibliotecas internas de cualquier proyecto de quimica medicinal.
- Evaluacion de citotoxicidad renal: la prediccion de RPTEC_Cytotoxicity permite descartar compuestos con perfil toxico en celulas epiteliales renales proximales.
- Analisis de union a proteinas plasmaticas: la prediccion de PPB_fu (fraccion libre) informa sobre la exposicion sistemica esperada y ayuda a ajustar dosis en etapas preclinicas.
- Reproduccion y extension de pipelines QSAR: al estar bajo licencia MIT y basarse en RDKit y modelos de arboles, es facil de integrar en flujos existentes de quimioinformatica y de reentrenar con datos propios.
- Benchmark interno de metodologias ADMET: sirve como referencia de validacion con scaffolds de Murcko y clusters de Butina para comparar nuevos enfoques (por ejemplo, GNN o modelos fundacionales quimicos) frente a un baseline clasico robusto.

## Benchmarks y rendimiento

Resultados de validacion en el conjunto de confirmacion independiente (1.172 moleculas), comparando v1 y v2:

| Endpoint | Metrica | v1 | v2 |
|---|---|---|---|
| HLM_CLint | RAE | 0,879 | 0,872 |
| MDCK-MDR1_Papp | RAE | 0,764 | 0,758 |
| PPB_fu | RAE | 0,659 | 0,644 |
| RPTEC_Cytotoxicity | RAE | 0,917 | 0,895 |
| hERG | MCC | 0,439 | 0,490 |

Resultados en el leaderboard del reto (envio v1 del 2026-12-15): MA-RAE de regresion 0,79 y MCC de hERG 0,31. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de ensamblados de arboles sobre descriptores tabulares, la inferencia se ejecuta en CPU y el consumo de memoria depende del numero y profundidad de los arboles por endpoint.
- GPU recomendadas: no aplica; no se requiere GPU para inferencia.
- Cabe en consumer GPU: no aplica (no necesita GPU).
- Opciones de despliegue: integracion como script de Python con RDKit para la generacion de descriptores y la libreria de entrenamiento correspondiente para cargar los modelos de arboles. No se documentan servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI, que no son aplicables.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia conceptual de la misma categoria (prediccion ADMET con modelos clasicos), cabria comparar con pipelines basados en Random Forest o XGBoost sobre descriptores de RDKit, pero no se dispone de cifras verificables para establecer una comparativa numerica.

## Limitaciones y advertencias

- El modelo esta entrenado con el conjunto oficial de 6.509 moleculas del reto; su generalizacion fuera de la distribucion quimica de ese conjunto no esta garantizada.
- Los resultados de validacion provienen de un conjunto de confirmacion independiente de 1.172 moleculas, pero no se reportan intervalos de confianza ni analisis de dominios de aplicabilidad.
- El rendimiento en el leaderboard (MA-RAE 0,79 y MCC 0,31 para la v1) es notablemente inferior al de validacion interna, lo que sugiere posible desajuste entre el split de validacion y el conjunto ciego oficial.
- No se documentan sesgos especificos, pero los modelos QSAR heredan los sesgos de la quimica presente en el conjunto de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones poco fiables para compuestos fuera del espacio quimico cubierto.
- La licencia MIT permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- No se especifican los formatos de serializacion de los pesos ni las versiones exactas de las librerias, lo que puede complicar la reproduccion exacta en produccion.
- El modelo no es un modelo de lenguaje: no debe utilizarse para tareas de generacion de texto, codigo o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yuanfenglyu/openadmet-phare-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
