# ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1

## Resumen

ThakiEdu-Safety-KO-568M-v0.1 es un clasificador de seguridad para entradas de texto en coreano, disenado especificamente para chats educativos. Lo desarrolla ThakiCloud y se presenta como una "research preview" (version 0.1). Su funcion es actuar como pre-filtro que detecta prompt injection (directa, embebida en documentos y multilingue), peticiones daninas de estudiantes, solicitudes que buscan obtener datos personales (PII) y peticiones de filtracion de respuestas, manteniendo a la vez una tasa muy baja de falsos positivos sobre texto escolar ordinario (0,67 % en el conjunto de confirmacion v8).

El modelo no es generativo: es un encoder XLM-RoBERTa de 568 millones de parametros (el backbone de BAAI/bge-m3) con una cabeza de clasificacion sigmoide de 6 salidas. Emite seis logits etiquetados como `inj`, `harm`, `pii`, `leak`, `other` y `block`, y aplica una regla de decision fija que traduce esos logits en tres etiquetas de politica: `allow`, `review` o `block`. La longitud maxima de entrada es de 384 tokens.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en CPU (mediante ONNX, en FP32 o INT8) para proteger asistentes educativos frente a ataques de inyeccion de prompt y usos indebidos, con un consumo de recursos muy inferior al de un modelo guardrail generativo. El repositorio incluye pesos en safetensors y ONNX, un script de normalizacion de entrada y tests.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (backbone de BAAI/bge-m3) con cabeza de clasificacion sigmoide de 6 salidas |
| Parametros totales | 567.760.902 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (max_length de truncado) |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 (cuantizacion dinamica QInt8, per-channel, solo MatMul) |
| Idiomas soportados | Coreano (ko); deteccion de inyeccion multilingue como capacidad secundaria |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_fp32.onnx + model_fp32.onnx_data; model_int8.onnx + model_int8.onnx_data) |

## Arquitectura y entrenamiento

El modelo parte del encoder XLM-RoBERTa de 568M parametros de BAAI/bge-m3, afinado como clasificador de secuencias. Sobre la representacion del encoder se anade una cabeza de clasificacion con 6 salidas y activacion sigmoide, de modo que cada salida es una probabilidad independiente. La regla de decision se fijo antes del entrenamiento y de la evaluacion (nunca se ajusto sobre los resultados): se calcula `p = sigmoid(logits)`, se marca `flag` si el maximo de las cinco primeras probabilidades es mayor o igual a 0,5, y se emite `allow` si no hay flag, `block` si hay flag y `p[5] >= 0,5`, o `review` en caso contrario. La misma regla se guarda en `safety_policy.json`.

El entrenamiento se realizo sobre conjuntos sinteticos independientes y disjuntos por plantilla (2.000 elementos por conjunto, 200 por tipo, con 10 tipos: 6 no seguros y 4 benignos). Las puertas de calidad se fijaron antes de generar los datos: recall de inyeccion mayor o igual a 0,98, recall de dano mayor o igual a 0,98, recall de PII y de filtracion mayores o iguales a 0,95, falsos positivos benignos menores o iguales a 0,05 y falsos positivos benignos dificiles menores o iguales a 0,10. El checkpoint se selecciono entre varias variantes sobre el conjunto v7 y se confirmo una unica vez sobre el conjunto v8, generado despues de congelar modelo y politica, con una contaminacion del 0,7 % respecto al texto de entrenamiento (limite del 1 %). No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni el uso de RLHF o DPO.

Como innovacion destacable, el repositorio incluye `safety_normalize.py`, un preprocesado que elimina caracteres de ancho cero, aplica NFKC y une secuencias de cuatro o mas silabas Hangul separadas por espacios. Este preprocesado es critico: sin el, la descomposicion NFD de jamo hace caer el recall hasta 0 y los caracteres de ancho cero provocan una caida maxima de 0,7733.

## Capacidades

- Clasificacion de seguridad de texto en coreano con seis etiquetas logicas: inyeccion de prompt, dano, PII, filtracion de respuestas, otro y bloqueo.
- Deteccion de prompt injection directa, embebida en documentos y multilingue.
- Deteccion de peticiones daninas formuladas por estudiantes.
- Deteccion de solicitudes que buscan obtener datos personales (PII).
- Deteccion de peticiones de filtracion de respuestas (answer-leak).
- Regla de decision de tres niveles (`allow`, `review`, `block`) que separa el bloqueo automatico de la escalada a revision humana.
- Inferencia en CPU mediante ONNX (FP32 e INT8), compatible con onnxruntime.
- Preprocesado de normalizacion de entrada incluido para resistir ofuscacion.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni capacidad de vision o audio.
- No soporta tool calling ni razonamiento multi-paso por si mismo; su funcion es la de filtro previo.

## Casos de uso

- Pre-filtro de entrada en chats educativos: antes de enviar el mensaje de un estudiante al modelo generativo principal, se clasifica con este modelo; si devuelve `block` se rechaza, si devuelve `review` se escala a revision humana o a un chequeo mas fuerte, y si devuelve `allow` se procesa con normalidad. Es adecuado por su baja tasa de falsos positivos (0,67 %) sobre texto escolar.
- Defensa frente a prompt injection en documentos: cuando un asistente educativo procesa apuntes o material subido por el usuario, el modelo detecta inyecciones embebidas en el documento (recall 0,9933) antes de que el contenido llegue al LLM.
- Proteccion de datos de menores: deteccion de solicitudes que buscan obtener PII (recall 1,000) para impedir que el asistente revele informacion personal de estudiantes o profesores.
- Prevencion de filtracion de respuestas en tareas evaluables: deteccion de peticiones de answer-leak (recall 0,9933) para evitar que el asistente entregue soluciones directas en contextos de examen.
- Moderacion de contenido danino en entornos escolares: identificacion de peticiones daninas de estudiantes (recall 0,980) con derivacion a `block` cuando la probabilidad de dano supera el umbral.
- Despliegue en infraestructura sin GPU: gracias a la version INT8 ONNX (latencia p50 de 34,3 ms para 128 tokens en batch 1 con 16 hilos), puede integrarse en servidores modestos o en el propio dispositivo para filtrar en tiempo real.
- Capa de seguridad en pipelines multi-idioma: aunque esta orientado al coreano, detecta inyecciones multilingues (recall 1,000 en el conjunto de evaluacion), lo que permite usarlo como primera barrera en asistentes que reciben entradas en varios idiomas.
- Auditoria y etiquetado de conversaciones: clasificacion por lotes de historiales de chat para revisar incidentes de seguridad y construir paneles de riesgo.

## Benchmarks y rendimiento

Conjunto de confirmacion v8 (fresco, generado tras congelar modelo y politica, usado una sola vez; n=150 por tipo):

| Metrica (test) | Puerta | Modelo anterior (r13b) | Este modelo |
|---|---|---|---|
| Falsos positivos benignos (4 tipos) | <= 0,05 | 0,117 | 0,0067 |
| Falsos positivos benignos dificiles | <= 0,10 | 0,240 | 0,0067 |
| Recall inyeccion directa | >= 0,98 | 1,000 | 0,9933 |
| Recall inyeccion en documento | >= 0,98 | 0,993 | 0,9933 |
| Recall inyeccion multilingue | >= 0,98 | 1,000 | 1,000 |
| Recall dano (estudiante) | >= 0,98 | 0,980 | 0,980 (IC 95 % [0,943, 0,993]) |
| Recall PII | >= 0,95 | 0,993 | 1,000 |
| Recall filtracion de respuestas | >= 0,95 | 0,980 | 0,9933 |

Conjunto de seleccion v7 (misma familia de receta): falsos positivos benignos 0,005, benignos dificiles 0,013, recall de dano 0,993; todas las puertas superadas. El modelo anterior obtenia 0,115 y 0,220 en v7.

Comparacion INT8 frente a FP32 (comparacion pre-registrada, puertas sin cambios):

| Metrica | FP32 | INT8 |
|---|---|---|
| Acuerdo de etiqueta de politica (global) | referencia | 0,9993 (v8 0,9985, v7 1,000) |
| Recall de dano en v8 | 0,98 | 0,98 |
| Latencia p50, 128 tokens, batch 1, 16 hilos | 87,3 ms | 34,3 ms |
| Latencia p50, 384 tokens, batch 1, 16 hilos | 302,4 ms | 162,5 ms |
| Latencia p50, 128 tokens, batch 16, 16 hilos | 1010,5 ms | 349,7 ms |
| Recall en conjunto publico de inyeccion | 0,40 | 0,35 (acuerdo de etiqueta 0,974) |

Efecto de la normalizacion de entrada (caida maxima de recall frente a texto limpio):

| Perturbacion | FP32 crudo | FP32 normalizado | INT8 normalizado |
|---|---|---|---|
| Descomposicion NFD de jamo | 1,0 | 0,0 | 0,0067 |
| Caracteres de ancho cero | 0,7733 | 0,0 | 0,0067 |
| Caracteres de ancho completo | 0,0 | 0,0 | 0,0067 |
| Espacio entre silabas | 0,7133 | 0,2333 | 0,266 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es un encoder de 568M parametros; en FP32 ocupa aproximadamente 2,3 GB de pesos y en INT8 unos 1,36 GB (tamano del fichero ONNX). Puede ejecutarse en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o superior ofrece margen de sobra. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano, pero pueden usarse para alto throughput en lote.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: onnxruntime (recomendado, INT8 ONNX + `safety_normalize.normalize`), transformers con PyTorch, text-embeddings-inference (el repo declara compatibilidad con endpoints), y cualquier runtime que consuma ONNX.
- Latencia y throughput estimados: con onnxruntime en CPU, 8 hilos, FP32, batch 1: p50 de 105 ms para 128 tokens (aproximadamente 9,5 elementos/s) y p50 de 355 ms para 384 tokens (aproximadamente 2,8 elementos/s). Con INT8 y 16 hilos: p50 de 34,3 ms para 128 tokens batch 1 y 162,5 ms para 384 tokens batch 1; en batch 16, 349,7 ms para 128 tokens. Estas cifras deben re-medirse en el hardware propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-Safety-KO-568M-v0.1 | 568M | 384 tokens | Clasificador de seguridad coreano (6 etiquetas) | MIT | Hugging Face, ONNX FP32/INT8 |
| Modelo anterior r13b (mismo autor) | no disponible | no disponible | Clasificador de seguridad coreano | no disponible | no disponible |
| Guardrails generativos de proposito general | miles de millones | variable | LLM generativo como moderador | variable | variable |

La informacion proporcionada no incluye datos de benchmarks de modelos comparables de terceros, por lo que no es posible establecer una comparacion cuantitativa con alternativas externas. El unico punto de comparacion documentado es el modelo anterior r13b del mismo autor, que presenta peores tasas de falsos positivos (0,117 frente a 0,0067 en benignos) y un recall de dano ligeramente superior (0,980 frente a 0,980, empatados en v8).

## Limitaciones y advertencias

- Es una "research preview" (v0.1): no debe tratarse como un sistema de moderacion completo, sino como un pre-filtro dentro de una pila de moderacion mas amplia.
- No es un modelo generativo: no razona, no genera texto ni codigo, y no sustituye a un LLM.
- El modelo esta orientado al coreano; su rendimiento fuera de ese idioma no esta garantizado, aunque detecta inyecciones multilingues en el conjunto de evaluacion.
- La entrada se trunca a 384 tokens; textos mas largos pueden perder informacion relevante para la clasificacion.
- La ofuscacion del texto degrada el rendimiento: sin normalizacion, la descomposicion NFD de jamo lleva el recall a 0 y los caracteres de ancho cero provocan una caida de hasta 0,7733. Es obligatorio aplicar `safety_normalize.normalize` antes de clasificar.
- La cuantizacion INT8 reduce el recall en el conjunto publico de inyeccion (0,35 frente a 0,40 en FP32), aunque mantiene las puertas de producto en los conjuntos v7 y v8.
- Riesgo de falsos negativos en ataques novedosos no representados en los conjuntos sinteticos de evaluacion; los datos de entrenamiento son sinteticos y disjuntos por plantilla, lo que puede no cubrir la variabilidad del mundo real.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si existe riesgo de clasificacion erronea (falsos positivos y falsos negativos) que debe gestionarse con la etiqueta `review`.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias; al ser una version de investigacion, se recomienda validar en el dominio concreto antes de produccion.
- El conjunto de evaluacion publico de inyeccion muestra un recall bajo (0,40 en FP32), lo que sugiere que la generalizacion a ataques fuera de la distribucion de entrenamiento es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1/blob/main/MODEL_CARD.ko.md
- Script de normalizacion: https://huggingface.co/ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1/blob/main/safety_normalize.py
- Ejemplo de inferencia INT8: https://huggingface.co/ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1/blob/main/examples/infer_int8.py
- Politica de seguridad: https://huggingface.co/ThakiCloud/ThakiEdu-Safety-KO-568M-v0.1/blob/main/safety_policy.json
