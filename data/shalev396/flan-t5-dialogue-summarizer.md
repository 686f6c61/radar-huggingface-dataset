# shalev396/flan-t5-dialogue-summarizer

## Resumen

`shalev396/flan-t5-dialogue-summarizer` es un adaptador LoRA sobre `google/flan-t5-base` especializado en resumir conversaciones cotidianas en tercera persona y en responder preguntas sobre una base de conocimiento ficticia mediante RAG. Lo desarrolla el autor independiente shalev396 dentro de su repositorio de experimentos `ml-lab`, y forma parte de una demo educativa que combina ajuste fino supervisado con recuperación aumentada.

El modelo resuelve dos tareas concretas: el resumen abstractivo de diálogos (entrada de hasta 512 tokens, salida de hasta 96 tokens en decodificación greedy) y la respuesta a preguntas ancladas a un corpus de 41 documentos sobre una tienda de electrónica ficticia llamada Nova Gadgets. La relevancia es principalmente didáctica: muestra un pipeline completo de PEFT con LoRA de rango 16 sobre las proyecciones de query y value, con solo 1.769.472 parámetros entrenables (0,71 % del total) y un adaptador de unos 7 MB.

La arquitectura subyacente es un transformer encoder-decoder T5 instruction-tuned de 247.577.856 parámetros, congelado durante el entrenamiento y fusionado con el adaptador en tiempo de carga mediante `merge_and_unload`. El resultado es un artefacto ligero que no incrementa el coste de inferencia respecto al modelo base y que se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) instruction-tuned, con adaptador LoRA fusionado en carga |
| Parametros totales | 247.577.856 (247,58 M) en el modelo fusionado |
| Parametros activos | No aplica (no es MoE); 1.769.472 parametros entrenables en el adaptador LoRA |
| Longitud de contexto | 512 tokens de entrada; hasta 96 tokens nuevos de salida |
| Tipos de cuantizacion | No disponible (el autor publica pesos en float32 y entrena en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible (hereda el multilingue parcial de flan-t5-base, no declarado por el autor) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`), mas tokenizer, `config.json` y `assets/kb.json` |

## Arquitectura y entrenamiento

El modelo base es `google/flan-t5-base`, un T5 encoder-decoder afinado con instrucciones. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 en las proyecciones de query y value de cada capa del encoder y del decoder. Los pesos base permanecen congelados durante el entrenamiento y se fusionan en CPU al cargar, de modo que la inferencia cuesta exactamente lo mismo que el modelo base. El prompt es fijo y compartido entre entrenamiento, evaluación y servicio: "Summarize the following conversation." seguido del diálogo y del prefijo "Summary:". La entrada se trunca a 512 tokens y la decodificación es greedy con un máximo de 96 tokens nuevos.

El entrenamiento usa el dataset DialogSum (13.460 diálogos con resúmenes humanos): los 12.460 diálogos de train para el ajuste y los 500 de validación para la pérdida por época. La receta es AdamW con learning rate 1e-3, weight decay 0,01, decaimiento lineal a cero, batch size 8, hasta 6 épocas de 1.558 pasos, clipping de gradiente a 1,0 y padding dinámico por lote. Se conserva el adaptador de la época con menor pérdida de validación (época 5 de 6) con parada temprana tras 2 épocas sin mejora. El entrenamiento se ejecutó en float32 o con autocast bf16 en GPUs compatibles (en este caso una NVIDIA A100 en Google Colab); el autor indica explícitamente que fp16 no se usa porque T5 desborda en esa precisión. La componente RAG emplea `sentence-transformers/all-MiniLM-L6-v2` para embeber la pregunta y los 41 documentos de la base de conocimiento en CPU, selecciona los 3 documentos con mayor similitud coseno y los inserta en un prompt de respuesta anclada al contexto.

## Capacidades

- Resumen abstractivo de diálogos en tercera persona, con estilo breve y plantilla de prompt fija.
- Respuesta a preguntas con recuperación aumentada (RAG) sobre una base de conocimiento de 41 documentos, devolviendo respuesta y fuentes con puntuación de similitud.
- Generación de texto condicionada por instrucciones, heredada del ajuste instruction-tuning de FLAN-T5.
- Manejo de entradas de hasta 512 tokens, suficiente para conversaciones de varias intervenciones.
- Exposición de dos salidas programáticas: `predict(dialogue) -> str` y `rag(question) -> {"answer", "sources"}`.
- Soporte de despliegue como Space de Hugging Face con runtime ZeroGPU y como Inference Endpoint mediante `handler.py`.
- No dispone de tool calling, function calling, modo thinking, visión ni audio.
- Capacidades multilingües no declaradas por el autor; no se documenta un conjunto de idiomas evaluado.

## Casos de uso

- Resumen de transcripciones de atención al cliente: el modelo condensa conversaciones de soporte en un resumen de tercera persona de hasta 96 tokens, adecuado para registrar el motivo de contacto en un CRM sin intervención humana.
- Generación de actas de reuniones cortas: con entradas de hasta 512 tokens, puede resumir diálogos de pocas intervenciones en notas breves para correo o herramientas de gestión de tareas.
- Asistente de FAQ sobre documentación interna: el pipeline RAG con MiniLM permite responder preguntas ancladas a un corpus pequeño (41 documentos en la demo) devolviendo las fuentes, un patrón trasladable a manuales de producto o políticas internas.
- Prototipado rápido de pipelines de resumen: al ser un adaptador de 7 MB sobre un modelo de 247 M de parámetros, se puede cargar en CPU o en una GPU modesta para validar ideas antes de escalar a modelos mayores.
- Docencia y experimentación con PEFT: sirve como ejemplo reproducible de ajuste LoRA con rango 16, comparación zero-shot/one-shot/few-shot y evaluación ROUGE sobre DialogSum, con notebook de Colab y código de entrenamiento publicados.
- Moderación y triaje de conversaciones: el resumen generado puede alimentar un clasificador posterior o una cola de revisión, reduciendo el texto que debe procesar un humano o un sistema aguas abajo.
- Demo interactiva en Space con ZeroGPU: permite exponer los endpoints `/predict` y `/rag` como API gratuita para pruebas de integración sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de DialogSum (500 diálogos únicos, cada uno con 3 resúmenes humanos, puntuados una vez con decodificación greedy). Las métricas figuran como no verificadas en el model-index.

| Metrica | Valor |
|---|---|
| ROUGE-1 | 0,4500 |
| ROUGE-2 | 0,1904 |
| ROUGE-L | 0,3660 |

No se han publicado en la información disponible resultados comparativos de las variantes zero-shot, one-shot y few-shot del modelo base, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 247,58 M de parámetros en float32, los pesos ocupan aproximadamente 1 GB; con overhead de activaciones y tokenizer, se puede ejecutar con comodidad en menos de 2 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para cargas de baja concurrencia, tal como documenta el autor con `device="cpu"`.
- GPU recomendadas para entrenamiento o inferencia de mayor volumen: NVIDIA A100 (la usada por el autor con bf16), H100 o cualquier GPU con soporte bf16; evitar fp16 por el desbordamiento de T5.
- Opciones de despliegue: carga directa con Transformers + PEFT, script `handler.py` para Inference Endpoints, Space de Hugging Face con runtime ZeroGPU y descarga vía `snapshot_download` con el módulo `model` incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shalev396/flan-t5-dialogue-summarizer | 247,58 M (1,77 M entrenables) | 512 tokens entrada / 96 salida | LoRA sobre FLAN-T5-base para resumen de diálogos + RAG | MIT | Hugging Face, Space y endpoint |
| google/flan-t5-base | 247,58 M | 512 tokens | Modelo base instruction-tuned, sin ajuste específico de diálogo | Apache 2.0 | Hugging Face |
| google/flan-t5-large | 783 M | 512 tokens | Modelo base de mayor tamaño, sin ajuste específico de diálogo | Apache 2.0 | Hugging Face |
| t5-base | 220 M | 512 tokens | Encoder-decoder original, sin instruction tuning | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente sobre DialogSum, con un dominio y un estilo de diálogo muy acotados; el rendimiento fuera de ese registro no está evaluado.
- La base de conocimiento RAG de la demo es ficticia (Nova Gadgets, 41 documentos); las respuestas sobre ella no son trasladables a dominios reales sin sustituir el corpus.
- El prompt está fijado en la plantilla de resumen y en la de RAG; desviarse de ella puede degradar la calidad de forma no documentada.
- Riesgo de alucinación inherente a un modelo de 247 M de parámetros, especialmente en el modo RAG si la recuperación no aporta pasajes relevantes.
- El límite de 512 tokens de entrada trunca diálogos largos, y el límite de 96 tokens de salida puede cortar resúmenes de conversaciones extensas.
- Las métricas ROUGE están marcadas como no verificadas en el model-index y proceden del propio autor.
- No se documentan sesgos conocidos ni evaluación de idiomas distintos del inglés; el autor no declara lista de idiomas soportados.
- La licencia MIT del adaptador no altera la licencia del modelo base, que se rige por sus propios términos (Apache 2.0 en flan-t5-base); conviene revisarla antes de un uso comercial.
- El repositorio tiene 12 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación comunitaria significativa.
- No se publican datos de latencia, throughput ni robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shalev396/flan-t5-dialogue-summarizer
- Space de demostración: https://huggingface.co/spaces/shalev396/flan-t5-dialogue-summarizer
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset DialogSum: https://huggingface.co/datasets/knkarthick/dialogsum
- Retriever MiniLM: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio GitHub del proyecto: https://github.com/shalev396/ml-lab/tree/main/flan-t5-dialogue-summarizer
- Código de entrenamiento: https://github.com/shalev396/ml-lab/tree/main/flan-t5-dialogue-summarizer/training
- Notebook de Colab: https://colab.research.google.com/github/shalev396/ml-lab/blob/main/flan-t5-dialogue-summarizer/training/notebook.ipynb
