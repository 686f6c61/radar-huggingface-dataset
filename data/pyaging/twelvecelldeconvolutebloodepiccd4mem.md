# pyaging/twelvecelldeconvolutebloodepiccd4mem

## Resumen

`twelvecelldeconvolutebloodepiccd4mem` es un componente de deconvolucion celular publicado dentro del ecosistema pyaging, una libreria de relojes epigeneticos y modelos de envejecimiento basados en datos de metilacion de ADN. No es un modelo de lenguaje ni una red neuronal generativa: es un estimador de deconvolucion restringida basada en referencias que devuelve la proporcion de celulas T CD4+ de memoria en muestras de sangre periferica medidas con arrays EPIC de metilacion. El desarrollo original corresponde a Salas, Zhang, Koestler y colaboradores (Nature Communications, 2022), y pyaging lo empaqueta y distribuye como artefacto reproducible.

La relevancia practica esta en la inmunodeficiencia de alta resolucion: en lugar de medir un unico porcentaje global de linfocitos, el modelo aisla un subtipo concreto (CD4+ memoria) a partir de senales de metilacion, lo que permite estudiar inmunosenescencia, respuesta a vacunas o progresion de enfermedades inflamatorias sin citometria de flujo. El paquete es pequeno (repo de 0.0 GB) y se integra mediante una unica llamada a `pya.pred.predict_age`, lo que facilita su inclusion en pipelines de analisis ya existentes.

Una advertencia importante: la model card indica que pyaging hereda la sustitucion de 240 CpGs de Biolearn, no documentada, en lugar de la libreria publicada de 1.200 CpGs del EPIC IDOL-Ext. Esos 240 CpGs no son un subconjunto de los 1.200 originales y se seleccionaron por contrastes maximos de metilacion celula frente a resto (10 positivos y 10 negativos por subtipo), lo que condiciona la comparabilidad con los resultados del paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deconvolucion restringida basada en referencias (regresion sobre firmas de metilacion, sin red neuronal) |
| Parametros totales | no disponible (el modelo se define por su matriz de coeficientes y su conjunto de sondas, no por parametros neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: vector de valores beta de metilacion por CpG) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT para el software pyaging; los pesos conservan los terminos de los autores originales |
| Formato de pesos | no disponible (artefacto empaquetado para la libreria pyaging, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El metodo es una deconvolucion restringida con referencia: se parte de perfiles de metilacion de referencia por subtipo celular y se resuelve, bajo restricciones de no negatividad y suma a uno, la mezcla de proporciones que mejor explica el perfil observado en sangre periferica. La implementacion de pyaging emplea una libreria de 240 CpGs heredada de Biolearn en lugar de los 1.200 CpGs del EPIC IDOL-Ext publicado; esos 240 marcadores se obtuvieron seleccionando, por subtipo, 10 contrastes positivos y 10 negativos de maxima diferencia de metilacion entre la celula diana y el resto. El modelo predice exclusivamente la proporcion de CD4+ de memoria en leucocitos de sangre purificados de Homo sapiens, con datos de array EPIC.

No hay informacion sobre el numero de muestras de entrenamiento, la composicion exacta del dataset ni procesos de ajuste tipo RLHF o DPO, que no aplican a este tipo de estimador. La innovacion tecnica relevante es la propia restriccion del problema de mezcla y el uso de contrastes maximos para reducir el numero de sondas necesarias, a costa de perder la trazabilidad respecto a la libreria publicada.

## Capacidades

- Estimacion de la proporcion de celulas T CD4+ de memoria a partir de valores beta de metilacion de array EPIC en sangre periferica.
- Deconvolucion restringida con salida interpretable como fraccion celular (no una puntuacion arbitraria).
- Integracion nativa con el resto de relojes y estimadores del catalogo pyaging mediante una unica llamada de prediccion.
- Procesamiento por lotes de matrices de metilacion (muestras x CpGs) dentro de flujos AnnData.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni modo de razonamiento explicito.
- No procesa vision ni audio.

## Casos de uso

- Inmunosenescencia en cohortes longitudinales: estimar la fraccion de CD4+ memoria en cientos de muestras de sangre ya perfiladas con EPIC para correlacionarla con edad cronologica y otros relojes epigeneticos de pyaging.
- Estudios de respuesta a vacunas: comparar la proporcion de CD4+ memoria antes y despues de la inmunizacion en ensayos con metilacion disponible, evitando el coste de citometria de flujo en cada punto temporal.
- Reanalisis de datos publicos de metilacion: aplicar el estimador a series depositadas en GEO que carecen de recuentos celulares pareados, aprovechando que solo requiere la matriz de valores beta.
- Control de calidad y ajuste de confusores: incluir la proporcion estimada como covariable en modelos de asociacion epigenetica (EWAS) para corregir la heterogeneidad de composicion leucocitaria.
- Investigacion en enfermedades inflamatorias y autoinmunes: monitorizar desplazamientos del compartimento CD4+ memoria en cohortes de lupus, artritis reumatoide o esclerosis multiple con datos de metilacion.
- Docencia y prototipado bioinformatico: usar el modelo como ejemplo reproducible de deconvolucion restringida dentro de notebooks que ya emplean pyaging, dado su tamano minimo y su licencia permisiva.
- Integracion en pipelines de biobancos: ejecutar la prediccion por lotes en infraestructura CPU estandar como paso previo a modelos de riesgo o clasificacion fenotipica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de error (MAE, correlacion de Pearson o concordancia con citometria) para esta variante de 240 CpGs, ni comparacion cuantitativa con la libreria original de 1.200 CpGs.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es una resolucion de sistema lineal sobre una matriz pequena y se ejecuta en CPU.
- GPU recomendadas: no necesaria. Cualquier CPU moderna es suficiente; una GPU solo aportaria ventaja en el preprocesado masivo de matrices de metilacion.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0.0 GB y el modelo se reduce a coeficientes y una lista de 240 CpGs.
- Opciones de despliegue: paquete `pyaging` en Python (`pya.pred.predict_age(adata, ["twelvecelldeconvolutebloodepiccd4mem"])`); no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del calculo, el coste dominante sera la carga y el alineamiento de la matriz de metilacion, no la prediccion en si.

## Comparativa con modelos similares

| Modelo | Tipo | Marcadores | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twelvecelldeconvolutebloodepiccd4mem (este) | Deconvolucion restringida, pyaging | 240 CpGs (heredados de Biolearn) | Proporcion CD4+ memoria | MIT (software); pesos con terminos de los autores | Hugging Face, via pyaging |
| EPIC IDOL-Ext (Salas et al., 2022) | Deconvolucion restringida, referencia publicada | 1.200 CpGs | Proporciones de 12 subtipos leucocitarios | Segun publicacion original | Libreria publicada por los autores |
| Relojes epigeneticos de pyaging (p. ej. Horvath, Hannum) | Regresion sobre metilacion | Variable | Edad epigenetica | MIT (software) | Hugging Face, via pyaging |
| HEpiDISH / EpiDISH | Deconvolucion con referencia | Variable | Proporciones de tipos celulares | GPL | Bioconductor |

La diferencia clave frente al EPIC IDOL-Ext publicado es la libreria de sondas: 240 frente a 1.200 CpGs, sin que las 240 sean subconjunto de las 1.200, lo que impide asumir equivalencia numerica entre ambas implementaciones.

## Limitaciones y advertencias

- La libreria de 240 CpGs procede de una sustitucion no documentada de Biolearn y no es un subconjunto de la publicada de 1.200 CpGs; los resultados no son directamente comparables con los del paper original.
- El modelo estima una sola poblacion (CD4+ memoria); no sustituye a una deconvolucion completa de 12 subtipos.
- Entrenado y validado para leucocitos de sangre purificados de Homo sapiens con array EPIC; su aplicacion a otros tejidos, especies o plataformas (450K, RRBS, secuenciacion) no esta respaldada por la informacion disponible.
- Sensible a la normalizacion y al preprocesado de los valores beta; diferencias de pipeline pueden alterar las proporciones estimadas.
- No hay metricas de calibracion publicadas para esta variante, por lo que el riesgo de sesgo sistematico en las proporciones no esta cuantificado.
- La licencia MIT cubre el software pyaging, no los pesos; el uso comercial requiere revisar los terminos de los autores originales.
- Solo 55 descargas y 0 likes en el momento de la consulta: validacion externa muy limitada.
- No es un modelo de lenguaje: no admite prompts, texto libre ni razonamiento; cualquier uso fuera de la deconvolucion celular es inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/twelvecelldeconvolutebloodepiccd4mem
- Catalogo de relojes de pyaging: https://pyaging.readthedocs.io
- Paper de referencia (Salas et al., Nature Communications, 2022): https://doi.org/10.1038/s41467-021-27864-7
