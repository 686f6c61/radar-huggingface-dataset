# pyaging/zhangmortality

## Resumen

`zhangmortality` es un reloj biológico de tipo weighted linear score incluido en el catálogo de la librería pyaging. No es un modelo de lenguaje ni una red neuronal: es una puntuación lineal ponderada de diez sitios CpG de metilación de ADN en sangre periférica que estima el riesgo de mortalidad por cualquier causa en humanos. Lo desarrolla el equipo de pyaging, que lo empaqueta como artefacto reproducible dentro de su ecosistema de relojes epigenéticos.

El modelo original procede del estudio de Zhang, Wilson, Heiss et al. publicado en Nature Communications en 2017, donde se identificaron firmas de metilación en sangre periférica con capacidad predictiva sobre la mortalidad global. La implementación de pyaging reproduce exactamente la puntuación continua del suplemento del artículo: la suma de los diez valores beta crudos multiplicados por sus coeficientes publicados, obtenidos mediante LASSO.

Su relevancia práctica es acotada pero clara: permite a investigadores en envejecimiento y epidemiología epigenética calcular un índice de riesgo de mortalidad a partir de datos de metilación ya procesados, sin reimplementar la fórmula ni depender del código original del estudio. El repositorio es minúsculo (0,0 GB) porque contiene únicamente los coeficientes del score, no pesos de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | weighted linear score (regresión lineal con pesos LASSO) |
| Parametros totales | 10 coeficientes (uno por CpG) más término de intercepto no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo secuencial) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT para el software pyaging; los pesos retienen los términos de los autores originales |
| Formato de pesos | no disponible (artefacto de la librería pyaging, repo de 0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un score lineal ponderado: para cada muestra se suman los valores beta de diez CpG concretos multiplicados por coeficientes derivados de una regresión LASSO. El modelo card indica que pyaging implementa la puntuación continua del suplemento del artículo de forma exacta. El mismo estudio define además un recuento alternativo de metilación aberrante en escala 0-10 basado en cuartiles específicos de cohorte, que pyaging no implementa como score continuo.

El entrenamiento original se realizó sobre datos de metilación de ADN en sangre total de humanos (Homo sapiens), con el objetivo de predecir mortalidad por cualquier causa. La información disponible no detalla el número de muestras, la composición del dataset ni los procedimientos de validación; esos datos deben consultarse en la publicación de Nature Communications de 2017. No hay RLHF, DPO ni fases de ajuste posteriores: es un modelo estadístico cerrado.

## Capacidades

- Predicción de riesgo de mortalidad por cualquier causa a partir de perfiles de metilación de ADN en sangre total.
- Cálculo de un score continuo reproducible mediante la función `pya.pred.predict_age` de pyaging.
- Integración directa con objetos AnnData del ecosistema Scanpy/pyaging.
- Uso en especies: Homo sapiens exclusivamente.
- Tejido de aplicación: sangre periférica (whole blood).
- Tipo de dato de entrada: metilación de ADN (valores beta).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Estudios de envejecimiento epigenético: calcular el score de riesgo de mortalidad en cohortes con datos de metilación de sangre para correlacionarlo con fenotipos de envejecimiento y supervivencia.
- Reanálisis de datasets públicos: aplicar el score a datos de metilación ya depositados en repositorios como GEO, sin necesidad de reimplementar los coeficientes del artículo original.
- Comparación de relojes epigenéticos: incluir `zhangmortality` junto a otros clocks del catálogo pyaging para evaluar qué métrica captura mejor el riesgo de mortalidad en una cohorte concreta.
- Control de calidad en pipelines epigenéticos: usar el score como variable auxiliar para detectar muestras atípicas o lotes problemáticos en estudios longitudinales.
- Investigación traslacional en biomarcadores: explorar la asociación entre el score y variables clínicas (edad, comorbilidades, hábitos) en estudios observacionales.
- Docencia y reproducción metodológica: ilustrar en cursos de bioinformática cómo se implementa un score LASSO publicado y cómo se integra en un flujo AnnData.
- Farmacoepigenética exploratoria: evaluar si intervenciones o exposiciones modifican el score en estudios piloto de pequeño tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de discriminación (AUC, C-index) ni comparaciones cuantitativas con otros relojes; esos datos deben consultarse en la publicación original de Zhang et al. (2017).

## Requisitos de hardware

- VRAM: no aplica; el cálculo es una suma ponderada de diez valores por muestra y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el coste computacional es despreciable.
- Opciones de despliegue: instalación de pyaging vía pip e invocación de `pya.pred.predict_age` sobre un AnnData con los CpG requeridos.
- Latencia y throughput: no disponibles de forma publicada; en la práctica el cálculo es prácticamente instantáneo por muestra y escala linealmente con el número de muestras.

## Comparativa con modelos similares

| Modelo | Tipo | Predictor | Tejido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhangmortality (pyaging) | weighted linear score, 10 CpG | Riesgo de mortalidad | Sangre total | MIT (software) / términos de autores (pesos) | Hugging Face, pyaging |
| Relojes de Horvath / Hannum | weighted linear score, cientos de CpG | Edad epigenética | Múltiples tejidos / sangre | Según implementación | pyaging y otras librerías |
| Relojes de DunedinPACE | score derivado de datos longitudinales | Ritmo de envejecimiento | Sangre | Según implementación | Disponibilidad variable |

La información disponible no permite comparar rendimiento numérico entre estos modelos. La comparativa se limita a tipo de predictor, tejido y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts.
- El score está entrenado y validado en cohortes concretas; su calibración en poblaciones distintas (otras etnias, edades o condiciones clínicas) puede degradarse.
- Requiere que los diez CpG específicos estén presentes y correctamente normalizados en los datos de entrada; la ausencia de alguno invalida el cálculo.
- Solo aplica a Homo sapiens y a sangre total; no debe extrapolarse a otros tejidos ni especies.
- Riesgo de mala interpretación clínica: es una herramienta de investigación, no un dispositivo diagnóstico ni un predictor individual validado para uso clínico.
- La licencia MIT cubre el software pyaging, pero los pesos retienen los términos de los autores originales; conviene revisar las condiciones del artículo y del suplemento antes de un uso comercial.
- El recuento alternativo 0-10 de metilación aberrante del estudio no está implementado en este artefacto.
- No hay información publicada sobre sesgos demográficos ni sobre el rendimiento diferencial por subgrupos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/zhangmortality
- Catálogo de relojes pyaging: https://pyaging.readthedocs.io
- Artículo original: https://doi.org/10.1038/ncomms14617
- Publicación en Nature Communications: Zhang, Y., Wilson, R., Heiss, J. et al. DNA methylation signatures in peripheral blood strongly predict all-cause mortality. Nature Communications 8, 14617 (2017)
