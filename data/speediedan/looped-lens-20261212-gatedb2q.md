# speediedan/looped-lens-20261212-gatedb2q

## Resumen

`looped-lens-20261212-gatedb2q` es un artefacto de investigacion publicado por el usuario speediedan en Hugging Face, no un modelo de lenguaje completo. Se trata de una lente de logits corregida y con compuerta ("gated corrected logit lens") desarrollada para el reto de interpretabilidad Looped Lens (issue #206, P2-Q76 de interpretune/looped-lens-dynamics). El objeto entrenado es un conjunto de seis expertos con correcciones de rango 64 que se aplican sobre la representacion oculta en cada visita del bucle ("coda visit") de un modelo base, mezcladas mediante una compuerta softmax de regimen.

El paquete ocupa 0,1 GB e incluye pesos entrenados durante 4 epocas sobre visitas 42-47, con un objetivo de NLL sobre un conjunto de nombres ("gold naming-set") combinado con filas b2 ponderadas. El NLL de hold-out reportado en la epoca 4 es 4,8653. Su relevancia es acotada: sirve para perfilar y analizar la dinamica interna de modelos con arquitecturas recurrentes o en bucle, no para tareas generativas de produccion. No se dispone de informacion sobre arquitectura del modelo base, parametros totales, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de logits corregida con compuerta (seis expertos, correcciones de rango 64) sobre las visitas de un modelo en bucle; arquitectura del modelo base no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El componente entrenado es una lente de logits ("logit lens") corregida. En cada visita del bucle ("coda visit"), se aplican correcciones de rango 64 sobre la concatenacion de `rmsn(h)` y `rmsn(finished blocks)`, mezcladas por una compuerta softmax de regimen calculada a partir de `rmsn(h)`. El resultado se suma a la normalizacion final de `h` y se decodifica con la propia cabeza del modelo base. La lente consta de seis expertos y las correcciones son cero en la inicializacion.

Los datos de entrenamiento combinan 88.552 filas de texto de 31 familias (issue #137) con 2.308 filas b2 admitidas (split=train, gate_in), lo que da 90.860 filas capturadas y, tras filtrado por control exacto, 86.092 de entrenamiento y 4.524 de hold-out. Las fuentes incluyen generadores propios (CC0 1.0, 38.206 filas), TwoHopFact (9.388), relaciones LRE (8.648), Calc-MathQA (4.063), GSM8K (3.831), listas de errores ortograficos de Wikipedia (4.074), NorthEuraLex (3.588), Concepticon (3.303), MuSiQue (2.224), MQuAKE (1.892), Hopping Too Late (1.465), TriviaQA (2.121), Natural Questions open (2.027) y ProPara (1.574). El objetivo es la NLL del conjunto de nombres "gold" como brazo 1, con pesos de fila b2 escalados por 14,2338 para que las filas b2 aporten una cuarta parte del peso total de la perdida. Se entrenaron 4 epocas con semilla 139, restringidas a las visitas 42-47, y se conservo la epoca 4 fijada antes de leer el ajuste. El NLL de hold-out en la epoca 4 es 4,8653. El perfilado se realizo en NDIF.

## Capacidades

- Analisis de interpretabilidad: inspeccion de la representacion oculta por visita en modelos con bucle o recurrencia.
- Correccion de logits con mezcla por compuerta de regimen (seis expertos, rango 64).
- Decodificacion mediante la cabeza del propio modelo base.
- Evaluacion de NLL sobre conjuntos de nombres ("gold naming-set").
- No se documentan capacidades generativas, de codigo, matematicas, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion de interpretabilidad en modelos en bucle: aplicar la lente por visita para observar como evoluciona la prediccion de nombres a lo largo de las iteraciones y detectar en que visita se forma la respuesta.
- Perfilado de dinamica interna: usar el artefacto en NDIF para comparar el comportamiento de las visitas 42-47 bajo distintos regimenes de compuerta.
- Estudio de compuertas de mezcla: analizar que expertos se activan en cada contexto mediante los pesos de la softmax de regimen.
- Reproduccion de experimentos del reto Looped Lens: reentrenar o evaluar variantes con la misma particion (86.092/4.524) y el mismo objetivo ponderado.
- Analisis de sesgo de conjuntos de nombres: medir la NLL sobre el conjunto gold para comparar variantes de lente con una metrica comun.
- Docencia y formacion en interpretabilidad mecanica: ilustrar como se construye una lente de logits corregida y como se pondera un objetivo multi-brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es el NLL de hold-out del conjunto gold en la epoca 4: 4,8653.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, pero requiere cargar el modelo base al que se aplica la lente.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: perfilado en NDIF segun la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El artefacto es una lente de interpretabilidad especifica de un reto, sin alternativas comparables documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: requiere el modelo base y su cabeza de decodificacion.
- Entrenado solo sobre visitas 42-47; su validez fuera de ese rango no esta documentada.
- El NLL de hold-out (4,8653) no se acompania de metricas de exactitud ni de comparaciones con lineas base.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica como modelo generativo, pero la lente puede producir lecturas erroneas si se interpreta fuera de su regimen de entrenamiento.
- Restricciones de licencia: la licencia del artefacto no esta indicada; los datos de entrenamiento tienen licencias variadas (CC0, MIT, Apache 2.0, CC BY 4.0, CC BY-SA 3.0/4.0).
- Caveat para produccion: artefacto de investigacion con 0 descargas y 0 likes; no apto para despliegue productivo.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261212-gatedb2q
- Dataset de filas de entrenamiento: https://huggingface.co/datasets/speediedan/looped-lens-training-rows (revision b07175568a25be00622821df21a22ee3510ae3bd)
- Reto Looped Lens (issue #206): https://github.com/interpretune/looped-lens-dynamics/issues/206
- TwoHopFact (arXiv:2402.16837): https://arxiv.org/abs/2402.16837
- GSM8K (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
- Hopping Too Late (arXiv:2406.12775): https://arxiv.org/abs/2406.12775
