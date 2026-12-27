# WhyNotZJ/taffy-regressor

## Resumen
TAFFY regressor es un modelo fundacional tabular orientado a regresion, desarrollado por WhyNotZJ (Zijian Li, Xiangchen Song, Gongxu Luo, Jie Qiao, Ruichu Cai, Zhenhao Chen, Xinshuai Dong, Fan Feng, Guangyi Chen y Kun Zhang) y presentado en el articulo "TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity" (arXiv:2610.07559, ICLR 2027). Resuelve el problema de la regresion sobre datos tabulares sin necesidad de entrenamiento supervisado convencional: dado un conjunto de entrenamiento, predice 999 cuantiles del objetivo (con la media como prediccion puntual).

El modelo funciona mediante aprendizaje en contexto (in-context learning): `fit` no ejecuta ningun paso de gradiente, simplemente almacena el conjunto de entrenamiento como contexto, y `predict` realiza una pasada forward por cada miembro del ensamble. Esta version es el modelo de tres capas (Loop = 3) empleado en todos los resultados de regresion del articulo.

Tiene 28.560.275 parametros en precision FP32, se distribuye como safetensors (393 tensores) y ocupa 0,1 GB en el repositorio del Hub. Su relevancia radica en que ofrece una alternativa sin ajuste fino al modelado tabular clasico, con cuantiles calibrados y licencia BSD 3-Clause, aunque con un contexto acotado por la memoria y sin datos publicados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo fundacional tabular con aprendizaje en contexto; constructor `taffy.Taffy`) |
| Parametros totales | 28.560.275 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acotada por memoria; depende del tamano del conjunto de entrenamiento y del numero de features) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP32) |
| Idiomas soportados | No disponible (modelo tabular, no linguistico) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (FP32, 393 tensores) y `config.json` |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura interna del transformer o bloque subyacente; si describe que el modelo pertenece a la familia TAFFY, un modelo fundacional tabular con "in-context diversity" que predice 999 cuantiles mediante aprendizaje en contexto. La variante publicada es la de tres iteraciones (Loop = 3), la usada para todos los resultados de regresion del articulo. El calculo se ejecuta integramente en FP32, sin AMP, sin Flash Attention y sin cache KV, lo que implica que las predicciones en GPU y CPU coinciden salvo por redondeo de punto flotante.

El entrenamiento utiliza tablas sinteticas generadas por el prior TAFFY descrito en el articulo. Ese prior tambien emplea estadisticas de columnas de tablas reales publicas, por lo que, segun el propio autor, las comparativas en benchmarks sobre dichas fuentes no estan completamente fuera de muestra (no son 100 % held-out). El protocolo de inferencia por defecto del estimador incluye 8 miembros de ensamble (permutaciones de features en cuadrado latino, con normalizacion "none" y "power transform"), tamano de lote 1, umbral de outliers 4,0 y `random_state` 42. El objetivo se estandariza sobre las filas de entrenamiento y, si es muy sesgado o de colas pesadas (|skew| > 2 o (q99 - q01)/IQR > 25), se aplica previamente una transformacion asinh robusta que luego se invierte al devolver las predicciones.

## Capacidades
- Regresion tabular en contexto: predice el objetivo a partir de un conjunto de entrenamiento almacenado en contexto, sin ajuste fino.
- Prediccion cuantilica: devuelve 999 cuantiles del objetivo, con la media como prediccion puntual; los cuantiles se exponen a traves de la API del estimador.
- Aprendizaje en contexto (in-context learning): `fit` solo almacena el conjunto de entrenamiento; `predict` ejecuta una pasada forward por miembro del ensamble.
- Ensamblado: 8 miembros con permutaciones de features en cuadrado latino y dos esquemas de normalizacion.
- Preprocesado integrado: con DataFrames, aplica el preprocesado del articulo ajustado unicamente sobre las filas de entrenamiento; acepta tambien arrays de NumPy.
- Tratamiento de objetivos sesgados: transformacion asinh robusta automática cuando se superan los umbrales de asimetria o dispersion indicados.
- No soporta: generacion de texto, tool calling, agentes, capacidades multilingues, vision ni audio. Es un modelo estrictamente tabular.

## Casos de uso
- Prediccion de precios o demanda: se le pasa un historico tabular (features de producto, fecha, promocion, etc.) y devuelve la prediccion puntual y los cuantiles, util para intervalos de confianza en planificacion.
- Estimacion de riesgo en scoring: con un conjunto de entrenamiento etiquetado (por ejemplo, perdidas o impagos), predice la distribucion del objetivo y permite operar con umbrales basados en cuantiles sin reentrenar.
- Analisis exploratorio y prototipado rapido: al no requerir ajuste fino, basta con `fit` sobre una muestra y `predict` para obtener lineas base inmediatas en pipelines de ciencia de datos.
- Prediccion de series de tiempo transformadas a tablas: si se construyen features de rezagos y ventanas moviles, el modelado tabular de regresion puede cubrir objetivos continuos con soporte para colas pesadas via asinh.
- Monitorizacion de procesos industriales: regresiones sobre sensores (consumo, temperatura, rendimiento) con cuantiles para detectar desviaciones fuera de los intervalos previstos.
- Evaluacion comparativa de metodos tabulares: sirve como linea base fundacional sin ajuste en experimentos con validacion cruzada, dado su protocolo fijado (8 ensambles, seed 42).
- Estimacion financiera o de precios de activos sobre features tabulares: los 999 cuantiles permiten obtener percentiles extremos (q01, q99) para analisis de escenarios, aplicando la transformacion asinh cuando la cola es pesada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: los pesos FP32 ocupan unos 0,11 GB (28,5 M de parametros). A esto hay que sumar el contexto almacenado, que crece con el numero de filas de entrenamiento y features; el autor indica que un conjunto muy grande o con muchas features requiere una GPU de gran capacidad.
- Precision forzada: FP32 en toda la inferencia (sin AMP ni Flash Attention), por lo que no cabe esperar aceleraciones de semiprecision.
- GPU recomendadas: no hay recomendacion especifica en la informacion; por tamano de pesos cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con recursos suficientes para el contexto. Para conjuntos muy grandes se necesitaria una A100 o H100.
- CPU: funciona, pero es lenta segun el propio autor.
- Opciones de despliegue: la libreria `taffy` (instalable desde el repositorio de GitHub; el enlace aparece como "to be added" en la model card). No se mentionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles; se ejecuta una pasada forward por cada uno de los 8 miembros del ensamble con tamano de lote 1.
- Reproducibilidad: para obtener numeros identicos bit a bit se requiere la misma clase de hardware y las mismas versiones de librerias (`requirements-paper.txt` en el repositorio).

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de datos sobre modelos comparables (por ejemplo, otros modelos fundacionales tabulares como TabPFN, TabPFNv2 o similares). No se puede elaborar una comparativa con cifras sin inventar valores.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAFFY regressor | 28.560.275 | Acotado por memoria | No disponible | BSD 3-Clause | Hugging Face (WhyNotZJ/taffy-regressor) |
| Alternativas tabulares fundacionales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos y fuga de datos en evaluacion: el prior de entrenamiento usa estadisticas de columnas de tablas reales publicas, por lo que las comparativas en benchmarks sobre esas fuentes no estan completamente fuera de muestra.
- Contexto acotado por memoria: conjuntos de entrenamiento muy grandes o con muchas features pueden exceder la VRAM disponible; en CPU es viable pero lento.
- Sin cuantizacion documentada: los pesos se distribuyen en FP32, lo que limita las optimizaciones de despliegue.
- Dependencia de la libreria: requiere `taffy` y, segun la model card, la instalacion se hace desde el repositorio de GitHub (enles pendientes de publicar).
- No es un modelo linguistico: no genera texto, no soporta tool calling ni agentes, y no tiene idiomas.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero al ser un modelo estadistico sin ajuste a los datos del usuario puede producir predicciones erroneas fuera de la distribucion de entrenamiento del prior.
- Restricciones de licencia: BSD 3-Clause permite uso comercial con las obligaciones de la licencia (mantener el aviso de copyright y la clausula de no aval); consultar los avisos de terceros del repositorio de codigo.
- Reproducibilidad numerica: los resultados identicos bit a bit solo se garantizan con la misma clase de hardware y versiones de libreria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WhyNotZJ/taffy-regressor
- Articulo (arXiv): https://arxiv.org/abs/2610.07559
- Repositorio de codigo de TAFFY: enlace pendiente de publicar ("to be added" en la model card)
- Cita (ICLR 2027): Li, Z., Song, X., Luo, G., Qiao, J., Cai, R., Chen, Z., Dong, X., Feng, F., Chen, G. y Zhang, K. "TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity". International Conference on Learning Representations (ICLR), 2027.
