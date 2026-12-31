# opoku-kwame/novartis-adaptive-coxnet

## Resumen

`opoku-kwame/novartis-adaptive-coxnet` no es un modelo de lenguaje: es un pipeline de supervivencia estadistica basado en CoxNet (regresion de Cox penalizada con red elastica y ponderacion adaptativa) publicado como repositorio de Hugging Face con 0,0 GB de contenido. Su objetivo es predecir un riesgo continuo de progresion (`prediction`) en pacientes con cancer de mama a partir de registros clinicos recogidos hasta el dia 99, en el marco de la competicion de codigo de Kaggle "Novartis Breast Cancer Progression Prediction".

El sistema combina cinco familias de CoxNet regularizadas entrenadas con validacion cruzada anidada y evaluadas mediante Harrell's C-index estratificado por dominio. El mejor componente, `adaptive_coxnet`, alcanza un C-index OOF anidado de 0,6412 con 351 caracteristicas y 50,5 coeficientes no nulos de media. Es relevante ahora porque aborda un problema critico de generalizacion entre dominios: el conjunto de entrenamiento solo contiene registros observacionales (`STUDYTYPE = 2`) mientras que el 50 % de la metrica final proviene de ensayos intervencionistas (`STUDYTYPE = 1`) no vistos en entrenamiento.

El repositorio no contiene pesos binarios, licencia, idiomas ni pipeline declarados en la plataforma, por lo que debe entenderse como codigo y metodologia en lugar de un artefacto de inferencia listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoxNet: regresion de Cox penalizada con red elastica y ponderacion adaptativa (modelo estadistico de supervivencia, no red neuronal) |
| Parametros totales | no disponible (el pipeline reporta 50,5 coeficientes no nulos de media en `adaptive_coxnet` sobre 351 caracteristicas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de datos fija: registros clinicos hasta el landmark del dia 99) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio contiene codigo Python y documentacion (ARCHITECTURE.md, LEARN.md) con tamano de repo de 0,0 GB |

## Arquitectura y entrenamiento

El pipeline entrena cinco familias complementarias de CoxNet dentro de un bucle de validacion cruzada estrictamente anidado (`3x5` o `5x5` folds externos y `4` folds internos para el ajuste de hiperparametros), con un solver exacto de Efron vectorizado en NumPy y backend opcional de `scikit-survival`. Los cinco modelos son `adaptive_coxnet` (351 caracteristicas, Ridge-Cox en dos etapas seguido de pesos de red elastica adaptativa), `domain_invariant` (224 caracteristicas, sin columnas dispersas de conteo MedDRA/ATC), `bagged_subspace` (224 caracteristicas, 60 modelos CoxNet con bootstrap al 85 % y subespacio aleatorio al 65 %), `weighted_penalty` (351 caracteristicas, penalizacion por grupos de 0,75x a 4,50x) y `stratified_denovo` (224 caracteristicas, riesgos base de Efron estratificados entre `de_novo` y `recurrent`).

Los pesos de enrutamiento para `STUDYTYPE = 1` son 0,40 para `adaptive_coxnet`, 0,25 para `domain_invariant`, 0,25 para `bagged_subspace`, 0,05 para `stratified_denovo` y 0,05 para `weighted_penalty`. El preprocesamiento se deriva del analisis exploratorio: se excluyen `QRSINTERV` y `PRINTERV` por valores faltantes sistematicos en `STUDYTYPE = 1`, se recorta `QTCFTIME` a `[300, 600]` tras detectar valores de hasta 952,9 ms, se agregan por media los duplicados del mismo dia (1 par en `ECOG.csv`, 13 pares en `ECG.csv`) y las tablas longitudinales se resumen con estadisticos invariantes a la cadencia de visitas (`first`, `last`, `mean`, `delta`, `range`, `slope90`, `ewma99`).

El entrenamiento utiliza 1.146 filas con 606 eventos (52,9 %) y `PROGRESSDAY` en el rango [100, 2515], todas ellas `STUDYTYPE = 2`. Se documentan columnas con alias especificos de estudio (`THERAPY5` y 56 columnas `CMATC_*`) que son cero en entrenamiento y activas en el test intervencionista, ademas de tres columnas `SAEHLG_*` (10, 29, 37) constantes en entrenamiento.

## Capacidades

- Estimacion de riesgo de progresion continuo como puntuacion de riesgo: valores altos indican supervivencia libre de progresion mas corta.
- Analisis de supervivencia con censura por la derecha mediante regresion de Cox penalizada.
- Generalizacion a dominio no visto: enrutamiento diferenciado con pesos especificos para `STUDYTYPE = 1`.
- Prediccion con datos longitudinales censurados al landmark del dia 99, con estadisticos invariantes a la cadencia de visitas.
- Reduccion de dimensionalidad implicita: seleccion de caracteristicas de 351 a 50,5 coeficientes no nulos de media.
- Diagnostico por subgrupos: reporta C-index por `de_novo`/`recurrent`, franja de edad, linea terapeutica (`therapy1_serd`, `therapy2_nsai`) y disponibilidad de `QS`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: no es un modelo generativo.

## Casos de uso

- Investigacion en bioestadistica y oncologia: replicar el pipeline completo con validacion anidada para comparar metodologias de supervivencia con censura en cohortes de cancer de mama.
- Clasificacion de riesgo en cohortes clinicas: ordenar pacientes por `prediction` para priorizar seguimiento intensivo, usando el C-index como metrica de validacion.
- Estudio de transferencia entre dominios: analizar el comportamiento de `domain_invariant` frente a `weighted_penalty` cuando el conjunto de entrenamiento solo contiene registros observacionales y el test incluye ensayos intervencionistas.
- Seleccion de variables en ensayos clinicos: aprovechar la reduccion de 351 a ~50 coeficientes no nulos para justificar que biomarcadores y variables longitudinales entran en el score final.
- Analisis de subgrupos terapeuticos: evaluar el rendimiento diferencial por regimen (`therapy1_serd`, `therapy2_nsai`) y franja de edad para detectar sesgos de rendimiento antes de desplegar un score.
- Docencia y formacion: ARCHITECTURE.md y LEARN.md sirven como material didactico sobre regresion de Cox penalizada, Efron, ponderacion adaptativa y validacion cruzada anidada.

## Benchmarks y rendimiento

Resultados OOF anidados (`3x5` externo, `4` folds internos, backend NumPy):

| Modelo | Caracteristicas | C medio por fold | C OOF anidado [IC 95 %] | Uno IPCW C | No nulos de media |
|---|---:|---:|---:|---:|---:|
| `adaptive_coxnet` | 351 | 0,6370 ± 0,0213 | 0,6412 [0,6247; 0,6651] | 0,6319 | 50,5 |
| `domain_invariant` | 224 | 0,6332 ± 0,0227 | 0,6387 [0,6196; 0,6627] | 0,6279 | 77,9 |
| `bagged_subspace` | 224 | 0,6366 ± 0,0201 | 0,6385 [0,6198; 0,6624] | 0,6310 | 215,8 |
| `weighted_penalty` | 351 | 0,6356 ± 0,0257 | 0,6380 [0,6202; 0,6633] | 0,6305 | 70,0 |
| `stratified_denovo` | 224 | 0,6306 ± 0,0208 | 0,6345 [0,6160; 0,6598] | 0,6252 | 72,3 |

Diagnostico por subgrupos (Harrell's C OOF anidado):

| Subgrupo | n | `adaptive_coxnet` | `domain_invariant` | `bagged_subspace` |
|---|---:|---:|---:|---:|
| `de_novo` | 393 | 0,5931 | 0,5745 | 0,5699 |
| `no_prior_med` | 524 | 0,6133 | 0,5979 | 0,5949 |
| `recurrent` | 699 | 0,6530 | 0,6553 | 0,6563 |
| `age_young_1_2` | 364 | 0,6047 | 0,6070 | 0,6090 |
| `age_older_3_5` | 782 | 0,6469 | 0,6446 | 0,6440 |
| `therapy1_serd` | 238 | 0,6308 | 0,6410 | 0,6455 |
| `therapy2_nsai` | 870 | 0,6357 | 0,6286 | 0,6274 |
| `has_qs` | 889 | 0,6470 | 0,6424 | 0,6426 |

En una ablation previa frente a un CoxNet plano sin ponderar sobre las 351 caracteristicas (0,6331 de C OOF, 0,5475 en `de_novo`, 0,5800 en `no_prior_med`), `adaptive_coxnet` mejora el C-index global en +0,0081, `de_novo` en +0,0456 y `no_prior_med` en +0,0333. Senales pronosticas individuales reportadas: `last_endday` de la ultima linea de `PriorMED` (C condicional 0,5998), rango de `QS1.SCORE2` (0,5472), rango de `QS1.SCORE3` (0,5377), rango de `ECOG` (0,5409) y delta de `ECG.QTCFTIME` (0,5276).

## Requisitos de hardware

- No requiere GPU: el solver por defecto solo necesita Python 3.10+ y NumPy.
- VRAM estimada: 0 GB; el cuello de botella es CPU y memoria RAM para la matriz de 1.146 filas x 351 caracteristicas y los 60 modelos del `bagged_subspace`.
- GPU recomendadas: ninguna necesaria; opcionalmente cualquier GPU para el backend de `scikit-survival` o para experimentos con librerias alternativas.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ejecucion como script de Python con NumPy; no aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Los datos de la competicion no se distribuyen en el repositorio y no se reportan tiempos de entrenamiento o inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adaptive_coxnet` | ~50,5 coeficientes no nulos | no aplica (landmark dia 99) | C-index OOF 0,6412 [0,6247; 0,6651] | no disponible | Repo de codigo, sin pesos (0,0 GB) |
| CoxNet plano sin ponderar (ablation del mismo autor) | 351 caracteristicas | no aplica | C-index OOF 0,6331 | no disponible | Referencia interna de la model card |
| `domain_invariant` | ~77,9 coeficientes no nulos | no aplica | C-index OOF 0,6387 | no disponible | Mismorepo |
| `bagged_subspace` | ~215,8 coeficientes no nulos | no aplica | C-index OOF 0,6385 | no disponible | Mismo repo |

No se han documentado comparaciones externas frente a otros metodos de supervivencia (Random Survival Forest, DeepSurv, XGBoost con objetivo de Cox) en la informacion disponible.

## Limitaciones y advertencias

- Dominio no visto: el entrenamiento contiene 0 filas de `STUDYTYPE = 1` mientras ese cohorte aporta el 50 % de la metrica final, por lo que el rendimiento en el test intervencionista es incierto.
- Columnas definidas solo en el dominio intervencionista: `THERAPY5` y 56 columnas `CMATC_*` son invariantes en entrenamiento, y `SAEHLG_10` tambien se activa solo en test; el modelo no puede aprender su efecto.
- Exclusion de variables por protocolo: `QRSINTERV` y `PRINTERV` se descartan porque siempre faltan en `STUDYTYPE = 1`.
- C-index modesto en subgrupos: 0,5931 en `de_novo` y 0,6133 en `no_prior_med`, por debajo de 0,60 en el primer caso, lo que limita la fiabilidad del score en pacientes sin linea previa.
- No es un modelo generativo ni un LLM: no aplican etiquetas think, tool calling, agentes ni razonamiento multi-paso.
- Riesgo de sobreajuste al esquema de competicion: los pesos de enrutamiento (`STUDYTYPE1_PRIOR_WEIGHTS`) estan fijados manualmente y no se ha documentado una validacion externa independiente.
- Sin licencia declarada: no se especifican condiciones de uso comercial, redistribucion ni atribucion; el uso en produccion clinica requiere aclaracion legal y validacion regulatoria ajena al repositorio.
- Sin pesos ni binarios: el repositorio tiene 0,0 GB y no incluye artefactos de inferencia; el modelo debe reentrenarse desde el codigo.
- Datos de la competicion no incluidos: los archivos de Kaggle deben obtenerse por separado y respetar sus terminos.
- Sin idiomas declarados ni pipeline de Hugging Face: no es desplegable como modelo de la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/opoku-kwame/novartis-adaptive-coxnet
- Competicion de Kaggle: https://www.kaggle.com/competitions/novartis-breastcancer
- Arquitectura del sistema (referenciado en la model card): ARCHITECTURE.md dentro del repositorio
- Guia de analisis de supervivencia y CoxNet (referenciada): LEARN.md dentro del repositorio
- Configuracion con pesos de enrutamiento: src/config.py dentro del repositorio
- Papers, blogs, demos y repositorios adicionales: no disponibles en la informacion proporcionada.
