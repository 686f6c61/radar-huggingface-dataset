# WhyNotZJ/taffy-regressor

## Resumen

Taffy regressor es un modelo fundacional tabular para regresion desarrollado por el usuario WhyNotZJ, publicado en Hugging Face bajo la libreria TAFFY. Resuelve tareas de regresion tabular mediante aprendizaje en contexto (in-context learning): en lugar de reentrenarse con descenso de gradiente, almacena el conjunto de entrenamiento como contexto y realiza una unica pasada hacia delante por cada miembro del ensamblado. El modelo predice 999 cuantiles del objetivo, y la prediccion puntual se obtiene como la media.

El checkpoint contiene 28.560.275 parametros en FP32 (393 tensores) y se distribuye en un unico archivo `model.safetensors` de aproximadamente 0,1 GB. La version publicada es el modelo de tres bucles (Loop = 3) empleado para todos los resultados de regresion del articulo asociado. El protocolo de inferencia por defecto usa 8 miembros de ensamblado con permutaciones Latin-square de columnas, sin normalizacion o con transformacion de potencia, umbral de outliers de 4,0 y semilla 42.

Su relevancia practica radica en que no requiere ajuste fino ni pasos de gradiente: `fit` almacena el conjunto de entrenamiento y `predict` ejecuta una pasada por miembro del ensamblado, lo que simplifica la integracion en pipelines tabulares. La licencia BSD 3-Clause permite uso comercial sin restricciones de copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular con aprendizaje en contexto, configuracion de 3 bucles (Loop = 3), que predice 999 cuantiles del objetivo |
| Parametros totales | 28.560.275 (393 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; el tamano de contexto queda acotado por la memoria disponible |
| Tipos de cuantizacion | no disponible; el modelo se publica y ejecuta en FP32 (sin AMP) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | BSD 3-Clause (codigo y pesos) |
| Formato de pesos | safetensors (FP32), archivo `model.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TAFFY descrita en el articulo "TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity". Es un modelo fundacional tabular de aprendizaje en contexto orientado a regresion, con 28.560.275 parametros y configuracion de tres bucles. La prediccion consiste en 999 cuantiles del objetivo, con prediccion puntual igual a la media. La inferencia se ejecuta por defecto con 8 miembros de ensamblado (permutaciones Latin-square de caracteristicas; normalizacion: ninguna y transformacion de potencia), batch size 1, umbral de outliers 4,0 y random_state 42. El objetivo se estandariza sobre las filas de entrenamiento y, si presenta sesgo fuerte o colas pesadas (|skew| > 2 o (q99 - q01) / IQR > 25), se aplica primero una transformacion asinh robusta cuyas predicciones se mapean de vuelta.

El modelo se preentrena con tablas sinteticas generadas por el prior TAFFY descrito en el articulo. Ese prior emplea tambien estadisticas de columnas de tablas publicas reales, por lo que el autor advierte que las comparaciones en benchmarks sobre esas fuentes no estan completamente fuera de muestra. La inferencia se realiza integramente en FP32, sin AMP, sin Flash Attention y sin cache KV; los resultados en GPU y CPU coinciden hasta el redondeo en coma flotante, aunque para obtener numeros identicos bit a bit se requiere la misma clase de hardware y las mismas versiones de librerias (`requirements-paper.txt` en el repositorio de codigo).

## Capacidades

- Regresion tabular en contexto sobre variables numericas y categoricas, con entrada como arrays de NumPy o DataFrames de pandas.
- Prediccion de distribuciones: devuelve 999 cuantiles del objetivo; la prediccion puntual es la media.
- Preprocesado integrado para DataFrames: el estimador aplica el preprocesado del articulo, ajustado unicamente sobre las filas de entrenamiento.
- Transformacion robusta automatica de objetivos sesgados o de colas pesadas (criterios |skew| > 2 o (q99 - q01) / IQR > 25) con mapeo inverso de predicciones.
- Ensamblado interno de 8 miembros con permutaciones de caracteristicas para robustez frente a orden de columnas.
- Sin ajuste fino: `fit` solo almacena el conjunto de entrenamiento como contexto y `predict` ejecuta una pasada hacia delante por miembro.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de demanda y prevision de series tabulares: el modelo permite obtener predicciones puntuales y cuantiles (por ejemplo, percentiles 5, 50 y 95) para estimar intervalos de incertidumbre en inventario o ventas, utilidad que aportan los 999 cuantiles predichos.
- Valoracion de inmuebles o activos: con un conjunto de caracteristicas tabulares de entrenamiento almacenado como contexto, `predict` genera una prediccion por inmueble sin reentrenar, y los cuantiles permiten acotar escenarios optimista y pesimista.
- Riesgo crediticio y scoring: la salida cuantilica permite construir puntuaciones conservadoras mediante cuantiles altos o bajos segun la direccion del riesgo, con la advertencia de que las predicciones se devuelven en las unidades originales del objetivo.
- Modelado en entornos con datos escasos o cambiantes: al no requerir descenso de gradiente, sustituir el conjunto de entrenamiento en el contexto equivale a reajustar el modelo, lo que simplifica flujos con reentrenamiento frecuente.
- Analisis exploratorio y baselines rapidos: el estimador se integra con datos de pandas aplicando su preprocesado interno, lo que sirve para obtener una linea base de regresion antes de desarrollar modelos especificos.
- Integracion en pipelines de ciencia de datos: la API tipo scikit-learn (`fit` y `predict`) permite sustituir otros regresores en cuadernos y scripts existentes sin cambiar el codigo de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que el checkpoint corresponde al modelo de tres bucles empleado para todos los resultados de regresion del articulo TAFFY, pero la model card no incluye tablas de resultados comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 0,1 GB con los pesos en FP32 (28.560.275 parametros); la memoria efectiva depende del tamano del conjunto de contexto cargado, que el autor senala como el limite principal.
- GPU recomendadas: no disponible; el autor indica que conjuntos de entrenamiento muy grandes o con muchas caracteristicas requieren una GPU grande, sin especificar modelos concretos.
- Ejecucion en GPU de consumo: no disponible; el modelo cabe en memoria por pesos en cualquier GPU moderna, pero el contexto introduce un consumo adicional no cuantificado en la informacion disponible.
- Opciones de despliegue: libreria TAFFY (instalacion desde el repositorio de GitHub, enlace pendiente en la model card) con la clase `TaffyRegressor`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se conoce que la prediccion ejecuta una pasada hacia delante por miembro (8 miembros por defecto) y que la ejecucion en CPU funciona pero es lenta.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparaciones con modelos fundacionales tabulares alternativos en la informacion proporcionada. Los unicos datos cuantitativos disponibles del modelo se recogen en la siguiente tabla.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taffy regressor (WhyNotZJ) | 28.560.275 (FP32) | Acotado por memoria | No disponible | BSD 3-Clause | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el prior de preentrenamiento emplea estadisticas de columnas de tablas publicas reales, por lo que las evaluaciones en benchmarks derivados de esas fuentes no estan completamente fuera de muestra; el autor lo advierte explicitamente.
- Riesgo de alucinacion o extrapolacion: no se documenta; en regresion tabular el riesgo equivalente es la prediccion fuera de la distribucion de entrenamiento, y la model card no aporta garantias al respecto.
- Contexto y memoria: el tamano de contexto esta acotado por la memoria; conjuntos de entrenamiento muy grandes o con muchas caracteristicas exigen GPU grandes y la ejecucion en CPU es lenta.
- Reproducibilidad numerica: los resultados en GPU y CPU coinciden hasta el redondeo en coma flotante, pero la identidad bit a bit exige la misma clase de hardware y las mismas versiones de librerias.
- Rendimiento en produccion: la inferencia se ejecuta en FP32 con 8 miembros de ensamblado y sin AMP ni cache KV, lo que implica un coste computacional superior al de una inferencia simple y no dispone de mecanismos de aceleracion documentados.
- Licencia: BSD 3-Clause, permisiva y apta para uso comercial; no se documentan restricciones adicionales, aunque se remite al repositorio de codigo y sus avisos de terceros.
- Idiomas: al ser un modelo tabular no se aplican capacidades linguisticas; no hay informacion sobre soporte de datos de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhyNotZJ/taffy-regressor
- Repositorio de codigo en GitHub: enlace pendiente ("link to be added" en la model card)
- Articulo TAFFY: "TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity" (autores indicados como "TODO", ano 2026; sin enlace disponible)
- Archivo de requisitos para reproducir resultados: `requirements-paper.txt` en el repositorio de codigo (enlace no disponible)
