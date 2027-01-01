# Shrijanagain/Speed-2-Decider-M6

## Resumen

Speed 2 Decider M6 es un modelo de generacion de texto de arquitectura personalizada (custom architecture, codigo remoto `speed2`) publicado por el autor Shrijanagain en Hugging Face bajo licencia Apache 2.0. Con 880.507.392 parametros totales, esta disenado especificamente como modelo de decision: en lugar de generar texto libre, puntua opciones candidatas mediante log-probabilidades de secuencia y las convierte en probabilidades calibradas mediante softmax, orientado a tareas de "typed decisions" (decisiones tipadas).

El entrenamiento indicado en la model card combina un backbone Speed-2 con destilacion tipo teacher (lemon-teacher) mediante divergencia KL durante 1 epoca, seguido de un pulido de 3 epocas con "gold dist-match polish". El resultado reportado en el conjunto de test oficial de LocalLLaMA/typed-decisions (2000 decisiones) es una precision de 0,6775, KL frente al gold de 0,2329, Brier de 0,1257 y ECE de 0,0648.

Es relevante ahora porque propone un patron de uso distinto al de los LLM generativos habituales: evaluacion de candidatos por log-probabilidad con calibracion probabilistica explicita (Brier y ECE publicados), lo que interesa a quienes necesitan modelos de clasificacion/decision con incertidumbre medible. Conviene senalar que el propio autor advierte que el modelo se ajusto sobre el split de entrenamiento de este benchmark, por lo que sus cifras no son comparables con resultados zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom architecture `speed2`, definida en `configuration_speed2.py` y `modeling_speed2.py`); backbone Speed-2 |
| Parametros totales | 880.507.392 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors; no se listan cuantizaciones GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), tamano del repo 1,8 GB |

## Arquitectura y entrenamiento

La arquitectura es propietaria del autor: no es un transformer estandar de transformers, sino una implementacion cargada con `trust_remote_code=True` a partir de `configuration_speed2.py` y `modeling_speed2.py`, compartida con el backbone de Speed-2-Decider-Pro. La model card no detalla la estructura interna (numero de capas, dimensiones, mecanismo de atencion ni si es densa o hibrida), por lo que esos datos quedan como no disponibles.

El entrenamiento se describe en dos fases: primero una destilacion con profesor ("lemon-teacher") optimizando divergencia KL durante 1 epoca, y despues un pulido de 3 epocas con "gold dist-match polish" para ajustar la distribucion de salida a las etiquetas de referencia. No se indica el numero de tokens de entrenamiento ni la composicion del dataset, ni si se empleo RLHF o DPO. La innovacion practica es el modo de inferencia: el modelo no genera la respuesta, sino que puntua cada opcion candidata por su log-probabilidad de secuencia y aplica softmax entre opciones, produciendo probabilidades calibradas (con metricas de calibracion publicadas).

## Capacidades

- Puntuacion de decisiones tipadas: evalua opciones candidatas por log-probabilidad de secuencia y devuelve una distribucion de probabilidad calibrada tras softmax.
- Generacion de texto via pipeline `text-generation` (segun los metadatos del Hub).
- Salida probabilistica calibrada, apta para umbrales de confianza (ECE de 0,0648 y Brier de 0,1257 en el test oficial).
- Uso conversacional: los tags del Hub incluyen `conversational`.
- Multilingue: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Enrutado de peticiones en un backend de IA: dado un conjunto de rutas candidatas (resumen, codigo, busqueda, etc.), se puntua cada una con el modelo y se elige la de mayor probabilidad; su calibracion permite fijar umbrales y derivar a un humano cuando la confianza es baja.
- Clasificacion con incertidumbre medible: en triaje de tickets o correos, el modelo asigna probabilidades a etiquetas candidatas y el ECE de 0,0648 permite usar la confianza como criterio operativo de escalado.
- Seleccion entre respuestas generadas por otros modelos: se puntua cada candidato de un LLM mayor por log-probabilidad y se elige el mejor, como reranker ligero de 880 M parametros.
- Validacion de decisiones estructuradas en pipelines de datos: elegir entre valores de un esquema (categoria, prioridad, accion) con distribucion de salida auditable frente al gold.
- Investigacion en calibracion y destilacion: el repo publica `eval/typed-decisions/predictions.jsonl` con las 2000 predicciones del test, util para replicar comparativas de Brier, ECE y KL.
- Evaluacion de politicas de decision en entornos controlados: simulacion de decisiones secuenciales donde se compara la distribucion del modelo frente a una distribucion de referencia ("gold dist-match").

## Benchmarks y rendimiento

Resultados reportados en LocalLLaMA/typed-decisions, 2000 decisiones de test oficiales:

| Metrica | Valor |
|---|---|
| Accuracy | 0,6775 |
| KL from gold | 0,2329 |
| Brier | 0,1257 |
| ECE | 0,0648 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares. El autor advierte que el modelo se ajusto sobre el split de entrenamiento de este benchmark, por lo que estas cifras no son comparables con filas zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 1,8 GB solo para pesos (880 M parametros) mas el overhead de activaciones y KV cache, que depende de una longitud de contexto no disponible.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM o mas resulta suficiente en bfloat16; A100 y H100 son validas pero sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 8 GB o mas; con cuantizacion a 8 o 4 bits (no publicada) cabria en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada; al ser arquitectura personalizada, no hay soporte garantizado en vLLM, llama.cpp, Ollama ni TGI (no disponibles en la informacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed 2 Decider M6 | 880,5 M | no disponible | Accuracy 0,6775; ECE 0,0648 en typed-decisions (2000 test) | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; el autor menciona Speed-2-Decider-Pro como backbone compartido, pero sin cifras publicadas aqui.

## Limitaciones y advertencias

- Sobreajuste al benchmark: el propio autor indica que el modelo se ajusto sobre el split de entrenamiento de typed-decisions; las metricas no son comparables con resultados zero-shot.
- Arquitectura personalizada: exige `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `configuration_speed2.py` y `modeling_speed2.py` antes de usarlo en produccion.
- Contexto e idiomas no documentados: se desconoce la ventana maxima y el soporte multilingue.
- Riesgo de alucinacion: aunque esta orientado a puntuar opciones, la generacion de texto libre no tiene garantias documentadas.
- Sesgos conocidos: no disponibles; no se describe la composicion del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; al ser un modelo de codigo remoto, la responsabilidad de seguridad recae en el integrador.
- Ausencia de cuantizaciones publicadas y de soporte en motores de inferencia habituales, lo que limita el despliegue en entornos de alto rendimiento.
- Modelo con 0 descargas y 0 likes en el Hub y publicado el 2027-01-01: sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Shrijanagain/Speed-2-Decider-M6
- Predicciones de test: `eval/typed-decisions/predictions.jsonl` (dentro del repositorio)
- Metadatos de benchmark: `.eval_results/` (dentro del repositorio)
- Arquitectura: `configuration_speed2.py` y `modeling_speed2.py` (dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
