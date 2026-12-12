# RockTheBoat/dinkelwaffeln-1-64k-bpe-decay

## Resumen

Dinkelwaffeln-1-64k-bpe-decay es un modelo de lenguaje de tipo decoder-only basado en la arquitectura Llama, desarrollado por el usuario RockTheBoat. Con 63.578.624 parámetros totales (de los cuales 30.024.192 están fuera de las capas de embedding), se trata de un modelo pequeno orientado a experimentacion con tokenizacion y comparacion de rendimiento entre polaco, ingles, codigo y matematicas. Su nombre hace referencia a un vocabulario BPE de 65.536 tokens y a una fase de decaimiento de la tasa de aprendizaje.

El modelo no esta pensado como un asistente de produccion, sino como una pieza de investigacion para comparar el impacto de distintas tokenizaciones en el rendimiento multilingue. Segun la model card, el entrenamiento se realizo en dos fases: una primera de 601 actualizaciones con tasa de aprendizaje constante y una segunda (la que da nombre al checkpoint) de 200 actualizaciones con un calendario de decaimiento, partiendo de los pesos finales de la fase anterior y con optimizadores Muon y Adam reiniciados.

La relevancia actual es limitada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con un contexto de entrenamiento de solo 2.048 tokens. Resulta util unicamente como referencia para estudios de tokenizacion o como base para experimentos controlados de entrenamiento a pequena escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 63.578.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Vocabulario | 65.536 tokens (BPE) |
| Parametros fuera de embeddings | 30.024.192 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama, con un vocabulario BPE de 65.536 tokens y una ventana de contexto de entrenamiento de 2.048 tokens. La model card indica que el checkpoint corresponde al "paso 801" de un proceso de entrenamiento dividido en dos etapas. La primera comprendio 601 actualizaciones con tasa de aprendizaje constante; la segunda (la que define este checkpoint) partio de los pesos finales de la anterior con optimizadores Muon y Adam reiniciados.

En la segunda etapa, las primeras 30 actualizaciones incrementaron linealmente la tasa de aprendizaje hasta 0,001, las siguientes 30 la mantuvieron y las ultimas 140 la redujeron segun la funcion `1 − √p` hasta 0,00005. Cada actualizacion proceso 4 millones de bytes, de modo que esta fase anadio 800.000.000 bytes de datos adicionales. La composicion del dataset asigna un 25% de peso a cada una de cuatro categorias: polaco, ingles, codigo y matematicas, con los textos orientados a agentes evaluados por separado. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto autoregresiva en polaco e ingles, con especial enfasis en la comparacion de tokenizacion entre ambos idiomas.
- Procesamiento de codigo y matematicas como dominios de entrenamiento explicitos (25% de peso cada uno).
- Evaluacion controlada de tokenizacion BPE mediante una metrica de bits por byte (BPB) sobre ventanas de validacion.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso; los textos agentivos se mencionan solo como conjunto de evaluacion separado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre tokenizacion multilingue: el modelo permite medir el efecto de un vocabulario BPE de 65.536 tokens en la eficiencia de codificacion de polaco frente a ingles, usando la metrica BPB documentada en la model card.
- Experimentos controlados de calendarios de learning rate: sirve como referencia para reproducir el esquema de calentamiento, meseta y decaimiento `1 − √p` descrito por el autor.
- Reproduccion de estudios de ablacion: al partir de un checkpoint intermedio con pesos conocidos, permite comparar variantes de entrenamiento sin partir de cero.
- Generacion de texto en polaco a pequena escala: util para prototipos academicos donde el contexto corto (2.048 tokens) sea suficiente.
- Benchmarking de infraestructura de inferencia: su tamano reducido (0,3 GB) lo hace adecuado para pruebas de integracion con transformers y text-generation-inference.
- Docencia y divulgacion: como ejemplo didactico de un modelo Llama pequeno con pesos en safetensors y pipeline de generacion de texto.
- Base para fine-tuning ligero: punto de partida para experimentos de ajuste en tareas concretas de polaco o ingles con recursos limitados.

## Benchmarks y rendimiento

La unica metrica publicada es la perdida media en bits por byte (BPB) sobre el conjunto de validacion, con ventanas de hasta 1.024 bytes y paso de 512 bytes, sobre una unica semilla.

| Metrica | Antes del decaimiento | Despues del decaimiento |
|---|---|---|
| BPB medio de validacion | 1,2988 | 1,2222 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los resultados por dominio se enlazan en el repositorio (`eval_results.json`), pero no se reproducen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3 GB en precision de 16 bits para los pesos (63,6 M de parametros), mas el espacio del contexto y del tokenizador; inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dinkelwaffeln-1-64k-bpe-decay | 63,6 M | 2.048 | pl, en | no disponible | Hugging Face |
| Modelos Llama pequenos de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables ni de alternativas equivalentes documentadas en la informacion proporcionada. La comparativa cuantitativa con otros modelos de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Contexto de entrenamiento muy corto (2.048 tokens), insuficiente para tareas de contexto largo o conversaciones multi-turno extensas.
- Solo cubre polaco e ingles; no se documenta soporte de castellano ni de otros idiomas.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue.
- Riesgo de alucinacion elevado por el tamano reducido del modelo y la ausencia de fases de alineacion documentadas (RLHF/DPO no mencionados).
- Evaluacion basada en una unica semilla y una metrica interna (BPB); no hay benchmarks estandar que permitan comparaciones fiables.
- Sesgos no documentados; la composicion del dataset (25% por dominio) no garantiza equilibrio linguistico ni cultural.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/dinkelwaffeln-1-64k-bpe-decay
- Repositorio de comparacion de modelos y codigo de entrenamiento: https://github.com/adamo1139/tokenizer-pl-en-4b
- Resultados de evaluacion por dominio: eval_results.json (referenciado en la model card, dentro del repositorio de Hugging Face)
