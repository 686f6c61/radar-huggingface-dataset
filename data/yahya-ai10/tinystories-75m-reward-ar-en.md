# yahya-ai10/tinystories-75m-reward-ar-en

## Resumen

`tinystories-75m-reward-ar-en` es un modelo de recompensa (reward model) para respuestas de chat en arabe e ingles, desarrollado por Yahya Majrashi (usuario `yahya-ai10`) en el marco del Diploma de Data Science e IA de Tuwaiq Academy. Recibe una pregunta y una respuesta y devuelve una puntuacion escalar: cuanto mayor es el valor, mayor es la preferencia del modelo por esa respuesta. Es el tercer paso de una familia de modelos de 75 millones de parametros construida sobre un TinyStories Llama preentrenado, tras el ajuste supervisado (`tinystories-75m-sft-ar-en`).

El modelo es relevante como pieza didactica: reproduce el pipeline completo de alineacion (preentrenamiento, SFT, reward model, RLHF y DPO) en un tamano que cabe en una GPU de consumo y que puede entrenarse en una Tesla T4 de Google Colab. El propio autor advierte de que se trata de un proyecto de aprendizaje y que las puntuaciones no son una medida fiable de la calidad de las respuestas. La arquitectura es un decoder estilo Llama de 24 capas, tamano oculto 512, 8 cabezas de atencion (4 cabezas clave/valor) y contexto de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (RoPE, SwiGLU, GQA con 8 cabezas de atencion y 4 de clave/valor) |
| Parametros totales | 74.999.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, cuantizacion GGUF no confirmada) |
| Idiomas soportados | ar, en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Vocabulario | 8.194 tokens (8.192 del modelo base mas `<|user|>` y `<|assistant|>`) |
| Tarea (pipeline) | text-classification (regresion escalar con una salida) |
| Modelo base | yahya-ai10/tinystories-75m-sft-ar-en |
| Tamano del repositorio | 0,3 GB |
| Librerias y compatibilidad | transformers (probado con 4.46.3), text-embeddings-inference, endpoints-compatible |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de `tinystories-75m-sft-ar-en`, un decoder estilo Llama con 24 capas, dimension oculta 512, 8 cabezas de atencion con 4 cabezas clave/valor (atencion de consulta agrupada), RoPE, activacion SwiGLU y ventana de 512 tokens. Sobre ese backbone se anade una cabeza de puntuacion de una unica salida, lo que convierte la generacion de texto en una tarea de clasificacion/regresion via `AutoModelForSequenceClassification`. El preentrenamiento original se hizo sobre TinyStories (cuentos infantiles en ingles) y solo se consumio aproximadamente el 2,6 % del presupuesto de tokens previsto, segun indica el autor.

El entrenamiento de recompensa usa datos construidos a partir de `CohereLabs/aya_dataset`: 5.817 pares de entrenamiento y 299 de validacion. En cada par, la respuesta preferida es la humana y la rechazada se genera con reglas, en proporciones iguales: respuesta fuera de tema (la respuesta a otra pregunta en el mismo idioma), respuesta en el idioma equivocado y respuesta degenerada (respuesta recortada a un tercio con las ultimas palabras repetidas). Se trata, por tanto, de preferencias sinteticas y no de rankings humanos.

La funcion de perdida es Bradley-Terry: `-log sigmoid(score_preferida - score_rechazada)`. La configuracion fue de 1 epoca, batch size de 2 pares, tasa de aprendizaje 3e-5 con scheduler coseno y un 5 % de calentamiento, semilla 42, sobre una Tesla T4 en Google Colab.

## Capacidades

- Puntuacion de respuestas de chat en arabe e ingles: devuelve un unico valor escalar por par (pregunta, respuesta).
- Discriminacion de idioma: aprende a penalizar respuestas escritas en el idioma equivocado (98,0 % de acierto en validacion).
- Deteccion de degeneracion y repeticion: aprende a penalizar respuestas truncadas o repetitivas (97,0 % de acierto en validacion).
- Integracion con plantillas de chat mediante `apply_chat_template`, con roles `user` y `assistant` y los tokens especiales `<|user|>` y `<|assistant|>`.
- Uso como componente de entrenamiento RLHF o DPO en pipelines de alineacion.
- Compatible con `AutoModelForSequenceClassification` de `transformers` y con infraestructura de text-embeddings-inference.
- No dispone de generacion de texto libre como funcion principal, ni de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de respuestas en un pipeline de RLHF o DPO: el modelo puede actuar como recompensa escalar para ordenar candidatos generados por un LM de tamano reducido, dado que la puntuacion solo es comparable entre respuestas a la misma pregunta.
- Prototipado académico de alineacion: permite reproducir el ciclo completo SFT -> reward model -> RLHF/DPO en una T4 o en una RTX de gama media, con fines de aprendizaje y docencia.
- Deteccion de respuestas en el idioma incorrecto: al alcanzar un 98,0 % de acierto en la validacion sobre el tipo "wrong language", puede usarse como filtro automatico para descartar respuestas de un chatbot que cambian de arabe a ingles o viceversa.
- Deteccion de texto degenerado o repetitivo: con un 97,0 % en validacion sobre respuestas truncadas y repetidas, sirve como heuristica aprendida para descartar salidas corruptas antes de mostrarlas al usuario.
- Investigacion sobre preferencias sinteticas frente a preferencias humanas: el modelo y su model card documentan de forma explicita como unas preferencias generadas por reglas producen un modelo que tambien explota atajos, lo que lo convierte en un estudio de caso reproducible.
- Evaluacion comparativa de checkpoints de SFT: al comparar puntuaciones del reward model entre distintas versiones de un modelo generador para las mismas preguntas, se puede observar que variante se acerca mas a las preferencias codificadas, siempre con cautela por los sesgos documentados.
- Pruebas de integracion en entornos de endpoints compatibles: su compatibilidad declarada con text-embeddings-inference y endpoints permite validar flujos de servicio antes de pasar a modelos de mayor escala.

## Benchmarks y rendimiento

Metrica del autor: frecuencia con la que el modelo puntua la respuesta preferida por encima de la rechazada, sobre los 299 pares de validacion.

| Tipo de respuesta rechazada | Antes del entrenamiento | Despues del entrenamiento |
|---|---:|---:|
| Fuera de tema | 51,5 % | 53,5 % |
| Idioma incorrecto | 66,0 % | 98,0 % |
| Degenerada | 84,0 % | 97,0 % |
| Total | 67,2 % | 82,9 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El autor indica ademas que seis prompts manuales no constituyen un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 0,3 GB para 75 millones de parametros; en bf16/fp16, aproximadamente 0,15 GB, mas el overhead del runtime.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 en Google Colab. Cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia, incluida una T4, una RTX 2060 o superiores.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.), incluso en cuantizacion de 8 o 4 bits si se convierte a GGUF.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` y endpoints compatibles segun los tags del repositorio. La model card no documenta despliegue en vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el contexto de 512 tokens y el tamano de 75 millones de parametros implican costes bajos por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| tinystories-75m-reward-ar-en | 75 millones | 512 tokens | Reward model (ar/en) | no disponible | Publicado |
| tinystories-75m-sft-ar-en | 75 millones | 512 tokens | Chat SFT (ar/en) | no disponible | Publicado (modelo base) |
| tinystories-75m-rlhf-ar-en | 75 millones | 512 tokens | RLHF (ar/en) | no disponible | Publicado |
| tinystories-75m-dpo-ar-en | 75 millones | 512 tokens | DPO (ar/en) | no disponible | Publicado |
| Modelos de recompensa de mayor escala | no disponible | no disponible | Reward model generalista | no disponible | no disponible |

No se dispone de datos publicados de rendimiento que permitan comparar estas variantes en benchmarks estandar; la unica comparacion documentada es la de la propia model card entre la version base SFT y la version de recompensa.

## Limitaciones y advertencias

- Proyecto de aprendizaje: el autor advierte expresamente de que las puntuaciones no son una medida fiable de la calidad de las respuestas.
- Sesgo documentado hacia respuestas vacias o no informativas: en una comprobacion manual con seis prompts, la palabra "Yes" obtuvo mayor puntuacion que la respuesta generada por el modelo SFT en cinco de los seis casos (por ejemplo, 5,30 frente a 3,54 en la pregunta por la capital de Arabia Saudi, y 6,06 frente a 0,07 en la version en arabe).
- Razonamiento sobre relevancia casi aleatorio: con un 53,5 % de acierto en la deteccion de respuestas fuera de tema, el modelo esta practicamente a nivel de azar en esa dimension.
- Preferencias sinteticas: los pares de entrenamiento se construyen con reglas y no con anotaciones humanas, por lo que el modelo aprende los atajos artificiales correspondientes.
- Modelo base muy limitado: se entreno durante solo el 2,6 % del presupuesto de tokens previsto y unicamente con cuentos infantiles en ingles.
- Tokenizacion desfavorable para el arabe: el tokenizador se ajusto sobre ingles y fragmenta el texto arabe en muchos subtokens pequenos, lo que penaliza la representacion del idioma.
- Contexto corto: 512 tokens, insuficiente para conversaciones o documentos largos.
- Uso desplazado: el modelo RLHF de la misma familia "aprendio a explotar exactamente este" sesgo, segun el autor.
- Comparabilidad: las puntuaciones solo son comparables entre respuestas a la misma pregunta.
- Licencia no declarada en la informacion disponible: debe confirmarse antes de cualquier uso comercial.
- La comprobacion manual con seis prompts no sustituye a una evaluacion sistematica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yahya-ai10/tinystories-75m-reward-ar-en
- Modelo base (SFT): https://huggingface.co/yahya-ai10/tinystories-75m-sft-ar-en
- Preentrenamiento: https://huggingface.co/yahya-ai10/tinystories-75m-llama
- Modelo RLHF de la familia: https://huggingface.co/yahya-ai10/tinystories-75m-rlhf-ar-en
- Modelo DPO de la familia: https://huggingface.co/yahya-ai10/tinystories-75m-dpo-ar-en
- Dataset utilizado: https://huggingface.co/datasets/CohereLabs/aya_dataset
