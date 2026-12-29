# sauLineon/SolvQ-DualFP

## Resumen

SolvQ-DualFP es un modelo de aprendizaje automatico supervisado, desarrollado por Saud Al-Otaibi (usuario de Hugging Face sauLineon), que predice la energia libre de solvatacion (ΔGsolv) y la entalpia de solvatacion (ΔHsolv) de un soluto en un disolvente a 298,15 K, en kcal/mol, directamente a partir de cadenas SMILES de soluto y disolvente. No es un modelo de lenguaje ni un transformer generativo: es un ensemble de redes neuronales multicapa (MLP) sobre huellas moleculares y un modelo LightGBM, con 2,88 millones de parametros en total en su version servida de 3 semillas.

La version v1.2, publicada el 27 de diciembre de 2026, corrige un error grave de la v1.0: la identidad de los disolventes estaba permutada respecto a los ficheros de datos. La correccion se reconstruyo resolviendo los nombres de disolvente contra PubChem (293 de 295 de forma automatizada y 2 manual), y mejoro especialmente la generalizacion a disolventes no vistos (MAE de ΔG en leave-solvent-out para LightGBM de 0,751 a 0,665 kcal/mol). El modelo es relevante para quimica computacional de bajo coste, ya que sustituye calculos COSMO-RS por inferencia en milisegundos.

El repositorio ocupa 0,1 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache 2.0 con los artefactos de inferencia en NumPy y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual fingerprint encoders (MLP separados para soluto y disolvente) + tronco compartido con dos cabezas multitarea (ΔG, ΔH); ensemble de 3 semillas mezclado con LightGBM (pesos 0,75 / 0,25) |
| Parametros totales | 960.066 por semilla; 2.880.198 en el ensemble de 3 semillas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: cadena SMILES de soluto y cadena SMILES de disolvente) |
| Tipos de cuantizacion | No disponible (no se documenta cuantizacion; pesos en NumPy `.npz` y PyTorch `.pt`) |
| Idiomas soportados | Ingles (etiqueta de idioma de la model card; la entrada real son SMILES) |
| Licencia | Apache 2.0 (codigo y artefactos); datos de entrenamiento CC BY 4.0; identidades de disolvente de PubChem |
| Formato de pesos | NumPy `.npz` (`solvq_final_seed{10,11,12}.npz`), PyTorch `.pt`, y LightGBM `.txt` (`lgbm_final_all_{G,H}.txt`) |

Otros datos tecnicos relevantes: entrada featurizada como huella de Morgan ECFP4 de 1024 bits mas 21 descriptores fisicoquimicos de RDKit por molecula; caracteristicas de interaccion `[hs, hv, hs·hv, |hs−hv|]`; salida con incertidumbre calibrada 1σ (dispersion del ensemble de 3 semillas multiplicada por un factor ajustado en validacion) y estado de dominio de aplicabilidad (Tanimoto de Morgan frente a solutos de entrenamiento, umbral aproximado de 0,407).

## Arquitectura y entrenamiento

La arquitectura consta de dos codificadores independientes que procesan soluto y disolvente: cada uno combina una huella de Morgan ECFP4 de 1024 bits con 21 descriptores fisicoquimicos calculados con RDKit, y se codifica mediante una MLP. Las representaciones resultantes se combinan en caracteristicas de interaccion `[hs, hv, hs·hv, |hs−hv|]` que alimentan un tronco compartido con dos cabezas multitarea que predicen ΔG y ΔH. El predictor servido es un ensemble de 3 semillas (ajustado con el 98 % de los datos de entrenamiento) mezclado con un modelo LightGBM sobre Morgan (pesos 0,75 / 0,25). El modelo incluye una estimacion de incertidumbre calibrada a 1σ y un indicador de dominio de aplicabilidad basado en la similitud de Tanimoto de Morgan.

El entrenamiento usa el conjunto QuantumPioneer de moleculas de capa cerrada y estado neutro (record de Zenodo 20060606, CC BY 4.0), con energias de solvatacion **calculadas con COSMO-RS** a 298,15 K sobre 295 disolventes. Se tomo una muestra estratificada de 59.000 pares soluto-disolvente de los 44.818.350 disponibles, con las mismas particiones que la v1.0. Los descriptores Abraham/LSER provienen del record de Zenodo 21271180 (CC BY 4.0). En la v1.2 se reconstruyeron las identidades de disolvente resolviendo cada nombre de fichero contra PubChem y se reentrenó la misma receta de ensemble DualFP/LightGBM sin otros cambios; los artefactos de la v1.0 se conservan en `archive_v1.0/`. Tambien se corrigio un bug de interseccion de Tanimoto en el codigo de servicio (XOR por AND del popcount), que solo afectaba al valor de similitud maxima y a la bandera de dominio, nunca a las predicciones energeticas.

## Capacidades

- Prediccion de energia libre de solvatacion (ΔGsolv) en kcal/mol a 298,15 K.
- Prediccion de entalpia de solvatacion (ΔHsolv) en kcal/mol a 298,15 K.
- Prediccion directa desde SMILES de soluto y SMILES de disolvente, sin pasar por calculos cuanticos.
- Intervalos de incertidumbre calibrados a 1σ a partir de la dispersion del ensemble de 3 semillas.
- Evaluacion de dominio de aplicabilidad mediante similitud de Tanimoto de Morgan frente a los solutos de entrenamiento (umbral aproximado de 0,407).
- Generalizacion a distinta combinacion de soluto y disolvente, incluidos disolventes fuera del conjunto de entrenamiento (split leave-solvent-out).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica; etiqueta de idioma en.
- Modo de pensamiento o vision/audio: no disponible.

## Casos de uso

- Cribado virtual de disolventes: para una biblioteca de miles de solutos, predecir ΔGsolv y ΔHsolv en cientos de disolventes en segundos y filtrar los pares con mayor afinidad, en lugar de lanzar miles de calculos COSMO-RS.
- Priorizacion de experimentos de solubilidad: predecir la energia libre de solvatacion de candidatos a farmacos en agua, etanol y otros disolventes habituales para ordenar que compuestos merecen sintetizarse y medirse en laboratorio.
- Diseno de procesos quimicos: estimar la entalpia de solvatacion de intermedios de reaccion en disolventes de proceso (tolueno, acetona, DMSO) para hacer balances energeticos preliminares y escoger disolventes con menor consumo.
- Formulacion de productos: evaluar rapidamente la compatibilidad soluto-disolvente de aditivos y excipientes en formulaciones liquidas, usando el indicador de dominio para descartar compuestos fuera del dominio de entrenamiento.
- Analisis de datos de reactividad y cinetica: generar descriptores de solvatacion (ΔG, ΔH, incertidumbre) para alimentar modelos aguas abajo de prediccion de constantes de velocidad o selectividad en disolucion.
- Construccion de conjuntos de datos curados: usar el ensemble con su incertidumbre y su bandera de dominio como filtro de calidad al generar etiquetas sinteticas de solvatacion para entrenar otros modelos.
- Exploracion de tendencias por familia quimica: calcular perfiles ΔGsolv–ΔHsolv de series homologas de solutos (por ejemplo alcanoles o amidas) y detectar discontinuidades o familias con comportamiento anomalo antes de un estudio experimental.

## Benchmarks y rendimiento

La model card publica MAE (kcal/mol) en test por split, con una sola semilla (semilla 42) para DualFP y LightGBM:

| Split | DualFP ΔG | DualFP ΔH | LightGBM ΔG | LightGBM ΔH |
|---|---|---|---|---|
| Interpolation | 0,544 | 0,875 | 0,636 | 1,015 |
| Scaffold | 0,630 | 1,011 | 0,685 | 1,092 |
| Leave-solvent-out | 0,591 | 0,935 | 0,665 | 1,056 |
| Double-cold | 0,682 | 1,043 | 0,729 | 1,138 |

El ensemble servido de 3 semillas mezclado con LightGBM alcanza en el split de interpolacion un MAE de 0,519 kcal/mol en ΔG y 0,834 kcal/mol en ΔH, con intervalos calibrados al 90 % que cubren entre el 87 % y el 88 % de los puntos de test. Para referencia, la v1.0 (con disolventes permutados) obtuvo 0,558/0,895 en interpolacion, 0,649/1,032 en scaffold, 0,687/1,018 en leave-solvent-out y 0,772/1,133 en double-cold; segun la model card, esas cifras se midieron contra el etiquetado permutado y no son directamente comparables.

No se han publicado resultados de benchmarks frente a modelos externos (por ejemplo, baselines COSMO-RS o modelos de quimica grafica) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 2,88 millones de parametros y entradas de 1045 bits, la inferencia cabe holgadamente en memoria RAM y CPU (decenas o cientos de MB contando RDKit y LightGBM).
- GPU recomendadas: no se requieren; el modelo puede ejecutarse en CPU. No se publican recomendaciones de GPU.
- GPU de consumo: si, cabe en cualquier GPU de consumo o incluso sin GPU; los pesos en NumPy y LightGBM admiten ejecucion en CPU.
- Opciones de despliegue: inferencia directa con `inference.py` del repositorio (dependencias: numpy, RDKit, lightgbm); los pesos PyTorch `.pt` permiten ejecucion con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a esta arquitectura).
- Latencia y throughput: no disponible; no se publican medidas.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible frente a otros predictores de energias de solvatacion. Se resume a continuacion el propio modelo y los datos de referencia citados en la model card:

| Modelo | Parametros | Contexto / entrada | Rendimiento (ΔG, kcal/mol) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolvQ-DualFP v1.2 (ensemble DualFP + LightGBM) | 2.880.198 | SMILES de soluto y disolvente | MAE 0,519 (interpolation, ensemble servido) | Apache 2.0 (artefactos) | Hugging Face |
| SolvQ-DualFP v1.0 (artefactos archivados) | No disponible | SMILES de soluto y disolvente | MAE 0,558 (interpolation, semilla 42) | Apache 2.0 | `archive_v1.0/` en el mismo repo |
| QuantumPioneer / COSMO-RS (generador de etiquetas) | No disponible | Estructura molecular | No disponible | CC BY 4.0 (datos) | Zenodo 20060606 |

No se dispone de otros modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias

- **Datos calculados, no experimentales:** las etiquetas de entrenamiento son valores COSMO-RS a 298,15 K, no medidas de laboratorio; el acuerdo con experimentos esta acotado por la precision de COSMO-RS.
- **Solo moleculas neutras de capa cerrada:** el universo de solutos de entrenamiento abarca de 2 a 21 atomos pesados; especies cargadas, solutos mas grandes y disolventes no vistos se marcan como fuera del dominio conocido.
- **Sin dependencia de temperatura:** solo valido a 298,15 K.
- **Ambiguedad residual de identidad:** `2-butylbenzene` se asigno al isomero sec-butil (documentado en el articulo adjunto); los otros 294 disolventes se resolvieron contra registros de PubChem.
- **Error historico corregido:** la v1.0 tenia las identidades de disolvente permutadas; las predicciones especificas por disolvente de la v1.0 son incorrectas. Debe usarse la v1.2.
- **Riesgo de extrapolacion:** fuera del dominio de aplicabilidad (Tanimoto de Morgan por debajo de ~0,407) las predicciones no son fiables; se recomienda comprobar la bandera de dominio antes de usar la salida en produccion.
- **Incertidumbre calibrada sobre test:** los intervalos al 90 % cubren entre el 87 % y el 88 % de los puntos de test, ligeramente por debajo del nivel nominal.
- **Licencias de datos:** los datos de entrenamiento QuantumPioneer estan bajo CC BY 4.0 y la atribucion a Wu et al., JACS 2026, es obligatoria; las identidades de disolvente proceden de PubChem (NIH).
- **Uso comercial:** el software y los artefactos tienen licencia Apache 2.0, por lo que se permite uso comercial, pero la redistribucion debe conservar la atribucion CC BY 4.0 de los datos y las licencias de RDKit (BSD-3-Clause), LightGBM (MIT), scikit-learn (BSD-3-Clause) y PyTorch (BSD-3-Clause).
- **Trazabilidad escasa:** el repositorio tiene 0 descargas y 0 likes, y el articulo acompanante esta en LaTeX dentro del propio repo; no se refiere a una revisión por pares externa en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sauLineon/SolvQ-DualFP
- Dataset QuantumPioneer (Zenodo, record 20060606): https://zenodo.org/records/20060606
- Descriptores Abraham/LSER (Zenodo, record 21271180): https://zenodo.org/records/21271180
- Articulo de referencia: Wu et al., *J. Am. Chem. Soc.* 2026, 148(34), 37018-37033, doi:10.1021/jacs.6c10371
- Codigo de inferencia y pesos: `inference.py`, `solvq_final_seed{10,11,12}.npz`, `solvq_final_seed{10,11,12}.pt`, `lgbm_final_all_{G,H}.txt`, `solvents_mapping.csv`, `serving_config.json`, `metrics.json` y articulo acompanante en `paper/`, todos dentro del repositorio de Hugging Face.
