# nprasann/citizen-feedback-classifier

## Resumen

`nprasann/citizen-feedback-classifier` es un clasificador de texto en inglés construido mediante ajuste fino de DistilBERT (`distilbert-base-uncased`) sobre un corpus sintético de 1.500 mensajes ciudadanos generados con Llama 3.1 8B. Su tarea es asignar cada mensaje a una de diez colas de servicio municipal: `roads`, `safety`, `waste`, `parks`, `utilities`, `housing`, `transit`, `administration`, `staff_conduct` y `general_feedback`. El modelo lo publica el usuario nprasann y está pensado como enrutamiento asistido con revisión humana obligatoria.

Con 66.961.162 parámetros de pesos y un encoder que lee hasta 160 tokens WordPiece, es un modelo muy ligero (repo de 0,3 GB) orientado a inferencia de bajo coste. Su relevancia es de nicho: demuestra un flujo completo de generación sintética de datos, limpieza, partición y evaluación por clase para una tarea de administración pública, y sirve como punto de partida para reentrenar con datos locales reales.

La ficha se basa exclusivamente en los metadatos y la model card del repositorio; no hay información adicional de búsqueda web en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (`distilbert-base-uncased`), encoder transformer con cabeza de clasificación de secuencia (10 logits) |
| Parametros totales | 66.961.162 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 160 tokens WordPiece |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp32 por defecto); el repo puede cuantizarse a int8/GGUF con herramientas externas, sin datos oficiales |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (el corpus sintético se generó con Llama 3.1, cuya licencia se aplica al generador) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un encoder DistilBERT con una cabeza de clasificación de secuencia que proyecta la representación del primer token (CLS) a diez logits; la softmax ordena las colas de servicio. Usa la revisión de DistilBERT `12040accade4e8a0f71eabdb258fecc2e7e948be`. No hay mecanismos de decodificación especulativa ni atención lineal: es un clasificador denso estándar.

El entrenamiento se hizo íntegramente sobre un corpus sintético: 1.500 mensajes (150 por categoría), repartidos en 120 de entrenamiento, 15 de validación y 15 de test por clase, es decir, 1.200 / 150 / 150 (80/10/10). Los textos se generaron con Llama 3.1 8B vía Ollama (`llama3.1:8b-instruct-q4_K_M`) con `temperature 0.95`, `top_p 0.92`, `repeat_penalty 1.1`, `num_predict 1600` y `num_ctx 4096`; las semillas por lote son 42 + 100 × índice de clase + índice de lote. El generador pide 15 mensajes ficticios por lote con el alcance de cada cola y situaciones rotativas, mezclando notas móviles telegráficas y correos, cuatro tonos y distintos niveles de detalle. El postprocesado elimina marcadores de lista, prefijos de canal, números de portal y patrones tipo teléfono, rechaza entradas malformadas o sensibles y deduplica globalmente ignorando puntuación, espacios y mayúsculas. Las reglas de criba exigen un término de tema y excluyen solapamientos frecuentes (por ejemplo, basura en parques), lo que puede favorecer vocabulario obvio y eliminar casos difíciles. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificación de texto en inglés en una de diez categorías municipales, con probabilidades por clase vía softmax.
- Enrutamiento a colas de servicio con una guía de alcance explícita (por ejemplo, superficies viarias, aceras, señales y puentes a `roads`; policía no urgente y patrullas a `safety`; agua, alcantarillado, drenaje y energía municipal a `utilities`).
- Distinción entre peticiones de reparación, quejas de conducta del personal, sugerencias ciudadanas y solicitudes administrativas (tasas, licencias, reembolsos).
- Soporte de mensajes cortos de móvil y correos más largos hasta 160 tokens.
- Capacidad multilingüe: no disponible, solo inglés.
- No dispone de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido: es un clasificador de una sola pasada.

## Casos de uso

- Enrutamiento asistido de mensajes ciudadanos: cada queja o solicitud entrante se clasifica en una de las diez colas para asignarla al equipo adecuado; la model card exige revisión humana posterior, por lo que encaja como primer filtro en una bandeja de entrada municipal.
- Triage de correo en servicios de atención al ciudadano: con 160 tokens de ventana bastan para mensajes breves de móvil, de modo que el modelo puede preetiquetar miles de entradas antes de que un operador las abra.
- Segmentación de solicitudes administrativas: separar peticiones de tasas, licencias y reembolsos de incidencias de servicio (que van a `utilities` o `roads`) reduce transferencias internas erróneas.
- Detección de quejas sobre conducta del personal: la guía de alcance identifica mensajes que piden actuar sobre el comportamiento de un empleado o reconocer su labor, para derivarlos a recursos humanos o supervisión.
- Análisis agregado de demanda municipal: acumulando predicciones por categoría se obtiene una distribución aproximada de temas, útil como señal exploratoria antes de auditar volúmenes con datos reales.
- Prototipo de pipelines de PLN en administración local: como modelo de 67 millones de parámetros y licencia Apache 2.0, sirve para validar la infraestructura de clasificación y después reentrenar con datos anonimizados propios.
- Filtrado y etiquetado previo en un sistema de participación ciudadana: las sugerencias y elogios sin destinatario concreto se agrupan en `general_feedback`, mientras que los elogios temáticos permanecen en su servicio.

## Benchmarks y rendimiento

Resultados en el conjunto de test (150 mensajes, 15 por clase; evaluación local según la model card):

| Metrica | Valor |
|---|---|
| Accuracy | 88,00 % |
| Macro F1 | 0,8798 |
| Weighted F1 | 0,8798 |

| Categoria | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| roads | 0,8125 | 0,8667 | 0,8387 | 15 |
| safety | 1,0000 | 0,8000 | 0,8889 | 15 |
| waste | 0,7778 | 0,9333 | 0,8485 | 15 |
| parks | 1,0000 | 0,9333 | 0,9655 | 15 |
| utilities | 0,9333 | 0,9333 | 0,9333 | 15 |
| housing | 0,7692 | 0,6667 | 0,7143 | 15 |
| transit | 0,8750 | 0,9333 | 0,9032 | 15 |
| administration | 0,7778 | 0,9333 | 0,8485 | 15 |
| staff_conduct | 1,0000 | 0,8000 | 0,8889 | 15 |
| general_feedback | 0,9375 | 1,0000 | 0,9677 | 15 |

La matriz de confusión publicada muestra, entre otros, que 2 de 15 mensajes de `safety` se predijeron como `roads` y 1 como `housing`, y que 1 mensaje de `roads` cayó en `housing` y otro en `transit`. La información de la matriz disponible está truncada tras la fila de `waste`.

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparación con modelos similares en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en fp32 para 67 millones de parámetros; aproximadamente 70-130 MB en fp16/int8. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en cualquier RTX consumer (por ejemplo, RTX 3060 o superior), y en aceleradores de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en GPUs integradas, y en CPU con latencias de milisegundos para lotes moderados.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles, y exportación a ONNX o GGUF mediante herramientas externas.
- Latencia y throughput estimados: no disponible (no se publican mediciones de latencia ni de tokens por segundo).

## Comparativa con modelos similares

No se ha publicado comparación con modelos similares en la información disponible. Como referencias de la misma categoría, aunque sin datos de rendimiento en este repositorio:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| nprasann/citizen-feedback-classifier | 66,9 M | 160 tokens | Apache 2.0 | Clasificador de 10 colas municipales, datos sintéticos |
| distilbert-base-uncased | 66,4 M | 512 tokens | Apache 2.0 | Modelo base; contexto nativo mayor pero sin cabeza específica de tareas municipales |
| BERT-base-uncased | 110 M | 512 tokens | Apache 2.0 | Alternativa más grande para clasificación de texto en inglés; sin datos aquí |
| Modelos encoder grandes (RoBERTa, ModernBERT) | 125 M - 395 M | 512 - 8.192 tokens | Apache 2.0 / MIT | Alternativas generales de clasificación; rendimiento comparado no disponible |

## Limitaciones y advertencias

- Entrenado únicamente con mensajes sintéticos generados por Llama 3.1: los patrones de prompt pueden inflar las métricas y no se garantiza transferencia a feedback ciudadano real.
- Parafraseos similares pueden aparecer en particiones diferentes del conjunto, lo que suaviza la evaluación.
- El generador puede malinterpretar el alcance de una cola y las reglas de criba favorecen vocabulario obvio, eliminando casos difíciles; el accuracy del 88 % debe interpretarse con esta cautela.
- Clases equilibradas artificialmente: la distribución no refleja la demanda real de un municipio.
- Las puntuaciones de confianza no están calibradas según el autor.
- Longitud máxima de 160 tokens: mensajes más largos se truncan.
- Solo inglés; no se ha auditado el rendimiento en variantes dialectales ni con necesidades de accesibilidad.
- Licencia Apache 2.0 para el modelo; el corpus sintético se generó con Llama 3.1, cuyos términos de licencia se aplican al generador y conviene revisar si se redistribuye el dataset.
- Uso previsto con revisión humana: la model card prohíbe explícitamente usarlo para despacho de emergencias o decisiones de elegibilidad.
- Sesgos conocidos: no disponible (no se documenta ningún análisis de sesgo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nprasann/citizen-feedback-classifier
- Dataset: https://huggingface.co/datasets/nprasann/synthetic-citizen-feedback-dataset
- Código: https://github.com/nprasann/synthetic-citizen-feedback-classifier
- Generador de datos: https://github.com/nprasann/synthetic-citizen-feedback-classifier/blob/main/src/feedback_classifier/generate.py
- Reglas de criba: https://github.com/nprasann/synthetic-citizen-feedback-classifier/blob/main/src/feedback_classifier/review.py
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia de Llama 3.1: https://www.llama.com/llama3_1/license/
