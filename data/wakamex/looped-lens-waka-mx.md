# wakamex/looped-lens-waka-mx

## Resumen

Looped Lens Waka MX es un artefacto de investigación en interpretabilidad mecanicista publicado por el usuario wakamex sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo de lenguaje nuevo, sino de un conjunto de "restart maps": adaptadores residuales afines de rango 128 entrenados para intervenir en visitas concretas del grafo de cómputo recurrente del modelo base y estudiar qué información fluye por él. El trabajo se enmarca en el reto Looped Lens Challenge de NDIF y examina si estos mapas decodifican estado intermedio local o, por el contrario, redirigen el cómputo aguas abajo.

El modelo base, Inkling-2-Mini, es un transformer de profundidad recurrente con esquema prelude-core-coda: 6 capas de preludio, un núcleo recurrente de 12 capas aplicado tres veces y 6 capas de coda, que se despliega en 48 visitas de capa (v0 a v47) con salida en v48. El checkpoint principal del autor (`s2500`, mapa en v36) alcanza 0,9375 de media macro en las cuatro suites de evaluación del reto, con 365/390 aciertos en micro-media.

La relevancia del artefacto es metodológica: demuestra que los mapas de reinicio estándar se comportan como vectores de función condicionados por familia que redirigen la atención de las visitas posteriores hacia el propio prompt, en lugar de actuar como lentes de decodificación. Además, propone y evalúa un objetivo de entrenamiento con intercambio contrafactual que debilita ese atajo y habilita la lectura de estados donantes. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, lo que sugiere que los pesos no están efectivamente alojados o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de profundidad recurrente (prelude-core-coda) sobre Inkling-2-Mini; artefacto de adaptadores residuales afines de rango 128 (restart maps) |
| Parametros totales | no disponible (el artefacto son mapas de rango 128; no se publican recuentos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (tamano del repo 0,0 GB; no se documenta safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base sigue un diseño prelude-core-coda con recurrencia en profundidad: 6 capas de preludio (v0-v5), un núcleo de 12 capas aplicado en tres pasadas (v6-v17, v18-v29, v30-v41) con reinicios de sub-bloque de 6 capas en v6, v12, v18, v24, v30 y v36, y 6 capas de coda (v42-v47). La capa física 12 aparece en las visitas v12, v24 y v36. El forward completo produce 48 aplicaciones de capa y la salida en v48.

Los restart maps son adaptadores afines de rango 128 de la forma M(h) = h + (hX)Y + z, aplicados en una única visita sobre el último token del prompt, tras lo cual el resto de visitas se ejecutan sin edición. La diferencia clave entre checkpoints es el canal de escritura: en `s2500` la edición modifica el tensor de entrada de capa in situ, actualizando también la copia de estado de bloque retenida por capas posteriores; en `lcb0b/rs20` se devuelve un tensor nuevo sin tocar esa copia. El entrenamiento del checkpoint principal se realizó sobre 8 mapas y el autor reporta además un experimento de 600 pasos con un objetivo de intercambio contrafactual 50/50, partiendo de una edición de salida nula (Y=0, z=0) con X fijada desde `s2500`, que reduce el atajo constante de 0,852 a 0,309 en dev y eleva la lectura del donante a 0,316 en dev y 0,374 en OOD.

## Capacidades

- No es un modelo generativo desplegable: es un conjunto de adaptadores de intervención para análisis mecanicista del modelo base.
- Lectura de estado intermedio: los mapas permiten evaluar si el objetivo intermedio no verbalizado aparece en el Top-10 de predicciones en v48.
- Intervención contrafactual: permite intercambiar estados editados entre prompts (patching) para atribuir causalidad.
- Análisis de atención downstream: combinado con máscaras de atención (`first + self`, `self-only`) sobre el último token del prompt tras v36.
- Entrenamiento con objetivo de intercambio: variante que debilita el atajo constante y habilita la lectura de estados donantes.
- Evaluación en dev (n=515) y OOD (n=541) sobre 20 familias de tareas.
- No se documentan tool calling, agentes, visión, audio ni capacidades multilingües para este artefacto.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar los mapas de v36 para estudiar qué estado intermedio codifica el modelo base y si las intervenciones lo decodifican o lo redirigen; el diseño con checkpoint in-place y new-tensor permite comparar canales de escritura.
- Atribución causal mediante intercambio contrafactual: parchear el estado editado del prompt A en el forward del prompt B y medir si la salida sigue al host o al donante, con las tasas reportadas (0,787 host frente a 0,054 donante en el conjunto agrupado).
- Validación de metodologías de lens: comparar mapas de reinicio frente a decodificación lineal directa (Tuned Lens, 0,184 en v36) para decidir qué técnica usar en auditorías de modelos recurrentes.
- Reproducción del reto NDIF Looped Lens: replicar los resultados del checkpoint `s2500` (0,9375 macro, 365/390 micro) y del checkpoint independiente `lcb0b/rs20` como línea base externa.
- Diseño de objetivos de entrenamiento para intervenciones: evaluar el objetivo de intercambio 50/50 con edición de salida nula como receta para evitar atajos constantes en adaptadores de interpretabilidad.
- Análisis de robustez fuera de distribución: usar el conjunto OOD (n=541) para medir si un vector constante global generaliza mejor que los mapas por prompt (+11,7 pp reportados).
- Estudio de redundancia de visitas: emplear las máscaras por visita (`first + self`, n=256) para cuantificar el impacto de bloquear la reconsulta de claves y valores del prompt en cada visita (≤1,5 pp por visita frente a -64,1 pp al bloquear las 11).

## Benchmarks y rendimiento

Resultados reportados por el autor en el reto NDIF Looped Lens (precisión Top-10 en dev, n=515, salvo indicación):

| Control en v36 | s2500 (in-place) | lcb0b/rs20 (new-tensor) |
|---|---|---|
| Sin mapa (salida sin editar) | 0,045 | 0,045 |
| Mapa propio por prompt, rango 128 | 0,874 | 0,757 |
| Constante global E[h'_36] | 0,852 | 0,724 |
| Constante global en OOD (n=541) | 0,871 (propio: 0,754) | no disponible |
| Constante family-LOO | 0,938 | 0,806 |
| Intercambio contrafactual (497 pares) | 0,787 host / 0,054 donante | 0,648 host / 0,030 donante |
| Todo el post-edit enmascarado (self-only, v37-47) | 0,175 | 0,146 |
| Máscara por visita (first + self, n=256) | 0,891-0,910 (base 0,906) | no disponible |
| v36 entrenado con swap, salida nula | 0,864 propio / 0,309 constante | no disponible |

El autor reporta además 0,9375 de media macro en las cuatro suites (Datasets A-D), 365/390 = 0,9359 en micro-media para el envío de 8 mapas, y 0,9400 para un envío anterior de 6 mapas. La decodificación lineal directa (Tuned Lens) alcanza 0,184 en v36.

## Requisitos de hardware

- No disponible: la ficha del artefacto no documenta requisitos de VRAM, GPU recomendadas ni opciones de despliegue.
- El tamaño del repositorio es de 0,0 GB, por lo que no se puede estimar la huella de los pesos a partir de los datos publicados.
- Cualquier requisito de inferencia vendría determinado por el modelo base `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones no se incluyen en la información disponible.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni métricas de latencia o throughput.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Licencia | Resultado reportado |
|---|---|---|---|---|
| Looped Lens Waka MX (`s2500`) | Inkling-2-Mini | Restart maps rango 128, in-place | MIT | 0,9375 macro; 0,874 dev propio |
| `lcb0b/rs20` | Inkling-2-Mini | Restart maps, new-tensor | no disponible | 0,757 dev propio |
| Tuned Lens (decodificación lineal directa) | Inkling-2-Mini | Lens lineal | no disponible | 0,184 en v36 |

No se dispone de información sobre otros artefactos comparables de la misma categoría fuera de los citados en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable para generación: son adaptadores de intervención sobre un modelo base concreto.
- El repositorio muestra 0 descargas, 0 likes y 0,0 GB de tamaño; los pesos pueden no estar efectivamente alojados o ser de tamaño despreciable.
- El alcance de los resultados está limitado al reto NDIF Looped Lens y a los conjuntos dev (n=515) y OOD (n=541) descritos; el autor remite a la sección 8 de la model card para el alcance y las limitaciones del experimento de entrenamiento con swap.
- El experimento de swap-training se realizó durante 600 pasos y partiendo de X fijada desde `s2500`, por lo que su generalización a otros checkpoints o visitas no está establecida.
- Las diferencias de canal de escritura (in-place frente a new-tensor) condicionan los resultados y dificultan la comparación directa entre checkpoints.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática del modelo base en la información disponible.
- La licencia MIT se aplica al artefacto publicado; deben verificarse por separado las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` para uso comercial.
- Los resultados de benchmarks provienen exclusivamente del autor y no se han replicado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wakamex/looped-lens-waka-mx
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint independiente citado: https://huggingface.co/lcb0b/rs20
- Referencia (arXiv:2303.08112): https://arxiv.org/abs/2303.08112
- Referencia (arXiv:2502.05171): https://arxiv.org/abs/2502.05171
- Referencia (arXiv:2401.06102): https://arxiv.org/abs/2401.06102
- Referencia (arXiv:2607.15495): https://arxiv.org/abs/2607.15495
- Referencia (arXiv:2307.09476): https://arxiv.org/abs/2307.09476
- Referencia (arXiv:2310.15916): https://arxiv.org/abs/2310.15916
- Referencia (arXiv:1909.03368): https://arxiv.org/abs/1909.03368
- Referencia (arXiv:2507.02199): https://arxiv.org/abs/2507.02199
- Referencia (arXiv:2311.17030): https://arxiv.org/abs/2311.17030
- Referencia (arXiv:2310.15213): https://arxiv.org/abs/2310.15213
- Referencia (arXiv:2609.01924): https://arxiv.org/abs/2609.01924
