# sergiogmn/juan-14b

## Resumen
Juan y Medio (sergiogmn/juan-14b) es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3-14B, orientado a una tarea muy concreta: actuar como motor de decisión que responde con un único token. Dado un contexto y una pregunta, devuelve `SI`/`NO` (o `YES`/`NO` en inglés), elige una opción entre 2 y 10 etiquetas propuestas, o se abstiene con `?` cuando la información es ambigua o incompleta. También puede clasificar enrutamientos de intención ("intent routing") sin generar texto libre.

El modelo lo publica el usuario sergiogmn bajo licencia Apache 2.0 y forma parte de la llamada "familia Juan", un conjunto de variantes (Juanito, Mega, Clef-2, Jev) evaluadas sobre un benchmark bilingüe de 811 decisiones en inglés y español. Según la model card, el 14B obtiene 674/811 (83,11 %) en ese conjunto, y 163 aciertos sobre 200 en inferencia de lenguaje natural en español. Es relevante porque demuestra un patrón práctico de ingeniería de modelos pequeños y especializados: en lugar de usar un LLM generativo general para tareas de enrutamiento y filtrado determinista, se adapta un modelo denso para emitir una única clasificación por token, lo que reduce latencia, costes de salida y ambigüedad de formato. No es un modelo generalista: no debería usarse como asistente conversacional abierto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3; no aplica mezcla de expertos |
| Parametros totales | Base Qwen3-14B (no disponible el recuento exacto en la model card) mas 20.971.520 parametros entrenables de LoRA |
| Parametros activos | No aplica (modelo denso; el adaptador LoRA tiene rango 32) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3-14B; la ficha no la documenta) |
| Tipos de cuantizacion | No se especifica un catálogo; la model card menciona ejecuciones en BF16, FP8 (L4) e HIP INT8 (Radeon RX 7900 XTX). El modelo base soporta las cuantificaciones habituales de Qwen3 (GGUF, AWQ/GPTQ, FP8) siempre que se fusionen pesos antes |
| Idiomas soportados | Inglés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | Adapter PEFT en `safetensors` (tamaño de repositorio ~0,1 GB); el runtime Blood requiere un único `model.safetensors` fusionado en BF16 |

## Arquitectura y entrenamiento
Es un adaptador LoRA sobre Qwen/Qwen3-14B (revisión del base `40c069824f4251a91eefaf281ebe4c544efd3e18`). El adaptador tiene rango 32, α=32 y 20,8 millones de parámetros entrenables; ataca las proyecciones query y value (`q_proj`, `v_proj`) de todas las capas de atención. El entrenamiento se realizó con 8.994 ejemplos bilingües en inglés y español con supervisión solo en Asistente ("assistant-only supervision"), es decir, se calcula la pérdida únicamente sobre el token de respuesta (`SI`/`NO`/`?` o la etiqueta elegida), no sobre el contexto.

El objetivo es clasificación de un solo token: en lugar de generar texto y parsearlo, el decoder responde con la etiqueta más probable entre las permitidas. El autor indica que se incluyeron temperaturas de calibración ajustadas para la evaluación original en FP8 y recomienda revalidarlas tras cualquier conversión de precisión. En el repositorio del runtime (Blood, escrito en el lenguaje propio "Blood") se describe soporte para una "mixed head" en la variante Mega y una interfaz HTTP `/v1/decide` que devuelve `value`, `raw` y `probs`. El motor mapea internamente `YES` a `SI` para unificar la salida bilingüe.

## Capacidades
- Clasificación binaria con un único token: respuesta `SI`/`NO` (traducción interna de `YES`/`NO` en inglés) a preguntas sobre un contexto dado.
- Selección entre 2 y 10 opciones: dado un contexto y una lista de etiquetas, devuelve la más probable.
- Abstención explícita: la etiqueta `?` permite rechazar la decisión cuando el contexto es insuficiente o ambiguo (comportamiento "abstention").
- Enrutamiento de intención ("intent routing") y clasificación de intención, apto para preclasificar peticiones antes de derivar a otro modelo o flujo.
- Funcionamiento bilingüe inglés y español, con prompts y etiquetas adaptadas a cada idioma (`SI`/`NO` frente a `YES`/`NO`).
- Salida determinista de un solo token sin generación libre, lo que elimina la variabilidad de formato en pipelines.
- No hay evidencia de capacidades de visión, audio, tool calling, agentes o razonamiento multi-paso; la model card lo describe exclusivamente como motor de decisión.

## Casos de uso
- Enrutamiento de intención en atención al cliente: clasificar un mensaje entrante como "reembolso", "facturación", "soporte técnico" o `?` (derivar a un humano) permite un triaje más barato que un LLM generativo, con una sola llamada por petición y sin parseo de texto.
- Filtrado de seguridad y moderación ligera: preguntas binarias del tipo "¿el mensaje contiene una amenaza?" o "¿el usuario solicita datos personales?" con `?` para revisión humana, integrando la salida en una puerta de decisión previa a un modelo generalista.
- Extracción de intención en agentes LLM: convertir respuestas abiertas de un planificador en decisiones puntuales (qué herramienta o qué rama) si el número de opciones es pequeño (2-10), reduciendo el contexto y el coste frente a generar una respuesta natural.
- Clasificación de tickets en plataformas de soporte: preguntas como "¿el cliente pide un reembolso?" o "¿el ticket requiere escalado?" sobre el contexto del ticket; la abstención `?` evita falsos positivos en casos ambiguos.
- Formularios y cumplimiento: validaciones deterministas sobre textos (por ejemplo, "¿el documento menciona una cláusula de rescisión?") donde se requiere respuesta booleana auditable.
- Inferencia de lenguaje natural (NLI) en español: evaluación de si una hipótesis se sigue de una premisa, tarea en la que la model card reporta 163/200 aciertos para este modelo.
- Búsqueda y filtrado de catálogos: clasificar productos o documentos mediante etiquetas jerárquicas con 2-10 opciones por llamada, encadenando varias preguntas si se necesitan desgloses finos.

## Benchmarks y rendimiento
| Tarea (bilingüe, 811 items) | Juan y Medio (14B, L4 FP8) | Juan y Medio (RX 7900 XTX, HIP INT8) |
|---|---|---|
| Decisiones totales (exact match) | 674/811 (83,11 %) | 672/811 |
| NLI en español (subconjunto de 200) | 163/200 correctas | no disponible |

La model card indica que el benchmarking se realizó sobre el mismo conjunto de 811 preguntas en inglés y español, con tamaños de tarea de 200, 200, 200, 150 y 61; el autor advierte que reutilizó esas preguntas durante el desarrollo y que los prompts y las interfaces de puntuación varían entre sistemas, por lo que diferencias pequeñas deben confirmarse con datos nuevos. No se publican resultados detallados por subconjunto en la información disponible.

## Requisitos de hardware
- Los pesos del runtime Blood ocupan unos 31 GB, lo que corresponde a los pesos del modelo base en BF16 tras fusionar el adaptador (el adaptador LoRA en sí ocupa ~0,1 GB).
- GPUs compatibles reportadas: NVIDIA L4 en FP8 y AMD Radeon RX 7900 XTX en HIP INT8, con resultados equivalentes (674/811 y 672/811).
- No cabe razonablemente en GPU consumer de gama media en BF16; en cuantizaciones de 4 bits (no se documenta un GGUF propio) podría caber en GPUs consumer como la RTX 4090, pero el autor no publica esos datos.
- Opciones de despliegue: el repositorio del autor (GodGMN/juan) ofrece Docker Compose con `JUAN_HORSE=medio` y el servidor HTTP "Blood" (`/v1/decide`, `/health`), con CPU por defecto y rutas para NVIDIA/AMD. También es posible cargarlo con PEFT + Transformers (script de fusión en la model card) o con vLLM, combinación usada en las evaluaciones de las variantes Juanito y Juan y Medio.
- Latencia y throughput: no disponibles. La arquitectura de salida de un solo token debe reducir el coste frente a generación libre, pero no se publican cifras.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juan y Medio (`sergiogmn/juan-14b`) | Base 14B + LoRA rango 32 (20,8 M trainables) | No disponible | 674/811 (83,11 %) en el benchmark de 811 decisiones | Apache 2.0 | HF + runtime propio (Blood) |
| Qwen3-14B base | 14B | Documentado por Qwen (fuera de esta ficha) | No aplica como clasificador de un token | Apache 2.0 | Hugging Face |
| Juanito (variante 14B v4 del mismo autor) | Sobre Qwen3 (tamaño no disponible) | No disponible | Reportado en el gráfico de la familia Juan (valor no legible en la información disponible) | Apache 2.0 | Colección Juan en HF |
| Mega (variante del mismo autor) | No disponible | No disponible | IQ3_XXS en RX 7900 XTX; resultado en el gráfico familiar no legible | Apache 2.0 | Colección Juan en HF |
| Clef-2 (variante del mismo autor) | No disponible | No disponible | Q4_K_M con llama.cpp; resultado en el gráfico familiar no legible | Apache 2.0 | Colección Juan en HF |

No se han identificado en la información proporcionada modelos externos directamente comparables (clasificadores de un token tipo "decision engine") con datos homogéneos.

## Limitaciones y advertencias
- La decisión es de elección forzada: incluso con alta confianza puede ser incorrecta; el autor recomienda calibrar umbrales con datos representativos y ofrecer una ruta de revisión para decisiones con consecuencias.
- El modelo emite etiquetas sin explicación; no justifica su elección.
- Puede fallar en hechos implícitos, negación y razonamiento multi-paso, tal como advierte la model card.
- No es un asistente conversacional: no debe usarse para generación libre ni para preguntas abiertas.
- Riesgo de alucinación en la etiqueta elegida: al no haber justificación intermedia, un error de clasificación es opaco.
- El conjunto de evaluación (811 items) se reutilizó durante el desarrollo; las cifras 674/811 y 163/200 pueden estar sobreajustadas al benchmark.
- Las temperaturas de calibración incluidas se ajustaron para FP8; conviene revalidarlas tras fusionar o cuantizar a otra precisión.
- El runtime Blood espera pesos ya fusionados en un único `model.safetensors`; el descargador integrado no carga adaptadores LoRA, por lo que hay que fusionar localmente (requiere RAM y disco suficientes para el cifrado en BF16, ~31 GB).
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo base Qwen3-14B debe cumplir también con su licencia (Apache 2.0, según la model card).
- Solo se soportan inglés y español; no hay evidencia de cobertura multilingüe adicional.
- La información de contexto, parámetros totales y throughput no está documentada en la fuente; cualquier uso en producción debe medirse con datos propios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sergiogmn/juan-14b
- Colección Juan: https://huggingface.co/collections/sergiogmn/juan-6b355a460928e785e233bdf4
- Modelo base Qwen3-14B (revisión fijada): https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Repositorio GitHub del runtime: https://github.com/GodGMN/juan
- Motor Blood: https://github.com/GodGMN/juan/blob/main/src/main.blood
- Harness de decisión: https://github.com/GodGMN/juan/blob/main/src/api.blood
- Instrucciones de despliegue e integración "Switch from Jev": https://github.com/GodGMN/juan/blob/main/INSTALL.md#use-an-existing-typesafe-client
- Dataset de resultados de la familia Juan: https://huggingface.co/sergiogmn/juan-14b/blob/main/juan-family-811.json
- Sumas SHA256: https://huggingface.co/sergiogmn/juan-14b/blob/main/SHA256SUMS.txt
