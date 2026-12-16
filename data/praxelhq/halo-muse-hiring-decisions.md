# praxelhq/halo-muse-hiring-decisions

## Resumen

`praxelhq/halo-muse-hiring-decisions` es un adaptador LoRA (PEFT) sobre el modelo base `meta-models/Muse-Glimmer-30B`, desarrollado por el equipo Praxel HQ para la competición White Circle Halo. No es un modelo generativo de propósito general: es un clasificador de decisiones que puntúa un menú de acciones definido por el llamante ante una pregunta sobre un requisito concreto de una oferta de empleo. Cada acción recibe una probabilidad, permitiendo al sistema pedir un dato faltante del candidato, consultar el documento de la vacante o emitir un veredicto cuando la regla y los hechos lo respaldan.

El adaptador se entrenó con SFT (rank-16 LoRA, una época, una sola GPU B200) sobre 1.792 decisiones ShARC adaptadas y 256 ejemplos ficticios de contratación, usando el dataset `praxelhq/halo-hiring-evidence-data`. El checkpoint raíz corresponde a la semilla 1701, designada para publicación antes de comparar resultados; las semillas alternativas y variantes experimentales (Muse Decide, benefit, workplace) se distribuyen en subdirectorios del repositorio.

Su relevancia radica en el enfoque de evaluación: en lugar de medir generación libre, mide la capacidad de abstenerse y solicitar evidencia cuando falta información, un comportamiento crítico en flujos de RR. HH. automatizados. El repositorio incluye un cliente autónomo descargable y scripts de evaluación reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rank 16) sobre transformer `meta-models/Muse-Glimmer-30B` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) |
| Libreria | peft |
| Revision del modelo base | `1297fd7dfeac4598948a5d15886968435c81c2b7` |
| Tamano del repositorio | 1,3 GB |
| Dataset de entrenamiento | `praxelhq/halo-hiring-evidence-data` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado mediante White Circle Halo SFT durante una época sobre una única GPU B200. El modelo base es Muse Glimmer, revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`. El fichero de entrenamiento contiene 1.792 decisiones ShARC adaptadas y 256 ejemplos ficticios de contratación, incluyendo acciones posteriores a una aclaración. Se entrenaron tres semillas con el mismo currículo y se seleccionó la semilla 1701 mediante una regla de desarrollo, con la primera semilla designada para publicación antes de la comparación.

La tarea no es generación de texto libre sino puntuación de un menú de acciones: el modelo asigna probabilidades a acciones como solicitar un hecho del candidato, leer un documento de la vacante o devolver un veredicto. El repositorio documenta variantes adicionales: Muse Decide (entrenada con 1.280 decisiones ShARC y 768 casos ficticios de política), benefit-1701 (experimento sobre términos de empleador) y workplace-1701 (experimento sobre ubicaciones de trabajo). La variante Decide se entrenó con tres semillas desde la misma base, y en 160 decisiones ficticias retenidas obtuvo 143 aciertos frente a 71 del base Muse y 81 del adaptador raíz; las otras dos semillas lograron 147 y 144.

## Capacidades

- Puntuación de menús de acciones: asigna una probabilidad a cada acción candidata definida por el llamante.
- Decisión de evidencia: puede elegir entre solicitar un hecho faltante del candidato, leer un documento de la vacante o emitir un veredicto.
- Razonamiento de dos condiciones: la lógica de entrenamiento combina dos condiciones por pregunta (regla y hechos del solicitante).
- Abstención ante evidencia ausente: en la variante Decide, de 80 preguntas con evidencia faltante emitió 11 respuestas no respaldadas, diez de ellas rechazos.
- Lectura controlada: en 100 preguntas BoolQ emparejadas con un segundo pasaje no relacionado acertó 91.
- Soporte de aclaraciones: el conjunto de entrenamiento incluye acciones posteriores a una aclaración.
- Capacidad multilingüe: no disponible.
- Tool calling, agentes y modo thinking: no documentados en la información disponible.

## Casos de uso

- Cribado automatizado de candidatos: el modelo puntúa, ante una pregunta sobre un requisito concreto, si conviene pedir un dato faltante al candidato, consultar el documento de la vacante o emitir veredicto. Es adecuado porque su entrenamiento se centra en la lógica de dos condiciones (regla más hechos).
- Sistemas de RR. HH. con abstención controlada: en flujos donde la evidencia puede faltar, el adaptador decide solicitar información en lugar de inventar una respuesta, lo que reduce falsos veredictos en producción.
- Verificación de términos de ofertas de empleo: la variante benefit-1701 responde términos visibles y solicita los ocultos; en 48 publicaciones federales seleccionadas prospectivamente respondió todos los términos visibles y solicitó todos los ocultos.
- Auditoría de políticas de contratación: la variante Decide permite servir menús de elección locales y reproducir pruebas de política y lectura con el cliente descargable.
- Evaluación de evidencia documental: el modelo puede integrarse en pipelines que comprueban si una afirmación sobre un requisito está respaldada por el documento de la vacante antes de emitir un veredicto.
- Investigación reproducible en decisiones estructuradas: el repositorio incluye scripts de evaluación (`ask.py`, `decide_evaluate.py`, `serve.py`) y un cliente con SHA-256 verificable que reproduce 360 elecciones registradas, útil para validar experimentos de decisión.

## Benchmarks y rendimiento

| Evaluacion | Base | Este adaptador |
|---|---:|---:|
| Decisiones de regla ShARC balanceadas | 113/160 | 127/160 |
| Decisiones de regla ShARC congeladas | 196/320 | 241/320 |
| Fixture ficticio de reclutamiento | 34/45 | 35/45 |
| Primera accion en criterios publicos de Praxy | 31/36 | 33/36 |
| Respuesta final respaldada por evidencia en esos criterios | 30/36 | 27/36 |
| Comprobacion de inferencia WANLI | 66/90 | 64/90 |
| Respuestas respaldadas para vacantes de NYC | 292/384 | 351/384 |
| Terminos de publicacion revisados por humanos, test oficial | 35/63 | 37/63 |

Las otras dos semillas de entrenamiento obtuvieron 133 y 126 en las mismas 160 preguntas de regla. En la variante Decide, sobre 160 decisiones ficticias retenidas: 143 aciertos frente a 71 del base Muse y 81 del adaptador raíz; las otras dos semillas lograron 147 y 144. En la variante benefit, sobre el test oficial de términos revisados, obtuvo 37/63; con un multiplicador de aclaración ajustado en publicaciones de desarrollo separadas subió a 54/63, con tres conjeturas no respaldadas y cuatro preguntas innecesarias al empleador (Jev 55, Gemini 58). En la variante workplace completó 30 de 35 extractos emparejados, frente a 33 de una regla de texto fija y 34 de Jev.

## Requisitos de hardware

- El adaptador raíz ocupa 1,3 GB en disco, pero la inferencia requiere cargar el modelo base Muse Glimmer de 30B.
- El entrenamiento se realizó en una única GPU B200; el cliente autónomo se ejecuta en la imagen oficial Halo Blackwell 1.3.0 sobre una B200.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: B200 (documentada para entrenamiento y ejecución del cliente); no se especifican alternativas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: cliente autónomo `decide-client.zip` con `serve.py` para servir menús de elección locales; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `praxelhq/halo-muse-hiring-decisions` (adaptador) | LoRA rank 16 sobre base 30B | No disponible | 127/160 ShARC balanceado; 351/384 NYC | No disponible | Hugging Face, 27 descargas |
| Base Muse Glimmer 30B | 30B | No disponible | 113/160 ShARC balanceado; 292/384 NYC | No disponible | Referenciado como base |
| Jev | No disponible | No disponible | 55/63 en términos de publicación; 42/48 pares federales | No disponible | Comparativa en la model card |
| Gemini | No disponible | No disponible | 58/63 en términos de publicación | No disponible | Comparativa en la model card |

## Limitaciones y advertencias

- El modelo no es un generador de propósito general: solo puntúa menús de acciones definidos por el llamante.
- En el test externo de publicaciones, dio incorrectamente una respuesta sí/no a 22 de 31 términos no especificados; Jev dio tres y Gemini una.
- En la variante Decide, emitió 11 respuestas no respaldadas sobre 80 preguntas con evidencia faltante (diez rechazos).
- El test ficticio comparte la lógica de dos condiciones de las plantillas de entrenamiento y los controles de lectura son artificiales, por lo que la generalización a dominios reales no está garantizada.
- El experimento evalúa preguntas sobre un requisito declarado, sin decisiones reales de solicitantes.
- La respuesta final respaldada por evidencia en criterios públicos de Praxy empeoró respecto al base (27/36 frente a 30/36).
- La comprobación WANLI también empeoró ligeramente (64/90 frente a 66/90).
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles.
- El benchmark original de publicaciones se etiquetó primero con un LLM y luego se revisó a mano, lo que introduce posible sesgo de anotación.
- En la variante benefit, el multiplicador de aclaración se ajustó en publicaciones de desarrollo separadas, por lo que su rendimiento depende de esa calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/praxelhq/halo-muse-hiring-decisions
- Variante Muse Decide: https://huggingface.co/praxelhq/halo-muse-hiring-decisions/tree/aba4d35f9200d39b209b5cd221d2915298acd14f/variants/decide-1701
- Variante workplace: https://huggingface.co/praxelhq/halo-muse-hiring-decisions/tree/72d7ab99293e21faf138c876b915b8d889f3ad9f/variants/workplace-1701
- Cliente autónomo: https://huggingface.co/praxelhq/halo-muse-hiring-decisions/resolve/main/decide-client.zip
- Dataset de entrenamiento: https://huggingface.co/datasets/praxelhq/halo-hiring-evidence-data
- Estudio de decisiones y errores: https://github.com/praxelhq/halo/blob/work/competition/decide-study.md
- Space con trazas interactivas: https://huggingface.co/spaces/praxelhq/halo-hiring-evidence
- Dataset externo de evaluación: https://github.com/mattmuldoon48/structured-eval-job-postings/tree/aa308f4c7b4c546779330d4814d5e547e265d540
