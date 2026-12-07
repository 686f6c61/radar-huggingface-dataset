# pyaging/vidalbralo

## Resumen

vidalbralo es un reloj epigenético de edad cronológica para sangre completa humana, publicado originalmente en 2016 por Vidal-Bralo, López-Golan y González (Frontiers in Genetics). No es un modelo de lenguaje ni una red neuronal: se trata de un modelo de regresión lineal múltiple sobre ocho sitios CpG de metilación del ADN, seleccionados mediante regresión por pasos hacia delante (forward stepwise) en una cohorte de 390 adultos. Su propósito es estimar la edad cronológica de un individuo a partir de un perfil de metilación de ADN de sangre periférica.

La relevancia actual del modelo no reside en su precisión frente a relojes epigenéticos modernos, sino en su diseño experimental: los ocho CpG se eligieron específicamente por su compatibilidad con un ensayo multiplex MS-SNuPE (single-nucleotide primer extension), lo que permite implementarlo en un formato de laboratorio sencillo y de bajo coste, sin necesidad de arrays de metilación de alta densidad ni secuenciación masiva. Esto lo convierte en una pieza útil para validación en laboratorios con infraestructura limitada.

El repositorio de Hugging Face (pyaging/vidalbralo) es un artefacto de empaquetado dentro del proyecto pyaging, que distribuye coeficientes de relojes epigenéticos en un formato unificado consumible desde Python. El modelo tiene 58 descargas y ningún "like", lo que refleja su carácter de utilidad de nicho dentro de la comunidad de biología del envejecimiento. No dispone de pipeline de Hugging Face ni de pesos en formato tensorial convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión lineal múltiple sobre 8 sitios CpG de metilación de ADN |
| Parametros totales | 8 predictores (coeficientes de regresión) más término independiente; no disponible el número exacto de coeficientes publicados en el repositorio |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular de 8 valores de metilación) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT para el software de empaquetado; los pesos retienen los términos de los autores originales |
| Formato de pesos | No disponible en detalle; artefacto consumible por la librería pyaging (tamaño de repositorio 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es una regresión lineal múltiple clásica. La selección de variables se realizó mediante regresión por pasos hacia delante sobre un conjunto candidato de CpG, con el criterio añadido de que los sitios elegidos fueran compatibles con un único ensayo multiplex MS-SNuPE. La cohorte de ajuste comprendió 390 adultos, y la variable dependiente fue la edad cronológica. No hay fases de preentrenamiento, ajuste fino supervisado con RLHF/DPO ni componentes de atención; la "arquitectura" es, por tanto, un vector de coeficientes lineales aplicado a valores de beta de metilación.

La innovación técnica es de naturaleza experimental, no computacional: la restricción a ocho CpG compatibles con MS-SNuPE reduce el coste y la complejidad del ensayo frente a relojes basados en arrays (por ejemplo, el reloj de Horvath con 353 CpG o el de Hannum con 71 CpG). El artículo original (Frontiers in Genetics, 2016) describe el procedimiento de selección y calibración; el repositorio de pyaging se limita a redistribuir los coeficientes en un formato estandarizado. No se documenta en la información disponible el número exacto de tokens, muestras de validación ni métricas de error del conjunto de test.

## Capacidades

- Estimación de edad cronológica a partir de metilación de ADN en sangre completa de adultos de la especie Homo sapiens.
- Entrada tabular de ocho valores de metilación correspondientes a los CpG seleccionados.
- Integración directa con la librería pyaging mediante `pya.pred.predict_age(adata, ["vidalbralo"])`.
- Compatibilidad declarada con un ensayo multiplex MS-SNuPE, lo que habilita su uso en formato de laboratorio de bajo coste.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento extendido.
- No es un modelo generativo: su salida es un escalar (edad estimada en años).

## Casos de uso

- Estudios de envejecimiento en cohortes con presupuesto limitado: el modelo permite estimar edad epigenética en muestras de sangre completa usando un ensayo MS-SNuPE de ocho marcadores, evitando el coste de un array de metilación completo en fases exploratorias.
- Validación cruzada de relojes epigenéticos: al ser un modelo lineal de referencia con pocos predictores, sirve como línea base para comparar relojes más complejos (Horvath, Hannum, PhenoAge) en el mismo conjunto de muestras.
- Control de calidad de biobancos: aplicar el reloj a muestras de ADN ya caracterizadas para detectar inconsistencias entre la edad declarada y el perfil de metilación, señalando posibles errores de registro o intercambio de muestras.
- Docencia y formación en bioinformática epigenética: su simplicidad (ocho coeficientes lineales) lo hace adecuado para ilustrar el flujo completo desde datos de metilación hasta una predicción de edad en cursos prácticos.
- Investigación en laboratorios sin secuenciador: al estar diseñado para MS-SNuPE, puede desplegarse en instalaciones con equipamiento de PCR y electroforesis capilar, ampliando el acceso a estudios de edad epigenética.
- Reproducibilidad y replicación: el empaquetado en pyaging facilita reejecutar el reloj original de 2016 sobre nuevos datos sin reimplementar los coeficientes desde la publicación, útil en estudios de replicación.
- Análisis exploratorio en pipelines de pyaging: integrado junto a otros relojes del catálogo para calcular un panel de edades epigenéticas y estudiar su concordancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de error (MAE, correlación de Pearson, R²) ni comparaciones cuantitativas con otros relojes; el artículo original de 2016 es la fuente que habría que consultar para obtener esos datos, pero no se proporcionan en la información suministrada.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU. La inferencia es una multiplicación de un vector de ocho valores por un vector de coeficientes.
- GPU recomendadas: ninguna. Cualquier CPU moderna ejecuta la predicción en microsegundos.
- Cabe en cualquier equipo consumer: sí, incluidos portátiles de gama baja y entornos sin aceleración.
- Opciones de despliegue: librería pyaging sobre Python (con AnnData como estructura de datos de entrada); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma publicada; por la naturaleza del cálculo (regresión lineal de ocho términos) la latencia por muestra es despreciable frente al coste del preprocesado de datos de metilación.
- Almacenamiento: el repositorio ocupa 0.0 GB según Hugging Face, por lo que el artefacto es de tamaño mínimo.

## Comparativa con modelos similares

| Modelo | Predictores | Tejido | Tipo | Año | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vidalbralo | 8 CpG | Sangre completa | Regresión lineal | 2016 | MIT (empaquetado); pesos con términos de los autores | Hugging Face (pyaging) |
| Reloj de Horvath | 353 CpG | Multitejido | Regresión penalizada (elastic net) | 2013 | No disponible en la información | No disponible en la información |
| Reloj de Hannum | 71 CpG | Sangre completa | Regresión lineal | 2013 | No disponible en la información | No disponible en la información |
| PhenoAge (Levine) | 513 CpG | Sangre completa | Regresión penalizada | 2018 | No disponible en la información | No disponible en la información |

La comparación cuantitativa de rendimiento entre estos relojes no está disponible en la información proporcionada; los datos de MAE y correlación deben consultarse en las publicaciones originales de cada modelo.

## Limitaciones y advertencias

- Ámbito restringido: solo válido para Homo sapiens, tejido de sangre completa y adultos; no debe aplicarse a otros tejidos, a población pediátrica ni a otras especies sin validación previa.
- Precisión limitada por diseño: con solo ocho CpG, la capacidad explicativa es estructuralmente menor que la de relojes de 71 a 513 CpG; no se dispone de métricas de error publicadas en la información suministrada.
- Dependencia del ensayo: los CpG se seleccionaron por compatibilidad con MS-SNuPE, no por optimalidad predictiva, lo que puede sacrificar precisión a cambio de viabilidad experimental.
- Licencia matizada: el empaquetado es MIT, pero los pesos conservan los términos de los autores originales; es necesario revisar la publicación de 2016 y las condiciones de Frontiers antes de un uso comercial.
- Riesgo de mala aplicación: introducir valores de metilación de plataformas distintas a la empleada en el ajuste (por ejemplo, arrays Illumina frente a MS-SNuPE) puede degradar las predicciones sin aviso explícito.
- Sin validación externa documentada en el repositorio: la model card no reporta cohortes de validación independientes ni análisis de sesgo por sexo, etnia o estado de salud.
- No es un modelo generativo: no admite prompts, instrucciones en lenguaje natural ni razonamiento; cualquier expectativa de uso como LLM es un error de categoría.
- Mantenimiento: 58 descargas y 0 "likes" sugieren una comunidad pequeña; la sostenibilidad del artefacto depende del proyecto pyaging.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pyaging/vidalbralo
- Catálogo de relojes de pyaging: https://pyaging.readthedocs.io
- Publicación original (Vidal-Bralo et al., 2016): https://doi.org/10.3389/fgene.2016.00126
