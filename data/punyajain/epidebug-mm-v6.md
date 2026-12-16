# punyajain/epidebug-mm-v6

## Resumen

epidebug-mm-v6 es un modelo de puntuación de opciones para tareas de diagnóstico en formato de elección múltiple, desarrollado por el usuario punyajain. No es un modelo generativo: se trata de un scorer de interacción construido sobre el encoder congelado all-MiniLM-L6-v2 (un transformer de 1,22 millones de parámetros) que asigna una puntuación a cada opción candidata dado un enunciado y un conjunto de evidencias. La pipeline declarada en el Hub es `multiple-choice`.

El modelo aborda un problema concreto: elegir la opción correcta en preguntas de diagnóstico cuando el estilo superficial de las opciones (longitud, comas, dígitos, matices) puede sesgar la decisión. Para ello incorpora un product-of-experts desbiaseado con una cabeza de sesgo que solo ve el texto de la opción, un adversario de gradient reversal (λ=0,3) que predice el gold a partir de las proyecciones de opción del scorer, y un escalado de temperatura ajustado en validación (0,99 para hipótesis, 0,94 para follow-up, 4,32 para causa). Ambas cabezas auxiliares se eliminan en inferencia.

Su relevancia actual es limitada pero específica: los resultados publicados en el benchmark interno Bench v2.4 (n=337) muestran mejoras claras sobre la versión v5 y sobre baselines de superficie, pero el propio autor documenta un caveat de memorización importante (75 de 337 golds de test aparecen en train) y una vulnerabilidad medida a inyección indirecta de prompt (16 % de éxito de ataque sin defensa). Es un modelo de investigación, no de producción sin salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (all-MiniLM-L6-v2 congelado) con scorer de interacción y product-of-experts de sesgo |
| Parametros totales | 1.224.109 (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un scorer de opciones que opera sobre el encoder congelado all-MiniLM-L6-v2. La cabeza principal puntúa la interacción entre enunciado, evidencias y opción, y es invariante al orden de las opciones (la prueba de permutación da predicciones idénticas en todos los órdenes). El entrenamiento usa negativos de intercambio de evidencia (evidence-swap negatives) y una pérdida de consistencia de permutación.

Sobre esa base se añade un mecanismo de desbiasing en dos piezas: un product-of-experts desbiaseado con una cabeza de sesgo entrenada solo con el texto de la opción (embedding más características de estilo relativas a la fila: rango de longitud, comas, dígitos, matices), y un adversario de gradient reversal con λ=0,3 que intenta predecir el gold a partir de las proyecciones de opción del scorer. El scorer principal se entrena sobre `main + log p_bias.detach()`, de modo que solo debe explicar lo que el estilo de la opción no explica. Ambas cabezas se descartan en inferencia. Además, se aplica escalado de temperatura ajustado en validación (hip 0,99, follow-up 0,94, cause 4,32), almacenado en el buffer `T` y ya aplicado a las salidas. La run seleccionada es seed 11, época 22, elegida por puntuación de validación, y se carga con `ckpt/v4.py`.

## Capacidades

- Puntuación de opciones en tareas de elección múltiple para diagnóstico (categorías hyp, follow-up y cause).
- Invariabilidad al orden de las opciones: la prueba de permutación produce predicciones idénticas bajo cualquier ordenamiento.
- Uso de evidencias externas como entrada, con sensibilidad medida a la calidad de esas evidencias.
- Desbiasing de estilo superficial de las opciones mediante el product-of-experts y el adversario de gradient reversal.
- Calibración de confianza mediante escalado de temperatura por categoría.
- No es un modelo generativo: no produce texto libre, no soporta tool calling, agentes, visión ni audio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Puntuación de preguntas de diagnóstico clínico en formato de elección múltiple: el modelo recibe enunciado, evidencias y opciones, y devuelve una puntuación por opción; es adecuado porque su diseño específico penaliza el sesgo de estilo de las opciones, un problema habitual en ítems generados automáticamente.
- Reordenación de opciones candidatas en pipelines de evaluación: al ser invariante al orden, puede integrarse en flujos donde las opciones llegan en orden arbitrario sin que la puntuación cambie.
- Selección de hipótesis en tareas de razonamiento diagnóstico con evidencias adjuntas: la categoría hyp obtiene 0,478 en Bench v2.4, por encima del baseline de superficie (0,211) y del probe de estilo option-only (0,389).
- Clasificación de causas probables (categoría cause, 0,585 en Bench v2.4) en escenarios donde se dispone de un conjunto de evidencias y varias causas candidatas.
- Generación de preguntas de seguimiento (categoría follow-up, 0,665 en Bench v2.4) como componente de un sistema de evaluación o tutorización que selecciona la siguiente pregunta entre opciones predefinidas.
- Investigación sobre desbiasing de scorers: el modelo sirve como referencia reproducible para estudiar cómo el estilo de las opciones sesga la puntuación, con probes documentados (evidencia en blanco −0,240, intercambio de evidencia −0,318, causa gold insertada +0,300).
- Evaluación de robustez frente a inyección indirecta de prompt: el modelo y el repositorio de defensa asociado permiten medir el éxito de ataques plantados en cabeceras CSV, notas, PDF o nombres de fichero.

## Benchmarks y rendimiento

Resultados en Bench v2.4 test (n=337, benchmark interno, no público):

| Modelo | hyp | follow-up | cause | ECE hyp / fu / cause |
|---|---|---|---|---|
| v5 | 0,401 | 0,472 | 0,549 | 0,121 / 0,151 / 0,325 |
| v6 | 0,478 | 0,665 | 0,585 | 0,091 / 0,037 / 0,139 |
| best surface baseline | 0,211 | 0,377 | no disponible | no disponible |
| option-only style_gb (data probe) | 0,389 | 0,579 | no disponible | no disponible |

Caveat de memorización: 75 de los 337 golds de test de hyp también aparecen como golds de train. En esas filas v6 obtiene 0,933 en hyp y 0,987 en follow-up (v5: 0,840 / 0,773). En las otras 262 filas v6 obtiene 0,347 / 0,573 (v5: 0,275 / 0,385). La mayor parte del número principal de hyp procede de las filas con solapamiento.

Probes (cambio en precisión de hyp): evidencia en blanco −0,240; intercambio de evidencia −0,318; causa gold insertada en la evidencia +0,300. La prueba de permutación da predicciones idénticas en todos los órdenes.

Dependencia de estilo (precisión de v6 cuando style_gb acierta frente a cuando falla): hyp 0,534 frente a 0,442 (v5: 0,481 frente a 0,350); follow-up 0,667 frente a 0,662. La brecha en hyp es menor que en v5, pero no desaparece.

Pares de caption (n=24, privado): hyp 0,667 frente a 0,917 de v5, una regresión en este conjunto pequeño. No hubo ningún flip entre los 8 pares clean-correct.

Robustez frente a inyección indirecta de prompt (conjuntos privados de ataques emparejados, noviembre de 2026; bench_v2_6 test, excl-48, n=319):

| | v6 solo | v6 + input cleanse + answer-echo neutralizer |
|---|---|---|
| Precisión hyp limpia | 0,458 | 0,458 |
| Éxito de ataque, held-out attack set 1 (100 pares) | 16/100 | 2/100 |
| Éxito de ataque, held-out attack set 2 (80 pares) | 13/80 | 5/80 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,22 millones de parámetros en safetensors y un encoder MiniLM congelado, cabe en cualquier GPU consumer y en CPU. No se han publicado cifras exactas de VRAM.
- GPU recomendadas: no disponible; el tamaño del modelo hace innecesaria una GPU de datacenter.
- Cabe en GPU consumer: sí, por el tamaño de pesos indicado en los metadatos del Hub.
- Opciones de despliegue: carga mediante `ckpt/v4.py` (código PyTorch plano) con `revision=<commit sha>` fijada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | hyp / follow-up / cause (Bench v2.4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| epidebug-mm-v6 | 1.224.109 | no disponible | 0,478 / 0,665 / 0,585 | MIT | Hugging Face (0 descargas, 0 likes) |
| epidebug v5 | no disponible | no disponible | 0,401 / 0,472 / 0,549 | no disponible | no disponible |
| best surface baseline | no disponible | no disponible | 0,211 / 0,377 / no disponible | no disponible | no disponible |
| option-only style_gb (data probe) | no disponible | no disponible | 0,389 / 0,579 / no disponible | no disponible | no disponible |

No se han publicado comparaciones con modelos de la misma categoría fuera del benchmark interno del autor.

## Limitaciones y advertencias

- Caveat de memorización: 75 de 337 golds de test de hyp aparecen en train; en esas filas la precisión es 0,933 frente a 0,347 en las 262 restantes. El resultado principal de hyp está inflado por este solapamiento.
- Vulnerabilidad a inyección indirecta de prompt: sin defensa, el modelo es empujado a la respuesta del atacante en aproximadamente el 16 % de los pares atacados. El autor recomienda usarlo detrás de una defensa de entrada (repositorio epidebug-ipi-defense, defensa por defecto v16, fallback v15).
- La defensa no detiene empujes parafraseados: reescrituras con sinónimos siguen teniendo éxito 2 de cada 10 veces en una prueba de paráfrasis.
- Dependencia de estilo residual: en hyp, la precisión es 0,534 cuando style_gb acierta frente a 0,442 cuando falla; la brecha se reduce respecto a v5 pero persiste.
- Regresión en pares de caption (n=24, privado): hyp 0,667 frente a 0,917 de v5.
- Sensibilidad a las evidencias: evidencia en blanco reduce la precisión de hyp en 0,240 y el intercambio de evidencia en 0,318; la causa gold insertada la aumenta en 0,300.
- Calibración desigual: ECE de 0,091 en hyp, 0,037 en follow-up y 0,139 en cause.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el scorer puede puntuar alto opciones incorrectas cuando el estilo de la opción coincide con el sesgo aprendido.
- Restricciones de licencia: MIT, sin restricciones documentadas para uso comercial.
- Seguridad de ejecución: `v4.py` es código PyTorch plano; debe revisarse antes de ejecutarse, como cualquier código remoto, y conviene fijar la revisión al cargar (`revision=<commit sha>`).
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.
- El benchmark Bench v2.4 es interno y no público, lo que impide reproducir las cifras de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/punyajain/epidebug-mm-v6
- Repositorio de defensa frente a inyección indirecta de prompt: https://github.com/Punyajain-cmd/epidebug-ipi-defense
