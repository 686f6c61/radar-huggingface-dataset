# tensorninja2/muse-glimmer-1.5-30b-decision-1

## Resumen

`muse-glimmer-1.5-30b-decision-1` es un adaptador LoRA de clasificación de texto desarrollado por el usuario `tensorninja2`, pensado para funcionar sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. Su función no es generar texto, sino leer un estado (por ejemplo, un mensaje de usuario) junto con preguntas tipadas y devolver una probabilidad para cada opción mediante una cabeza de tipo pointer. Es, por tanto, un modelo de decisión calibrado para tareas de clasificación y enrutado.

El adaptador se distribuye en formato propietario `.ninfer` (216.536.823 bytes) y solo puede cargarse con el runtime NInfer-4090, que requiere el artefacto NInfer del modelo base. No es compatible con PEFT, Transformers ni GGUF. Está orientado a ejecución en una RTX 4090 con pesos INT4 y activaciones INT8 por token, y se sirve a través de una API compatible con OpenAI (endpoint `decisions.create`) y con TypeSafe System One.

Su relevancia radica en el enfoque: en lugar de pedir al LLM que genere una respuesta y parsearla, expone directamente una distribución de probabilidad sobre opciones tipadas, lo que facilita la calibración (temperatura ajustada de 1,866) y la integración en sistemas con contratos de tipos. El autor publica métricas detalladas de exactitud, Brier, NLL y ECE frente a adaptadores equivalentes sobre modelos Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Muse-Glimmer 1.5 30B, con cabeza pointer (query/key de 256 dimensiones sobre la salida de la final norm, anchura 6.656) |
| Parametros totales | No disponible (adaptador de 216.536.823 bytes; el modelo base tiene 30B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor `--max-context` en el ejemplo de servicio del autor) |
| Tipos de cuantizacion | Pesos INT4 y activaciones INT8 por token en el artefacto servido; KV `fq4g32` por defecto en la evaluación |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (propietario de NInfer); no compatible con PEFT, Transformers ni GGUF |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre los ocho sitios de cada una de las 52 capas del modelo base: query, key, value, output gate y output de atención, y gate, up y down del MLP. Sobre la salida de la final norm (anchura 6.656) se añade una cabeza pointer con proyecciones query y key de 256 dimensiones y anchura 6.656, que produce una probabilidad por opción sin generar texto. La temperatura de calibración es 1,866 (intervalo de confianza del 90%: 1,70 a 2,05).

El entrenamiento partió de un adaptador a cero y una cabeza pointer nueva, sobre los pesos INT4 congelados del artefacto servido, con activaciones INT8 por token. El autor indica que se entrenó desde un arranque en frío sobre la misma mezcla "decision-2" que los adaptadores hermanos `qwen4-35b-a3b-decision-1` y `qwen3.8-27b-decision-2`. La temperatura se ajustó sobre 648 preguntas reservadas procedentes de ocho fuentes públicas del split de calibración transfer-r3 y de filas MMLU-Pro de transfer-v9 development, ninguna presente en entrenamiento. No se detallan el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión tipada: devuelve una probabilidad por opción para preguntas declaradas con tipo (por ejemplo, `predicate`) e instrucciones.
- Enrutado y etiquetado sin generación de texto: la cabeza pointer evita la decodificación autoregresiva y sus costes asociados.
- Calibración explícita: temperatura ajustada y métricas de calibración publicadas (ECE, Brier, NLL).
- Detección de incertidumbre: en el panel de 110 registros "unknowable" de transfer-v9, solo 2 respuestas alcanzaron confianza de 0,9 o más.
- Integración mediante API compatible con OpenAI (`client.decisions.create`, OpenAI Python SDK 3.26.0 o superior).
- Integración con TypeSafe System One en `POST /typesafe/v1/systemone` (TypeSafe SDK 0.6 o 0.7).
- Ejecución en modo prefill sin CUDA Graphs ni DFlash-2, de modo que puede convivir con chat en un servidor iniciado con `--spec dflash`.
- Soporte de contexto de hasta 32.768 tokens y concurrencia máxima de 4 con 2 slots LoRA en el ejemplo del autor.
- Capacidades de generación de texto, código, visión, audio, tool calling o agentes: no disponibles (el adaptador está orientado a decisión/clasificación).

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del usuario y preguntas tipadas como "¿es sobre facturación?" y devuelve la probabilidad, lo que permite dirigir el ticket al equipo adecuado sin generar texto ni parsear salidas.
- Clasificación de correos entrantes en categorías tipadas (reclamaciones, consultas, incidencias), aprovechando la calibración (ECE de 0,017 en hard-v1) para fijar umbrales de derivación a revisión humana.
- Filtrado previo en pipelines de agentes: usar el adaptador como "System One" para decidir si una petición requiere una llamada a herramienta o a un modelo mayor, reduciendo el coste de los pasos de razonamiento.
- Moderación y detección de contenido: clasificación con probabilidades calibradas para decidir entre aceptar, revisar o bloquear, usando la baja tasa de confianza excesiva en registros "unknowable" como salvaguarda.
- Extracción de decisiones sobre documentos largos: con 32.768 tokens de contexto y el panel documents-v1 (exactitud 0,930), puede responder preguntas de tipo predicado sobre contratos o informes extensos.
- Validación de formularios y datos estructurados: al aceptar preguntas tipadas, encaja en servicios que necesitan contratos de tipos estrictos (TypeSafe System One) y respuestas probabilísticas en lugar de texto libre.
- Enrutado de consultas en un asistente multi-turno: dado un estado conversacional, decidir la siguiente acción (aclarar, responder, escalar) mediante probabilidades por opción, sin consumir presupuesto de generación.
- Evaluación de calidad de respuestas: usar el adaptador como juez binario o multietiqueta sobre pares pregunta/respuesta en pipelines de evaluación offline.

## Benchmarks y rendimiento

El autor publica resultados del adaptador servido en una RTX 4090 con KV `fq4g32`, comparados con `qwen4-35b-a3b-decision-1` y `qwen3.8-27b-decision-2` (estos con KV BF16 y su propia temperatura ajustada). Las columnas de cambio son puntos porcentuales de exactitud; los corchetes, intervalos de bootstrap pareado al 95% con 2.000 remuestreos estratificados por fuente.

| Panel de desarrollo | Preguntas | Exactitud | Brier | NLL | ECE | Cambio vs Qwen4 (pp) | Cambio vs Qwen3.8-27B (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| hard-v1 y devtools-v1 | 1.855 | 0,883 | 0,166 | 0,296 | 0,024 | +2,0 [+0,6; +3,5] | +2,5 [+0,9; +4,0] |
| hard-v1 | 1.083 | 0,923 | 0,114 | 0,212 | 0,017 | +3,3 [+1,5; +5,2] | +6,0 [+4,0; +7,9] |
| devtools-v1 | 772 | 0,825 | 0,241 | 0,413 | 0,037 | +0,3 [−1,8; +2,2] | −2,5 [−4,9; −0,1] |
| documents-v1 | 920 | 0,930 | 0,112 | 0,231 | 0,024 | +1,7 [+0,2; +3,3] | +1,7 [+0,0; +3,5] |
| decision-v7 | 1.264 | 0,879 | 0,187 | 0,359 | 0,033 | +0,7 [−0,6; +2,1] | −0,2 [−1,4; +1,1] |
| transfer-v4 short states | 576 | 0,858 | 0,205 | 0,348 | 0,038 | −2,1 [−5,0; +0,7] | −3,0 [−5,4; −0,5] |
| breadth-v1 | 2.475 | 0,815 | 0,255 | 0,460 | 0,016 | +0,9 [−0,4; +2,3] | −0,4 [−1,5; +0,7] |

Datos adicionales publicados:

- En el panel de estados cortos (transfer-v4 short states), el adaptador no supera las tres salvaguardas del evaluador frente a ninguno de los dos adaptadores Qwen (exactitud, Brier y errores con alta confianza).
- En el índice de amplitud estilo Decision-Index: 49,6 para este adaptador, frente a 48,1 de `qwen4-35b-a3b-decision-1` y 49,4 de `qwen3.8-27b-decision-2`.
- En los 110 registros "unknowable" de transfer-v9: 2 respuestas con confianza ≥ 0,9, frente a 0 de `qwen4-35b-a3b-decision-1` y 25,5% de `qwen3.8-27b-decision-2`.
- Comparación servido frente a entrenador en decision-v7 (1.468 preguntas de desarrollo, KV `fq4g32`, temperatura 1,447): cambio mediano por probabilidad de opción de 0,0001, percentil 95 de 0,018 y máximo de 0,25; 22 respuestas cambian. En las 1.264 preguntas limpias, exactitud servida de 0,879 frente a 0,873 del entrenador.
- Los splits de test bloqueados no se leyeron para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador ocupa 216.536.823 bytes (unos 0,2 GB) y debe sumarse a la memoria del modelo base de 30B en INT4 con activaciones INT8 por token; el autor indica que el entrenamiento partió de esos pesos INT4 congelados.
- GPU recomendada: RTX 4090 (el nombre del runtime, NInfer-4090, y la evaluación publicada apuntan a ese objetivo; la etiqueta `rtx-4090` aparece en el repositorio).
- Compatibilidad con GPU de consumo: sí, orientado a RTX 4090. No hay datos publicados para otras GPU de consumo.
- Opciones de despliegue: exclusivamente el servidor NInfer (`./build-sm89/apps/ninfer-serve`) con el artefacto `muse_glimmer_1_5_30b.ninfer`; no es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni PEFT.
- Parámetros de servicio del ejemplo: `--max-context 32768 --max-concurrency 4 --lora-dir lora/muse-glimmer-1.5-30b --lora-slots 2`.
- Latencia y throughput: no disponibles. El autor indica que las decisiones se ejecutan en modo prefill sin CUDA Graphs ni DFlash-2, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Contexto | Rendimiento relativo |
|---|---|---|---|---|---|
| muse-glimmer-1.5-30b-decision-1 | Muse-Glimmer 1.5 30B | `.ninfer` (NInfer) | Apache-2.0 | 32.768 tokens | Referencia de esta ficha; +3,3 pp en hard-v1 y −2,5 pp en devtools-v1 frente a Qwen3.8-27B |
| qwen4-35b-a3b-decision-1 | Qwen4 35B A3B | Adaptador de decisión (runtime no especificado) | No disponible | No disponible | Inferior en hard-v1 (−3,3 pp) y documents-v1 (−1,7 pp); empate en devtools-v1; mejor en short states (+2,1 pp) |
| qwen3.8-27b-decision-2 | Qwen3.8 27B | Adaptador de decisión (runtime no especificado) | No disponible | No disponible | Inferior en hard-v1 (−6,0 pp); mejor en devtools-v1 (+2,5 pp) y short states (+3,0 pp) |

Los tres adaptadores comparten la mezcla de entrenamiento "decision-2" y se comparan con la misma metodología de evaluación (bootstrap pareado, temperatura ajustada por adaptador). No se dispone de datos de parámetros activos, cuantización ni contexto de los adaptadores Qwen en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario: el archivo `.ninfer` solo lo lee NInfer; PEFT, Transformers y GGUF no pueden cargarlo. Además, el servidor rechaza adaptadores de otro modelo base, por lo que hay que mantener aislados los adaptadores de Muse Glimmer en `lora/muse-glimmer-1.5-30b/`.
- Requiere el artefacto NInfer específico del modelo base (`tensorninja2/Muse-Glimmer-1.5-30B-NInfer`), lo que añade una dependencia adicional de descarga y despliegue.
- No genera texto: no sirve para tareas generativas, tool calling conversacional ni razonamiento multi-paso; su salida es una probabilidad por opción.
- Rendimiento desigual: en el panel de estados cortos (transfer-v4 short states) queda por detrás de ambos adaptadores Qwen y no supera las salvaguardas de exactitud, Brier y errores con alta confianza; en devtools-v1 también queda 2,5 pp por debajo de `qwen3.8-27b-decision-2`.
- Riesgo de sobreconfianza: aunque bajo (2 respuestas con confianza ≥ 0,9 en 110 registros "unknowable"), existe; conviene fijar umbrales de abstención en producción.
- Idiomas soportados no disponibles: no hay declaración de cobertura multilingüe, por lo que no debe asumirse buen comportamiento fuera del idioma de entrenamiento.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo ni composición detallada del dataset.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial está sujeto además a las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` y del runtime NInfer, que no se detallan en la información disponible.
- Los splits de test bloqueados no se leyeron, de modo que las cifras publicadas corresponden a paneles de desarrollo y calibración, no a una evaluación ciega final.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tensorninja2/muse-glimmer-1.5-30b-decision-1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artefacto NInfer del modelo base: https://huggingface.co/tensorninja2/Muse-Glimmer-1.5-30B-NInfer
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Documentación de servicio (System One Decisions): https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md#system-one-decisions
- Adaptador hermano Qwen4: https://huggingface.co/tensorninja2/qwen4-35b-a3b-decision-1
- Adaptador hermano Qwen3.8-27B: https://huggingface.co/tensorninja2/qwen3.8-27b-decision-2
