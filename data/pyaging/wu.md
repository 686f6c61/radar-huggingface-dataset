# pyaging/wu

## Resumen

El modelo `wu` es un reloj epigenético de edad cronológica específico para población infantil, desarrollado originalmente por Wu et al. y publicado en 2019 en la revista *Aging*. Predice la edad cronológica a partir de perfiles de metilación de ADN en sangre completa de *Homo sapiens*, empleando un predictor de 111 sitios CpG construido mediante cribado de independencia segura (sure independence screening) seguido de regresión elastic net. No es un modelo de lenguaje ni una red neuronal: es un modelo estadístico lineal regularizado empaquetado para su uso dentro de la librería `pyaging`.

El artefacto alojado en Hugging Face bajo el identificador `pyaging/wu` es una redistribución del modelo original con fines de interoperabilidad con el ecosistema `pyaging`, que normaliza la salida publicada en escala de meses a años. Su relevancia actual radica en la estandarización de relojes epigenéticos dispares en una interfaz común, lo que facilita la reproducibilidad en estudios de envejecimiento biológico pediátrico.

El repositorio es de tamaño mínimo (0.0 GB), no declara pipeline ni idiomas, y cuenta con 56 descargas y ningún "like" en el momento de la consulta. La licencia del contenedor es MIT, pero los pesos conservan los términos de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión elastic net con cribado previo de variables (sure independence screening) |
| Parametros totales | 111 predictores CpG (coeficientes del modelo lineal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de metilación, no secuencial) |
| Tipos de cuantizacion | No disponible (coeficientes en precisión nativa; no se documentan variantes) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | MIT para el contenedor pyaging; los pesos retienen los términos de los autores originales |
| Formato de pesos | No disponible (artefacto gestionado por la librería `pyaging`; tamaño de repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un regresor lineal regularizado (elastic net) precedido de una etapa de selección de variables por cribado de independencia segura, que reduce el espacio de CpGs candidatos antes de la regularización. El resultado final es un conjunto de 111 sitios CpG con coeficientes asociados que predicen la edad cronológica en sangre completa. La salida original se expresa en meses y `pyaging` la convierte a años.

No se dispone en la información proporcionada de detalles sobre el número de muestras de entrenamiento, la composición del dataset, el esquema de validación ni el valor de los hiperparámetros de regularización (alpha, l1_ratio). Tampoco se documenta ningún proceso de ajuste tipo RLHF o DPO, algo por otra parte ajeno a este tipo de modelo. La innovación técnica reseñable es metodológica: el uso combinado de cribado de independencia segura y elastic net para obtener un predictor escaso y estable en un rango de edad pediátrico, donde los relojes epigenéticos de adultos rinden peor.

## Capacidades

- Predicción de edad cronológica a partir de metilación de ADN en sangre completa.
- Modelo específico para población infantil, con 111 CpGs seleccionados.
- Salida en escala de años tras la conversión automática desde meses por `pyaging`.
- Integración directa con el ecosistema `pyaging` mediante `pya.pred.predict_age(adata, ["wu"])`.
- Entrada tabular: matriz de valores de metilación (beta values) alineados con los CpGs requeridos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa texto, imagen ni audio.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en envejecimiento pediátrico: estimar la edad epigenética en cohortes infantiles y calcular la aceleración de edad (edad predicha menos edad cronológica) como biomarcador de desarrollo.
- Estudios longitudinales de cohortes: aplicar el mismo predictor de forma consistente a lo largo de múltiples visitas gracias a la interfaz estable de `pyaging`, reduciendo la variabilidad entre pipelines.
- Comparación de relojes epigenéticos: ejecutar `wu` junto a otros relojes del catálogo de `pyaging` sobre el mismo objeto `AnnData` para contrastar predicciones en muestras pediátricas frente a relojes entrenados en adultos.
- Control de calidad de datos de metilación: usar la desviación entre edad predicha y cronológica como señal de alerta ante muestras mal procesadas o mezclas de tejido.
- Reproducción de literatura: replicar los resultados del artículo original de Wu et al. (2019) sin reimplementar el modelo desde cero.
- Docencia y formación bioinformática: ejemplo didáctico de reloj epigenético con arquitectura interpretable (coeficientes por CpG) para enseñar regresión regularizada aplicada a datos ómicos.
- Análisis secundario de datos públicos: aplicar el reloj a matrices de metilación de acceso abierto (por ejemplo, series de GEO) para generar hipótesis sobre desarrollo infantil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de error (MAE, RMSE ni correlación) ni comparaciones cuantitativas con otros relojes.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un conjunto de coeficientes lineales y se ejecuta en CPU.
- GPU: no requiere GPU. Cualquier CPU moderna es suficiente.
- GPU de consumo: irrelevante para este modelo; cabe en cualquier equipo, incluidos portátiles de gama baja.
- Memoria: el cuello de botella es la matriz de metilación de entrada, no el modelo; conviene disponer de RAM suficiente para el `AnnData` completo.
- Despliegue: mediante la librería `pyaging` en Python. No aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica la inferencia es una multiplicación matriz-vector sobre 111 CpGs por muestra.

## Comparativa con modelos similares

| Modelo | Tipo | CpGs | Población diana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wu (este modelo) | Elastic net con cribado | 111 | Infantil | MIT (contenedor), pesos con términos de los autores | Hugging Face vía `pyaging` |
| Horvath 2013 | Elastic net | 353 | Multi-tejido, amplio rango de edad | No disponible en esta consulta | Ampliamente reimplementado |
| Hannum 2013 | Elastic net | 71 | Adultos, sangre | No disponible en esta consulta | Ampliamente reimplementado |
| PhenoAge (Levine 2018) | Elastic net sobre mortalidad | 513 | Adultos | No disponible en esta consulta | Ampliamente reimplementado |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal de `wu` frente a los relojes clásicos es su entrenamiento específico en población infantil y su menor número de CpGs que Horvath o PhenoAge.

## Limitaciones y advertencias

- Ámbito restringido: solo válido para sangre completa y especie *Homo sapiens*; su aplicación a otros tejidos o especies carece de respaldo.
- Población diana pediátrica: el rendimiento fuera del rango de edad de entrenamiento no está documentado en la información disponible.
- Dependencia del preprocesado: requiere que los 111 CpGs estén presentes y normalizados según la convención esperada; metilación medida con plataformas distintas (450K frente a EPIC) puede introducir desviaciones no cuantificadas aquí.
- Sensibilidad a la composición celular: los relojes de sangre completa pueden verse afectados por la heterogeneidad de tipos celulares; la model card no documenta corrección por composición.
- Licencia: el contenedor es MIT, pero los pesos conservan los términos de los autores originales; es necesario revisar la licencia de la publicación original antes de un uso comercial.
- Interpretación clínica: es una herramienta de investigación; no debe usarse como diagnóstico ni para decisiones médicas.
- Alucinación: no aplica en el sentido generativo, pero la predicción puede ser errónea ante entradas fuera de distribución sin que el modelo emita señal de incertidumbre.
- Documentación escasa: no se publican métricas de error, hiperparámetros ni detalles del conjunto de entrenamiento en la información disponible.
- Repositorio con muy baja adopción (56 descargas, 0 likes): menor probabilidad de validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/wu
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Publicación original: Wu, X., et al. "DNA methylation profile is a quantitative measure of biological aging in children." *Aging* 11(22): 10031–10051 (2019). https://doi.org/10.18632/aging.102399
