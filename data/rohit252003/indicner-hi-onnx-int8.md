# Rohit252003/indicner-hi-onnx-int8

## Resumen

IndicNER-hi-onnx-int8 es una exportación a ONNX del modelo IndicNER de AI4Bharat, cuantizada dinámicamente a int8 mediante ONNX Runtime (`quantize_dynamic`, QInt8). No se ha reentrenado ningún peso: el modelo conserva los parámetros originales de AI4Bharat y solo cambia el formato y la precisión de los pesos para facilitar su despliegue en entornos con recursos limitados. Realiza reconocimiento de entidades nombradas (NER) sobre texto en hindi, con siete etiquetas en formato BIO que cubren persona, organización y localización.

El modelo original IndicNER se entrenó sobre los corpus Naamapadam y Samanantar, ambos de dominio público (CC0), y se distribuye bajo licencia MIT. Esta versión ONNX int8 está pensada para integrarse en aplicaciones de transcripción y dictado en hindi; de hecho, el autor indica que la usa ShrutLekh para identificar a la persona nombrada en una declaración dictada en hindi.

La relevancia de esta ficha radica en su carácter práctico: es un artefacto de despliegue (repo de 0,2 GB, formato ONNX, cuantización int8) que permite ejecutar NER en hindi sin depender de PyTorch ni de GPUs, a costa de una pérdida de precisión que el autor documenta como nula en una muestra pequeña de 15 frases. No hay información sobre arquitectura interna, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ai4bharat/IndicNER; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (QInt8, ONNX Runtime `quantize_dynamic`) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | ONNX (`indicner.int8.onnx`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del IndicNER original de AI4Bharat, que a su vez es un modelo transformer de clasificación de tokens. La información disponible no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención ni tokenizador concreto). Los pesos no se han reentrenado: la cuantización es dinámica a int8 sobre el grafo ONNX, aplicada con ONNX Runtime, lo que reduce el tamaño del artefacto y acelera la inferencia en CPU a cambio de una posible pérdida de precisión numérica.

El entrenamiento original de IndicNER se realizó sobre Naamapadam (corpus anotado de entidades nombradas para lenguas indias) y Samanantar (corpus paralelo), ambos liberados bajo CC0 según la model card. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo ajuste fino con RLHF o DPO. La innovación técnica de esta versión es exclusivamente de despliegue: exportación a ONNX y cuantización dinámica int8, con la entrada estándar `input_ids`, `attention_mask` y `token_type_ids`, y salida `logits` sobre siete etiquetas.

## Capacidades

- Reconocimiento de entidades nombradas en hindi con siete etiquetas: `B-LOC`, `B-ORG`, `B-PER`, `I-LOC`, `I-ORG`, `I-PER`, `O`.
- Clasificación de tokens a nivel de palabra o subtoken, adecuada para extraer personas, organizaciones y localizaciones de texto libre.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de PyTorch ni de GPU.
- Integración con el tokenizador propio del modelo a través de `tokenizer.json`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta soporte multilingüe más allá del hindi.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Extracción de personas en declaraciones dictadas: el modelo identifica la entidad `B-PER`/`I-PER` en una transcripción en hindi, lo que permite a aplicaciones como ShrutLekh localizar a la persona mencionada en una denuncia o testimonio.
- Anonimización de datos personales en textos en hindi: se pueden detectar nombres de personas y organizaciones para sustituirlos por marcadores antes de almacenar o compartir documentos.
- Indexación de entidades en bases documentales: procesar lotes de texto en hindi y almacenar las entidades detectadas para búsqueda posterior por persona, organización o lugar.
- Enriquecimiento de registros de atención al cliente: extraer nombres de personas y organizaciones de mensajes o formularios en hindi para enrutarlos al departamento adecuado.
- Preprocesado para pipelines de NLP en hindi: usar las entidades detectadas como características de entrada para tareas posteriores de resumen, clasificación o extracción de relaciones.
- Despliegue en entornos sin GPU: al ser ONNX int8, puede ejecutarse en servidores modestos o en el borde (edge) para tareas de NER en tiempo real sobre texto en hindi.
- Verificación de extracciones en producción: comparar las salidas del modelo int8 con las del modelo de precisión completa en un conjunto de validación para decidir si la cuantización es aceptable en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que, sobre 15 frases de queja en hindi, el modelo int8 etiqueta los mismos nombres que la exportación de precisión completa. No se proporcionan métricas de F1, precisión, recall ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoría de despliegues, ya que el modelo está pensado para ejecutarse en CPU mediante ONNX Runtime; el repo ocupa 0,2 GB.
- GPU recomendadas: no disponibles; al ser un modelo pequeño en formato int8, cualquier GPU con soporte ONNX Runtime o CUDA sería suficiente, pero no se documentan requisitos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto (0,2 GB), aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con el grafo `indicner.int8.onnx` y el tokenizador `tokenizer.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Rohit252003/indicner-hi-onnx-int8 | no disponible | no disponible | hi | MIT | ONNX int8 | Cuantización dinámica del IndicNER original; orientado a CPU |
| ai4bharat/IndicNER | no disponible | no disponible | lenguas indias | MIT | PyTorch (no confirmado) | Modelo base original, precisión completa |
| Modelos NER multilingües genéricos (p. ej. XLM-R NER) | no disponible | no disponible | multilingüe | variable | PyTorch/ONNX | No especializados en hindi ni en el esquema BIO de IndicNER |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int8 puede degradar la precisión en dominios distintos al de la muestra de validación (15 frases de queja), por lo que conviene evaluar el modelo en el corpus concreto de producción.
- Solo soporta hindi; no se debe esperar un comportamiento correcto en otras lenguas indias ni en inglés.
- El esquema de etiquetas es limitado: solo cubre persona, organización y localización; no detecta fechas, cantidades, eventos ni otras categorías.
- Riesgo de alucinación y de falsos positivos en textos con nombres ambiguos o sin contexto suficiente; la model card no documenta sesgos conocidos.
- La licencia MIT permite uso comercial, pero se debe mantener la atribución a AI4Bharat y a la publicación Naamapadam (arXiv:2212.10168).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan límites de longitud de contexto ni de tokens de entrada; textos largos pueden requerir truncado o segmentación.
- Al ser una exportación ONNX, requiere ONNX Runtime y el tokenizador propio; no es directamente compatible con pipelines de Hugging Face basados en PyTorch sin conversión adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rohit252003/indicner-hi-onnx-int8
- Modelo base: https://huggingface.co/ai4bharat/IndicNER
- Paper Naamapadam: https://arxiv.org/abs/2212.10168
