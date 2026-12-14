# sandeep123/grpo-qwen3-4b-nonthinking-entropy-2048-20260918

## Resumen

El modelo `grpo-qwen3-4b-nonthinking-entropy-2048-20260918` es un adaptador LoRA publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un conjunto de pesos PEFT (adaptadores de bajo rango) entrenados mediante aprendizaje por refuerzo con el algoritmo GRPO (Group Relative Policy Optimization) sobre un conjunto de 2.048 problemas matematicos. El objetivo del experimento es estudiar la estabilidad del entrenamiento incorporando una regularizacion de entropia muestreada condicionada por ventaja positiva.

El adaptador se entrena con el modo de razonamiento desactivado de forma explicita (etiquetas think deshabilitadas en la plantilla de chat), con un presupuesto de 4 epocas, 128 actualizaciones de optimizador planificadas y una ventana maxima de 8.192 tokens por prompt mas respuesta. La relevancia actual reside en que documenta de forma exhaustiva la receta de RL (coeficiente de entropia 0,01, KL 0,01, LoRA rango 16, alpha 32) y publica cada checkpoint intermedio con metadatos y manifiestos SHA256, lo que facilita la reproducibilidad.

El repositorio ocupa 23 GB e incluye todos los adaptadores de actualizacion de optimizador publicados, incluido el de actualizacion cero (adaptador inicial sin entrenar). No se declara licencia, idiomas soportados ni resultados de evaluacion, y el autor indica explicitamente que no se formula ninguna afirmacion de superioridad sobre otros metodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; el adaptador en si es de bajo rango, r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (limite de prompt mas respuesta durante el entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), configuracion de adaptador, tokenizer y plantilla de chat |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554) |
| Rango LoRA / alpha | r=16 / alpha=32, dropout 0, sin bias |
| Modulos adaptados | q, k, v, o, gate, up, down |
| Modo de razonamiento | Desactivado explicitamente (enable_thinking=False) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Qwen3 en su variante Instruct-2507 de 4.000 millones de parametros. El entrenamiento utiliza GRPO con una regularizacion de entropia muestreada condicionada por ventaja positiva: la funcion de perdida de entropia se define como `h_t = -exp(logp_t - stopgrad(logp_t)) * logp_t` y se agrega sobre las respuestas elegibles cuyo advantage original de resultado es positivo. El coeficiente de entropia es 0,01 y la normalizacion se realiza sobre el total global de tokens generados elegibles. El estimador es un surrogate sobre tokens muestreados, no la entropia completa del vocabulario.

La recompensa de resultado es binaria (respuesta correcta o incorrecta), con estandarizacion de grupo mediante desviacion estandar muestral mas 1e-6. Se usa un presupuesto fijo de rollouts: lote global de 64 preguntas con 8 rollouts cada una (512 respuestas por actualizacion), lo que da 32 actualizaciones por epoca y 128 planificadas en 4 epocas, con semilla 42. La tasa de aprendizaje maxima es 2e-5 con 10 actualizaciones de warmup lineal (la actualizacion 1 usa 2e-6 y la 10 alcanza 2e-5) seguida de tasa constante. Se aplica una penalizacion KL de 0,01 con el estimador k3 sobre tokens muestreados respecto a la politica base congelada. El credito de diversidad STRIDE esta inactivo y no se usa recompensa de formato. El autor advierte que el codigo publicado usa el logprob actual detachado y la puerta de ventaja positiva, mientras que la ecuacion del paper usa el denominador de la politica antigua y la puerta de correccion.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos, especialidad declarada del adaptador.
- Razonamiento en modo no-thinking: el entrenamiento fuerza `enable_thinking=False`, por lo que el adaptador esta optimizado para respuestas directas sin cadena de pensamiento explicita.
- Aprendizaje por refuerzo sobre respuestas verificables: el adaptador se entrena con recompensa binaria de correccion de respuesta final.
- Compatibilidad con el ecosistema PEFT: se puede cargar con `PeftModel.from_pretrained` sobre el base fijado y tambien permite continuar el entrenamiento con `is_trainable=True`.
- Soporte de plantilla de chat y tokenizer del modelo base Qwen3, incluidos en cada carpeta de checkpoint.
- Capacidades del modelo base (tool calling, agentes, multilingue) no verificadas para este adaptador concreto; no disponible en la informacion.

## Casos de uso

- Investigacion en RL para matematicas: el adaptador sirve como baseline reproducible de GRPO con regularizacion de entropia para comparar recetas de entrenamiento sobre el mismo split de 2.048 preguntas.
- Evaluacion de estabilidad del entrenamiento: los checkpoints intermedios con metadatos de tasa de aprendizaje, KL y semilla permiten estudiar la evolucion del aprendizaje y detectar divergencias.
- Reproduccion de experimentos: cada checkpoint tiene un commit inmutable en el Hub y un manifiesto SHA256, lo que permite fijar revisiones exactas en pipelines de evaluacion.
- Fine-tuning posterior: al ser un adaptador PEFT con `is_trainable=True`, se puede continuar el entrenamiento sobre dominios matematicos especificos partiendo de un adaptador ya ajustado.
- Generacion de soluciones matematicas directas: adecuado para escenarios donde se requiere respuesta sin cadena de pensamiento visible, reduciendo tokens de salida frente al modo thinking.
- Estudio de la interaccion entre KL y entropia: util para investigadores que analizan como el coeficiente de entropia 0,01 y el KL 0,01 afectan a la exploracion y al colapso de politica.
- Base para comparativas de metodos RL: al declararse como baseline GRPO separado de STRIDE, sirve como referencia en estudios comparativos de algoritmos de refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se realiza ninguna afirmacion de evaluacion ni de superioridad.

## Requisitos de hardware

- El adaptador LoRA en si es ligero (rango 16 sobre proyecciones q/k/v/o y gate/up/down), pero requiere cargar el modelo base Qwen3-4B-Instruct-2507 en bfloat16, lo que supone aproximadamente 8 GB de VRAM solo para los pesos base.
- VRAM estimada para inferencia: en torno a 9-10 GB en bfloat16 (base mas adaptador y cache KV); con cuantizacion del base a 8 bits o 4 bits podria reducirse, aunque no se documentan cuantizaciones del adaptador.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en bfloat16, y en tarjetas de 8 GB si se cuantiza el base.
- Opciones de despliegue: transformers con PEFT (receta oficial de la model card), vLLM y TGI si se fusiona el adaptador con el base; llama.cpp/Ollama requeririan conversion a GGUF tras fusionar los pesos.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-qwen3-4b-nonthinking-entropy-2048 (este) | Adaptador LoRA sobre base 4B | 8.192 tokens (entrenamiento) | Adaptador PEFT + GRPO | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la informacion | Modelo completo instruct | No disponible en la informacion | Hugging Face |
| Alternativas de RL sobre matematicas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con otros adaptadores o modelos de la misma categoria.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita hasta que el autor la defina.
- El autor no publica evaluacion alguna; no hay evidencia de mejora frente al modelo base ni frente a otros metodos.
- El entrenamiento esta planificado para 4 epocas y 128 actualizaciones; la model card advierte que la finalizacion se determina por las entradas reales de `checkpoint_index.json`, no por lo planificado.
- El adaptador esta entrenado exclusivamente en modo no-thinking; usarlo con `enable_thinking=True` puede degradar el comportamiento esperado.
- El conjunto de entrenamiento se limita a 2.048 preguntas matematicas, lo que reduce la generalizacion fuera de ese dominio.
- Riesgo de alucinacion y de pasos intermedios incorrectos: el autor senala que una respuesta final correcta no verifica cada paso de la demostracion.
- El estimador de entropia es un surrogate sobre tokens muestreados, no la entropia completa del vocabulario, y el KL k3 no garantiza un gradiente exacto de KL inversa.
- El codigo publicado difiere de la ecuacion del paper en el denominador y la puerta de elegibilidad, lo que puede afectar a la reproducibilidad exacta.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado para este adaptador.
- El repositorio ocupa 23 GB e incluye todos los checkpoints, lo que exige descargar solo la carpeta del checkpoint deseado mediante `allow_patterns`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandeep123/grpo-qwen3-4b-nonthinking-entropy-2048-20260918
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del autor del codigo de referencia: https://github.com/nigelyaoj/R1_zero_Div
- Commit del codigo del autor: a381e1e5379bd58e6679dc1c8715a808930031db
