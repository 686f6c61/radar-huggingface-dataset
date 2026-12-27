# WhyNotZJ/taffy-classifier

## Resumen
TAFFY classifier es un modelo fundacional para datos tabulares orientado a clasificación mediante aprendizaje en contexto (in-context learning), desarrollado por WhyNotZJ. Su mecanismo consiste en recibir una tabla de entrenamiento etiquetada y predecir las filas de test en un único pase hacia delante, sin fine-tuning ni actualización de gradientes. Es la variante de 4 bucles ("Loop = 4") empleada para todos los resultados de clasificación del artículo asociado.

El modelo se distribuye bajo licencia BSD 3-Clause y pesa 27.568.959 parámetros en FP32 (393 tensores), con un repositorio de 0,1 GB. Su relevancia actual radica en que evita el reentrenamiento por tarea: `fit` únicamente almacena el conjunto de entrenamiento como contexto y `predict` ejecuta un pase por cada miembro del ensamble, lo que simplifica el despliegue en escenarios donde los datos cambian con frecuencia.

La información disponible no detalla la arquitectura interna ni el contexto máximo en tokens, y la model card no publica resultados numéricos de benchmarks; solo describe el protocolo de inferencia empleado en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional tabular; la model card no especifica si es transformer u otra) |
| Parametros totales | 27.568.959 (FP32, 393 tensores) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; la model card indica que el contexto está acotado por la memoria (tamaño del conjunto de entrenamiento y número de características) |
| Tipos de cuantizacion | no disponible; solo se publican pesos FP32 |
| Idiomas soportados | no disponible (entrada tabular, no textual) |
| Licencia | BSD 3-Clause (código y pesos) |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo más allá de identificarlo como un modelo fundacional tabular con aprendizaje en contexto. El repositorio contiene `config.json`, con los argumentos del constructor de `taffy.Taffy`, y `model.safetensors`, con los pesos en FP32. La variante publicada corresponde a 4 bucles (Loop = 4), la usada en todos los resultados de clasificación del artículo.

El preentrenamiento se realizó sobre tablas sintéticas generadas por el prior de TAFFY descrito en el paper. Ese prior incorpora además estadísticas de columnas de tablas reales públicas, por lo que, según el propio autor, las comparativas de benchmark sobre esas fuentes no están completamente fuera de muestra. No se indica si hubo RLHF, DPO u otras etapas de alineación; en cualquier caso, el uso del modelo es de inferencia sin ajuste de gradientes.

## Capacidades
- Clasificación tabular supervisada mediante aprendizaje en contexto: `fit` almacena el conjunto etiquetado como contexto y `predict` devuelve etiquetas en un pase hacia delante.
- Salida de probabilidades por clase mediante `predict_proba`.
- Entrada con arrays de NumPy o DataFrames de pandas; con DataFrames se aplica el preprocesado del paper ajustado solo sobre las filas de entrenamiento.
- Ensamble de 32 miembros con ordenación de características por permutaciones de cuadrado latino, orden de clases por desplazamientos cíclicos y normalización con y sin transformación de potencia; promedio de logits y temperatura softmax de 0,9.
- Clasificación jerárquica automática cuando la tarea tiene más de 20 clases.
- Umbral de valores atípicos de 4,0 y semilla por defecto `random_state = 42`.
- Soporte de ejecución en GPU y CPU con resultados equivalentes salvo redondeo en coma flotante.
- Sin cuantización, sin Flash Attention, sin KV cache y sin precisión mixta: inferencia en FP32.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso
- Detección de fraude en transacciones: el modelo recibe un histórico etiquetado de operaciones y clasifica las nuevas sin reentrenar, lo que permite recalibrar el contexto con las transacciones recientes.
- Scoring de riesgo crediticio: se entrega la cartera histórica con impagos etiquetados y se puntúan las solicitudes nuevas en un único pase, manteniendo el preprocesado ajustado solo con las filas de entrenamiento.
- Clasificación de tickets de soporte por categoría: con pocos cientos de ejemplos etiquetados se construye el contexto y se predicen las categorías, útil cuando el taxón cambia con frecuencia y no compensa ajustar un modelo supervisado.
- Predicción de abandono de clientes: se etiquetan cohortes pasadas con la variable de churn y se clasifican los clientes activos por probabilidad de abandono, aprovechando `predict_proba` para priorizar acciones.
- Control de calidad en manufactura: con registros de sensores y etiquetas de piezas defectuosas, el modelo clasifica lotes nuevos; el umbral de atípicos de 4,0 ayuda a aislar lecturas anómalas.
- Clasificación diagnóstica en datos tabulares de salud: con variables clínicas tabulares y etiquetas de diagnóstico, la variante jerárquica permite manejar taxonomías con más de 20 clases sin cambiar de modelo.
- Estudio de datos tabulares en investigación: la combinación de ensamble, preprocesado reproducible y semilla fija facilita la comparación controlada de métodos sobre benchmarks tabulares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numéricos en la información disponible. La model card referencia el artículo ICLR 2027 para las comparativas de clasificación.

## Requisitos de hardware
- Memoria estimada: el modelo con 27,57 millones de parámetros en FP32 ocupa aproximadamente 0,11 GB en pesos; el consumo real lo determina el tamaño del conjunto de entrenamiento y el número de características almacenados como contexto.
- En la family de GPUs consumer modernas (RTX 4090, RTX 3090) el modelo cabe con holgura para tablas de tamaño moderado; el cuello de botella es la memoria necesaria para el contexto y el coste de los 32 miembros del ensamble.
- Las GPUs de datacenter (A100, H100) son adecuadas cuando el conjunto de entrenamiento o la dimensionalidad son grandes; la model card advierte de que hace falta una GPU grande para contextos muy grandes.
- Ejecución en CPU posible pero lenta, sin soporte de precisión mixta ni Flash Attention.
- Lote de inferencia de 8 por miembro del ensamble y decodificación en FP32 en todo el proceso, lo que limita el throughput respecto a implementaciones con cuantización (no disponible en este repositorio).
- Opciones de despliegue: la librería `taffy` con `TaffyClassifier`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato safetensors solo se carga con la libería propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAFFY classifier (WhyNotZJ) | 27.568.959 | No disponible (acotado por memoria para datos de entrenamiento) | Sin benchmarks numéricos en la información disponible | BSD 3-Clause | Hugging Face: WhyNotZJ/taffy-classifier |
| Alternativas de modelos fundacionales tabulares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre otras alternativas de la misma categoría (parámetros, contexto, benchmarks o licencia), por lo que no se pueden establecer comparaciones cuantitativas.

## Limitaciones y advertencias
- El tamaño del contexto está acotado por la memoria: conjuntos de entrenamiento muy grandes o con muchas características requieren una GPU grande; en CPU funciona pero con alta latencia.
- Soporta de forma nativa hasta 20 clases por pase; por encima se usa un esquema jerárquico con coste de cómputo adicional.
- El preentrenamiento usa estadísticas de columnas de tablas públicas reales, por lo que las comparativas en los benchmarks derivados de esas fuentes no están completamente fuera de muestra; los resultados pueden estar sobreestimados en esos casos.
- La inferencia es FP32 y sin precisión mixta; los resultados en GPU y CPU coinciden salvo redondeo, pero para obtener cifras idénticas bit a bit hay que igualar hardware y versiones de las librerías (`requirements-paper.txt` en el código).
- El ensamble de 32 miembros multiplica el coste computacional de cada predicción.
- Sesgos y riesgo de alucinación: no documentados; al ser un clasificador tabular no génra texto, pero hereda los sesgos estadísticos implícitos en las tablas de entrenamiento y en el prior sintético.
- Enlaces pendientes: la model card indica "link to be added" para el repositorio de GitHub y la instrucción de instalación, de modo que la liberación completa del código está por concretar.
- Licencia BSD 3-Clause para código y pesos: permite uso comercial con atribución y conservación del aviso de derechos de autor y cláusulas de exención; revisar los avisos de terceros del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/WhyNotZJ/taffy-classifier
- Paper: https://arxiv.org/abs/2610.07559
- Repositorio de código: no disponible por ahora (la model card indica "link to be added")
- BibTeX citado en la model card: TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity (ICLR 2027), Zijian Li, Xiangchen Song, Gongxu Luo, Jie Qiao, Ruichu Cai, Zhenhao Chen, Xinshuai Dong, Fan Feng, Guangyi Chen y Kun Zhang.
