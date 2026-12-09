# Sentovara/qwen2.5-7b-first-time-player

## Resumen

Qwen2.5-7B First Time Player es un ajuste fino de Qwen/Qwen2.5-7B-Instruct publicado por Sentovara dentro de su "Mission 006". El modelo ha sido entrenado mediante aprendizaje por refuerzo (double Q-learning) para jugar a diez pequenos juegos de texto que nunca habia visto, aprendiendo unicamente a partir de la pantalla, los botones disponibles y la variacion de la puntuacion. No se le proporcionaron reglas ni ejemplos supervisados.

Tecnicamente se trata de un LoRA de rango 16 aplicado sobre las proyecciones q, k, v y o del modelo base (unos 10 millones de parametros, aproximadamente el 0,1% del total), que posteriormente se fusiono en los pesos, de modo que el artefacto publicado es un unico modelo estandar de 7.615.616.512 parametros en formato safetensors. No incorpora adaptadores separados ni requiere cargas adicionales.

Su relevancia es experimental: demuestra que un LLM instruct de 7B puede adquirir habilidades de decision secuencial mediante RL ligero con un presupuesto de computo modesto (una sola NVIDIA A10G y unas 4,3 horas por ejecucion completa de los diez juegos), y sirve como banco de pruebas para estudiar aprendizaje continuo y olvido catastrofico. No esta pensado como chatbot ni como modelo de proposito general, sino como puntuador de botones en entornos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el modelo base admite cuantizaciones habituales tipo GGUF/AWQ, pero no se documentan para este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct en bf16 y se modifica mediante un LoRA de rango 16 sobre las proyecciones q, k, v y o, con aproximadamente 10 millones de parametros entrenables. La regla de aprendizaje es double Q-learning: la salida del propio modelo para cada numero de boton (1, 2, 3...) se interpreta como el valor esperado de esa accion en el estado actual. El entrenamiento se realizo con 4.000 movimientos por juego, ejecutando 16 copias en paralelo sobre layouts nuevos en cada ronda, con una politica de exploracion que decae desde seleccion completamente aleatoria hasta 1 movimiento aleatorio de cada 20 hacia el movimiento 900.

Se empleo replay buffer con mezcla al 50% de movimientos del juego actual y de juegos anteriores para mitigar el olvido catastrofico. Los pesos publicados corresponden a una copia promediada (Polyak averaging) mantenida durante el entrenamiento, con cada actualizacion desplazando la copia un 1% hacia los pesos actuales. Hiperparametros: learning rate 1e-4, factor de descuento 0,95, batch de 32, sincronizacion de la red target cada 25 actualizaciones. Todo el ciclo de diez juegos se ejecuto en una unica NVIDIA A10G (AWS ml.g5.2xlarge).

## Capacidades

- Seleccion de acciones en juegos de texto: dado un estado descrito en lenguaje natural y una lista de botones, devuelve el indice del boton con mayor valor estimado.
- Aprendizaje por refuerzo sobre la marcha: el modelo fue entrenado con Q-learning, no con supervision directa.
- Razonamiento implicito sobre pantallas de texto: en juegos como Parcel, donde leer las palabras de la pantalla aporta informacion, el modelo alcanza puntuaciones de 87 a 106 frente a 37 del enfoque alternativo.
- Retencion tras aprendizaje secuencial: conserva gran parte del rendimiento en juegos aprendidos antes (Parcel 107, Pressure 103, Ledger 89, Weave 40 tras completar los diez).
- No soporta tool calling ni function calling de forma nativa para este uso.
- No esta documentado soporte de agentes multi-paso ni modo thinking.
- Capacidades multilingues: no evaluadas tras el ajuste.
- Capacidad conversacional general: no evaluada tras el entrenamiento y podria haberse degradado.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con LLM: sirve como referencia reproducible para estudiar Q-learning sobre modelos de lenguaje, con hiperparametros y resultados documentados.
- Estudio de olvido catastrofico: el modelo permite analizar como se degrada el rendimiento en tareas previas al aprender tareas nuevas de forma secuencial, con metricas por juego.
- Benchmark de agentes en entornos de texto: util como baseline para comparar metodos de RL, replay buffers o tecnicas de consolidacion de pesos.
- Prototipado de politicas de decision: el codigo de inferencia incluido (lectura de logits sobre los tokens de digito) permite integrar el modelo como funcion de politica en pipelines propios.
- Evaluacion de eficiencia de LoRA: con solo ~10M parametros entrenables y una A10G, es un caso practico para medir el coste de adaptar un modelo de 7B a una tarea nueva.
- Docencia y divulgacion: ejemplo didactico de como un LLM instruct puede reconvertirse en agente de decision secuencial sin reentrenamiento completo.

## Benchmarks y rendimiento

Resultados publicados por el autor: puntuacion media por ronda sobre 50 layouts de test no vistos, con 60 movimientos por ronda.

| Juego | Modelo base (sin entrenar) | Este modelo |
|---|---|---|
| Cargo | 0,1 | 0,0 |
| Shelter | −35,4 | −13,0 |
| Crossing | −3,2 | −0,7 |
| Weave | −7,2 | 46,2 |
| Pulse | −54,5 | 50,4 |
| Echo | 11,2 | 7,8 |
| Pressure | −7,0 | 101,3 |
| Parcel | −17,2 | 105,6 |
| Ledger | 7,5 | 89,1 |
| Tether | −21,2 | 4,2 |
| Media | −12,7 | 39,1 |

Comparativas internas del autor: media de 39,1 para este checkpoint (run "seed 1"), frente a 34,3 de media en cuatro ejecuciones del mismo metodo, 28,3 del enfoque "modelo congelado + pequeno aprendiz", 13,5 del aprendiz desde cero y −5,4 de pulsar botones al azar. Con presupuesto igualado de 2.000 movimientos, este metodo practicamente empata con el enfoque de modelo congelado (29,4 frente a 28,3 en tres semillas emparejadas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, alrededor de 15,2 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits cabria en GPUs de 24 GB, y en 4 bits en GPUs de 16 GB (estimaciones no confirmadas por el autor para este checkpoint).
- GPU recomendadas: NVIDIA A10G (usada en entrenamiento), A100 40/80 GB, H100 para mayor throughput; RTX 4090 (24 GB) suficiente en bf16 para inferencia con batch pequeno.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 en bf16 con margen ajustado; en RTX 4080/4070 Ti Super (16 GB) requeriria cuantizacion.
- Opciones de despliegue: transformers (metodo documentado por el autor), vLLM, TGI (tag text-generation-inference y endpoints_compatible), llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles. El autor reporta unas 4,3 horas por ejecucion de entrenamiento de diez juegos en una A10G, dato de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B First Time Player | 7,6B | no disponible | RL (double Q-learning) sobre juegos de texto | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | no disponible en la informacion proporcionada | Instruct generalista | Apache-2.0 | Hugging Face |
| Aprendiz desde cero (mismo paper) | no disponible | no aplica | RL tabular/pequeno | no disponible | no disponible |
| Modelo congelado + pequeno aprendiz | 7,6B + aprendiz | no aplica | RL con cabeza auxiliar | no disponible | no disponible |

No se dispone de comparaciones con otros modelos publicos de la misma categoria (LLM ajustados por RL para juegos de texto) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en diez juegos de texto creados para esta mision; no es un jugador general y su transferencia a otros juegos no se ha probado.
- Es un unico checkpoint de una unica ejecucion; las puntuaciones varian entre ejecuciones (medias de 31 a 39).
- Algunos juegos siguen siendo dificiles: en Cargo obtiene aproximadamente 0, igual que todos los enfoques probados.
- Con el mismo presupuesto de practica que enfoques anteriores no supera globalmente a estos; solo aventaja con mas entrenamiento.
- La capacidad conversacional general no se evaluo tras el ajuste y puede haberse degradado.
- Riesgo de alucinacion: el modelo esta disenado para puntuar botones, no para generar texto libre; el autor advierte que la generacion libre es menos fiable que la lectura de logits.
- Sesgos: no documentados en la informacion proporcionada; al derivar de Qwen2.5-7B-Instruct hereda los sesgos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no esta validado para produccion fuera del dominio de los juegos de la mision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/qwen2.5-7b-first-time-player
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Sitio del autor: https://sentovara.com
