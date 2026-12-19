# SutanshuRaj/Kulfi-Gemma4-E4B-ASR

## Resumen

Kulfi-Gemma4-E4B-ASR es un ajuste fino de google/gemma-4-E4B-it orientado a reconocimiento automatico del habla (ASR) en once lenguas indias: hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayalam, odia, punjabi y urdu, ademas de ingles. Lo desarrolla SutanshuRaj como checkpoint de investigacion, con un pipeline de dos fases: un calentamiento supervisado de hasta 2.000 pasos y, a continuacion, aprendizaje por refuerzo con GRPO (900 pasos) cuya recompensa es 1 − min(1, WER). El modelo parte de la arquitectura multimodal image-text-to-text de Gemma 4 y reutiliza su encoder de audio y su tokenizador.

El checkpoint tiene unos 8.000 millones de parametros (7.996.156.490 segun los metadatos del Hub) y un repositorio de 32 GB, porque los pesos se almacenan en coma flotante de 32 bits. Su relevancia es metodologica: forma parte de una comparacion emparejada entre RL y entrenamiento supervisado con el mismo numero de actualizaciones. El autor advierte explicitamente de que el error esta muy por encima del de los mejores reconocedores dedicados a lenguas indias, por lo que no debe tratarse como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text de Gemma 4 (con encoder de audio) |
| Parametros totales | 7.996.156.490 (aprox. 8,0B, incluyendo embeddings) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de generacion en evaluacion: 448 tokens nuevos) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32, aprox. 30 GB) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, or, pa, ur, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (solo pesos y config; sin processor ni tokenizer) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E4B-it, un transformer multimodal de tipo image-text-to-text con capacidad de audio, y se especializa en transcripcion mediante ajuste fino. El entrenamiento consta de dos etapas. La primera es un calentamiento supervisado de hasta 2.000 pasos con tasa de aprendizaje 1e-6 partiendo de los pesos publicados del modelo base, conservando el paso 2.000. La segunda aplica GRPO durante 1.000 pasos con 32 prompts × 8 transcripciones muestreadas por paso, temperatura 1.0, tasa de aprendizaje 1e-6 y una penalizacion KL de 0,01 respecto al modelo de calentamiento; el checkpoint publicado corresponde al paso 900.

La recompensa es 1 − min(1, WER), que se anula si la salida esta vacia, tiene formato de chat, usa el alfabeto equivocado, supera 1,5 veces la longitud de la referencia o contiene un 4-grama repetido. Los datos son exclusivamente corpus publicos de AI4Bharat (IndicVoices y Kathbath, CC BY 4.0), con 4.000 clips por idioma y sin datos propietarios. Como innovacion metodologica, el modelo es el brazo de RL de una comparacion emparejada frente a un control supervisado con el mismo numero de actualizaciones.

## Capacidades

- Transcripcion de voz a texto en once lenguas indias y en ingles.
- Procesamiento de entrada de audio mediante el pipeline automatic-speech-recognition con la clase Gemma4ForConditionalGeneration.
- Generacion de texto condicionada por prompt, lo que permite instrucciones como nombrar el alfabeto requerido.
- Reutilizacion del tokenizador y del extractor de caracteristicas de audio del modelo base google/gemma-4-E4B-it.
- Capacidad multimodal heredada del modelo base (image-text-to-text), no validada en este checkpoint.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Investigacion comparativa de RL frente a supervisado en ASR: el checkpoint permite reproducir la comparacion emparejada con el control supervisado y analizar el efecto de GRPO sobre la tasa de error, incluida la reduccion de repeticiones desbocadas.
- Experimentos academicos sobre recompensas basadas en WER: sirve como punto de partida para estudiar funciones de recompensa alternativas, penalizaciones por alfabeto incorrecto o limites de longitud en generacion.
- Generacion de datos sinteticos de evaluacion: con controles de calidad (n-grama sin repeticion de 12 y verificacion de longitud frente a un segundo reconocedor) puede usarse para preetiquetar clips de IndicVoices o Kathbath en prototipos de investigacion.
- Analisis de errores por alfabeto en hindi: el fallo documentado de escritura en perso-arabe en aproximadamente el 19% de las salidas lo convierte en un caso de estudio util para tecnicas de prompting y postprocesado.
- Prototipado de transcripcion multilingue en entornos de investigacion sin requisitos de latencia ni precision estrictos, aprovechando la cobertura de once lenguas indias con un unico modelo.
- Evaluacion de cuantizacion y despliegue de modelos de 8B multimodales: al publicarse en float32 (aprox. 30 GB), es un banco de pruebas para medir el impacto de cuantizar pesos en tareas de ASR.

## Benchmarks y rendimiento

Error de palabra (%), media sobre enunciados, en Vistaar (81.747 enunciados), decodificacion greedy:

| Modelo | hi | bn | ta | te | mr | gu | kn | ml | or | pa | ur | macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo | 32,18 | 22,15 | 44,18 | 36,98 | 27,60 | 29,49 | 30,08 | 43,67 | 35,94 | 25,83 | 29,56 | 32,52 |
| Control supervisado, mismas actualizaciones | 29,94 | 23,94 | 48,34 | 41,65 | 28,54 | 33,75 | 34,23 | 44,12 | 37,93 | 27,08 | 35,12 | 34,97 |
| Punto de partida (calentamiento) | 34,27 | 23,49 | 48,57 | 42,05 | 28,81 | 34,18 | 32,16 | 43,52 | 37,63 | 26,74 | 31,65 | 34,83 |

- Frente al control supervisado, el error macro es 2,45 puntos menor (intervalo del 95%: 1,90 a 3,09). Aproximadamente la mitad de la ganancia procede de menos repeticiones desbocadas; con el error de cada clip limitado al 100%, la ganancia es de 1,11 puntos.
- Ingles (FLEURS, 647 enunciados): 10,21, frente a 11,65 del punto de partida y 17,64 del control supervisado.
- La hipotesis registrada no se sostuvo: en hindi el error empeora 2,24 puntos respecto al control supervisado (intervalo del 95%: 1,46 a 2,96).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 GB en float32, segun el tamano de los pesos publicados (32 GB de repositorio). En cuantizacion de 8 bits o 4 bits el requisito se reduciria, pero no se han publicado mediciones para este checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen de pesos en float32, el despliegue en precision completa exige GPU de clase centro de datos (A100 40/80 GB, H100).
- GPU de consumo: no se documenta soporte; con cuantizacion agresiva podria ser viable en tarjetas de 24 GB, sin datos que lo confirmen.
- Opciones de despliegue: la model card solo documenta carga con transformers (AutoProcessor y Gemma4ForConditionalGeneration). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta que la decodificacion por lotes en media precision no es completamente repetible: aproximadamente el 1,2% de las salidas cambian entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kulfi-Gemma4-E4B-ASR | aprox. 8,0B | no disponible | WER macro 32,52 en Vistaar; 10,21 en FLEURS ingles | apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (modelo base) | aprox. 8,0B | no disponible | no disponible para ASR en la informacion proporcionada | apache-2.0 | Hugging Face |
| Control supervisado del mismo estudio | aprox. 8,0B | no disponible | WER macro 34,97 en Vistaar; 17,64 en FLEURS ingles | apache-2.0 | no disponible (no publicado como checkpoint independiente en la informacion) |

No se dispone de datos de reconocedores dedicados a lenguas indias en la informacion proporcionada para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El hindi se escribe en el alfabeto equivocado (perso-arabe) en aproximadamente el 19% de las salidas; nombrar el alfabeto en el prompt baja el error en hindi a 21,34, pero no elimina el habito.
- Puede entrar en bucles: algunos clips producen texto repetido con error superior al 100%. Se recomienda decodificar con n-grama sin repeticion de 12 y verificar la longitud frente a un segundo reconocedor.
- La decodificacion por lotes en media precision no es totalmente repetible (aprox. 1,2% de salidas variables entre ejecuciones).
- Solo se publica una semilla; una segunda semilla mostro el mismo patron y fallo la comprobacion en ingles.
- Los pesos estan en float32 (aprox. 30 GB) y el repositorio no incluye processor ni tokenizer: ambos deben cargarse del modelo base.
- El error esta muy por encima del de los mejores reconocedores dedicados a lenguas indias; es un checkpoint de investigacion, no apto para produccion sin validacion adicional.
- La hipotesis registrada del estudio no se sostuvo en hindi, donde el modelo empeora respecto al control supervisado.
- Licencia Apache 2.0, la misma de Gemma 4 E4B; el archivo NOTICE declara que los pesos fueron modificados mediante ajuste fino.
- Los datos de entrenamiento (IndicVoices y Kathbath, AI4Bharat) estan bajo CC BY 4.0, con obligaciones de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Kulfi-Gemma4-E4B-ASR
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- IndicVoices (AI4Bharat, CC BY 4.0): no disponible (sin URL en la informacion proporcionada)
- Kathbath (AI4Bharat, CC BY 4.0): no disponible (sin URL en la informacion proporcionada)
- Vistaar (conjunto de evaluacion): no disponible (sin URL en la informacion proporcionada)
- FLEURS (conjunto de evaluacion): no disponible (sin URL en la informacion proporcionada)
