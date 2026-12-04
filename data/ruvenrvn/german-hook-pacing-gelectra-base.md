# RuvenRVN/german-hook-pacing-gelectra-base

## Resumen

`german-hook-pacing-gelectra-base` es un clasificador de secuencias en alemán desarrollado por RuvenRVN, derivado del modelo base `deepset/gelectra-base` (una variante de ELECTRA preentrenada en alemán) y exportado a ONNX con cuantización dinámica INT8. Su función no es la generación de texto, sino la clasificación de segmentos de guion de vídeo (YouTube y formato corto) en cinco categorías retóricas orientadas a la retención: `BODY`, `HOOK`, `TWIST`, `EMPHASIS` y `CTA`. Sustituye heurísticas frágiles basadas en expresiones regulares (signos de interrogación, palabras clave como "warum" o "problem") por comprensión semántica del segmento.

El modelo resuelve un problema muy concreto en el flujo de edición de vídeo asistido: identificar automáticamente los "beats" retóricos de alto valor (ganchos de curiosidad, giros, énfasis numéricos, llamadas a la acción) frente a la narración neutra. Está pensado para ejecutarse localmente en CPU, con latencias declaradas de 0,09–0,28 segundos por guion de 11 a 30 segmentos, lo que lo hace viable en pipelines de edición sin infraestructura GPU.

Se trata de un modelo pequeño (repo de 0,2 GB, pesos INT8 de 175 MB), con una longitud máxima de secuencia de 160 tokens, licencia MIT y soporte exclusivo del idioma alemán. Su relevancia actual radica en que ejemplifica el patrón de "clasificador de tarea específica destilado de un encoder preentrenado" frente al uso de LLM generativos para tareas de etiquetado estructurado, con coste computacional muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer), exportado a ONNX |
| Parametros totales | no disponible (modelo base `deepset/gelectra-base`; el repo contiene pesos INT8 de 175,0 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 160 tokens (max sequence length) |
| Tipos de cuantizacion | INT8 dinamica (QUInt8, solo operadores MatMul) |
| Idiomas soportados | aleman (de) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8.onnx`), tokenizer de Transformers |
| Libreria de inferencia | onnxruntime |
| Tamano del repo | 0,2 GB |
| Pipeline | text-classification |
| Etiquetas de salida | BODY, HOOK, TWIST, EMPHASIS, CTA |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo parte de `deepset/gelectra-base`, un encoder ELECTRA para alemán. ELECTRA emplea un esquema de preentrenamiento con un discriminador que distingue tokens originales de tokens sustituidos por un generador, lo que resulta más eficiente en muestra que el enmascaramiento clásico (MLM). Sobre esa base se ha añadido una cabeza de clasificación de secuencias de cinco clases y se ha exportado a ONNX con cuantización dinámica INT8 restringida a operadores `MatMul`, preservando el resto de la topología en precisión original. El autor declara una paridad de argmax del 98,33 % frente a la versión PyTorch (Macro-F1 de verificación 0,9457 frente a 0,9520).

Los datos de entrenamiento citados en la model card incluyen `emilpartow/german-parliament-speeches` y `HuggingFaceFW/fineweb-2`, complementados con un conjunto propio de guiones de YouTube en alemán ("German YouTube Script & Discourse Validation Split (v2)"). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de ajuste fino con RLHF o DPO; para un clasificador de este tipo lo habitual sería ajuste supervisado con anotaciones de etiqueta, pero el dato no está disponible. La innovación destacable es el diseño "anti-regex": el conjunto de evaluación incluye negativos duros (preguntas factuales que contienen "?", "warum" o "problem" pero que deben clasificarse como `BODY`), y el modelo declara 216/216 aciertos en esa prueba.

## Capacidades

- Clasificación de texto en alemán en cinco categorías retóricas: `BODY`, `HOOK`, `TWIST`, `EMPHASIS`, `CTA`.
- Detección semántica de ganchos de curiosidad (preguntas hipotéticas, aperturas fuertes) sin depender de palabras clave.
- Detección de giros contrastivos y advertencias ocultas ("Aber das eigentlich Verrückte...", "Doch genau hier...").
- Detección de énfasis numérico y escalas extremas (cifras de billones, stakes altos).
- Detección de llamadas a la acción (comentarios, suscripción, like, vídeo enlazado).
- Inferencia en CPU pura mediante ONNX Runtime, sin GPU.
- Procesamiento por lotes (declarado ~38 lotes/s en GPU para 2.200 filas de validación).
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe: no, solo alemán.

## Casos de uso

- **Edición automática de vídeo en YouTube:** el modelo etiqueta cada segmento del guion o de la transcripción y permite al editor resaltar visualmente los `HOOK`, `TWIST` y `EMPHASIS` en la línea de tiempo, acelerando la decisión de qué cortes conservar. Es adecuado por su latencia sub-segundo en CPU y su vocabulario de etiquetas alineado con la retención.
- **Generación de subtítulos con énfasis:** en pipelines de postproducción, las etiquetas `EMPHASIS` permiten aplicar estilos tipográficos o animaciones distintas a las líneas con cifras extremas, sin revisión manual línea a línea.
- **Auditoría de guiones antes de grabar:** un creador puede pasar el borrador por el clasificador y comprobar la distribución de `HOOK`/`TWIST`/`CTA`; si el guion es casi todo `BODY`, el modelo señala la falta de beats de retención.
- **Enrutado en herramientas de creador (CreatorFlow):** integrado como microservicio ONNX, el clasificador decide qué segmentos enviar a un módulo de reescritura o a un generador de miniaturas, reduciendo el coste frente a usar un LLM para cada segmento.
- **Análisis competitivo de canales:** procesar transcripciones de vídeos de la competencia y comparar la densidad de `HOOK` y `CTA` por minuto para extraer patrones de retención.
- **Moderación de formato corto (Shorts):** detectar automáticamente si un clip cumple la estructura esperada (gancho en los primeros segundos, CTA al final) antes de publicarlo.
- **Etiquetado de datasets para entrenamiento posterior:** usar las predicciones como preetiquetado de bajo coste en CPU para construir un corpus mayor de guiones alemanes clasificados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor | Conjunto |
|---|---|---|
| Validation Macro-F1 | 0,8316 | German YouTube Script & Discourse Validation Split (v2) |
| Validation Accuracy | 0,8378 | mismo split |
| Anti-Regex BODY Accuracy | 1,0000 (216/216) | negativos duros con "?", "warum", "problem" |
| INT8 Argmax Agreement vs PyTorch | 0,9833 | paridad de cuantizacion |

Métricas adicionales citadas en la model card (fuera del model-index):

| Metrica | Valor |
|---|---|
| Mined Natural German Accuracy | 100,0 % |
| Compositional Test Accuracy | 75,02 % |
| Macro-F1 de verificacion (PyTorch) | 0,9457 (INT8: 0,9520) |

Holdout de vídeos reales no vistos (INT8, CPU): un explicativo financiero de 16 minutos (30 segmentos, 0,28 s) detectó líneas de escala billonaria como `EMPHASIS` (0,97), reversiones como `TWIST` (0,96–0,97) y preguntas hipotéticas como `HOOK` (0,91–0,96); un ensayo de gaming (30 segmentos, 0,27 s) identificó tesis de apertura como `HOOK` (0,85–0,97) y `TWIST` (0,51); dos Shorts (0,09–0,10 s) detectaron stakes de crash como `EMPHASIS` (0,65–0,71) y ganchos de apertura como `HOOK` (0,97).

## Requisitos de hardware

- **VRAM:** no requiere GPU; el modelo INT8 pesa 175 MB y se ejecuta en CPU con ONNX Runtime.
- **RAM:** estimacion no disponible de forma explicita; por el tamano del modelo, un entorno con 1–2 GB libres es suficiente para lotes pequenos.
- **GPU recomendadas:** no necesarias. El autor menciona ejecucion en GPU para el barrido de validacion (2.200 filas, ~38 lotes/s), pero no especifica modelo de GPU.
- **Consumer GPU:** no aplica; el caso de uso declarado es CPU local.
- **Opciones de despliegue:** ONNX Runtime (`CPUExecutionProvider`), con tokenizer de Transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificacion).
- **Latencia:** 0,09–0,28 s por guion de 11–30 segmentos en CPU; 1,9 s para 2.200 filas de validacion en GPU.
- **Throughput:** ~38 lotes/s en GPU (dato declarado por el autor).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `RuvenRVN/german-hook-pacing-gelectra-base` | ELECTRA + cabeza de clasificacion, ONNX INT8 | no disponible (base Gelectra-base) | 160 tokens | MIT | 5 clases retoricas, CPU, latencia 0,09–0,28 s |
| `deepset/gelectra-base` | ELECTRA encoder aleman | no disponible | tipicamente 512 tokens | MIT | Modelo base; requiere ajuste para esta tarea |
| `deepset/gelectra-large` | ELECTRA encoder aleman | no disponible | tipicamente 512 tokens | MIT | Version mayor del mismo linaje; mas coste de inferencia |
| Clasificadores de genero/tono en aleman (p. ej. derivados de XLM-R) | Encoder multilingue + clasificacion | no disponible | 512 tokens | variable | Multilingues, pero sin el esquema de etiquetas retoricas |

No se dispone de comparativas publicadas frente a modelos especificos de deteccion de ganchos o pacing en aleman; el campo de comparacion directa es limitado.

## Limitaciones y advertencias

- **Idioma unico:** solo aleman; cualquier texto en otro idioma producira etiquetas sin significado fiable.
- **Ventana corta:** 160 tokens por segmento; guiones largos deben trocearse, y el contexto entre segmentos no se modela (clasificacion independiente).
- **Esquema de etiquetas cerrado:** las cinco clases estan disenadas para guiones de video; usarlo sobre otros dominios (prensa, legal, conversacion) dara etiquetas poco informativas.
- **Riesgo de alucinacion:** no aplica en sentido generativo, pero si hay riesgo de falsos positivos en `HOOK`/`EMPHASIS` cuando el texto contiene cifras o preguntas sin intencion retorica; el autor mitiga esto con negativos duros (216/216), aunque la evaluacion no es independiente.
- **Metricas no verificadas:** todos los resultados del model-index estan marcados como `verified: false`; no hay evaluacion de terceros.
- **Compositional Test Accuracy de 75,02 %:** indica margen de mejora en composiciones complejas; conviene validar en el dominio propio antes de produccion.
- **Sesgos:** derivados de los corpus de preentrenamiento (parlamento aleman y FineWeb-2) y del corpus de guiones de YouTube, que puede sobrerrepresentar ciertos generos (finanzas, gaming, explicativos).
- **Licencia:** MIT permite uso comercial y no comercial; se recomienda conservar el aviso de copyright.
- **Cuantizacion:** la paridad INT8 es del 98,33 % en argmax; en produccion conviene monitorizar discrepancias frente a la version PyTorch en casos limite.
- **Fecha de publicacion futura:** el modelo figura creado el 2026-11-30, lo que puede indicar metadatos inconsistentes; conviene verificar la vigencia del repo antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuvenRVN/german-hook-pacing-gelectra-base
- Modelo base: https://huggingface.co/deepset/gelectra-base
- Dataset de discursos parlamentarios alemanes: https://huggingface.co/datasets/emilpartow/german-parliament-speeches
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper de ELECTRA: https://arxiv.org/abs/2003.10555
- Documentacion de ONNX Runtime: https://onnxruntime.ai/docs/
- Documentacion de Transformers (tokenizer): https://huggingface.co/docs/transformers
