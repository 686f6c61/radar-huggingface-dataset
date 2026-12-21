# ZenoAbderrahim/laya-multilingual-fatwa-relevance

## Resumen

Laya Multilingual: Islamic Fatwa Relevance Judge (v2, `M6`) es un modelo de clasificacion de relevancia entrenado por ZenoAbderrahim sobre el modelo base `convaiinnovations/laya-multilingual`, un motor de decision no autorregresivo de 322 millones de parametros basado en la arquitectura mmBERT. Su tarea es determinar si una fatua islamica responde directa y especificamente a la consulta de un usuario, lo que lo convierte en un componente critico de filtrado para sistemas RAG (retrieval-augmented generation) especializados en contenido religioso islamico.

El modelo se ha afinado sobre un conjunto de 20.030 pares (18.039 de entrenamiento y 1.991 de validacion) procedentes de fatuas escritas y transcripciones ASR de YouTube, con un reparto estricto a nivel de pregunta para evitar fugas de datos. La version v2 incorpora calibracion de temperatura (T = 1,53) y recomienda un umbral operativo de p >= 0,30, lo que lo hace directamente desplegable en pipelines de recuperacion y filtrado.

Su relevancia actual radica en que resuelve un problema practico de los sistemas RAG en dominio religioso: distinguir entre fatuas que abordan exactamente la pregunta del usuario y fatuas que solo tocan un tema relacionado. Con un ROC-AUC de 0,919 en el conjunto de evaluacion independiente, ofrece un rendimiento solido sin coste de API y con latencia de inferencia de unos 33 ms en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT no autorregresivo (motor de decision basado en transformer, segun model card: "322M mmBERT non-autoregressive decision engine") |
| Parametros totales | 321.908.998 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (library: transformers) |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, descrito en la model card como un motor de decision mmBERT no autorregresivo de 322 millones de parametros. A diferencia de los modelos generativos autorregresivos, este clasificador produce una decision en un unico forward pass, lo que explica su baja latencia (~33 ms por decision en GPU) y su coste cero de tokens de API. El afinado se realizo desde el modelo base sobre un pool de entrenamiento denominado "Clean 3-Teacher" de 20.030 pares, con un reparto 90/10 a nivel de pregunta (18.039 de entrenamiento y 1.991 de validacion).

La composicion del dataset de entrenamiento combina tres fuentes: 10.000 pares de DeepSeek V4.1 Flash (7.160 escritos y 2.840 de ASR de YouTube), 7.034 pares reparados de MiniMax-M3.1-Flash (restaurando cuerpos de respuesta ausentes desde `multi_scholar_clean.csv` y corrigiendo 950 errores de etiquetado de la v1) y 2.996 pares "official" limpios de GPT-4o Mini. El entrenamiento se realizo sobre el pool completo desbalanceado (tasa positiva del 34,9 %, conservando todos los negativos dificiles) con calibracion de temperatura posterior (T = 1,53). El dataset de origen es `ZenoAbderrahim/binbaz_fatwas_rag`. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO, ya que se trata de un modelo de clasificacion y no generativo.

## Capacidades

- Clasificacion binaria de relevancia: determina si una fatua responde directa y especificamente a una consulta del usuario ("answers-it" frente a "does-not-answer").
- Evaluacion de pares consulta-fatua con metadatos opcionales de erudito, titulo y cuerpo de la fatua.
- Procesamiento de fatuas escritas y de transcripciones ASR de audio (conjuntos de YouTube).
- Soporte multilingue en arabe y ingles.
- Integracion con el framework `laya` mediante `laya.load(...)` y `agent.predict(state, questions)`.
- Salida de probabilidades calibradas (`probabilities["answers-it"]`) para ajustar el umbral operativo.
- Funcionamiento no autorregresivo: una sola pasada de inferencia por decision, sin generacion de tokens.
- Endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio de entrada directa ni modo de razonamiento ("thinking mode").

## Casos de uso

- Filtrado de candidatos en un sistema RAG islamico: el modelo recibe cada par (consulta del usuario, fatua recuperada) y descarta las fatuas que no responden directamente a la pregunta, reduciendo las alucinaciones del generador final. El umbral recomendado de p >= 0,30 prioriza el recall en la fase de busqueda.
- Atencion de consultas religiosas en produccion: con latencia de ~33 ms por decision en GPU, el modelo puede evaluar decenas de fatuas candidatas por consulta en tiempo real, permitiendo respuestas en menos de un segundo en un pipeline completo.
- Busqueda sobre transcripciones de YouTube: el modelo se ha entrenado especificamente con pares ASR de YouTube (incluido un conjunto de estres de 285 pares de Fawzan y un conjunto OOD de Al-Anazi con 95,7 % de exactitud), lo que lo hace adecuado para indexar y filtrar contenido hablado.
- Moderacion de calidad en bases de conocimiento: antes de ingerir fatuas en un indice vectorial, el modelo puede etiquetar automaticamente pares de alta relevancia para construir un corpus curado.
- Evaluacion automatica de sistemas de recuperacion: el modelo actua como juez de relevancia para medir la calidad de un retriever, comparando las fatuas devueltas frente a la consulta original.
- Despliegue autoalojado sin coste de API: al ser un modelo de 322M con licencia Apache 2.0 y formato safetensors, puede ejecutarse en infraestructura propia sin depender de proveedores externos, con coste cero de tokens.
- Clasificacion en lote de pares consulta-fatua para auditoria: con una sola pasada por par y sin generacion, es viable procesar miles de pares en minutos en una GPU consumer.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a 1.385 pares no vistos sin fuga de datos, distribuidos en tres slices:

| Benchmark | Pares | M6 @ 0,50 (estricto) | M6 @ 0,30 (recomendado) | ROC-AUC | Ganancia vs v1 (M0) |
|---|---|---|---|---|---|
| Slice C - conjunto gold independiente | 1.000 | 85,6 % acc · 0,828 MF1 | 84,9 % acc · 0,830 MF1 (83,4 % rec / 85,5 % spec) | 0,919 | +17,6 pp acc |
| ↳ C1 - eruditos escritos (4 fuentes) | 400 | 77,8 % acc · 0,769 MF1 | 75,8 % acc | 0,861 | +16,3 pp acc |
| ↳ C2 - Saleh Al-Fawzan (ASR YouTube) | 300 | 86,0 % acc · 0,817 MF1 | 86,3 % acc | 0,925 | +10,7 pp acc |
| ↳ C3 - Aziz Farhan Al-Anazi (OOD YouTube) | 300 | 95,7 % acc (42/42 negativos dificiles rechazados) | 95,7 % acc (91,8 % rec / 96,7 % spec) | 0,982 | +26,4 pp acc |
| ↳ C3 - subconjunto arabe conversacional | 100 | 96,0 % acc · 0,940 MF1 | - | 0,994 | +46,0 pp acc |
| Slice A - eval_100 (escrito etiquetado a mano) | 100 | 79,0 % acc | 82,0 % acc | 0,938 | +4,0 pp acc |
| Slice B - YouTube 55 preguntas (estres de negativos faciles) | 285 | 30/60 pos · 0/165 FP | 34/60 pos · 0/165 FP | 0,955 | -7 FP (7 → 0) |

Metricas adicionales declaradas: latencia de inferencia de ~33 ms por decision en GPU y coste de 0,00 USD (autoalojado, sin tokens de API).

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en la informacion disponible. Con 321.908.998 parametros, en precision completa (fp32) los pesos ocupan aproximadamente 1,29 GB; en fp16/bf16, unos 0,64 GB, a lo que habria que sumar el overhead de activaciones y el contexto, no cuantificado en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. La latencia publicada (~33 ms por decision en GPU) no especifica el modelo de GPU empleado.
- Encaje en GPU consumer: por el tamano de pesos (inferior a 1 GB en fp16), es previsible que quepa en practicamente cualquier GPU consumer con al menos 4 GB de VRAM, aunque no se confirma en la documentacion.
- Opciones de despliegue: la model card documenta el uso mediante la libreria `laya` (`pip install laya`, `laya.load(...)`). Tambien es compatible con `transformers` (library_name: transformers) y con endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~33 ms por decision en GPU, en una sola pasada no autorregresiva. El throughput no se especifica.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion proporcionada. El modelo se compara internamente con su version anterior (v1, checkpoint `M0`), con ganancias de +17,6 puntos porcentuales de exactitud en el conjunto gold independiente (Slice C) y de +4,0 pp en `eval_100`. No hay datos de modelos alternativos de clasificacion de relevancia para fatuas islamicas en la documentacion disponible.

| Modelo | Parametros | Contexto | Rendimiento (Slice C acc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya Multilingual Fatwa Relevance v2 (M6) | 321.908.998 | No disponible | 84,9 % @ 0,30 / 85,6 % @ 0,50 | Apache 2.0 | Hugging Face |
| Laya Multilingual Fatwa Relevance v1 (M0) | No disponible | No disponible | ~67,3 % (inferido de +17,6 pp) | Apache 2.0 | Hugging Face (tag v1) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card. El modelo se entrena sobre fatuas de eruditos concretos (Ibn Baz, Saleh Al-Fawzan, Aziz Farhan Al-Anazi), por lo que su comportamiento puede estar sesgado hacia el estilo y las posiciones de esas fuentes.
- Riesgo de alucinacion: al ser un clasificador no generativo, no produce texto libre; el riesgo se limita a errores de clasificacion (falsos positivos o falsos negativos), no a fabricacion de contenido. En el Slice B de estres se observan 0 falsos positivos sobre 165 negativos faciles, pero el recall en ese slice es bajo (34/60 positivos a umbral 0,30).
- Limitacion de contexto: la longitud de contexto no esta documentada, lo que impide saber si fatuas muy extensas se truncan.
- Limitacion de idioma: solo se declaran arabe e ingles. No hay soporte documentado para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No se documentan restricciones adicionales.
- Caveats para produccion: el umbral operativo recomendado (p >= 0,30) prioriza recall; para precision estricta se sugiere 0,50. La calibracion de temperatura (T = 1,53) es parte del modelo, por lo que las probabilidades deben interpretarse con ese umbral. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad. No se especifica la GPU empleada para medir los 33 ms de latencia, por lo que esa cifra no es directamente extrapolable a otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZenoAbderrahim/laya-multilingual-fatwa-relevance
- Checkpoint v1 (tag del repositorio): https://huggingface.co/ZenoAbderrahim/laya-multilingual-fatwa-relevance/tree/v1
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio del proyecto Daleel: https://github.com/AbderrahimZineddineEsi/daleel
- Dataset de entrenamiento: https://huggingface.co/datasets/ZenoAbderrahim/binbaz_fatwas_rag
