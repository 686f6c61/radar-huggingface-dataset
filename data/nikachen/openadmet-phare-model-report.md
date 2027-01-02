# NIKAchen/openadmet-phare-model-report

## Resumen

`NIKAchen/openadmet-phare-model-report` no es un modelo de lenguaje, sino un repositorio de documentacion tecnica que describe las soluciones presentadas por el autor (NIKAchen) al reto OpenADMET x Phare Bio Blind Challenge, centrado en la prediccion de propiedades ADMET (absorcion, distribucion, metabolismo, excrecion y toxicidad) de compuestos quimicos. El repositorio cubre dos entregas: una de regresion (E112, presentada el 2 de enero de 2027) y otra de clasificacion de cardiotoxicidad hERG (E83, presentada el 30 de diciembre de 2026).

El informe detalla un pipeline de ML tabular y molecular que combina embeddings congelados de un codificador quimico (surrogate-ADME de OpenADMET, 2.048 dimensiones), descriptores RDKit, predicciones de modelos auxiliares y algoritmos de gradient boosting (LightGBM) y regresion con Transfer Tabular (TabICLv2) y SVR. Los datos empleados son el conjunto oficial del reto, con 6.509 compuestos de entrenamiento y 2.789 ciegos, validados mediante particiones por clustering estructural y pruebas de estres con similitud de Tanimoto.

Su relevancia radica en la transparencia metodologica: expone las metricas de desarrollo (RAE macro promedio de 0,705 en E112 frente a 0,721 en E92), documenta las limitaciones de independencia estructural respecto a los datos de preentrenamiento del codificador y aclara que ni el codigo ni los modelos entrenados se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neural unico; pipeline de ML tabular/molecular con ensambles de LightGBM, TabICLv2 (regresion transfer tabular), SVR con kernel RBF y features derivadas de un codificador quimico congelado (surrogate-ADME, 2.048 dimensiones) |
| Parametros totales | No disponible (el repositorio es solo documentacion; no se publican modelos entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (tarea de prediccion de propiedades sobre moleculas, no procesamiento de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (documentacion y tags) |
| Licencia | No disponible (no declarada en el repositorio) |
| Formato de pesos | No disponible (pesos no publicados) |

## Arquitectura y entrenamiento

El pipeline descrito en el informe no es un transformer de lenguaje, sino un ensamble especifico para cada endpoint ADMET. Para los tres endpoints de regresion continua (aclaramiento hepatico HLM, permeabilidad MDCK-MDR1 y fraccion no enlazada en plasma humano al 10%), E112 emplea como componente principal un codificador surrogate-ADME de OpenADMET congelado de 2.048 dimensiones (`surrogate_adme__s42.pt`, revision `0f8201d06c4656c3f97bc244ce2dc18ac2881be9`). A cada fold de entrenamiento se le ajusta estandarizacion y un PCA de 128 componentes, y se anaden 217 descriptores RDKit y nueve predicciones de propiedades externas imputadas por mediana del fold. La regresion con TabICLv2 usa cuatro estimadores con semilla 20261222 y se mezcla en espacio log con el ensamble E92 anterior. E92 combina un predictor LightGBM L1 sobre caracteristicas del surrogate con un ensamble historico de arboles de fingerprints y descriptores, TabICL y propiedades externas. Las predicciones de PPB en log se limitan a cero por arriba.

Para RPTEC (muerte celular, escala original de porcentaje) se promedian el ensamble previo de fingerprints/arboles y el TabICL de descriptores con cinco regresores SVR de kernel RBF sobre embeddings del surrogate centrados y normalizados L2, con C=1, epsilon=0,1, estandarizacion de objetivos por fold y gamma calculado como la mediana inversa de distancias al cuadrado sobre 4.096 pares muestreados.

La tarea de clasificacion hERG (inhibicion a 10 µM, E83) se resuelve con LightGBM sobre el embedding del surrogate congelado, descriptores RDKit y predicciones de propiedades externas: 500 arboles, 15 hojas, tamano minimo de hoja 30, tasa de aprendizaje 0,035, penalizacion L2 de 5 y semilla 20261230. Se promedian cinco vectores de probabilidad de clase y se elige el tier mas probable. La validacion usa cinco folds por clustering estructural, una segunda particion de clusters y pruebas de estres eliminando compuestos de entrenamiento con similitud Tanimoto de Morgan superior a 0,5 respecto a cualquier compuesto retenido. Los datos externos provienen de repositorios publicos de OpenADMET (`herg-chemeleon-baseline`, `microsomal-clearance-chemeleon-v1`, `permeability-logd-ppb-chemeleon-baseline`) tras filtrado estructural.

## Capacidades

- Prediccion de propiedades ADMET de compuestos quimicos: aclaramiento hepatico humano (HLM), permeabilidad MDCK-MDR1, fraccion no enlazada en plasma humano al 10% (PPB) y muerte celular RPTEC.
- Clasificacion de inhibicion de hERG a 10 µM por tiers de probabilidad.
- Extraccion de representaciones moleculares mediante el codificador surrogate-ADME de OpenADMET congelado (2.048 dimensiones).
- Calculo de 217 descriptores RDKit como caracteristicas complementarias.
- Integracion de predicciones de modelos auxiliares externos (potencia hERG, aclaramiento microsomal humano/rojo/raton, logD, permeabilidad Caco-2 bidireccional, union a proteinas plasmaticas humana y de raton).
- Capacidad de validacion por clustering estructural y pruebas de estres con similitud de Tanimoto.
- No es un modelo de generacion de texto, codigo ni razonamiento; no soporta tool calling, agentes ni conversacion multi-turno.

## Casos de uso

- Filtrado temprano de candidatos en descubrimiento de farmacos: el pipeline predice aclaramiento hepatico y permeabilidad para cribar bibliotecas de compuestos antes de sintesis o ensayos in vitro, reduciendo costes y acelerando las fases iniciales del desarrollo.
- Evaluacion de riesgo de cardiotoxicidad: la clasificacion hERG de E83 (MCC local de 0,512 en la particion primaria) permite ordenar compuestos por probabilidad de bloqueo del canal hERG antes de avanzar a ensayos de seguridad cardiovascular.
- Optimizacion de farmacocinetica: la prediccion de fraccion no enlazada en plasma (PPB) ayuda a estimar la fraccion libre disponible para interaccion con el objetivo terapeutico y a ajustar dosis en modelos PK/PD.
- Evaluacion de toxicidad renal: la prediccion de muerte celular RPTEC (muerte celular en celulas epiteliales renales proximas) se emplea para descartar muestras con riesgo de nefrotoxicidad en fases tempranas.
- Reproduccion academica de metodologias ADMET en retos abiertos: investigadores pueden replicar el esquema de validacion por clustering estructural y las pruebas de estres con Tanimoto para evaluar sus propios modelos de forma mas rigurosa.
- Benchmarking de modelos de prediccion de propiedades: las metricas RAE de desarrollo publicadas para E92 y E112 (macro promedio 0,721 y 0,705 respectivamente) sirven de referencia para comparar nuevas aproximaciones sobre el mismo conjunto de datos.
- Documentacion de limitaciones de independencia estructural: el informe identifica 606 estructuras parentales de entrenamiento y 24 ciegas presentes en la fuente publica del surrogate, util para disenar particiones experimentales mas limpias en estudios futuros.

## Benchmarks y rendimiento

Resultados de desarrollo (RAE, menor es mejor) reportados en la model card:

| Endpoint | E92 | E112 |
|---|---:|---:|
| HLM | 0,816516 | 0,807153 |
| MDCK | 0,700524 | 0,686568 |
| PPB | 0,535497 | 0,500881 |
| RPTEC | 0,834141 | 0,825513 |
| Macro promedio | 0,721669 | 0,705029 |

Clasificacion hERG (E83):

| Particion | MCC local |
|---|---:|
| Primaria | 0,5120 |
| Secundaria | 0,5098 |

Nota: el propio autor advierte que las etiquetas de desarrollo se reutilizaron para seleccion de modelo y las puntuaciones pueden ser optimistas. Las puntuaciones oficiales del reto ciego se reportan por separado por el organizador y no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- No disponible. El repositorio contiene unicamente documentacion; no se publican pesos ni codigo, por lo que no pueden estimarse requisitos de inferencia.
- Segun la descripcion del pipeline, el entrenamiento/inferencia requeriria recursos comodamente disponibles en GPU consumer (por ejemplo, RTX 4090) o incluso CPU para LightGBM y SVR, dado que no se entrena ningun modelo neural: el codificador usado esta congelado y es de 2.048 dimensiones.
- No se indican marcos de despliegue (vLLM, llama.cpp, Ollama, TGI no aplican al formato de la solucion).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible: el repositorio es una documentacion de solucion a un reto especifico (OpenADMET x Phare Bio Blind Challenge) sin modelos publicados. No hay informacion suficiente para establecer comparaciones con EarlyADMET, Chemprop, DeepPurpose u otras librerias de prediccion ADMET.

## Limitaciones y advertencias

- El repositorio es exclusivamente documental: no contiene codigo, pesos ni pipeline ejecutable; no puede usarse para inferencia directa.
- Riesgo de optimismo en las metricas: el propio autor indica que las etiquetas de desarrollo se reutilizaron para seleccion de modelo y que las puntuaciones RAE y MCC publicadas pueden ser optimistas.
- Independencia estructural no garantizada: el codificador surrogate-ADME de OpenADMET se entrena con datos publicos derivados de mediciones propietarias, y se han detectado 606 estructuras parentales de entrenamiento y 24 ciegas en la fuente publica del surrogate. La inclusion exacta en el preentrenamiento del codificador es incierta.
- Sesgo metodologico en las predicciones externas: las predicciones de modelos auxiliares se usan como caracteristicas pese a que las condiciones experimentales difieren entre fuentes.
- No es un modelo de lenguaje ni soporta tareas de texto, codigo o razonamiento; su alcance se limita a endpoints ADMET concretos.
- Licencia no declarada: no puede asumirse permisos de uso comercial ni de redistribucion.
- Resultados oficiales del reto ciego no disponibles en el repositorio; las cifras citadas son de desarrollo.
- SHA256 del CSV de regresion E112: `230585a2707cde49bf19a7003d7b397c48dd8b7d055be2518a28caa3b022b709`, util para verificar integridad si se obtiene la submission.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NIKAchen/openadmet-phare-model-report
- Conjunto de datos oficial del reto: https://huggingface.co/datasets/openadmet/pharebio-challenge-train-test
- Codificador surrogate-ADME de OpenADMET: https://huggingface.co/openadmet/chemprop-foundation-pretraining-weights
- Publicacion asociada al codificador: https://doi.org/10.1038/s41467-024-49979-3
- Repositorio auxiliar hERG: https://huggingface.co/openadmet/herg-chemeleon-baseline (referenciado en la model card)
- Repositorio auxiliar de aclaramiento microsomal: https://huggingface.co/openadmet/microsomal-clearance-chemeleon-v1 (referenciado en la model card)
- Repositorio auxiliar de permeabilidad/logD/PPB: https://huggingface.co/openadmet/permeability-logd-ppb-chemeleon-baseline (referenciado en la model card)
