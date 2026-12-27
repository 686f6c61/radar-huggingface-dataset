# Tafa3/b4-fusion

## Resumen

`Tafa3/b4-fusion` es un repositorio de investigacion publicado por el autor Tafa3 (Mostafa Hammouda, Universidad de Saarland) que reproduce el resultado principal de la tesis *HMS-VQ-ProSST: Learnable, Multi-Scale Structure Tokenization for Protein Language Models*. No es un checkpoint neuronal: es una receta de fusion tardia a nivel de puntuacion que combina un canal estructural (ProSST) con un canal evolutivo (GEMME) para prediccion zero-shot de efectos de variantes en ProteinGym.

El repositorio empaqueta los dos conjuntos de puntuaciones (217 ensayos CSV de ProSST y 214 de GEMME), los pliegues de validacion cruzada de 5 folds con separacion por familia y el codigo de fusion, de modo que el resultado se reproduce con un solo comando. El modelo base ProSST vive en un repositorio separado (`Tafa3/hms-vq-prosst`) y los pesos de GEMME provienen de ProteinGym v1.3.

Su relevancia radica en que demuestra que la complementariedad entre senales supera a la potencia bruta: GEMME por si solo es mas debil que ProSST (0,4738 frente a 0,5175 de correlacion de Spearman media por ensayo), pero fusionado eleva el resultado a 0,5520, con una ganancia de +0,0345 (IC bootstrap del 95 % [+0,0260, +0,0433], p de Wilcoxon = 4,9e-12) y mejora en 154 de los 214 ensayos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: fusion tardia a nivel de puntuacion entre ProSST (canal estructural) y GEMME (canal evolutivo) |
| Parametros totales | No disponible (los pesos de ProSST residen en `Tafa3/hms-vq-prosst`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (no hay pesos cuantizables en este repositorio) |
| Idiomas soportados | No disponible (dominio de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | No hay pesos; el repositorio contiene CSV de puntuaciones, JSON de folds y scripts Python. Tamano del repo: 0,2 GB |

## Arquitectura y entrenamiento

La "arquitectura" de B4 es una fusion tardia por ensayo: para cada mutacion, las puntuaciones de cada modelo se normalizan con z-score y se combinan segun `ensemble = (1-w)*z(ProSST) + w*z(GEMME)`. El peso `w` se elige sobre pliegues reservados y nunca sobre los ensayos evaluados, lo que evita fuga de informacion. Cada CSV por ensayo esta indexado por `mutant` e incluye `DMS_score` (etiqueta experimental) y `model_score` (prediccion del modelo); la fusion solo usa las dos columnas `model_score` y la `DMS_score` compartida.

El canal estructural procede de ProSST (Li et al., NeurIPS 2024, `AI4Protein/ProSST-2048`), un modelo de lenguaje de proteinas con tokenizacion estructural multi-escala aprendible y diseno sin alineamiento. El canal evolutivo procede de GEMME a traves de las puntuaciones zero-shot precalculadas de ProteinGym v1.3. La evaluacion emplea validacion cruzada de 5 folds con separacion por familia sobre 214 ensayos comunes de sustitucion DMS (de los 217 totales de ProteinGym). El repositorio incluye tambien `late_fuse_task.py` (fusion tardia supervisada) y `clinical_fuse_auc.py` (fusion ROC-AUC clinica sobre BRCA1 ClinVar) como referencia, aunque no se empaquetan sus entradas.

## Capacidades

- Prediccion zero-shot del efecto de variantes de sustitucion (variant-effect prediction) sobre ensayos DMS.
- Fusion de senales estructurales y evolutivas a nivel de puntuacion por mutacion.
- Evaluacion estadistica reproducible: bootstrap de intervalos de confianza al 95 % y test de Wilcoxon sobre 214 ensayos.
- Validacion cruzada con separacion por familia de proteinas (5 folds) para evitar sesgo por homologia.
- Conversion de puntuaciones de ProteinGym a CSV por ensayo mediante `proteingym_to_preds.py`.
- Extensiones de referencia para fusion supervisada y fusion con AUC clinico (requieren entradas propias no incluidas).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: el dominio es exclusivamente bioinformatica de proteinas.

## Casos de uso

- Priorizacion de variantes en estudios geneticos: dado un ensayo DMS, el pipeline z-normaliza las puntuaciones de ProSST y GEMME y devuelve un ranking fusionado de mutaciones, adecuado porque la fusion mejora en 154 de 214 ensayos frente a ProSST solo.
- Reproduccion de resultados de tesis: `bash reproduce.sh` regenera exactamente las cifras publicadas (ProSST 0,5175; ensemble 0,5520; ganancia +0,0345), util para revision por pares y auditoria metodologica.
- Benchmarking de nuevos modelos de proteinas: el conjunto de CSV y folds sirve como linea base para comparar cualquier predictor zero-shot contra la fusion B4 bajo el mismo esquema de validacion por familia.
- Investigacion en fusion de modelos: el codigo `ensemble_scores.py` demuestra una receta de peso aprendido en pliegues reservados que se puede trasladar a otros dominios con dos canales de puntuacion.
- Analisis de complementariedad de senales: el repositorio cuantifica que GEMME, siendo mas debil aisladamente, aporta la mayor ganancia como socio, lo que orienta que canales combinar en pipelines de anotacion.
- Extension a clasificacion clinica de variantes: `clinical_fuse_auc.py` sirve de plantilla para fusionar puntuaciones estructurales y evolutivas en tareas de ROC-AUC sobre variantes ClinVar (aportando las puntuaciones propias).
- Docencia y formacion: ejemplo autocontenido de validacion cruzada con separacion por familia, bootstrap y test no parametrico aplicado a datos reales de ProteinGym.

## Benchmarks y rendimiento

Resultados reproducidos por `reproduce.sh` con validacion cruzada de 5 folds con separacion por familia sobre 214 ensayos comunes (media por ensayo de correlacion de Spearman rho):

| Canal | Spearman rho medio por ensayo |
|---|---:|
| ProSST solo (estructura) | 0,5175 |
| GEMME solo (evolucion) | 0,4738 |
| ProSST + GEMME (B4) | 0,5520 |

Ganancia frente a ProSST solo: +0,0345, IC bootstrap del 95 % [+0,0260, +0,0433], p de Wilcoxon = 4,9e-12, mejor en 154 de 214 ensayos.

Advertencia metodologica del propio autor: se trata de una agregacion interna por media de ensayos, no de la agregacion del leaderboard de ProteinGym corregida por sesgo.

## Requisitos de hardware

- VRAM para inferencia: no aplica al repositorio B4, que solo ejecuta scripts Python sobre CSV; el coste es de CPU y disco (repo de 0,2 GB).
- GPU recomendadas: no disponibles para B4; la inferencia de ProSST (canal estructural) requiere GPU y se documenta en el repositorio `Tafa3/hms-vq-prosst`.
- GPU de consumo: la fusion B4 cabe en cualquier maquina, incluido un portatil sin GPU.
- Despliegue: no es un modelo desplegable con vLLM, llama.cpp, Ollama ni TGI; se ejecuta con Python 3 (`pip install -r requirements.txt` y `bash reproduce.sh`, o directamente `python3 code/ensemble_scores.py --a scores/prosst --b scores/gemme --folds folds/assay_folds.json`).
- Latencia y throughput: no disponibles; el cuello de botella es la lectura de 214-217 CSV y el bootstrap estadistico, no el calculo neuronal.

## Comparativa con modelos similares

| Modelo | Tipo | Senal | Spearman rho (214 ensayos) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| ProSST solo | PLM estructural | Estructura | 0,5175 | No disponible en la informacion | `AI4Protein/ProSST-2048` |
| GEMME solo | Predictor evolutivo | Evolucion | 0,4738 | No disponible en la informacion | ProteinGym v1.3 |
| ProSST + GEMME (B4) | Fusion tardia | Estructura + evolucion | 0,5520 | MIT | Este repositorio |

No se dispone de comparativas con otros ensembles de ProteinGym en la informacion proporcionada.

## Limitaciones y advertencias

- B4 no es un checkpoint neuronal entrenado: es una receta de fusion con puntuaciones precalculadas; no se puede "inferir" sobre una proteina nueva sin generar antes las puntuaciones de ProSST y GEMME.
- La evaluacion usa media por ensayo en validacion cruzada interna, no la agregacion del leaderboard de ProteinGym corregida por sesgo, por lo que las cifras no son directamente comparables con las del leaderboard oficial.
- El peso de fusion `w` se elige sobre pliegues reservados; reutilizar los mismos folds para seleccionar y reportar invalidaria la estimacion.
- `late_fuse_task.py` y `clinical_fuse_auc.py` se incluyen como referencia pero necesitan entradas de puntuacion propias que no estan empaquetadas.
- Los ensayos con variantes de sustitucion son el unico tipo evaluado; no hay evidencia en este repositorio sobre inserciones, deleciones u otros tipos de variante.
- Licencia MIT en el repositorio de fusion, pero las licencias de ProSST y GEMME deben verificarse por separado antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad ni soporte garantizado.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de sobreinterpretar las puntuaciones como predicciones clinicas: el propio autor las etiqueta como comparacion interna.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tafa3/b4-fusion
- Checkpoints ProSST / HMS-VQ-ProSST: https://huggingface.co/Tafa3/hms-vq-prosst
- Codigo completo de la tesis: https://github.com/MostafaHammouda/Thesis
- Modelo base ProSST: https://huggingface.co/AI4Protein/ProSST-2048
- Benchmark ProteinGym: https://proteingym.org (puntuaciones GEMME v1.3)
