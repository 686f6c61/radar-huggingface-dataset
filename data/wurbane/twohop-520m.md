# WUrbane/twohop-520m

## Resumen

RebindEval · TwoHop · 520M es un conjunto de cuatro modelos de investigación de 520M de parámetros publicados por el autor WUrbane (usuario de Hugging Face) como parte del proyecto RebindEval, un banco de pruebas sobre si el ajuste fino con distintos optimizadores (AdamW frente a Muon) hace que los modelos ejecuten la computación aprendida o dependan de la memorización mediante el reenlazado de variables. Los modelos parten de dos checkpoints preentrenados con 42B de tokens (uno entrenado con AdamW y otro con Muon, ambos de 520M y arquitectura Llama) y se ajustan durante una época sobre la tarea sintética TwoHop, que exige recuperar una relación almacenada, un atributo almacenado y su composición.

Cada uno de los cuatro modelos combina una fuente de preentrenamiento (AdamW o Muon) con un optimizador de ajuste fino (AdamW o Muon), lo que permite comparar el efecto del optimizador de forma controlada. La relevancia es metodológica: no es un modelo de propósito general, sino un artefacto experimental para estudiar el comportamiento de Muon frente a AdamW en tareas de razonamiento con datos sintéticos.

Todos los modelos comparten arquitectura y tamaño (799,6M de parámetros totales, 536,9M sin embeddings) y se distribuyen en subcarpetas independientes dentro del repositorio, cada una con pesos, configuración, tokenizador y `EXPORT.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden size 1.024, MLP 4.096, 16 cabezas de atención) |
| Parametros totales | 799,6M (536,9M sin embeddings) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Prompts de hasta 1.024 tokens; objetivo de hasta 768 tokens; secuencias de hasta 2.048 tokens en entrenamiento |
| Tipos de cuantizacion | No disponible (distribución en FP32; productos matriciales en TF32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / base-model-terms (términos del modelo base) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Arquitectura transformer tipo Llama de 32 capas con hidden size de 1.024, MLP de 4.096 y 16 cabezas de atención. El modelo total suma 799,6M de parámetros, de los cuales 536,9M son no-embedding. Parte de dos checkpoints preentrenados con 42B de tokens: `OptimizerStudy/adamw_520m_4` (fuente AdamW) y `OptimizerStudy/muon_520m_4` (fuente Muon).

El ajuste fino se realiza durante una época (682 pasos) sobre 43.648 problemas sintéticos de la tarea TwoHop, con lotes de 64 secuencias de hasta 2.048 tokens. La pérdida es entropía cruzada sobre los tokens objetivo y el token EOS, sin pérdida en el prompt y sin token BOS. El optimizador bajo comparación (AdamW o Muon) actualiza las matrices ocultas de los bloques de atención y MLP; embeddings, capa de salida y normalizaciones se actualizan siempre con AdamW a η = 3e-5. La tasa de aprendizaje sigue un calentamiento lineal de 48 pasos y luego decae cosenoidalmente hasta 0,1 del pico; se eligió por modelo sobre el conjunto de validación. AdamW usa β = (0,9; 0,95), ε = 1e-8; Muon usa momento 0,95 con actualizaciones Nesterov y 5 iteraciones de Newton–Schulz, escalando la actualización de una matriz m × n por √max(1, m/n). Sin weight decay, con recorte de gradiente a norma 1. Precisión FP32 para parámetros y estados del optimizador, con productos matriciales en TF32. Entrenamiento en NVIDIA H100, H200, A100 y A800.

## Capacidades

- Generación de texto autoregresiva sobre prompts sintéticos de la tarea TwoHop (recuperar una relación, un atributo y su composición).
- Razonamiento composicional de dos saltos sobre entidades y atributos definidos en el dataset sintético.
- Recuerdo de hechos (BioFacts) evaluado con prompts cloze en la formulación de entrenamiento.
- Evaluación de reenlazado de variables: capacidad de generalizar a nombres entrenados movidos a roles nuevos.
- Generalización a números nuevos ("Seen") frente a reenlazado ("Rebind").
- Decodificación greedy en evaluación; generación de hasta 256 tokens nuevos.
- Idioma: inglés exclusivamente, con vocabulario y formato propios del dataset sintético.
- No soporta tool calling, visión, audio ni modos de razonamiento extendido.

## Casos de uso

- Estudio comparativo de optimizadores: usar los cuatro modelos para medir si Muon frente a AdamW produce diferencias en la ejecución del algoritmo aprendido frente a la memorización, manteniendo constantes fuente y bloque de datos.
- Evaluación de reenlazado de variables en investigación: el modelo permite probar si un modelo ajustado ejecuta la regla TwoHop o recupera memorias cuando se intercambian los nombres entrenados entre roles.
- Reproducción de experimentos de learning rate: cada subcarpeta documenta su tasa de aprendizaje y `EXPORT.json`, lo que facilita reproducir curvas de precisión por paso.
- Análisis de memorización frente a generalización: los pares "Seen" y "Rebind" sirven para cuantificar cuánto depende el modelo de la memoria de los nombres de entrenamiento.
- Validación de infraestructura de entrenamiento con Muon: los modelos pueden usarse como referencia para comprobar implementaciones propias de Muon (momentum Nesterov, Newton–Schulz) en un régimen pequeño y controlado.
- Benchmarking de pipelines de evaluación con `transformers`: carga mediante `AutoModelForCausalLM` y `AutoTokenizer` con subcarpetas, útil para pruebas de integración de flujos de evaluación con decodificación greedy y sin token BOS.
- Docencia y formación sobre artefactos de investigación: ejemplo reproducible de modelos pequeños (799,6M) con configuración, tokenizador y registro de hiperparámetros completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación sigue el apéndice "Control Tasks" del artículo y que los resultados por paso se publican en el paper y en el dataset de registros de evaluación (`WUrbane/rebindeval-results`), pero los números concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32 (precisión indicada por el autor): alrededor de 3,2 GB solo para pesos (799,6M × 4 bytes), más overhead de activaciones y caché KV para prompts de hasta 1.024 tokens.
- El modelo se probó en entrenamiento con NVIDIA H100, H200, A100 y A800; el autor no indica GPU concretas de inferencia.
- Por tamaño (799,6M), cabe en GPU de consumo como RTX 4090, RTX 3090 o similares con 24 GB en FP32; en FP16/BF16 el autor no publica una configuración validada.
- Opciones de despliegue: carga nativa con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) mediante `subfolder`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La generación de referencia usa decodificación greedy y `max_new_tokens=256`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WUrbane/twohop-520m | 799,6M totales (536,9M sin embeddings) | Prompts ≤ 1.024; objetivo ≤ 768 | Modelo de investigación de tarea sintética | base-model-terms (`other`) | Hugging Face, 4 modelos en subcarpetas |
| OptimizerStudy/adamw_520m_4 | ~520M | No disponible | Checkpoint preentrenado (fuente AdamW) | No disponible | Hugging Face |
| OptimizerStudy/muon_520m_4 | ~520M | No disponible | Checkpoint preentrenado (fuente Muon) | No disponible | Hugging Face |
| Llama 3.2 1B | ~1,24B | 128K | Modelo de propósito general | Llama 3.2 Community License | Hugging Face |

Los dos checkpoints base comparten arquitectura y se usan como fuente de los cuatro modelos ajustados, por lo que la comparación con ellos es metodológica, no de tarea. No se dispone de otros modelos comparables en la documentación analizada.

## Limitaciones y advertencias

- Es un modelo de investigación especializado en la tarea sintética TwoHop; no está destinado a uso general ni a producción fuera del experimento.
- Los prompts durante el entrenamiento tienen hasta 1.024 tokens y los objetivos hasta 768, con una longitud máxima de secuencia de 2.048; la ventana de contexto efectiva no se ha caracterizado más allá de esos valores.
- Solo inglés y solo el formato exacto de los prompts de TwoHop descrito en el apéndice "Control Tasks".
- Entrenamiento no determinista: según la model card, reentrenar una configuración puede mover la precisión de un mismo modelo varios puntos.
- No se han publicado resultados de benchmarks en la documentación disponible; cualquier comparación de rendimiento debe tomarse del artículo y del dataset de registros de evaluación.
- Licencia `other` con nombre `base-model-terms`: las condiciones de uso comercial dependen de los términos del modelo base, que no se detallan en la informasi\ón listada proporcionada. Debe revisarse antes de cualquier uso fuera de investigación.
- Los datos de entrenamiento son sintéticos y generados por reglas; el modelo no ha sido validado frente a sesgos del mundo real ni a alucinaciones en dominios abiertos.
- No se documentan soporte de tool calling, agentes, visión ni cuantizaciones oficiales; cualquier integración en producción requeriría validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/twohop-520m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset de registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base (fuente AdamW): https://huggingface.co/OptimizerStudy/adamw_520m_4
- Modelo base (fuente Muon): https://huggingface.co/OptimizerStudy/muon_520m_4
