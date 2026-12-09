# pyaging/xchrom

## Resumen

xchrom es un componente de análisis de componentes principales (PCA) entrenado sobre datos de metilación de ADN de sangre completa para inferir la dosis del cromosoma X. Se utiliza junto con una puntuación del cromosoma Y para clasificar muestras como 46,XX, 46,XY, 45,X (síndrome de Turner) y 47,XXY (síndrome de Klinefelter). Lo desarrolla el proyecto pyaging, que lo distribuye como parte de su catálogo de relojes epigenéticos, y procede del trabajo publicado por Wang et al. en BMC Genomics en 2021.

No es un modelo de lenguaje ni una red neuronal profunda: es un artefacto estadístico ligero (0,1 GB de repositorio) que proyecta perfiles de metilación sobre el primer componente principal de un conjunto de sondas del cromosoma X. Su relevancia es práctica: permite control de calidad de sexo y detección de aneuploidías de cromosomas sexuales en estudios epigenéticos con arrays Illumina 450K y EPIC, un paso habitual antes de cualquier análisis de relojes de envejecimiento.

La integración se realiza a través de la librería pyaging, que expone una API uniforme para todos sus relojes. El modelo se entrenó con datos 450K de individuos de 18 años y se validó con datos EPIC.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Análisis de componentes principales (PCA) sobre betas de metilación |
| Parámetros totales | no disponible (modelo estadístico, no neuronal) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantización | no aplica |
| Idiomas soportados | no aplica (entrada biológica, no texto) |
| Licencia | MIT para el software pyaging; los pesos retienen los términos de los autores originales |
| Formato de pesos | no disponible (artefacto cargado por la librería pyaging) |

## Arquitectura y entrenamiento

El modelo aplica un pipeline clásico de selección de características seguido de PCA. Primero se criban las sondas de metilación del cromosoma X y después se calcula el primer componente principal sobre las betas resultantes; la puntuación de ese componente es la que se combina con la puntuación del cromosoma Y para asignar la dosis de X. El ajuste se hizo con datos de arrays Illumina 450K de sangre completa de individuos de 18 años, y la validación se llevó a cabo con datos EPIC, lo que comprueba la transferibilidad entre plataformas de array.

No hay entrenamiento neuronal, RLHF ni ajuste por preferencias. La innovación es metodológica: usar la estructura de covarianza de las sondas del cromosoma X para capturar la dosis génica de forma robusta, y complementarla con el cromosoma Y para distinguir ausencias totales (45,X) de duplicaciones (47,XXY).

## Capacidades

- Predicción de la dosis del cromosoma X a partir de perfiles de metilación de ADN.
- Clasificación conjunta, junto con la puntuación de Y, de muestras 46,XX, 46,XY, 45,X y 47,XXY.
- Control de calidad de sexo en estudios epigenéticos antes de aplicar relojes de envejecimiento.
- Detección de aneuploidías de cromosomas sexuales en sangre completa.
- Compatibilidad con datos de arrays 450K (entrenamiento) y EPIC (validación).
- Integración directa en el ecosistema pyaging mediante `pya.pred.predict_age(adata, ["xchrom"])`.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales.

## Casos de uso

- Control de calidad en cohortes epigenéticas: antes de calcular edades epigenéticas, se ejecuta xchrom sobre las betas para verificar que el sexo declarado coincide con el inferido y detectar muestras mal etiquetadas o intercambiadas.
- Detección de aneuploidías de cromosomas sexuales en biobancos: permite cribar grandes series de sangre completa y señalar candidatos 45,X o 47,XXY para validación citogenética.
- Armonización entre plataformas: al haberse validado en EPIC tras entrenarse en 450K, sirve para comprobar la coherencia de muestras procesadas con distintas versiones de array.
- Estudios de envejecimiento: se usa como covariable o filtro previo en pipelines de relojes epigenéticos, evitando que anomalías de dosis de X contaminen las estimaciones de edad.
- Reproducibilidad de análisis publicados: permite replicar la clasificación de sexo del trabajo de Wang et al. dentro de un flujo pyaging estandarizado.
- Docencia y formación en bioinformática: ejemplo compacto de selección de características y PCA aplicado a datos ómicos, con API de una sola llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un PCA sobre un conjunto reducido de sondas, sin requisitos de GPU.
- VRAM estimada: no aplica; no requiere acelerador gráfico.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,1 GB y el cálculo es una proyección lineal sobre las betas.
- Despliegue: mediante la librería pyaging en Python, integrado en flujos de AnnData; no se distribuye para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del tamaño de la matriz de metilación de entrada, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xchrom (pyaging) | PCA sobre metilación | Betas 450K/EPIC, sangre completa | Dosis de cromosoma X | MIT (software); pesos con términos de los autores | Hugging Face, vía pyaging |
| Puntuación de cromosoma Y de pyaging | PCA sobre metilación | Betas 450K/EPIC | Dosis de cromosoma Y | MIT (software); pesos con términos de los autores | Hugging Face, vía pyaging |
| Clasificadores de sexo basados en metilación (Wang et al., 2021) | Modelo original del artículo | Betas de metilación | Sexo y aneuploidía | Según publicación original | No disponible como artefacto independiente en la información proporcionada |

## Limitaciones y advertencias

- Entrenado exclusivamente con sangre completa; su aplicación a otros tejidos no está validada.
- Entrenamiento con muestras de 18 años en 450K; el comportamiento en rangos de edad muy distintos o en plataformas no probadas puede degradarse.
- No es un modelo de lenguaje: no procesa texto ni admite instrucciones, tool calling ni agentes.
- La licencia MIT cubre el software pyaging, pero los pesos conservan los términos de los autores originales; conviene revisarlos antes de un uso comercial.
- No sustituye un diagnóstico citogenético: la clasificación de aneuploidías debe confirmarse con técnicas clínicas.
- Riesgo de resultados espurios si las betas de entrada no han pasado un control de calidad previo o presentan normalización inadecuada.
- El repositorio tiene un uso muy bajo (36 descargas, 0 likes), por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/xchrom
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo de referencia: Wang, Y. et al. DNA methylation-based sex classifier to predict sex and identify sex chromosome aneuploidy. BMC Genomics 22, 484 (2021). https://doi.org/10.1186/s12864-021-07675-2
