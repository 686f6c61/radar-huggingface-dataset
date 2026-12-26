# sauLineon/SolvQ-DualFP

## Resumen

SolvQ-DualFP es un modelo de aprendizaje automatico para quimica computacional que predice la energia libre de solvatacion (ΔGsolv) y la entalpia de solvatacion (ΔHsolv) de un soluto en un disolvente a 298,15 K, en kcal/mol, directamente a partir de cadenas SMILES de soluto y disolvente. Lo desarrolla Saud Al-Otaibi y se publica bajo el identificador sauLineon/SolvQ-DualFP en Hugging Face con version v1.0 (2026).

El modelo emplea una arquitectura de doble codificador de huellas moleculares: cada molecula se representa con un fingerprint Morgan (ECFP4, 1024 bits) mas 21 descriptores fisicoquimicos de RDKit, procesados por MLP separados cuyas interacciones alimentan un tronco compartido con dos cabezas multitarea. Es relevante porque ofrece una inferencia extremadamente ligera (960.066 parametros por semilla) para una tarea de quimica cuantica costosa, pero su version v1.0 arrastra un problema conocido de emparejamiento de identidades de disolventes que afecta a la fiabilidad de las predicciones especificas por disolvente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble codificador de fingerprints (Morgan ECFP4 1024 bits + 21 descriptores RDKit) con MLP separados por soluto y disolvente, tronco compartido con dos cabezas multitarea; ensamblado de 3 semillas (0,75) combinado con LightGBM (0,25) |
| Parametros totales | 960.066 por semilla; 2.880.198 en el ensamblado de 3 semillas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: dos cadenas SMILES) |
| Tipos de cuantizacion | No disponible (pesos NumPy y PyTorch en precision nativa) |
| Idiomas soportados | Ingles (documentacion); la entrada es quimica (SMILES), no texto natural |
| Licencia | Other (codigo y artefactos © Saud Al-Otaibi; datos de entrenamiento CC BY 4.0) |
| Formato de pesos | NumPy `.npz`, PyTorch `.pt`, LightGBM `.txt` |

## Arquitectura y entrenamiento

Cada molecula (soluto o disolvente) se featuriza con Morgan ECFP4 de 1024 bits mas 21 descriptores fisicoquimicos calculados con RDKit. Dos MLP independientes generan representaciones latentes `hs` y `hv`, y las caracteristicas de interaccion `[hs, hv, hs·hv, |hs−hv|]` alimentan un tronco compartido con dos cabezas multitarea para ΔG y ΔH. El predictor servido combina un ensamblado de 3 semillas con un modelo Morgan + LightGBM (pesos 0,75/0,25). El modelo tambien produce una incertidumbre 1σ calibrada a partir de la dispersion del ensamblado (cobertura nominal del 90% ≈ 87% en validacion) y un estado de dominio de aplicabilidad basado en similitud Tanimoto de Morgan frente a los solutos de entrenamiento (umbral 0,407).

Los datos de entrenamiento proceden del conjunto QuantumPioneer de moleculas de capa cerrada (CC BY 4.0, Zenodo 20060606), con energias de solvatacion computadas mediante COSMO-RS a 298,15 K sobre 295 disolventes. Se tomo una muestra estratificada de 59.000 pares soluto–disolvente de los 44.818.350 disponibles. Las etiquetas son calculadas, no experimentales. Los descriptores de Abraham/LSER provienen del registro Zenodo 21271180 (CC BY 4.0). No se indica uso de RLHF o DPO, al ser un modelo de regresion molecular.

## Capacidades

- Prediccion de energia libre de solvatacion ΔGsolv en kcal/mol a 298,15 K.
- Prediccion de entalpia de solvatacion ΔHsolv en kcal/mol a 298,15 K.
- Inferencia directa desde cadenas SMILES de soluto y disolvente.
- Estimacion de incertidumbre calibrada 1σ mediante dispersion del ensamblado.
- Comprobacion de dominio de aplicabilidad (Tanimoto de Morgan contra solutos de entrenamiento, umbral 0,407).
- Entrada limitada a moleculas neutras de capa cerrada (universo de solutos de entrenamiento: 2 a 21 atomos pesados).
- No soporta tool calling, agentes ni capacidades multilingues de texto natural.

## Casos de uso

- Cribado virtual de disolventes en quimica medicinal: el modelo permite evaluar rapidamente ΔGsolv de un soluto candidato frente a cientos de disolventes usando solo SMILES, reduciendo la necesidad de calculos COSMO-RS completos en primeras fases de exploracion.
- Priorizacion de condiciones de reaccion: como apoyo para seleccionar disolventes en los que un intermediario sea mas o menos soluble, empleando ΔGsolv calculado en kcal/mol como proxy de afinidad del disolvente.
- Estimacion de entalpias para analisis termodinamico preliminar: el modelo proporciona ΔHsolv junto con ΔGsolv, util para examinar tendencias de entalpia dentro de una serie quimica.
- Filtrado previo en pipelines de descubrimiento: integrable como etapa ligera de filtro en estado de solucion para descartar combinaciones soluto-disolvente con valores extremos antes de llevar a cabo simulaciones mas costosas.
- Identificacion de regiones fuera del dominio: gracias al estado de aplicabilidad, el modelo sirve para marcar solutos o disolventes no representados en el entrenamiento (por ejemplo, mas de 21 atomos pesados o especies cargadas), evitando extrapolaciones silenciosas.
- Generacion de conjuntos de datos sinteticos con incertidumbre: los valores de ΔGsolv, ΔHsolv y σ calibrada pueden usarse para construir datasets etiquetados con confianza para entrenar o validar modelos posteriores.
- Consulta de solvatacion en scripts de Python: con las dependencias numpy, rdkit y lightgbm, el modelo se ejecuta en CPU local para obtener predicciones sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados v1.0 con el emparejamiento de disolventes original (ver advertencia en limitaciones; en revalidacion):

| Division | MAE ΔG (kcal/mol) | MAE ΔH (kcal/mol) | R² ΔG | R² ΔH |
|---|---|---|---|---|
| Interpolacion | 0,558 | 0,895 | 0,907 | 0,903 |
| Scaffold | 0,649 | 1,032 | 0,862 | 0,864 |
| Leave-solvent-out | 0,687 | 1,018 | 0,852 | 0,867 |
| Double-cold | 0,772 | 1,133 | 0,792 | 0,821 |

La reproduccion limpia con NumPy y RDKit mostro una diferencia maxima de prediccion de ≈ 2×10⁻⁶ frente a las predicciones registradas. Las metricas completas estan en `metrics.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; los pesos completos (3 semillas mas LightGBM) ocupan unos pocos megabytes (≈ 2,88 M de parametros en el ensamblado).
- GPU recomendadas: no son necesarias; el modelo se ejecuta en CPU con numpy, rdkit y lightgbm, y tambien ofrece pesos PyTorch `.pt` para inferencia en GPU si se desea.
- Cabe sobradamente en cualquier GPU consumer; de hecho, funciona en portatiles sin GPU dedicada.
- Opciones de despliegue: script local `inference.py` del repositorio; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no procede para este tipo de modelo).
- Latencia y throughput: no se proporcionan valores; por el tamano (960.066 parametros por semilla) cabe esperar inferencia muy rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible modelos comparables directos de prediccion de ΔGsolv/ΔHsolv a partir de SMILES con esta arquitectura de doble fingerprint y este tamano. Alternativas conocidas del area (modelos basados en COSMO-RS, QSPR o redes grafo) no aparecen referenciadas en la ficha proporcionada, por lo que no puede establecerse una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Problema conocido en v1.0: el emparejamiento de SMILES de disolventes con los 295 archivos de datos se realizo por matching hungaro de coeficientes LSER, y una auditoria interna hallo que las etiquetas `solvent_smiles` del registro Zenodo son inconsistentes con la identidad real de los disolventes en varios casos (por ejemplo, el archivo `h2o` se comporta como agua, pero su etiqueta emparejada no es agua; y la etiqueta "O" esta emparejada con el archivo `so2`). Las predicciones especificas por disolvente pueden, por tanto, corresponder a una identidad permutada. Hay un reentrenamiento correctivo en curso y la version se actualizara en el mismo repositorio.
- Las metricas de interpolacion se midieron bajo el emparejamiento v1.0 y estan pendientes de revalidacion.
- Solo moleculas neutras de capa cerrada y con 2 a 21 atomos pesados en el universo de entrenamiento; especies cargadas, solutos mayores y disolventes no vistos se marcan como fuera del dominio conocido.
- No se modela la dependencia con la temperatura: solo 298,15 K.
- Las etiquetas de entrenamiento son valores COSMO-RS computados, no experimentales; la concordancia con datos reales esta acotada por la precision del metodo cuantico subyacente.
- La licencia "other" con copyright del autor exige revisar los terminos concretos antes de uso comercial; los datos de entrenamiento son CC BY 4.0 con atribucion obligatoria.
- El modelo no incluye informacion textual en castellano; la documentacion disponible esta en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/sauLineon/SolvQ-DualFP
- Dataset QuantumPioneer (Zenodo 20060606): https://zenodo.org/record/20060606
- Descriptores Abraham/LSER (Zenodo 21271180): https://zenodo.org/record/21271180
- Paper: J. Am. Chem. Soc. 2026, 148(34), 37018–37033, doi:10.1021/jacs.6c10371 — https://doi.org/10.1021/jacs.6c10371
