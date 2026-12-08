# pyaging/twelvecelldeconvolutebloodepicnk

## Resumen

`twelvecelldeconvolutebloodepicnk` es un modelo de deconvolucion celular basado en referencias que estima la proporcion de celulas natural killer (NK) en sangre periferica a partir de datos de metilacion de ADN obtenidos con arrays EPIC. Lo desarrolla el equipo de Salas, Zhang y Koestler (publicado en Nature Communications en 2022) y se distribuye empaquetado para la libreria `pyaging`, un catalogo de relojes biologicos y predictores de biologia computacional.

No es un modelo de lenguaje ni una red neuronal generativa: es un estimador estadistico de deconvolucion restringida que, dada una matriz de betas de metilacion, devuelve una proporcion celular. Su relevancia radica en que permite descomponer mezclas de leucocitos en sangre completa sin necesidad de citometria de flujo, algo util en estudios epidemiologicos y de envejecimiento a gran escala.

La implementacion de `pyaging` no usa la libreria publicada original de 1.200 CpGs del EPIC IDOL-Ext, sino una sustitucion no documentada heredada de Biolearn de 240 CpGs (10 contrastes positivos y 10 negativos por subtipo). Este detalle es importante para la reproducibilidad: los resultados no son identicos a los del paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolucion restringida basada en referencias (regresion lineal restringida sobre betas de metilacion) |
| Parametros totales | no disponible (no es una red neuronal; el modelo se define por coeficientes y una matriz de referencia) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica (entrada numerica: matriz de metilacion) |
| Licencia | MIT para el codigo de pyaging; los pesos retienen los terminos de los autores originales |
| Formato de pesos | no disponible (repo de 0.0 GB; se carga via `pyaging`) |

## Arquitectura y entrenamiento

El metodo es una deconvolucion celular restringida (constrained deconvolution) basada en referencias. Se apoya en una matriz de referencia de perfiles de metilacion especificos de cada tipo celular y resuelve, para cada muestra, un problema de regresion con restricciones de no negatividad y suma a uno sobre las betas de un conjunto reducido de CpGs discriminativos. El objetivo es recuperar proporciones celulares conocidas en mezclas artificiales.

La libreria publicada original (EPIC IDOL-Ext) selecciono 1.200 CpGs optimizados para recuperar proporciones de mezclas artificiales conocidas. La version empaquetada en `pyaging` hereda de Biolearn una sustitucion de 240 CpGs, cuyas filas comprenden 10 contrastes positivos y 10 negativos de metilacion maxima celula-frente-a-resto por subtipo, y que no es un subconjunto de los 1.200 probes publicados. No se documenta en la informacion disponible el proceso de ajuste, regularizacion ni validacion de esta variante de 240 CpGs.

## Capacidades

- Estimacion de la proporcion de celulas natural killer en muestras de sangre periferica.
- Entrada: matriz de betas de metilacion de arrays EPIC (Homo sapiens, leucocitos de sangre purificados).
- Salida: valor escalar o vector de proporciones por muestra.
- Integracion con el ecosistema `pyaging` mediante `pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepicnk"])`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo generativo: no produce texto ni codigo.

## Casos de uso

- Estudios de inmunofenotipado en cohortes grandes: estimar la fraccion NK en miles de muestras de metilacion sin citometria de flujo, reduciendo coste y tiempo de laboratorio.
- Analisis de envejecimiento inmunologico: correlacionar la proporcion de NK con relojes epigeneticos de edad en estudios longitudinales.
- Control de calidad en biobancos: detectar heterogeneidad en la composicion leucocitaria de muestras de sangre antes de analisis posteriores.
- Ajuste de covariables en estudios epigenome-wide: incluir la proporcion NK estimada como covariable para corregir la mezcla celular.
- Reanalisis de datos publicos: aplicar el estimador a matrices EPIC depositadas en GEO para comparar perfiles inmunes entre condiciones.
- Validacion cruzada de pipelines: usar la salida como referencia frente a otros metodos de deconvolucion (p. ej. CIBERSORT, EpiDISH) en el mismo conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de correlacion, error absoluto medio ni comparaciones con la libreria original de 1.200 CpGs.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es CPU-bound y de huella minima (matriz de coeficientes de 240 CpGs).
- GPU: no necesaria.
- Cabe en cualquier maquina consumer; el cuello de botella es la memoria RAM para cargar la matriz de metilacion completa (Anndata).
- Despliegue: paquete Python `pyaging` sobre `anndata`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del numero de muestras y del backend de algebra lineal (NumPy/SciPy).

## Comparativa con modelos similares

| Modelo | Tipo | CpGs | Licencia | Disponibilidad |
|---|---|---|---|---|
| twelvecelldeconvolutebloodepicnk (pyaging) | Deconvolucion restringida, sustituto Biolearn | 240 | MIT (codigo) / terminos de autores (pesos) | Hugging Face, via pyaging |
| EPIC IDOL-Ext (Salas et al. 2022) | Deconvolucion restringida, libreria publicada | 1.200 | Terminos de los autores | Libreria original del paper |
| EpiDISH | Deconvolucion robusta basada en referencias | Variable | GPL | Bioconductor |
| CIBERSORT | Deconvolucion con support vector regression | Variable | Uso restringido | Web/script |

## Limitaciones y advertencias

- La variante de 240 CpGs no es la libreria publicada de 1.200 CpGs; los resultados pueden diferir de los del paper original y la sustitucion no esta documentada por Biolearn.
- Solo estima un tipo celular (NK); no devuelve el resto de proporciones leucocitarias en esta entrada.
- Entrenado para Homo sapiens y leucocitos de sangre purificados; no validado para otros tejidos ni especies.
- Sensible al tipo de array: asume datos EPIC; su uso con arrays 450K no esta documentado en la informacion disponible.
- Riesgo de sesgo si la matriz de referencia no representa la poblacion de estudio (edad, etnia, condiciones clinicas).
- La licencia MIT cubre el software de pyaging, no relicencia los pesos; el uso comercial requiere revisar los terminos de los autores originales.
- No hay benchmarks publicados que permitan estimar el error de la variante de 240 CpGs.

## Enlaces

- Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepicnk
- Paper: https://doi.org/10.1038/s41467-021-27864-7
- Catalogo de relojes pyaging: https://pyaging.readthedocs.io
