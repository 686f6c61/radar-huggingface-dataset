# Raggs04/contextpii-enc-r8-v1

## Resumen

`contextpii-enc-r8-v1` es un encoder de clasificación de tokens (token classification) publicado por el usuario Raggs04, afinado a partir de `microsoft/deberta-v3-large`. Su tarea es etiquetar fragmentos de información personal identificable (PII) presentes en un contexto y, además, señalar su relevancia respecto a una pregunta del usuario, mediante el esquema de etiquetas `O`, `B-LOW`, `I-LOW`, `B-HIGH` e `I-HIGH`.

El modelo se emplea en tiempo de inferencia dentro de una solución de competición ContextPII. La entrada es el par `[TRACK] question` junto con el contexto, procesado en ventanas de 512 tokens con un desplazamiento (stride) de 128, según el fichero `contextpii_config.json` incluido en el repositorio.

El repositorio contiene únicamente los pesos afinados: no se publican datos de entrenamiento, código de entrenamiento ni material de evaluación. La versión está congelada en su primera revisión y cualquier cambio futuro de pesos se publicará como un repositorio nuevo. Con 434.017.285 parámetros y 1,7 GB de tamaño de repositorio, es un encoder grande orientado a detección de PII contextual, no a generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large, base `microsoft/deberta-v3-large`, revisión `64a8c8ea`) |
| Parámetros totales | 434.017.285 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens con stride 128 (según `contextpii_config.json`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 1.736.118.156 bytes) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-large de Microsoft, con aproximadamente 434 millones de parámetros, adaptado a una tarea de etiquetado de secuencias con cinco clases (`O`, `B-LOW`, `I-LOW`, `B-HIGH`, `I-HIGH`). La entrada combina una pregunta precedida del token especial `[TRACK]` y el contexto, y se trocea en ventanas de 512 tokens con solapamiento de stride 128 para cubrir documentos largos, tal como recoge `contextpii_config.json`.

No se dispone de información sobre el procedimiento de entrenamiento: la model card indica explícitamente que los datos de entrenamiento, el código de entrenamiento y el material de evaluación no están incluidos en el repositorio. Por tanto, no se conocen el número de tokens vistos, la composición del dataset, el régimen de ajuste (por ejemplo, si hubo RLHF/DPO o alguna técnica de destilación) ni innovaciones técnicas específicas del afinado. El sufijo `r8` del nombre del repositorio no viene explicado en la documentación proporcionada.

## Capacidades

- Etiquetado de tokens para detección de PII: identifica fragmentos de información personal identificable en un contexto y asigna etiquetas `B-LOW`/`I-LOW` y `B-HIGH`/`I-HIGH` según su relevancia para la pregunta.
- Clasificación contextual por pares pregunta-contexto: la entrada utiliza el prefijo `[TRACK]` antes de la pregunta para condicionar el etiquetado del contexto.
- Procesamiento de documentos largos mediante ventanas de 512 tokens con stride 128.
- Salida compatible con el pipeline `token-classification` de la librería `transformers`.
- No dispone de generación de texto, tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio: es un encoder discriminativo.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Detección de PII en documentos de contexto extensos: el modelo trocea el contexto en ventanas de 512 tokens con stride 128 y etiqueta cada tramo, lo que permite escanear contratos, historiales o correos largos para localizar nombres, identificadores u otros datos personales.
- Preguntas y respuestas con contexto sensible (RAG con privacidad): en un pipeline de recuperación aumentada, el etiquetado `HIGH`/`LOW` permite priorizar o filtrar los fragmentos del contexto que contienen PII relevante para la pregunta del usuario antes de pasarlos a un modelo generador.
- Anonimización previa a un LLM: las etiquetas `B-LOW`/`I-LOW`/`B-HIGH`/`I-HIGH` se pueden traducir en operaciones de redacción o sustitución de spans de PII en el contexto antes de enviarlo a un servicio externo.
- Cumplimiento normativo y auditoría de datos: revisión automática de conjuntos de documentos para inventariar dónde aparecen datos personales y cuáles son relevantes respecto a una consulta de auditoría.
- Filtrado de contexto en atención al cliente: al recibir una conversación con historial largo, el modelo señala qué fragmentos contienen PII del cliente y cuáles son pertinentes para la consulta actual, permitiendo mostrar solo lo necesario.
- Enmascaramiento selectivo en registros clínicos o jurídicos: etiquetado de spans que deben ocultarse antes de compartir expedientes con terceros, priorizando los marcados como `HIGH` cuando la consulta se centra en ellos.
- Investigación sobre protección de datos: el modelo sirve como línea base reproducible (MIT, pesos congelados y hashes SHA-256 publicados) para comparar estrategias de detección y relevancia de PII.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 434 millones de parámetros, los pesos en precisión nativa de DeBERTa-v3-large ocupan aproximadamente 1,7 GB en el fichero safetensors; en fp16 rondaría 0,9 GB y en int8 aproximadamente 0,45 GB (estimaciones derivadas del tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM permite cargar los pesos en fp16 o int8; para procesar lotes grandes de ventanas de 512 tokens es conveniente una RTX 3090/4090, A10, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 y superiores; incluso en GPU de 4-6 GB en fp16 o int8 con lotes reducidos.
- Opciones de despliegue: librería `transformers` (pipeline `token-classification`), inferencia con ONNX Runtime o integración en servidores de inferencia tipo TorchServe/Triton. No se han publicado ficheros GGUF ni configuraciones para llama.cpp u Ollama, y vLLM/TGI no son la vía natural para un encoder de este tipo.
- Latencia y throughput estimados: no disponible.
- Nota: el fichero `tokenizer.json` ocupa 8,65 MB, relevante para el consumo de memoria en CPU al cargar el tokenizador.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye resultados de rendimiento ni referencias a modelos comparables de detección de PII.

## Limitaciones y advertencias

- No se publican datos de entrenamiento, código de entrenamiento ni material de evaluación, por lo que no es posible auditar el régimen de anotación, la cobertura de tipos de PII ni el sesgo del dataset.
- Riesgo de alucinación en el sentido de falsos positivos/negativos en el etiquetado: sin métricas publicadas (precisión, recall, F1) no se puede caracterizar su fiabilidad en producción.
- La salida está limitada al esquema de cinco etiquetas (`O`, `B-LOW`, `I-LOW`, `B-HIGH`, `I-HIGH`); no se publica la definición operativa de `LOW` y `HIGH` más allá de la referencia a la relevancia respecto a la pregunta.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe aunque el modelo base sea DeBERTa-v3-large.
- Longitud de contexto efectiva de 512 tokens por ventana: documentos más largos requieren troceo externo con stride 128, con el coste computacional y el posible ruido en los bordes de ventana.
- Licencia MIT, permisiva para uso comercial, si bien conviene verificar las condiciones de la licencia del modelo base `microsoft/deberta-v3-large` (también MIT según la model card).
- El repositorio está congelado en su primera revisión; no habrá actualizaciones de pesos en el mismo ID.
- El modelo no genera texto ni ejecuta herramientas: cualquier aplicación debe integrarlo como componente de etiquetado dentro de un pipeline mayor.

## Enlaces

- Hugging Face: https://huggingface.co/Raggs04/contextpii-enc-r8-v1
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios de código o demos) asociados a este modelo.
