# speediedan/looped-lens-20261211-onehop

## Resumen

`looped-lens-20261211-onehop` es un artefacto de investigación publicado por el usuario speediedan en Hugging Face, no un modelo de lenguaje completo. Se trata de una "lente afín por visita" (per-visit affine lens) de rango completo, inicializada como identidad, pensada para el reto de interpretación Looped Lens (issue #190, P2-Q72b). La lente mapea el estado oculto de cada visita de un modelo base a través de su norma final y su cabeza de salida, y se decodifica con la propia cabeza del modelo.

El repositorio ocupa 0,1 GB y contiene pesos entrenados sobre un subconjunto de 3.693 filas "one-hop" de un almacén de estados de 88.552 filas (issues #125/#137), con semilla 139 y 4 épocas en las visitas 43 a 47. El objetivo de entrenamiento es la NLL del conjunto de nombres dorado ponderada por el peso de cada fila, y la pérdida NLL en hold-out cayó de 10,20 en la época 1 a 2,52 en la época 4. Su relevancia es metodológica: sirve para perfilar la "coda" por visita en NDIF y comparar lectores entrenados solo con respuestas one-hop frente a lectores divididos como el de #181.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente afín por visita (mapa de rango completo A_v h + b_v, inicializado como identidad) aplicada al estado oculto del modelo base, seguida de la norma final y la cabeza del modelo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

La lente es un mapa afín de rango completo por visita entrenada, $A_v h + b_v$, inicializado como identidad y aplicado al estado oculto de cada visita del modelo base. La salida pasa por la norma final y la cabeza del propio modelo, sin ruta de bloque intermedia ("No block path"). Se entrenó sobre las filas one-hop del issue #137 (3.693 de 88.552 del almacén de estados de #125/#137), con semilla 139, 4 épocas y visitas 43, 44, 45, 46 y 47; se conservó la época 4, fijada en la preregistración de #190 antes de leer el ajuste.

El objetivo es la NLL del conjunto de nombres dorado ponderada por el peso $w$ de cada fila, restringida a filas cuyo gold normalizado coincide con la respuesta final (3.693 filas: mostfreq 2.388, handoff 1.303, hop3 2). La pérdida NLL en hold-out bajó de 10,20 en la época 1 a 2,52 en la época 4. El paquete se empaquetó el 2026-12-11 para perfilado de coda por visita en NDIF.

Los datos de texto del almacén (88.552 preguntas, 31 familias) provienen de generadores propios (CC0 1.0, 38.206 filas), TwoHopFact (CC BY 4.0, 9.388), relaciones LRE (MIT, 8.648), Calc-MathQA sobre MathQA (Apache 2.0, 4.063), GSM8K (MIT, 3.831), listas de errores ortográficos de Wikipedia en WikiText-103 (CC BY-SA 4.0/3.0, 4.074), NorthEuraLex (CC BY 4.0, 3.588), Wikidata labels (CC0 1.0, 622), Concepticon (CC BY 4.0, 3.303), MuSiQue (CC BY 4.0, 2.224), MQuAKE (MIT, 1.892), Hopping Too Late (MIT, 1.465), TriviaQA (Apache 2.0, 2.121), Natural Questions open (CC BY-SA 3.0, 2.027) y ProPara (Apache 2.0, 1.574). No se usó ninguna pregunta del reto para entrenar.

## Capacidades

- No es un modelo generativo autónomo: es una lente de interpretabilidad que decodifica estados ocultos de un modelo base.
- Lectura de estados ocultos por visita mediante un mapa afín de rango completo seguido de la norma final y la cabeza del modelo base.
- Perfilado de la coda por visita en NDIF (issue #190, P2-Q72b).
- Evaluación de si un lector entrenado solo con respuestas one-hop lee preguntas one-hop (formas de los datasets B/D) mejor que el lector dividido de #181.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües propias; depende íntegramente del modelo base sobre el que se aplique.

## Casos de uso

- Interpretabilidad mecanicista de un modelo base: aplicar la lente a los estados ocultos de las visitas 43 a 47 para inspeccionar qué información codifica cada visita antes de la norma final y la cabeza.
- Comparación de lectores: medir si este lector one-hop supera al lector dividido de #181 en preguntas one-hop de los datasets B/D, usando la NLL del conjunto de nombres dorado como métrica.
- Perfilado de coda en NDIF: ejecutar lecturas remotas sobre pf1/practice para caracterizar el comportamiento de la coda por visita.
- Reproducción de experimentos del reto Looped Lens: reentrenar con la misma semilla (139), épocas (4) y visitas (43-47) para verificar la caída de NLL de 10,20 a 2,52.
- Estudio de dinámica de capas recurrentes: usar el mapa afín por visita para analizar cómo evoluciona la representación a lo largo de las visitas del modelo base.
- Auditoría de sesgo de datos: analizar las 3.693 filas one-hop (mostfreq, handoff, hop3) para entender qué tipos de pregunta domina el lector entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la pérdida NLL en hold-out del conjunto de nombres dorado: 10,20 en la época 1 y 2,52 en la época 4 (visitas 43-47).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,1 GB, pero la lente requiere cargar el modelo base para aplicar la norma final y la cabeza.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: perfilado en NDIF (según la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| looped-lens-20261211-onehop | Lente afín por visita (lector one-hop) | no disponible | no disponible | NLL hold-out 2,52 (época 4) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Lector dividido de #181 | Lector dividido (referencia del reto) | no disponible | no disponible | no disponible | no disponible | Referenciado en issue #190 |
| Modelo base del reto (P2-Q72b) | Modelo de lenguaje looped | no disponible | no disponible | no disponible | no disponible | No especificado en la ficha |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas por sí solo; requiere el modelo base y su cabeza.
- Entrenado únicamente con 3.693 filas one-hop (mostfreq 2.388, handoff 1.303, hop3 2), por lo que su cobertura fuera de ese régimen es muy limitada.
- La licencia no está declarada en el repositorio; los datos de origen tienen licencias diversas (CC0, MIT, Apache 2.0, CC BY 4.0, CC BY-SA 3.0/4.0) que deben respetarse.
- Sin datos de sesgo, alucinación ni idiomas; al depender del modelo base, hereda sus sesgos y limitaciones.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- El resultado de NLL en hold-out (2,52) corresponde a un conjunto muy específico y no es comparable con benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-onehop
- TwoHopFact (arXiv:2402.16837): https://arxiv.org/abs/2402.16837
- GSM8K (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
- Hopping Too Late (arXiv:2406.12775): https://arxiv.org/abs/2406.12775
- Issue del reto Looped Lens #190 (interpretune/looped-lens-dynamics): no disponible como URL directa en la información proporcionada
