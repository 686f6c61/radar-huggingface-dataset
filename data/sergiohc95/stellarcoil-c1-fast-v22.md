# SergioHC95/stellarcoil-c1-fast-v22

## Resumen

SergioHC95/stellarcoil-c1-fast-v22 es un predictor neuronal en FP32 puro publicado por el usuario SergioHC95 en Hugging Face, orientado a la generacion y evaluacion de bobinas de stellarators (campo `coilstellaration`). Segun su model card, se trata de un modelo de dos vias ("two-track") optimizado en media, con 1,58 millones de parametros y sin cuantizacion INT8, distribuyendo sus pesos en formato ONNX.

El modelo declara soporte para dos pistas de trabajo, `fixed_shape` y `variable_shape`, y reporta valores de referencia ("Verbatim DESC") de 0,6513/0,8717 en la variante VAR y 0,6470/0,8733 en la variante FIX, sin que la model card detalle que metricas representan esos pares de cifras. Se presenta como "clean-room compliant" con `no_eval_training: true`, es decir, el autor afirma que no hubo exposicion a los limites del split `eval` del dataset `proxima-fusion/coilstellaration` durante el entrenamiento, la generacion del profesor, la calibracion ni la seleccion.

El repositorio tiene un tamano de 0,0 GB, no registra descargas ni likes, y carece de informacion sobre licencia, idiomas, pipeline o arquitectura interna. Su relevancia actual es limitada: es una publicacion muy reciente y con documentacion escasa, aunque el dominio (prediccion de bobinas para reactores de fusion por confinamiento magnetico tipo stellarator) encaja con lineas de investigacion de IA para fisica de plasmas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (predictor neuronal "two-track" con 1,58 M de parametros; no se detalla el tipo de red) |
| Parametros totales | 1,58 M |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 puro (sin INT8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Tracks soportados | `fixed_shape`, `variable_shape` |
| Cumplimiento clean-room | `no_eval_training: true` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna: solo indica que es un "two-track mean-optimized neural predictor" con 1,58 millones de parametros y precision FP32 pura, sin cuantizacion INT8. El calificativo "two-track" corresponde a las dos pistas declaradas (`fixed_shape` y `variable_shape`), que probablemente comparten tronco o se entrenan en paralelo, pero no se aporta detalle sobre capas, mecanismos de atencion ni funcion de perdida.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO. Lo unico que se documenta sobre el entrenamiento es la declaracion de cumplimiento "clean-room": cero exposicion a los limites del split `eval` de `proxima-fusion/coilstellaration` durante el entrenamiento, la generacion del teacher, la calibracion y la seleccion del modelo. Esta afirmacion no incluye evidencia verificable en el repositorio.

## Capacidades

- Prediccion sobre bobinas de stellarators dentro del dominio `coilstellaration`.
- Soporte de dos pistas de trabajo: `fixed_shape` (geometria fija) y `variable_shape` (geometria variable).
- Optimizacion orientada a la media, segun la model card ("mean-optimized").
- Inferencia en precision FP32 pura, sin perdida por cuantizacion INT8.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes.
- No se documentan capacidades multilingues.
- No se documenta ningun modo especial (thinking, vision, audio, etc.).

## Casos de uso

- Optimizacion de bobinas en diseno de stellarators: el modelo puede emplearse como predictor rapido para evaluar geometrias de bobinas candidatas en pistas de geometria fija (`fixed_shape`), reduciendo el coste frente a simulaciones fisicas completas. Su tamano de 1,58 M de parametros permite ejecutarlo en CPU.
- Exploracion de geometrias variables: la pista `variable_shape` permite predecir el comportamiento de bobinas con parametros geometricos libres dentro de un bucle de optimizacion.
- Filtrado previo en pipelines de simulacion: integrarlo como surrogato que descarte configuraciones de bobina poco prometedoras antes de lanzar codigos de equilibrio de plasma.
- Prototipado en investigacion de fusion: al ser FP32 y ONNX, se puede cargar en entornos de Python con `onnxruntime` sin infraestructura GPU dedicada.
- Evaluacion comparativa de metricas: los valores DESC VAR 0,6513/0,8717 y FIX 0,6470/0,8733 permiten usarlo como referencia reproducible frente a otros predictores del mismo dominio, siempre que se conozca la metrica exacta.
- Despliegue ligero en entornos educativos o de demostracion: con 1,58 M de parametros y formato ONNX, cabe en cualquier portatil para experimentos de codigo abierto sobre stellarators.

## Benchmarks y rendimiento

La unica informacion cuantitativa disponible son las cifras declaradas en la model card. No se indica el nombre de las metricas ni se comparan con modelos de referencia.

| Variante | Metrica declarada (pista VAR) | Metrica declarada (pista FIX) |
|---|---|---|
| SergioHC95/stellarcoil-c1-fast-v22 | 0,6513 / 0,8717 | 0,6470 / 0,8733 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 1,58 M de parametros en FP32 el peso de los pesos ronda los 6,3 MB, por lo que cabe en memoria RAM/VRAM de cualquier dispositivo.
- GPU recomendadas: no se indica ninguna; el tamano del modelo hace innecesaria una GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU actual (y en CPU), dado el volumen de parametros y el formato ONNX.
- Opciones de despliegue: `onnxruntime` (CPU o GPU) es la via natural al ser pesos ONNX; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un predictor de este tipo y tamano.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables del mismo dominio y tamano en la documentacion proporcionada. Tabla comparativa: no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SergioHC95/stellarcoil-c1-fast-v22 | 1,58 M | no disponible | DESC VAR 0,6513/0,8717; FIX 0,6470/0,8733 | no disponible | ONNX en Hugging Face |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion muy escasa: no consta licencia, por lo que no puede asumirse permiso para uso comercial.
- No se especifica que representan las cifras reportadas (0,6513/0,8717 y 0,6470/0,8733), lo que impide validar su rendimiento frente a terceros.
- No se describe la arquitectura ni el dataset de entrenamiento; la afirmacion `no_eval_training: true` no viene acompanada de evidencia verificable en el repositorio.
- Repositorio con 0 descargas y 0 likes y creado y actualizado el mismo dia (2027-01-01), lo que sugiere una publicacion sin validacion de la comunidad.
- Tamano de repositorio reportado de 0,0 GB: no se confirma que los pesos ONNX esten realmente subidos.
- No aplica el riesgo de alucinacion de texto, pero si el riesgo comun a modelos surrogato de que las predicciones se extraigan a configuraciones fuera de la distribucion de entrenamiento.
- No hay informacion sobre sesgos, cobertura geografica ni limitaciones de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c1-fast-v22
- Dataset citado en la model card: `proxima-fusion/coilstellaration` (no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio de codigo o demo: no disponibles.
