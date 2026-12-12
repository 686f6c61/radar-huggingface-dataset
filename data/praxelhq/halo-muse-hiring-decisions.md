# praxelhq/halo-muse-hiring-decisions

## Resumen

Halo-muse-hiring-decisions es un adaptador LoRA de rango 16 desarrollado por el equipo praxelhq para la competición White Circle Halo. Se construye sobre el modelo base meta-models/Muse-Glimmer-30B (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`) y está especializado en una tarea muy concreta: puntuar menús de acciones definidos por el llamante ante preguntas sobre un único requisito de una oferta de empleo. Cada acción recibe una probabilidad, lo que permite al sistema decidir si conviene solicitar un dato faltante del candidato, leer un documento de la vacante o emitir un veredicto cuando la regla y los hechos lo permiten.

El modelo no es un asistente conversacional generalista ni un generador de texto libre: es un cabezal de decisión entrenado con SFT supervisado sobre 1.792 decisiones ShARC adaptadas y 256 ejemplos ficticios de contratación. Su relevancia radica en que demuestra un patrón de uso de modelos grandes como evaluadores de acciones estructuradas en dominios de cumplimiento normativo y recursos humanos, con métricas reproducibles y trazas interactivas publicadas. El repositorio ocupa 1,3 GB e incluye el adaptador original en la raíz y una variante exploratoria bajo `variants/benefit-1701/`.

La información pública no detalla la arquitectura interna del modelo base Muse-Glimmer-30B ni su licencia, por lo que los datos de esta ficha se limitan a lo declarado en la model card y en los artefactos asociados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer (Muse-Glimmer-30B); rango 16 |
| Parámetros totales | No disponible (adaptador LoRA; el base se denomina Muse-Glimmer-30B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería PEFT) |
| Modelo base | meta-models/Muse-Glimmer-30B (revisión 1297fd7dfeac4598948a5d15886968435c81c2b7) |
| Dataset de entrenamiento | praxelhq/halo-hiring-evidence-data |
| Tamaño del repositorio | 1,3 GB |
| Fecha de creación | 2026-12-07 |
| Última actualización | 2026-12-12 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado durante una época mediante SFT (supervised fine-tuning) en una única GPU B200. El corpus de entrenamiento combina 1.792 decisiones ShARC adaptadas (incluyendo acciones posteriores a una aclaración) y 256 ejemplos ficticios de contratación. La selección del currículo se realizó mediante una regla de desarrollo evaluada sobre tres semillas; la semilla 1701 fue designada para publicación antes de la comparación y las otras dos obtuvieron 133 y 126 sobre las mismas 160 preguntas de reglas, frente a 127 de la semilla publicada.

La tarea modelada es la puntuación de un menú de acciones definido por el llamante: el modelo recibe una pregunta sobre un requisito concreto de una oferta y un conjunto de acciones posibles (solicitar un hecho faltante del candidato, leer un documento de la vacante, emitir un veredicto), y devuelve una probabilidad por acción. El repositorio incluye además una variante exploratoria (`variants/benefit-1701/`) con un umbral de aclaración al empleador ajustado sobre publicaciones de desarrollo separadas. La reproducibilidad está documentada: un reentrenamiento limpio de la semilla 1701 en una B200 tardó 424 segundos incluyendo evaluación y obtuvo 126/160, y una repetición HTTP local con los pesos descargados reprodujo las 159 elecciones y probabilidades brutas de ambos conjuntos de benchmark.

## Capacidades

- Puntuación de menús de acciones con probabilidades calibradas para preguntas sobre un requisito de empleo.
- Decisión entre tres tipos de acción: solicitar un hecho faltante del candidato, leer un documento de la vacante o emitir un veredicto.
- Manejo de acciones posteriores a una aclaración (el modelo puede decidir después de recibir información adicional).
- Procesamiento de términos de ofertas en tres formatos estandarizados y en texto libre.
- Capacidad de abstenerse de emitir un veredicto cuando la regla o los hechos no lo soportan (aunque con errores documentados, ver limitaciones).
- No se declaran capacidades de tool calling genérico, agentes multi-paso, visión, audio ni modo thinking más allá del mecanismo de selección de acciones descrito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de solicitudes de empleo: el modelo evalúa si un candidato cumple un requisito concreto de la vacante y decide si necesita más evidencia antes de emitir un veredicto, lo que permite automatizar la primera fase de cribado con trazabilidad de la decisión.
- Detección de información faltante en candidaturas: ante una pregunta sobre un requisito, el modelo puede seleccionar la acción de solicitar el dato ausente al candidato en lugar de asumir un valor, reduciendo falsos positivos en procesos de selección.
- Lectura dirigida de documentos de vacantes: cuando la regla no es explícita en los datos del candidato, el modelo puede optar por consultar el documento de la vacante, integrable en pipelines de extracción documental.
- Auditoría de cumplimiento en ofertas de empleo: la variante `benefit-1701` con umbral de aclaración al empleador permite verificar términos de publicaciones laborales y solicitar aclaraciones cuando un término queda oculto o ambiguo.
- Evaluación estructurada de políticas de contratación: el patrón de menú de acciones puntuadas es reutilizable para validar reglas internas de RR. HH. contra expedientes ficticios o históricos.
- Investigación en evaluación de modelos como decisores: las trazas interactivas y los conjuntos congelados permiten reproducir experimentos de comparación entre modelos (Muse base, Jev, Gemini) sobre las mismas preguntas y menús.
- Despliegue local controlado: el cliente de inferencia standalone y el servidor HTTP incluidos permiten servir preguntas de elección de texto en local sin dependencia de APIs externas, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados declarados en la model card (base frente a adaptador):

| Evaluación | Base | Adaptador |
|---|---:|---:|
| Decisiones de reglas ShARC balanceadas | 113/160 | 127/160 |
| Decisiones de reglas ShARC congeladas | 196/320 | 241/320 |
| Fixture ficticio de reclutamiento | 34/45 | 35/45 |
| Primera acción en criterios públicos de Praxy | 31/36 | 33/36 |
| Respuesta final soportada por evidencia en esos criterios | 30/36 | 27/36 |
| Comprobación de inferencia WANLI | 66/90 | 64/90 |
| Respuestas soportadas para vacantes de NYC | 292/384 | 351/384 |
| Términos de publicación revisados por humanos (test oficial) | 35/63 | 37/63 |

Comparaciones adicionales citadas en la model card:

| Evaluación | Adaptador | Jev | Gemini |
|---|---:|---:|---:|
| Términos no especificados con respuesta sí/no incorrecta (test externo) | 22/31 | 3 | 1 |
| Pares completados en 48 publicaciones federales | — | 42/48 | — |
| Pares consistentes en cuatro órdenes de acciones (benefit-1701) | 44 | 37 | — |
| Texto libre (benefit-1701 calibrado) | 54/63 | 55/63 | 58/63 |
| Test oficial de términos revisados (benefit-1701 calibrado) | 54/63 | 55 | 58 |

Un parser de campos específico para los tres formatos estandarizados obtuvo 48/48 en el orden original. El reentrenamiento limpio de la semilla 1701 obtuvo 126/160 en ShARC balanceado en 424 segundos en una B200.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 1,3 GB, pero requiere cargar el modelo base Muse-Glimmer-30B completo.
- GPU utilizada en entrenamiento: una NVIDIA B200 (entorno Halo Blackwell).
- GPU recomendadas: no disponibles más allá de la B200 citada; para un base de 30B se necesitaría al menos una GPU de 80 GB en precisión completa, aunque este dato no está confirmado en la documentación.
- ¿Cabe en GPU de consumo? No disponible; depende del base y de la cuantización, no documentada.
- Opciones de despliegue: cliente de inferencia standalone incluido en `hiring-client.zip` (commit `100f24e7`, SHA-256 `bcc1980c89b75f1da956841c45525ac254a1ba42fc87c4c59764d202b381ce89`), servidor HTTP local con `python decision_bench/hiring/serve.py --profile posting-clarification`, endpoint POST en `http://127.0.0.1:8787/api/alpha/decisions`.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de entrenamiento (424 s por época en B200).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en test oficial (términos revisados) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| halo-muse-hiring-decisions (este) | LoRA sobre Muse-Glimmer-30B | No disponible | 37/63 (54/63 con variante calibrada) | No disponible | Hugging Face |
| Jev | No disponible | No disponible | 55/63 | No disponible | Citado en la model card |
| Gemini | No disponible | No disponible | 58/63 | No disponible | Citado en la model card |
| Muse-Glimmer-30B (base) | Transformer | No disponible | 35/63 | No disponible | meta-models |

La comparación se limita al benchmark de términos de publicación revisados por humanos y al conjunto de publicaciones federales; no hay datos de MMLU, HumanEval ni GSM8K para estos modelos en la información disponible.

## Limitaciones y advertencias

- El modelo dio una respuesta sí/no incorrecta a 22 de 31 términos no especificados en el test externo, frente a 3 de Jev y 1 de Gemini; tiende a forzar veredictos cuando debería abstenerse.
- En el conjunto de criterios públicos de Praxy, la respuesta final soportada por evidencia empeoró respecto al base (27/36 frente a 30/36), lo que sugiere sobreajuste a la selección de acciones en detrimento de la respuesta final.
- La comprobación WANLI también retrocedió (64/90 frente a 66/90 del base).
- El test oficial ya había sido observado cuando se diseñó la variante calibrada `benefit-1701`, por lo que sus 54/63 no constituyen una evaluación prospectiva limpia.
- La variante calibrada produjo tres conjeturas no soportadas y cuatro preguntas innecesarias al empleador.
- La licencia no está declarada, lo que impide confirmar el uso comercial.
- No se documentan idiomas soportados ni sesgos conocidos; el dominio es exclusivamente de contratación y cumplimiento de ofertas de empleo.
- El modelo no es un asistente general: fuera del patrón de menú de acciones puntuadas su comportamiento no está caracterizado.
- El experimento evalúa preguntas sobre un único requisito con historiales de candidatos fabricados; no hay decisiones reales de candidatos involucradas.
- El uso en producción requeriría validación adicional con datos propios y revisión humana de las decisiones, dado el riesgo de falsos veredictos en contextos de RR. HH.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/praxelhq/halo-muse-hiring-decisions
- Dataset de entrenamiento: https://huggingface.co/datasets/praxelhq/halo-hiring-evidence-data
- Write-up y trazas interactivas: https://huggingface.co/spaces/praxelhq/halo-hiring-evidence
- Cliente de inferencia standalone: https://huggingface.co/praxelhq/halo-muse-hiring-decisions/resolve/de65b10dbc0310adafc055f468e616da5cd0eaf6/hiring-client.zip
- Dataset externo y método: https://github.com/mattmuldoon48/structured-eval-job-postings/tree/aa308f4c7b4c546779330d4814d5e547e265d540
- Modelo base: meta-models/Muse-Glimmer-30B (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`)
