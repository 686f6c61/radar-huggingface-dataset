# PxALabs/irg-xgboost-longk

## Resumen

`PxALabs/irg-xgboost-longk` es un conjunto de 21 clasificadores XGBoost que predicen si una ventana de 1.000 pb del genoma humano es un elemento regulador candidato (cCRE: PLS, pELS o dELS) de un biosample concreto, frente a fondo genómico emparejado por contenido GC. Lo publica PxALabs como parte del proyecto `interpretable-regulatory-genomics` y se entrenó sobre el dataset `PxALabs/encode-regulatory-elements`, derivado de ENCODE SCREEN v4 y del genoma de referencia GRCh38.

El objetivo experimental era comprobar si características k-mer más largas (8-mers, 65.536 rasgos dispersos) o con huecos (tres k-mers con peso 6 y offsets definidos, 3 x 4.096 rasgos) reproducen la pequeña ventaja que mostraban las CNN sobre los modelos de 6-mers en GM12878. El resultado es negativo: los modelos son menos precisos que los de 6-mers. Se publican como artefacto de investigación documentado, no como modelos recomendados para uso productivo.

No hay modelos de lenguaje ni pesos preentrenados implicados: son clasificadores tabulares de boosting de gradiente sobre frecuencias de k-mers, con modelos nativos `.ubj` de XGBoost y un script de extracción de características (`longk_features.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient-boosted decision trees), hasta 6.000 árboles, `max_bin` 64, early stopping 100 |
| Parametros totales | No disponible (no es una red neuronal; 21 modelos binarios `.ubj`, repo de 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada fija de 1.000 pb de ADN |
| Tipos de cuantizacion | No aplica (modelos nativos XGBoost en `.ubj`; no hay cuantización de pesos) |
| Idiomas soportados | No aplica (entrada de secuencias de ADN; no es multilingüe) |
| Licencia | MIT |
| Formato de pesos | XGBoost nativo `.ubj` (sin pickle); manifiesto SHA-256 en `MANIFEST.sha256` |

## Arquitectura y entrenamiento

Cada modelo es un clasificador binario XGBoost entrenado sobre características dispersas en formato CSR: frecuencias de k-mers presentes en la ventana, con los k-mers ausentes como ceros (tratados como missing por XGBoost). Hay tres familias de características: `k8` (frecuencias de 8-mers, 65.536 rasgos, semillas 0-2), `spaced` (tres k-mers con peso 6 y offsets 0,1,3,4,6,7 / 0,1,4,6,7,8 / 0,2,3,5,6,8, 3 x 4.096 rasgos, semillas 0-2) y `k6_ctrl` (6-mers por el mismo pipeline disperso, solo semilla 0, como control). Los biosamples son `tcell`, `k562` y `gm12878`.

El split de datos es idéntico al de los notebooks 07-14 del proyecto: entrenamiento en cromosomas chr1-14, X e Y; validación en chr15-18; test en chr19-22. Por biosample y conjunto de características se probaron dos configuraciones: la configuración seleccionada en el notebook 11 (C0) y la misma con `colsample_bytree` reducido a la mitad (C1); se eligió la de mejor AUROC en validación para las semillas finales, sin usar nunca los cromosomas de test para seleccionar. El entrenamiento se ejecutó en un kernel de Kaggle (`purvanshj009/irg-15-longk-xgb` v2) con XGBoost 3.4.1 en GPU.

## Capacidades

- Clasificación binaria tabular: predice si una ventana de 1.000 pb es un cCRE (PLS, pELS o dELS) de un biosample concreto frente a fondo genómico emparejado por GC.
- Extracción de características de secuencia de ADN mediante `longk_features.py` (`sparse_feats`, `MASKS`): frecuencias de 8-mers y de k-mers con huecos con offsets fijos.
- Modelos específicos por biosample: `tcell`, `k562` y `gm12878`.
- Soporte de tres semillas por configuración para estimar la dispersión entre semillas.
- No incluye tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- Control de pipeline (`k6_ctrl`) para aislar el efecto de las características frente al efecto del pipeline disperso.

## Casos de uso

- Reproducción de un resultado negativo en investigación: usar los 21 modelos y las tablas de `results/` para verificar que las características k-mer largas o con huecos no igualan a las CNN en GM12878, documentando la brecha de 0,018 (ShallowCNN, IC 95 % +0,012 a +0,024) y 0,025 (AttnCNN, +0,019 a +0,031) en el subconjunto emparejado.
- Línea base interpretable para genómica reguladora: los árboles de XGBoost permiten inspeccionar la importancia de k-mers concretos en la predicción de cCREs, algo más difícil en una CNN.
- Auditoría de pipelines de características: el modelo `k6_ctrl` sirve para medir cuánto del déficit de AUROC (0,0015-0,0047 en el test completo, semilla 0) proviene del pipeline disperso y no de las características.
- Validación de integridad de artefactos: el manifiesto SHA-256 y el informe de re-puntuación (`verification/rescore_report.md`, diferencia máxima 4,7e-08 frente a los AUROC registrados) permiten auditar la reproducibilidad de los pesos antes de reutilizarlos.
- Docencia y métodos de evaluación: el protocolo con split por cromosomas, emparejamiento GC/CpG y selección en validación es un ejemplo concreto de diseño experimental sin fuga de test.
- Comparación metodológica k-mer frente a CNN: usar los AUROC por biosample (tcell, k562, gm12878) en el conjunto completo y en el emparejado para decidir si merece la pena invertir en características más largas o en modelos neuronales.

## Benchmarks y rendimiento

AUROC de test en cromosomas chr19-22 (media de semillas, 3 semillas), conjunto completo y subconjunto emparejado por GC y CpG observed/expected:

| Biosample | 6-mer (nb11) completo / emparejado | k8 completo / emparejado | spaced completo / emparejado |
|:--|--:|--:|--:|
| tcell | 0,893 / 0,749 | 0,879 / 0,740 | 0,881 / 0,714 |
| k562 | 0,873 / 0,776 | 0,858 / 0,762 | 0,856 / 0,740 |
| gm12878 | 0,848 / 0,760 | 0,839 / 0,753 | 0,838 / 0,739 |

Frente a las CNN del notebook 07 en GM12878 (emparejado), el modelo k8 seleccionado en validación queda 0,018 por detrás de ShallowCNN (IC 95 % +0,012 a +0,024) y 0,025 por detrás de AttnCNN (+0,019 a +0,031). Los modelos `k6_ctrl` puntúan 0,0015-0,0047 por debajo de los modelos densos de 6-mers del notebook 11 en el test completo (semilla 0).

## Requisitos de hardware

- Inferencia en CPU: los modelos XGBoost con hasta 6.000 árboles y `max_bin` 64 son ligeros; el repo completo ocupa 0,5 GB y cada `.ubj` es de tamaño reducido.
- GPU: no necesaria para inferencia; el entrenamiento se hizo con XGBoost 3.4.1 en GPU (kernel de Kaggle), pero no se especifica el modelo de GPU utilizado.
- Cabe en cualquier GPU de consumo e incluso en CPU; no hay requisitos de VRAM publicados.
- Despliegue: carga directa con `xgboost.XGBClassifier().load_model(...)` y la función `sparse_feats` de `longk_features.py`; no hay integración con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Características | AUROC GM12878 (emparejado) | Licencia |
|:--|:--|:--|--:|:--|
| `PxALabs/irg-xgboost-wide` (notebook 11) | XGBoost | 6-mers densos | 0,760 | MIT (proyecto) |
| `PxALabs/irg-xgboost-longk` (k8) | XGBoost | 8-mers dispersos | 0,753 | MIT |
| `PxALabs/irg-xgboost-longk` (spaced) | XGBoost | k-mers con huecos | 0,739 | MIT |
| ShallowCNN (notebook 07) | CNN | secuencia cruda | 0,771 (0,018 por encima del k8) | MIT (proyecto) |
| AttnCNN (notebook 07) | CNN con atención | secuencia cruda | 0,778 (0,025 por encima del k8) | MIT (proyecto) |

## Limitaciones y advertencias

- Resultado negativo documentado: los modelos k8 y spaced son menos precisos que los de 6-mers; no se recomiendan como modelos de referencia. Para una línea base de k-mers, usar `PxALabs/irg-xgboost-wide`.
- No aptos para uso clínico ni para predicción de efectos de variantes.
- Cada modelo es específico del biosample con el que se entrenó (`tcell`, `k562`, `gm12878`); no generalizan a otros biosamples sin reentrenar.
- Los negativos son ventanas genómicas emparejadas por GC fuera de los cCREs del biosample, no elementos no reguladores validados experimentalmente.
- Solo se probaron dos conjuntos de características y una búsqueda de dos configuraciones; esto no demuestra que ningún modelo de k-mers pueda igualar a la CNN.
- Parte del déficit de k8 y spaced es de pipeline, no de características: los `k6_ctrl` con el mismo pipeline disperso puntúan 0,0015-0,0047 por debajo de los 6-mers densos.
- Evaluación con solo tres semillas y cuatro cromosomas de test; los intervalos cubren únicamente el ruido de muestreo de test.
- Nota de datos: las tablas antiguas del proyecto etiquetadas como `k562_*` correspondían a elementos de células T; estos modelos usan las tablas v2.1 corregidas.
- La re-puntuación de integridad reutiliza el código de características del notebook 15, por lo que un fallo compartido con ese código no sería detectado.
- Uso comercial: la licencia MIT lo permite, pero se pide acreditar también ENCODE al usar los modelos, dado que los datos derivan de ENCODE SCREEN v4 y GRCh38.

## Enlaces

- Hugging Face: https://huggingface.co/PxALabs/irg-xgboost-longk
- Dataset: https://huggingface.co/datasets/PxALabs/encode-regulatory-elements
- Repositorio del proyecto: https://github.com/PxA-Labs/interpretable-regulatory-genomics
- Análisis completo: `docs/results/longk_xgb.md` en el repositorio de GitHub
- Informe de re-puntuación: `verification/rescore_report.md` y `verification/rescore_report.csv`
- Kernel de Kaggle de entrenamiento: `purvanshj009/irg-15-longk-xgb` (v2)
- Kernel de Kaggle de subida: `irg-15b-push-longk-to-hf`
