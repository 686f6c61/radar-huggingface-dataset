# speediedan/looped-lens-20261211-gatedmodel

## Resumen

`speediedan/looped-lens-20261211-gatedmodel` es un componente de interpretabilidad mecanística, no un modelo de lenguaje completo. Se trata de una "lente corregida con compuerta" (gated corrected logit lens) construida para el reto de interpretación Looped Lens (interpretune/looped-lens-dynamics#176, P2-Q68b), en el formato v2 de prismane16. Su función es aproximar la distribución de salida del modelo en visitas concretas del bucle de capas, añadiendo correcciones de bajo rango sobre el estado oculto antes de decodificar con la cabeza del propio modelo.

Técnicamente, por cada visita de la "coda" aplica correcciones de rango 64 sobre `[rmsn(h); rmsn(finished blocks)]`, mezcladas mediante una compuerta softmax de regímenes calculada a partir de `rmsn(h)`, que se suman a la normalización final de `h` y se decodifican con la cabeza del modelo. Dispone de seis expertos y la corrección es nula en la inicialización. Se entrenó con 88.552 filas de texto (84.122 de entrenamiento y 4.430 de validación) durante 4 épocas en las visitas 42-47, con objetivo KL respecto a la distribución de la propia logit lens (sin etiquetas de referencia en la pérdida).

Es relevante ahora porque documenta un resultado negativo informativo: el objetivo model-KL es estacionario en la inicialización con corrección cero, de modo que esta variante permaneció en la práctica en la logit lens (KL de validación de 0,0002 en la época 4). El repositorio ocupa 0,1 GB y está empaquetado para perfilado por visita en NDIF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente corregida con compuerta sobre un transformer con bucle de capas (logit lens corregida, formato v2 de prismane16) |
| Parametros totales | no disponible (correcciones de rango 64 por visita y seis expertos; el modelo base subyacente no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,1 GB; formato no indicado en la model card) |

## Arquitectura y entrenamiento

El componente es una lente de interpretabilidad añadida a un modelo con bucle de capas. En cada visita de la coda, calcula correcciones de rango 64 sobre la concatenación `[rmsn(h); rmsn(finished blocks)]`, las mezcla con una compuerta softmax de regímenes derivada de `rmsn(h)`, suma el resultado a la normalización final de `h` y decodifica con la cabeza del propio modelo. Consta de seis expertos y la corrección es exactamente cero en la inicialización.

El entrenamiento utilizó 88.552 filas de texto de 31 familias procedentes del almacén de estados de #125/#137 (84.122 de entrenamiento y 4.430 de validación), semilla 139, 4 épocas y únicamente las visitas 42-47. El objetivo es la divergencia KL entre la distribución de la logit lens sobre el mismo estado y la distribución de la lente (objetivo tuned-lens), sin etiqueta de referencia en la pérdida. Las fuentes de datos incluyen generadores propios (38.206 filas, CC0 1.0), TwoHopFact (9.388 filas, CC BY 4.0), relaciones LRE (8.648 filas, MIT), Calc-MathQA (4.063 filas, Apache 2.0), GSM8K (3.831 filas, MIT), listas de errores ortográficos de Wikipedia (4.074 filas, CC BY-SA 4.0), NorthEuraLex (3.588 filas, CC BY 4.0), Concepticon (3.303 filas, CC BY 4.0), MuSiQue (2.224 filas, CC BY 4.0), MQuAKE (1.892 filas, MIT), Hopping Too Late (1.465 filas, MIT), TriviaQA (2.121 filas, Apache 2.0), Natural Questions open (2.027 filas, CC BY-SA 3.0) y ProPara (1.574 filas, Apache 2.0), entre otras. No se empleó ninguna pregunta del reto para el entrenamiento.

Como innovación destacable, el objetivo model-KL es estacionario en la inicialización con corrección cero, lo que explica que esta variante no se apartase de la logit lens (KL de validación de 0,0002 en la época 4). El artefacto se empaquetó el 11 de diciembre de 2026 para perfilado por visita en NDIF.

## Capacidades

- Interpretabilidad mecanística: aproxima la distribución de salida del modelo en visitas específicas del bucle mediante una lente corregida con compuerta.
- Correcciones de bajo rango (rango 64) por visita, mezcladas por una compuerta softmax de seis expertos.
- Decodificación con la cabeza del propio modelo tras aplicar la normalización final corregida.
- No es un modelo generativo autónomo: no se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- Perfilado por visita en NDIF como flujo de trabajo previsto.

## Casos de uso

- Investigación en interpretabilidad mecanística: analizar cómo evoluciona la representación interna de un transformer con bucle de capas a lo largo de las visitas 42-47, usando la lente como sonda de la distribución latente.
- Reproducción de experimentos del reto Looped Lens: el paquete permite replicar el brazo P2-Q68b del issue #176 con la semilla 139 y el conjunto de datos documentado.
- Estudio de objetivos de entrenamiento para lentes: sirve como referencia de un caso donde el objetivo model-KL permanece estacionario en la inicialización con corrección cero (KL de validación de 0,0002).
- Perfilado en NDIF: ejecutar análisis por visita sobre el modelo subyacente en la infraestructura NDIF para comparar regímenes de la compuerta.
- Auditoría de datos de entrenamiento: las 88.552 filas y sus 31 familias, con licencias y recuentos por fuente, permiten trazar la composición del conjunto y verificar el cumplimiento de licencias.
- Línea base para variantes de lentes corregidas: comparar futuras implementaciones (por ejemplo, con inicializaciones no nulas o rangos superiores) contra este brazo que se mantuvo en la logit lens.
- Validación de pipelines de evaluación de lentes: usar el conjunto de validación de 4.430 filas y la métrica KL para comprobar la corrección de implementaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una métrica interna: KL de validación de 0,0002 en la época 4 para el objetivo model-KL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, pero el modelo base sobre el que opera la lente no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el artefacto está empaquetado para perfilado por visita en NDIF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| speediedan/looped-lens-20261211-gatedmodel | Lente corregida con compuerta (interpretabilidad) | no disponible | no disponible | KL de validación 0,0002 (época 4) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Logit lens estándar | Sonda de interpretabilidad | no aplica | no disponible | Línea base del objetivo model-KL | no disponible | Técnica publicada |
| Tuned lens | Sonda de interpretabilidad entrenada | no disponible | no disponible | Objetivo KL con etiquetas de referencia | no disponible | Técnica publicada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El objetivo model-KL es estacionario en la inicialización con corrección cero; esta variante permaneció en la práctica en la logit lens (KL de validación de 0,0002), por lo que las correcciones aprendidas aportan poco o nada.
- No es un modelo de lenguaje utilizable para generación, razonamiento ni tareas de producción; es un artefacto de investigación en interpretabilidad.
- La licencia no está indicada en la información disponible, lo que impide confirmar condiciones de uso comercial del paquete.
- Los datos de entrenamiento tienen licencias heterogéneas (CC0 1.0, CC BY 4.0, CC BY-SA 3.0, CC BY-SA 4.0, MIT, Apache 2.0) que deben respetarse al redistribuir o reutilizar el conjunto.
- El modelo base subyacente, su tamaño, contexto y requisitos de hardware no se documentan, lo que limita la reproducibilidad fuera de NDIF.
- El entrenamiento solo cubre las visitas 42-47; el comportamiento en otras visitas no está validado.
- No se empleó ninguna pregunta del reto en el entrenamiento, pero tampoco se documenta una evaluación independiente más allá de la KL de validación.
- Riesgo de sesgos y alucinación: no evaluado en la información disponible; el artefacto no genera texto por sí mismo.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-gatedmodel
- Issue del reto Looped Lens (P2-Q68b): interpretune/looped-lens-dynamics#176
- TwoHopFact (arXiv:2402.16837): https://arxiv.org/abs/2402.16837
- GSM8K (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
- Hopping Too Late (arXiv:2406.12775): https://arxiv.org/abs/2406.12775
- NDIF: no disponible (infraestructura citada en la model card sin enlace directo)
