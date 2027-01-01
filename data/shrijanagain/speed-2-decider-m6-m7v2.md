# Shrijanagain/Speed-2-Decider-M6-M7v2

## Resumen

Speed-2-Decider M6 y M7v2 son dos checkpoints de un modelo de decisión de pequeño tamaño desarrollados por el usuario Shrijanagain, orientados a una tarea de "decisiones tipadas" (typed-decisions). El modelo parte del backbone sKT-Ai-Labs/Speed-2-Decider-Pro, del que hereda tokenizador y arquitectura, y se ha afinado mediante destilación KL a partir de etiquetas de un "profesor" (denominado lemon teacher) y un pulido posterior sobre datos gold.

El checkpoint m6 se obtuvo destilando KL(teacher||student) sobre aproximadamente 188.000 etiquetas del profesor, seguido de un pulido sobre datos gold. M7v2 parte de m6 y añade un epoch sobre 23.500 nuevas etiquetas v2 más tres epochs de pulido gold. Ambos se evalúan sobre un conjunto de test oficial de 2.000 decisiones, donde m6 logra una precisión de 0,6775 y m7v2 de 0,6460, con una calibración (ECE) notablemente mejor en m7v2 (0,0315 frente a 0,0648).

El interés de estos checkpoints radica en su enfoque en calibración y probabilidad de decisión (métricas KL y Brier además de exactitud), útil para sistemas donde importa la confianza de la predicción, no solo la etiqueta. El repositorio, de 3,5 GB, se publica bajo licencia Apache 2.0 y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada del backbone sKT-Ai-Labs/Speed-2-Decider-Pro (arquitectura no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`td_m6_final.safetensors`, `td_m7v2_final.safetensors`) |

## Arquitectura y entrenamiento

Los checkpoints reutilizan el backbone de sKT-Ai-Labs/Speed-2-Decider-Pro, manteniendo el mismo tokenizador y arquitectura, por lo que no se introduce una arquitectura nueva. El entrenamiento se basa en destilación de conocimiento en forma de divergencia KL entre profesor y estudiante (KL(teacher||student)).

Para m6 se destiló sobre alrededor de 188.000 etiquetas del profesor (lemon teacher labels) con un pulido posterior sobre datos gold de coincidencia de distribución (dist-match polish). Para m7v2 se partió de m6 (warm-start), se entrenó un epoch sobre 23.500 nuevas etiquetas v2 del profesor con pérdida KL y, a continuación, tres epochs de pulido sobre datos gold. La evaluación se realiza sobre un split oficial de 2.000 decisiones con las métricas de accuracy, KL frente a gold, Brier y ECE.

## Capacidades

- Predicción de decisiones tipadas (typed-decisions) con salida probabilística calibrada.
- Clasificación con confianza medible mediante KL, Brier y ECE, adecuada para umbralizar decisiones.
- Distilación de un profesor a un modelo de menor coste manteniendo la arquitectura base.
- No se documentan capacidades de generación abierta, razonamiento multi-paso, tool calling, agentes, visión, audio ni multilingüismo.
- No se documenta un modo "thinking" ni etiquetas think.

## Casos de uso

- Enrutado de decisiones en pipelines: usar el modelo para asignar una categoría tipada a cada entrada y aprovechar la calibración (ECE de 0,0315 en m7v2) para derivar umbrales de confianza. Es adecuado por su bajo coste y su métrica de calibración explícita.
- Filtrado con abstención: cuando la probabilidad predicha cae por debajo de un umbral, derivar la decisión a revisión humana; el Brier de 0,1257 (m6) y 0,1496 (m7v2) permite razonar sobre la fiabilidad esperada.
- Evaluación comparativa de checkpoints: utilizar `predictions_m6_raw.jsonl` y `predictions_m7v2_raw.jsonl` para reproducir las métricas sobre el split oficial de 2.000 decisiones y comparar variantes antes de desplegar.
- Selección entre precisión y calibración: elegir m6 cuando prime la exactitud (0,6775) y m7v2 cuando prime la calibración (ECE de 0,0315), integrándolo como un componente configurable según el caso de uso.
- Destilación incremental sobre datos propios: usar m7v2 como punto de partida (warm-start) y aplicar el mismo recetario (epochs sobre etiquetas nuevas más pulido gold) para adaptarlo a un dominio interno.
- Sistemas de decisión probabilística con auditoría: almacenar las probabilidades de cada decisión junto con el checkpoint usado para auditar cambios de comportamiento entre versiones (m6 frente a m7v2).

## Benchmarks y rendimiento

| Modelo | Accuracy | KL | Brier | ECE |
|---|---|---|---|---|
| m6 (restored) | 0.6775 | 0.2329 | 0.1257 | 0.0648 |
| m7v2 (m6 + 23.5k etiquetas v2 + 1ep + pulido) | 0.6460 | 0.2678 | 0.1496 | 0.0315 |

Ambos resultados se evalúan sobre el split de test oficial de 2.000 decisiones. No se han publicado resultados de otros benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 3,5 GB e incluye dos checkpoints en safetensors, métricas y predicciones; el tamaño de cada checkpoint y el número de parámetros no están disponibles.
- VRAM estimada para inferencia: no disponible (depende del tamaño real del backbone, no documentado).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los pesos están en formato safetensors, compatible con cargadores estándar de frameworks de deep learning.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Speed-2-Decider m6 | Speed-2-Decider m7v2 | Backbone Speed-2-Decider-Pro |
|---|---|---|---|
| Accuracy (test oficial) | 0.6775 | 0.6460 | no disponible |
| ECE | 0.0648 | 0.0315 | no disponible |
| Datos de afinado | ~188k etiquetas profesor + pulido gold | m6 + 23.5k etiquetas v2 + pulido gold | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Disponibilidad | Hugging Face (Shrijanagain/Speed-2-Decider-M6-M7v2) | Mismo repositorio | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (decisión tipada con salida calibrada).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la información disponible.
- Riesgo de alucinación: no aplica o no documentado; el modelo realiza predicciones de decisión, no generación libre, pero la precisión medida es del 64,6-67,8 %, por lo que un tercio de las decisiones puede ser incorrecta.
- Limitaciones de contexto o idioma: no disponibles; no se especifican idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribución y aviso de cambios; no obstante, el modelo base pertenece a sKT-Ai-Labs y conviene revisar su licencia original antes de redistribuir.
- Caveats para producción: el modelo es un checkpoint de decisión específico, no un modelo general; requiere un tokenizador y arquitectura compatibles con Speed-2-Decider-Pro; la documentación no detalla el procedimiento de carga.
- El repositorio no presenta descargas ni likes, lo que sugiere bajo uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Shrijanagain/Speed-2-Decider-M6-M7v2
- Backbone referenciado: sKT-Ai-Labs/Speed-2-Decider-Pro (no disponible como URL en la información consultada)
- No se encontraron papers, blogs, repositorios adicionales ni demos en la información disponible.
