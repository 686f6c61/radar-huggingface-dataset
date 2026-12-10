# Queimo/rem3di-cosmo10-combisolv-multitask

## Resumen

rem3di-cosmo10-combisolv-multitask es un checkpoint de continuacion multitarea desarrollado por el autor Queimo, publicado en Hugging Face. Parte del checkpoint PCQM epoch 2 → COSMO epoch 10 y lo extiende con cinco epocas adicionales de entrenamiento conjunto sobre tres objetivos: representacion molecular (PCQM), prediccion de propiedades COSMO (sigma-perfil, area y volumen) y energia libre de solvatacion en CombiSolv-QM. El modelo combina un encoder REM3DI con preprocesadores atomicos/geometricos aprendidos y tres cabezas de tarea.

El modelo no es un LLM ni un modelo de lenguaje: es un modelo cientifico especializado en quimica computacional, orientado a la prediccion de propiedades fisicoquimicas de moleculas y disoluciones. Su relevancia radica en que integra representaciones aprendidas con objetivos fisicos (COSMO) y termodinamicos (solvatacion), y se evalua con protocolos congelados sobre el benchmark BigSolDB 2.0 mediante sondas Kumo Large.

El repositorio ocupa 10,3 GB y el entrenamiento se documento con detalle poco habitual: hashes byte a byte, membresias de datos, exclusiones de contaminacion y comparaciones de gradiente contra el codigo fuente original. La model card es tecnicamente densa pero no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder REM3DI (denoising sobre embeddings atomicos) con preprocesadores atomico/geometrico aprendidos y tres cabezas de tarea (PCQM, COSMO, CombiSolv) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en float32/float16 segun la card) |
| Idiomas soportados | no disponible (modelo quimico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 10,3 GB; la card menciona checkpoints por epoca) |

## Arquitectura y entrenamiento

El modelo es un sistema multitarea con un encoder REM3DI compartido y tres cabezas. La cabeza de solvatacion es una MLP 1281 → 256 → 1 con activacion SiLU sobre la concatenacion ordenada solute640/solvent640/T÷298. La cabeza COSMO promedia con igual peso el MSE de bins de sigma, el MSE de area y el MSE de volumen. REM3DI aplica denoising con ruido gaussiano σ=0,3 sobre embeddings atomicos preprocesados, con mascara atomica original y objetivo limpio sin detach; la perdida historica se normaliza por sus 1088 canales. Las entradas MACE estan congeladas y cacheadas en float32, mientras que ambos preprocesadores, el encoder y las tres cabezas se entrenan.

El entrenamiento conjunto duro cinco epocas completas, con cobertura garantizada de todas las moleculas COSMO retenidas y todos los pares CombiSolv-QM retenidos en cada epoca (el flujo corto cicla para igualar al largo). Se usan tres log-varianzas de tarea inicializadas en −0,5 y aprendidas con el objetivo exacto de Monroe `sum(L_t / (2*exp(s_t)) + s_t/2)`, sin normalizacion softmax. Se anade una penalizacion de decorrelacion `8 * mean(CovOffDiag(...))` con coeficiente 8 del checkpoint liberado de Monroe. Los datos: CombiSolv tiene 1.000.000 de filas crudas con membresias `{auxiliary_holdout: 31497, benchmark_overlap: 8430, train: 940497, validation: 19576}`; COSMO tiene `{new_holdout: 251, train: 352926, validation: 7082}`. Se excluyen los grupos de conectividad de soluto del holdout BigSolDB y se preserva la cuarentena ESOL/FreeSolv original de COSMO. La identidad molecular de CombiSolv se define por InChI de origen.

## Capacidades

- Prediccion de energia libre de solvatacion con signo a 298 K en kcal/mol (objetivo CombiSolv-QM, no solubilidad directa).
- Prediccion de propiedades COSMO: perfil sigma (bins), area y volumen molecular.
- Representacion molecular aprendida (objetivo PCQM) reutilizable como embedding.
- Denoising de embeddings atomicos como tarea auxiliar de autorreconstruccion.
- Aprendizaje multitarea con ponderacion adaptativa de perdidas y penalizacion de decorrelacion entre embeddings de tareas.
- Procesamiento de pares soluto-disolvente con temperatura como feature de entrada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas.

## Casos de uso

- Cribado virtual de solvatacion: estimar energia libre de solvatacion de pares soluto-disolvente a 298 K para priorizar candidatos antes de calculos DFT o experimentos, aprovechando la cabeza CombiSolv entrenada sobre 940.497 pares.
- Prediccion de perfiles sigma COSMO: generar descriptores de polaridad superficial para modelos de solubilidad o coeficientes de actividad, usando la cabeza COSMO con perdida compuesta de bins, area y volumen.
- Feature extraction para modelos downstream: usar los embeddings del encoder REM3DI como entrada a modelos tabulares (tipo Kumo, XGBoost) en pipelines de prediccion de propiedades, tal como se hace en las sondas BigSolDB 2.0.
- Diseno de disolventes verdes: comparar la energia de solvatacion de un soluto en distintos disolventes para seleccionar alternativas con mejores propiedades termodinamicas.
- Filtrado de datasets experimentales: detectar pares soluto-disolvente con predicciones anomalas para revision manual antes de incorporarlos a bases de datos.
- Investigacion en aprendizaje multitarea: servir como punto de partida reproducible (checkpoints por epoca, cobertura documentada) para estudiar transferencia entre objetivos fisicos y termodinamicos.
- Preentrenamiento de representaciones quimicas: reutilizar el encoder y los preprocesadores como inicializacion en tareas de quimica computacional con datos limitados.

## Benchmarks y rendimiento

Resultados de las sondas congeladas BigSolDB 2.0 con Kumo Large (9.686 medidas, 126 solutos retenidos, contexto de 75.731 medidas no test). Unidades de error en log10 mol/L.

| Modelo | MAE | MSE | RMSE | R² | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|---:|
| PCQMep2 COSMOep10 + Kumo L (inicio) | 0,5949 | 0,6141 | 0,7836 | 0,5269 | 0,7404 | 0,7326 |
| Joint epoch 1 + Kumo L | 0,5697 | 0,5547 | 0,7448 | 0,5726 | 0,7667 | 0,7550 |
| Joint epoch 2 + Kumo L | 0,5713 | 0,5599 | 0,7483 | 0,5686 | 0,7642 | 0,7536 |
| Joint epoch 3 + Kumo L | 0,5766 | 0,5622 | 0,7498 | 0,5669 | 0,7646 | 0,7544 |
| Joint epoch 4 + Kumo L | 0,5685 | 0,5444 | 0,7378 | 0,5806 | 0,7708 | 0,7599 |
| Joint epoch 5 + Kumo L | 0,5774 | 0,5629 | 0,7503 | 0,5663 | 0,7639 | 0,7545 |
| Monroe + Kumo L | 0,5774 | 0,5555 | 0,7453 | 0,5720 | 0,7697 | 0,7594 |
| XGBoost-DFT | 0,6210 | 0,6500 | 0,8060 | 0,4990 | 0,7220 | 0,7220 |
| XGBoost-CFP | 0,7490 | 0,8890 | 0,9430 | 0,3150 | 0,5920 | 0,5610 |
| XGBoost-MMB | 0,7100 | 0,8310 | 0,9120 | 0,3600 | 0,6160 | 0,5910 |
| SolvBERT | 0,8710 | 1,2310 | 1,1100 | 0,0520 | 0,2470 | 0,2220 |
| MPNN | 0,6680 | 0,7460 | 0,8640 | 0,4250 | 0,7240 | 0,6930 |
| EquiformerV2 | 0,6910 | 0,8580 | 0,9260 | 0,3450 | 0,6260 | 0,6060 |
| Solvaformer | 0,6430 | 0,7000 | 0,8370 | 0,4600 | 0,6940 | 0,6770 |
| MPNN+Charges | 0,6290 | 0,6670 | 0,8170 | 0,4860 | 0,7210 | 0,7100 |

El mejor checkpoint conjunto (epoca 4) alcanza MAE 0,5685 y R² 0,5806, frente a 0,5949 y 0,5269 del checkpoint inicial. La card advierte que los modelos publicados usan preentrenamiento y clases de modelo distintas, que no se adjunta desviacion estandar de validacion cruzada y que el paper original menciona 9.250 filas de test mientras su fichero de predicciones contiene 9.686.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 10,3 GB y las sondas usan inferencia float16, por lo que se requiere una GPU con al menos ~12-16 GB para cargar el modelo completo en memoria.
- GPU recomendadas: no especificadas en la card; por tamano, una RTX 4090 (24 GB) o A100/H100 son opciones razonables para inferencia float16.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) y modelos con 16 GB o mas; no confirmado por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo); el uso previsto es mediante scripts de PyTorch y las sondas Kumo Large con cuatro estimadores, seed 42, float16 y chunks de consulta de 128.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (BigSolDB 2.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rem3di-cosmo10-combisolv-multitask | no disponible | no aplica | 0,5685 (mejor epoca) | no disponible | Hugging Face (10,3 GB) |
| MPNN+Charges | no disponible | no aplica | 0,6290 | no disponible | referencia publicada |
| Solvaformer | no disponible | no aplica | 0,6430 | no disponible | referencia publicada |
| EquiformerV2 | no disponible | no aplica | 0,6910 | no disponible | referencia publicada |
| SolvBERT | no disponible | no aplica | 0,8710 | no disponible | referencia publicada |

La comparacion no es estrictamente homogenea: los modelos publicados usan distintos preentrenamientos y clases de modelo, y la card lo advierte explicitamente.

## Limitaciones y advertencias

- La comparacion es de continuacion, no de preentrenamiento limpio: las exclusiones no pueden deshacer la exposicion previa del checkpoint COSMO10/PCQM2.
- CombiSolv-QM predice energia libre de solvatacion con signo, no solubilidad directa; usarlo como objetivo de solubilidad seria un error de interpretacion.
- La identidad molecular depende del InChI de origen; discrepancias en la conversion SMILES/InChI pueden alterar resultados.
- No se declara licencia, lo que impide asumir permisos de uso comercial.
- No hay datos de sesgo linguistico (no es un modelo de lenguaje), pero si riesgo de extrapolacion fuera de la distribucion quimica de entrenamiento (CombiSolv-QM y COSMO).
- El protocolo de evaluacion usa un unico holdout liberado, sin desviacion estandar ni significancia estadistica.
- Discrepancia documentada entre las 9.250 filas de test del paper y las 9.686 del fichero de predicciones.
- La subdivision privada de train/validation neuronal del paper original no esta disponible; Kumo usa el complemento no test auditado.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso; no debe presentarse como un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Queimo/rem3di-cosmo10-combisolv-multitask
- Dataset preparado: https://huggingface.co/datasets/Queimo/combisolv-qm-rem3di-multitask
- Fuente CombiSolv: https://zenodo.org/records/5970538
