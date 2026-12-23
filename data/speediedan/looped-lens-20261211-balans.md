# speediedan/looped-lens-20261211-balans

## Resumen

`speediedan/looped-lens-20261211-balans` (denominado `balans_U` en la model card) es un artefacto de interpretabilidad publicado por el usuario speediedan, no un modelo de lenguaje generativo completo. Se trata de una "lente afín por visita" (per-visit affine lens) de rango completo, inicializada en la identidad y entrenada para su uso en el reto de interpretación Looped Lens (repositorio `interpretune/looped-lens-dynamics`, issue #178, tarea P2-Q69b).

Cada visita entrenada define un mapa afín $A_v h + b_v$ que se aplica sobre las activaciones del modelo, pasa por la norma final y la cabeza de salida del propio modelo, y se decodifica con esa misma cabeza. No incluye ruta de bloques (no block path). El objetivo experimental es comprobar si el reequilibrado de frecuencia de las filas de entrenamiento elimina el sesgo previo hacia distractores del mismo tipo que detectó la puerta CPU (un 3,72x sobre la línea base en tokens gold del top-50).

El repositorio ocupa 0,1 GB y no está pensado para inferencia de texto: es un componente de análisis que se perfila en NDIF dentro del flujo del reto. Su relevancia es metodológica, para investigadores que estudian dinámicas de modelos con bucles y sondas lineales por visita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente afín por visita (mapa $A_v h + b_v$ de rango completo) sobre las activaciones de un modelo base, decodificada por la norma final y la cabeza del propio modelo; sin ruta de bloques |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,1 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El componente es una lente afín por visita: para cada visita entrenada se aprende un mapa lineal de rango completo $A_v h + b_v$, inicializado en la identidad, que transforma las activaciones $h$ del modelo base y se decodifica a través de su norma final y su cabeza de salida. Las visitas entrenadas son 27, 29, 36, 38, 39, 43, 44, 45, 46 y 47.

Los datos de entrenamiento son las 88.552 filas del almacén de estados de las issues #125/#137, con semilla 139, durante 4 épocas; se conserva la época 4, fijada antes de leer el ajuste. La variante "arm (a)" reequilibra las filas de modo que cada token gold dentro de su familia tenga el mismo peso total, preservando los totales por familia. La función objetivo es la NLL del conjunto de nombrado gold, ponderada por ese peso equilibrado. El conjunto cubre 31 familias de preguntas de texto, con etiquetas calculadas o nombradas por la fuente (salvo las filas de trivia de dominio abierto, cuya etiqueta es la primera palabra de respuesta del propio modelo) y sin usar ninguna pregunta del reto para entrenar. La puerta CPU detectó que las líneas distractor nombraban un token gold del top-50 con una frecuencia 3,72 veces la línea base (R5); este brazo prueba si el reequilibrado elimina ese sesgo previo de mismo tipo. El perfilado se realiza en NDIF.

## Capacidades

- No es un modelo generativo: no produce texto, código ni respuestas de forma autónoma.
- Interpretabilidad de activaciones: aplica mapas afines por visita sobre las activaciones de un modelo base y las decodifica con su cabeza.
- Sondas de nombrado gold: evalúa la NLL sobre conjuntos de tokens gold ponderados por familia.
- Análisis de sesgo de distractor: permite medir la tasa de tokens gold del top-50 nombrados por líneas distractor frente a una línea base.
- Perfilado remoto en NDIF dentro del flujo del reto Looped Lens.
- No dispone de tool calling, soporte de agentes, capacidades multilingües declaradas ni modos de razonamiento.

## Casos de uso

- Estudio de dinámicas por visita en modelos con bucles: aplicar cada lente $A_v h + b_v$ a las activaciones de una visita concreta y comparar cómo cambia la representación decodificada entre visitas 27, 29, 36, 38, 39, 43, 44, 45, 46 y 47.
- Auditoría de sesgo de frecuencia en sondas: reproducir el experimento de reequilibrado de filas y medir si la tasa de tokens gold del top-50 en líneas distractor baja del 3,72x de línea base.
- Validación de metodologías de interpretabilidad: usar el artefacto como referencia para comparar lentes afines de rango completo frente a alternativas con ruta de bloques.
- Perfilado reproducible en NDIF: ejecutar el componente en el entorno del reto P2-Q69b con la configuración fijada (semilla 139, época 4) para contrastar resultados con otros brazos.
- Investigación sobre conjuntos de datos de sondas: analizar el efecto de las 31 familias y del reequilibrado por familia sobre la NLL de nombrado gold.
- Reproducción de experimentos de interpretación: servir como punto de partida para replicar el ajuste sobre las 88.552 filas del almacén de estados #125/#137.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es una lente de interpretabilidad de 0,1 GB y no un modelo de inferencia de texto.
- GPU recomendadas: no disponible; el perfilado se realiza en NDIF.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el uso previsto es el perfilado en NDIF dentro del reto Looped Lens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros artefactos de lentes por visita comparables ni métricas para establecer una comparación.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe esperarse generación de texto, código ni razonamiento autónomo.
- Sesgo conocido: la puerta CPU detectó un sesgo previo hacia distractores del mismo tipo (tokens gold del top-50 nombrados a 3,72x la línea base, R5); este brazo solo prueba si el reequilibrado lo elimina.
- Riesgo de alucinación no aplicable en el sentido habitual, pero la decodificación depende de la cabeza del modelo base y de las etiquetas de las fuentes; las filas de trivia de dominio abierto usan la primera palabra de respuesta del propio modelo como etiqueta.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia del artefacto no está disponible; los datos de entrenamiento mezclan licencias CC0 1.0, MIT, CC BY 4.0, CC BY-SA 3.0, CC BY-SA 4.0 y Apache 2.0, lo que condiciona su reutilización.
- Caveat para producción: el artefacto está empaquetado para perfilado en NDIF (P2-Q69b) y no se ha validado fuera de ese flujo; no se usó ninguna pregunta del reto para entrenar.

## Enlaces

- Hugging Face: https://huggingface.co/speediedan/looped-lens-20261211-balans
- Repositorio del reto: interpretune/looped-lens-dynamics, issue #178 (tarea P2-Q69b)
- TwoHopFact (Yang, Gribovskaya, Kassner, Geva y Riedel, ACL 2024): arXiv:2402.16837
- GSM8K (Cobbe et al.): arXiv:2110.14168
- Hopping Too Late (Biran et al., EMNLP 2024): arXiv:2406.12775
- LRE relations (Hernandez et al., 2023)
- TriviaQA (Joshi et al., 2017)
- Natural Questions open (Kwiatkowski et al., 2019; Lee et al., 2019)
