# TheHuggerFacer/AranPredicts

## Resumen

AranPredicts es un modelo de clasificación financiera publicado por el usuario TheHuggerFacer en Hugging Face. Se presenta como un modelo de elección múltiple (multiple-choice) que, dada una pregunta, un pasaje financiero y entre 2 y 16 opciones, devuelve la opción mejor puntuada junto con un índice y una puntuación por candidato. Está orientado a tres tareas concretas: identificación de eventos corporativos (EDT), clasificación de la postura de política monetaria de la Reserva Federal (FOMC) y análisis de sentimiento de titulares hacia una entidad nombrada (SEntFiN).

El modelo parte de los pesos y el tokenizador de Qwen3.5-9B, según declara el propio autor, con parámetros, tokenizador, configuración y código de inferencia modificados. El repositorio ocupa 16,1 GB y los metadatos del Hub reportan 7.983.937.906 parámetros de pesos completos. Requiere `transformers==5.5.4` y carga con `trust_remote_code=True`, ya que incluye código propio de modelado.

Su relevancia es acotada: es un modelo de nicho, sin descargas ni likes en el momento de la consulta, con licencia no especificada en los metadatos y con un conjunto de evaluaciones limitado a tres tareas de clasificación. Resulta interesante como ejemplo de adaptación de un modelo base grande a tareas de decisión financiera con formato de elección múltiple, pero no debe confundirse con un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (pesos y tokenizador modificados); cabecera de elección múltiple |
| Parametros totales | 7.983.937.906 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.024 tokens en la evaluación (pasajes truncados para encajar con todas las opciones); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo usa `dtype="auto"` y bf16 en CUDA) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible en los metadatos; el modelo base Qwen3.5-9B se distribuye bajo Apache 2.0 según el archivo LICENSE-QWEN del repo |
| Formato de pesos | safetensors |
| Pipeline | multiple-choice |
| Librería | transformers 5.5.4 (requiere `trust_remote_code=True`) |
| Tamaño del repositorio | 16,1 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B: el autor declara haber modificado los parámetros, los marcadores del tokenizador, la configuración y el código de inferencia. La interfaz expuesta es `AutoModelForMultipleChoice` con un método `predict` que recibe pregunta, estado (pasaje), lista de opciones y una semilla, y devuelve la opción elegida, su índice y las puntuaciones de todas las alternativas en el orden suministrado. Las puntuaciones no están calibradas, por lo que solo son comparables dentro de una misma consulta.

El proceso de puntuación descrito en la model card emplea por defecto cinco pasos, cinco arranques, guía (guidance) de 7 y una lectura de candidato; con `steps=1` se obtiene una predicción más rápida. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se especifica si se aplicó ajuste fino supervisado sobre las tres tareas evaluadas o un entrenamiento conjunto.

## Capacidades

- Clasificación de elección múltiple con entre 2 y 16 opciones por consulta.
- Identificación de eventos corporativos (EDT) a partir de un pasaje financiero.
- Clasificación de la postura de política monetaria de la Fed (hawkish, neutral, dovish) en comunicados del FOMC.
- Análisis de sentimiento de titulares hacia una entidad nombrada (SEntFiN).
- Devolución de puntuaciones por opción, útiles para comparar alternativas dentro de una misma consulta.
- Control de la semilla de muestreo para reproducibilidad.
- Modo rápido con `steps=1` frente al modo por defecto de cinco pasos.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.
- Tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de comunicados del FOMC: introducir el texto del comunicado como pasaje y las opciones hawkish, neutral y dovish para obtener la postura dominante; útil en sistemas de seguimiento de política monetaria que necesitan etiquetar automáticamente cientos de comunicados históricos.
- Detección de eventos corporativos en notas de prensa: pasar el comunicado y un conjunto de opciones de eventos (resultados, dividendo, fusión, cambio de consejero delegado) para etiquetar el anuncio; encaja en pipelines de ingesta de noticias financieras.
- Análisis de sentimiento por entidad en titulares: dada una frase que menciona varias empresas, indicar la entidad de interés en la pregunta y ofrecer opciones positivo, negativo y neutro; el modelo puntúa cada opción y devuelve la mejor.
- Enriquecimiento de bases de datos de noticias: procesar titulares en lote y almacenar la etiqueta predicha junto con las puntuaciones para permitir revisiones posteriores y análisis de estabilidad.
- Filtrado previo en investigación cuantitativa: usar las etiquetas como señal descriptiva para segmentar corpus de noticias antes de un análisis manual o estadístico, sin asumir capacidad predictiva sobre precios.
- Evaluación de la robustez frente al orden de opciones: repetir la misma consulta con opciones reordenadas y comparar la predicción para detectar casos inestables antes de automatizar una decisión.
- Clasificación de titulares con múltiples entidades: formular la pregunta nombrando explícitamente la empresa objetivo, como recomienda la model card, para reducir ambigüedad en frases con varias compañías.

## Benchmarks y rendimiento

Los datos de la model card comparan AranPredicts con Arbiter-8B en tres tareas. Cada columna usa una única configuración para las tres tareas y el formato de entrada propio de AranPredicts.

| Tarea | Ítems | AranPredicts, un paso | AranPredicts, por defecto | Arbiter, reportado |
|---|---:|---:|---:|---:|
| EDT · Eventos corporativos | 1.933 | 96,38% | 96,90% | 94,2% |
| FOMC · Postura de política | 496 | 67,94% | 68,35% | 67,5% |
| SEntFiN · Sentimiento por entidad | 14.318 | 77,29% | 77,22% | 76,4% |

Auditoría del orden de opciones (una permutación aleatoria por ítem, con remapeo de predicciones):

| Tarea | Precisión original | Precisión con orden aleatorio | Predicción cambiada |
|---|---:|---:|---:|
| EDT | 96,90% | 96,48% | 45 / 1.933 (2,33%) |
| FOMC | 68,35% | 65,73% | 34 / 496 (6,85%) |
| SEntFiN | 77,22% | 77,36% | 284 / 14.318 (1,98%) |

El propio autor advierte de que la comparabilidad con Arbiter es imperfecta: no pudo verificar la identidad exacta de las filas frente a un manifiesto de ítems de Arbiter y, en SEntFiN, evaluó 14.318 pares titular-entidad únicos frente a los 14.329 reportados por Arbiter. Además, al puntuar las 14.405 anotaciones fuente (incluyendo duplicados y juicios en conflicto) obtuvo 77,14% con la configuración por defecto. Las cifras de FOMC muestran una sensibilidad notable al orden de las opciones: 21 predicciones correctas pasaron a erróneas y 8 erróneas pasaron a correctas al reordenar.

## Requisitos de hardware

- Peso del repositorio: 16,1 GB en safetensors; la descarga completa ronda esa cifra y hay que reservar memoria adicional para la inferencia.
- VRAM estimada: no disponible de forma explícita; con ~8.000 millones de parámetros, en bf16 se necesitan aproximadamente 16 GB solo para los pesos, más memoria para activaciones y el proceso de puntuación de múltiples opciones.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, encaja en GPUs con 24 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100) si se mantiene bf16; en GPUs de 16 GB probablemente requiera cuantización o descarga parcial.
- ¿Cabe en GPU de consumo? No confirmado. El ejemplo de la model card usa `dtype="auto"` y mueve el modelo a CUDA si hay soporte bf16, pero no se documenta el consumo real.
- Opciones de despliegue: el ejemplo oficial usa `transformers==5.5.4` con `trust_remote_code=True` y `AutoModelForMultipleChoice`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El modo `steps=1` se ofrece como alternativa más rápida al modo por defecto de cinco pasos, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas evaluadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AranPredicts | 7.983.937.906 | 1.024 tokens en evaluación | EDT, FOMC, SEntFiN | no disponible (base Apache 2.0) | Hugging Face, repo de 16,1 GB |
| Arbiter-8B | ~8B (según nombre) | no disponible | EDT, FOMC, SEntFiN | no disponible | Hugging Face (ternary/Arbiter-8B) |
| Qwen3.5-9B (base) | ~9B (según nombre) | no disponible | no aplica (modelo generativo) | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-9B) |

La comparación directa con Arbiter-8B es la más pertinente porque comparte las tres tareas de evaluación y el formato de elección múltiple. AranPredicts supera a Arbiter en las tres tareas según los datos del autor, aunque con las salvedades de comparabilidad ya señaladas. Qwen3.5-9B se incluye como referencia del modelo base, no como alternativa funcional para estas tareas.

## Limitaciones y advertencias

- Las evaluaciones miden clasificación de texto; no aportan evidencia sobre precios futuros ni rendimientos de trading, como advierte el propio autor.
- Las puntuaciones no están calibradas: solo son comparables dentro de una misma consulta.
- Sensibilidad al orden de las opciones, especialmente en FOMC: el 6,85% de las predicciones cambió al reordenar, y el paso de 68,35% a 65,73% de precisión indica fragilidad en esa tarea.
- Contexto limitado a 1.024 tokens en la evaluación, con truncado de pasajes largos; pasajes más extensos pueden perder información relevante.
- Solo inglés; no hay soporte multilingüe declarado.
- Licencia no disponible en los metadatos del modelo; el uso comercial debe verificarse contra la licencia del modelo base (Apache 2.0 según LICENSE-QWEN) y contra cualquier restricción adicional del autor.
- Requiere `trust_remote_code=True` y código de inferencia propio: la model card recomienda revisar `modeling_aranpredicts.py` antes de habilitarlo y fijar la revisión (`revision`) para despliegues reproducibles.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de clasificación con opciones cerradas, el riesgo se traslada a etiquetas incorrectas más que a texto inventado.
- Sesgos conocidos: no documentados en la información disponible.
- Sin descargas ni likes en el momento de la consulta y con fecha de creación en 2026, lo que limita la evidencia de uso en producción por terceros.
- Advertencia de atribución: el modelo incorpora pesos y tokenizador modificados de Qwen3.5-9B; conviene conservar y respetar los avisos de la licencia upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheHuggerFacer/AranPredicts
- Código de inferencia del modelo: https://huggingface.co/TheHuggerFacer/AranPredicts/blob/main/modeling_aranpredicts.py
- Resultados agregados de evaluación: https://huggingface.co/TheHuggerFacer/AranPredicts/blob/main/evaluation.json
- Licencia del modelo base: https://huggingface.co/TheHuggerFacer/AranPredicts/blob/main/LICENSE-QWEN
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/adf92718afd26af732696aea9e8d5a917148131d
- Arbiter-8B (referencia de comparación): https://huggingface.co/ternary/Arbiter-8B
- Definiciones de preguntas y orden de opciones de Arbiter: https://huggingface.co/ternary/Arbiter-8B/blob/e94b090b699d76c2d7b5bf414d44a8026fdd910d/questions.py
- Informe de evaluación de Arbiter v0.5: https://huggingface.co/ternary/Arbiter-8B#evaluation
- Repositorio SEntFiN: https://github.com/pyRis/SEntFiN
