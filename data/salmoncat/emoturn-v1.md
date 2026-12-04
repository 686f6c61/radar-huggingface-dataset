# Salmoncat/emoturn-v1

## Resumen

Emoturn V1 es un modelo de comportamiento conversacional de pequeno tamano desarrollado por Salmoncat. No genera texto ni clasifica emociones del usuario: su funcion es predecir, dado un prefijo de conversacion, la postura conductual que deberia adoptar un asistente en su siguiente respuesta a lo largo de ocho dimensiones continuas (calidez, empatia, curiosidad, creatividad, rigor, franqueza, asertividad y cautela), ademas de tres senales auxiliares de confianza, probabilidad de cambio e intensidad objetivo.

El modelo se construye sobre un encoder XLM-RoBERTa-base congelado de 12 capas, seguido de un pooling con media ponderada por mascara de atencion y una GRUCell de 256 dimensiones que procesa los turnos de forma secuencial. Es, por tanto, un modelo recurrente sobre representaciones de un transformer, bilingue ingles-chino, con contexto truncado a 192 tokens por turno y un total de parametros dominado por los aproximadamente 278 millones del encoder XLM-R.

Su relevancia actual es la de artefacto de investigacion reproducible: hace explicita e inspeccionable una decision que la mayoria de sistemas de dialogo deja implicita (como responder, no solo que responder) y sirve como senal reutilizable para prompting consciente del comportamiento, steering de activaciones, seleccion dinamica de adaptadores y control de estilo multi-turno. El propio autor advierte que este checkpoint no supera la linea base de media constante en MAE global, por lo que debe tratarse como punto de partida y no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder XLM-RoBERTa-base congelado + pooling por media de atencion + GRUCell (estado de 256 dim.) + cabezas de estado, compuerta, confianza e intensidad |
| Parametros totales | no disponible (dominado por los ~278 M del encoder XLM-R base; el resto son capas GRU y cabezas de salida) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens por turno; procesamiento secuencial multi-turno via estado recurrente |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `state_dict` PyTorch; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y `checkpoints/emotion_model_best.pt` (state_dict estricto de PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente compacta. Un encoder `FacebookAI/xlm-roberta-base` de 12 capas y congelado lee el prefijo de conversacion; un pooling por media ponderada con la mascara de atencion produce un vector contextual por turno de usuario; una `GRUCell` con estado oculto de 256 dimensiones procesa los turnos de forma secuencial, de modo que el comportamiento se modela de forma recurrente y no como clasificaciones independientes por turno. Sobre el estado recurrente se montan cuatro cabezas: estado conductual (ocho dimensiones continuas), compuerta (probabilidad de cambio respecto al turno anterior), confianza e intensidad objetivo.

El entrenamiento usa etiquetas derivadas del dataset de preferencias bilingue `llamafactory/DPO-En-Zh-20k`, con aproximadamente 11,9 mil turnos en chino e ingles anotados por dos LLM anotadores y validados solo por consistencia de esquema y rango. Son etiquetas debiles, no anotaciones humanas gold. Los splits de entrenamiento, validacion y test se agruparon por conversacion para reducir la fuga de informacion entre turnos. La configuracion es de cinco epocas con AdamW, learning rate `2e-4`, weight decay `0.01`, batch de dos rutas y hasta 192 tokens por turno. La funcion de perdida combina Smooth L1 sobre el estado, BCE sobre la compuerta, MSE sobre confianza e intensidad y una penalizacion de suavidad entre turnos consecutivos; el checkpoint se selecciona por perdida de validacion. El repositorio incluye ademas un adaptador QLoRA companion (`quality_sft_adapter`) sobre `Qwen/Qwen3.5-4B`, entrenado como smoke run de SFT de calidad sobre las respuestas `chosen`, que no forma parte de la arquitectura conductual ni esta condicionado por el estado de ocho dimensiones.

## Capacidades

- Prediccion de postura conductual del asistente en ocho dimensiones continuas: `warmth`, `empathy`, `curiosity`, `creativity`, `rigor`, `directness`, `assertiveness` y `caution`.
- Prediccion de senales auxiliares: `confidence`, `change_probability` (si el comportamiento debe cambiar respecto al turno previo) y `target_intensity`.
- Modelado multi-turno mediante estado recurrente, no clasificacion aislada por turno.
- Soporte bilingue ingles-chino a nivel de encoder (XLM-R).
- Independencia del modelo generador: puede usarse junto a distintos LLM como senal externa.
- Integracion probada con dos stacks de generacion: Qwen3.5-4B con adaptador QLoRA en CUDA y un Qwen3-8B GGUF local servido con Ollama en CPU.
- No soporta tool calling, function calling, agentes, vision, audio ni modos de razonamiento; no es un modelo generativo.

## Casos de uso

- Investigacion en prompting consciente del comportamiento: usar las ocho dimensiones como entrada a un prompt constructor que ajuste el tono del LLM generador turno a turno, aprovechando que el modelo es independiente del generador.
- Steering de activaciones en LLM: emplear el vector de estado conductual como senal para modular intervenciones sobre activaciones internas del modelo generador en experimentos de interpretabilidad.
- Seleccion dinamica de adaptadores: mapear el estado predicho (por ejemplo, alta `rigor` y baja `creativity`) a un adaptador LoRA concreto en un pipeline de generacion, usando `change_probability` para decidir cuando conmutar.
- Control de estilo multi-turno en evaluacion: registrar la evolucion de las dimensiones a lo largo de una conversacion para auditar si el asistente mantiene coherencia de estilo o deriva, gracias al estado recurrente de 256 dimensiones.
- Evaluacion con humano en el bucle: presentar al anotador el estado conductual predicho junto a la respuesta generada para comparar la postura esperada con la observada, en estudios de calidad de asistentes.
- Baseline reproducible para investigación: servir como referencia minima y reproducible (entrenamiento en cinco epocas, encoder congelado) contra la que medir modelos conductuales mas grandes o con etiquetas humanas.
- Filtrado y analisis de datasets de dialogo: anotar turnos de un corpus bilingue con las ocho dimensiones para estudiar la distribucion de posturas y seleccionar subconjuntos con un perfil conductual concreto.

## Benchmarks y rendimiento

Resultados en test retenido sobre datos con etiquetas debiles, segun la model card:

| Metrica | Valor |
|---|---:|
| MAE global del estado | 0,1767 |
| MAE de la linea base constante | 0,1205 |

MAE por dimension:

| Dimension | MAE |
|---|---:|
| `warmth` | 0,1225 |
| `empathy` | 0,0706 |
| `curiosity` | 0,1174 |
| `creativity` | 0,1679 |
| `rigor` | 0,2569 |
| `directness` | 0,2844 |
| `assertiveness` | 0,2304 |
| `caution` | 0,1633 |

El autor senala explicitamente que el modelo no supera la linea base de media constante en el MAE global, que las predicciones tienden a contraerse hacia el centro del rango y que `directness`, `assertiveness` y `rigor` son las dimensiones mas debiles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio ocupa 1,2 GB e incluye el encoder congelado y el adaptador companion. La inferencia del modelo conductual cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no se requieren GPU de datacenter; una RTX 3060, RTX 4060 o superior es suficiente. En CPU la inferencia es viable dado el tamano del encoder y el estado recurrente de 256 dimensiones.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien en CPU.
- Opciones de despliegue: carga directa del `state_dict` en PyTorch (`checkpoints/emotion_model_best.pt`) con el tokenizador XLM-R incluido; el adaptador companion QLoRA se sirve con el stack de Qwen3.5-4B. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para el modelo conductual, ya que no es un modelo generativo. El backend Qwen3-8B GGUF via Ollama se uso solo como generador de prueba.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de prediccion de postura conductual multi-turno sobre encoder congelado. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emoturn V1 (Salmoncat) | ~278 M (encoder XLM-R) + GRU 256 | 192 tokens/turno, multi-turno recurrente | Prediccion de 8 dimensiones conductuales + 3 senales auxiliares | Apache 2.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | ~278 M | 512 tokens | Representaciones multilingues (encoder base) | MIT | Hugging Face |
| Clasificadores de emocion basados en XLM-R | ~278 M tipicamente | 512 tokens | Clasificacion de emocion del usuario (no del asistente) | variable | Hugging Face |

La diferencia clave frente a clasificadores de emocion es conceptual: Emoturn estima como debe comportarse el asistente, no como se siente el usuario. No se dispone de datos de rendimiento de alternativas directas para una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo no supera la linea base de media constante en MAE global (0,1767 frente a 0,1205); las predicciones se contraen hacia el centro del rango.
- Las dimensiones `directness`, `assertiveness` y `rigor` presentan el peor rendimiento (MAE de 0,2844, 0,2304 y 0,2569 respectivamente).
- Las etiquetas de entrenamiento son debiles, generadas por dos LLM anotadores sin validacion humana gold, lo que limita la fiabilidad de las metricas.
- Solo cubre ingles y chino; no hay soporte documentado para otros idiomas.
- Contexto truncado a 192 tokens por turno, insuficiente para turnos largos o documentos extensos.
- No clasifica emociones del usuario, no infiere personalidad ni diagnostica salud mental; un uso en ese sentido seria incorrecto.
- El adaptador QLoRA companion no esta condicionado por el estado conductual y no debe presentarse como sistema de control hibrido completo.
- Las pruebas de integracion con Qwen solo validan que la inferencia de estado y la generacion funcionan juntas; no demuestran que Emoturn mejore la calidad de la generacion.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigacion del checkpoint (rendimiento por debajo de la linea base) desaconseja su uso en produccion sin validacion adicional.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de predicciones poco calibradas por la contraccion hacia la media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Salmoncat/emoturn-v1
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/llamafactory/DPO-En-Zh-20k
- Modelo generador companion (adaptador QLoRA): https://huggingface.co/Qwen/Qwen3.5-4B
