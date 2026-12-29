# shash42/decision-assistant-26b

## Resumen

decision-assistant-26b es un adaptador LoRA de rango 64 publicado por el usuario shash42 sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo de mezcla de expertos (MoE) de aproximadamente 26 000 millones de parametros segun indica el propio nombre del repositorio. El adaptador fue entrenado para forecasting calibrado (prediccion probabilistica con incertidumbre explicita) sobre datos de News, Reddit y Science, y se exporto desde la plataforma Tinker en el paso 600 de un proceso de aprendizaje por refuerzo, dentro del trabajo recogido en el paper "Decision Assistants" (Goel et al., 2026, arXiv:2612.37771).

El modelo resuelve un problema concreto: dado un escenario o evento descrito en lenguaje natural, generar una prediccion acompanada de una estimacion explicita de incertidumbre. Es relevante ahora porque combina un ajuste fino con RL orientado a calibracion sobre un modelo base MoE de tamano medio, lo que permite desplegar un asistente de decision especializado sin entrenar un modelo desde cero.

Conviene senalar que el repositorio contiene exclusivamente el adaptador (2,97 GB en safetensors); no incluye pesos base, tokenizador ni estado del optimizador. Para usarlo es necesario descargar por separado thinkingmachines/Inkling-2-Mini, y el autor proporciona una segunda publicacion con el modelo fusionado en BF16 (shash42/decision-assistant-26b-bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion y bias de posicion relativa; adaptador LoRA rango 64 sobre thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26B (segun nombre del repositorio y referencia al modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor publica pesos en BF16 y el adaptador en safetensors (sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); version fusionada BF16 en shash42/decision-assistant-26b-bf16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de mezcla de expertos (MoE) heredada de thinkingmachines/Inkling-2-Mini, con atencion que incluye bias de posicion relativa (los mapeos del adaptador cubren proyecciones q/k/v/o, relative_position_bias y una compuerta de atencion, ademas de expertos enrutados y la cabeza de salida). Sobre esa base se aplica un adaptador LoRA de rango 64 con train_attn, train_mlp y train_unembed activados: actualiza atencion, expertos enrutados y head de salida, dejando intactos el resto de componentes.

El entrenamiento se realizo con aprendizaje por refuerzo sobre datos de dominios News, Reddit y Science, orientado a forecasting calibrado (predicciones con incertidumbre). El checkpoint corresponde al paso 600 de RL exportado desde la plataforma Tinker. No se dispone de datos sobre numero de tokens, composicion exacta del dataset, algoritmo concreto de RL (PPO, DPO u otro) ni sobre si se aplico RLHF adicional. Detalles adicionales pueden consultarse en el paper enlazado por el autor.

## Capacidades

- Forecasting calibrado: genera predicciones sobre escenarios hipoteticos con explicacion explicita del grado de incertidumbre.
- Razonamiento multi-paso: el ejemplo del autor usa reasoning_effort para controlar el esfuerzo de razonamiento en la generacion.
- Mezcla de expertos enrutada: aprovecha la arquitectura MoE del modelo base.
- Modelo base multilingue y de proposito general (hereda capacidades de Inkling-2-Mini), aunque no se documenta que idiomas soporta el adaptador.
- Integracion con Tinker: soporte nativo para servir el adaptador mediante la infraestructura de Thinking Machines.
- Carga local experimental con Transformers 5.27.1 mediante mapeo manual de tensores Tinker; el autor advierte que el auto-load estandar de PEFT no reconoce el layout compartido de factores por expertos.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Asistentes de decision politica publica: el modelo puede evaluar escenarios como el ejemplo del autor ("una ciudad duplica la frecuencia del bus") y producir una prediccion con margen de incertidumbre cuantificado, util en simulaciones de impacto.
- Analisis de senales de mercado: entrenado sobre datos de News y Reddit, puede usarse para estimar la direccion y probabilidad de eventos noticiosos o discusiones sociales, con el grado de confianza explicito.
- Apoyo a investigacion cientifica: dado que el dataset incluye Science, el modelo es util para predecir tendencias o resultados plausibles de experimentos con una valoracion de riesgo.
- Sistemas de soporte a la decision con human-in-the-loop: al emitir incertidumbre explicita, puede integrarse en flujos donde un analista consume la prediccion y decide con el margen de confianza.
- Investigacion sobre calibracion en LLMs: el adaptador sirve como referencia reproducible para estudiar RL aplicado a calibracion probabilistica sobre News/Reddit/Science.
- Prototipado rapido con Tinker: gracias al flujo de importar pesos y crear un sampler, se puede desplegar el adaptador en horas sin descargar el modelo completo, util para demos internas o pruebas de concepto.
- Evaluacion comparativa de modelos MoE en tareas de forecasting: el adaptador permite medir cuantas mejoras en calibracion obtiene un ajuste LoRA de rango 64 sobre un modelo base de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El author hace referencia al paper "Decision Assistants" (Goel et al., 2026, arXiv:2612.37771), pero no se ha detallado en la model card ningun valor numerico concreto de MMLU, HumanEval, GSM8K ni de metricas de calibracion (ECE, Brier score, etc.).

## Requisitos de hardware

- VRAM para inferencia: el propio autor estima aproximadamente 53 GB para pesos BF16 del modelo base fusionado, mas margen para carga, tensores temporales y cache de generacion. El adaptador por si solo ocupa 2,97 GB.
- GPU recomendadas: para servir localmente en BF16 hace falta una GPU con 60-80 GB de VRAM (A100 80 GB, H100, H200). Para uso en consumer GPU no se documenta cuantizacion disponible, por lo que un RTX 4090 (24 GB) no podria mantener los pesos residentes en BF16.
- Opciones de despliegue: Tinker de Thinking Machines es la via soportada oficialmente (no requiere descargar el modelo base). Inferencia local con Transformers==5.27.1 usando el codigo experimental publicado por el autor; requiere mapear manualmente los tensores y fusionar el adaptador en memoria. El autor advierte que esta ruta no se ha probado end-to-end y que no soporta offload a disco.
- Latencia y throughput: no disponibles. No hay datos de tiempos en la model card.
- No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| decision-assistant-26b (adaptador LoRA) | 26B base | no disponible | no disponible | Hugging Face + Tinker | Solo adaptador; requiere Inkling-2-Mini |
| thinkingmachines/Inkling-2-Mini (base) | ~26B (MoE) | no disponible | no disponible | Hugging Face | Modelo base sin adaptar; mismas limitaciones de hardware |
| shash42/decision-assistant-26b-bf16 | 26B | no disponible | no disponible | Hugging Face | Version fusionada BF16, lista para servir sin codigo experimental |
| Alternativas publicas de forecasting LLM | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

La comparativa se limita al propio ecosistema del proyecto: el adaptador frente al modelo base y a su version fusionada. No se han identificado en la informacion disponible modelos de forecasting calibrado comparables con datos publicos.

## Limitaciones y advertencias

- Repositorio solo-adaptador: no contiene pesos base, tokenizador ni estado del optimizador; sin descargar thinkingmachines/Inkling-2-Mini el modelo no es ejecutable.
- Layout no estandar: los tensores siguen la convencion de Tinker y comparten factores LoRA entre expertos. El auto-load de PEFT no lo reconoce; hay que aplicar el codigo experimental publicado por el autor.
- Ruta local no validada: el propio autor indica que la generacion completa local no se ha probado y que la fusion BF16 o diferencias en el servidor pueden alterar las salidas.
- Requisitos de hardware elevados: ~53 GB en BF16, sin opciones de cuantizacion documentadas; no cabe en GPUs de consumo.
- Restricciones de licencia: no disponible, por lo que no se puede confirmar el uso comercial sin verificar la licencia del modelo base y del adaptador.
- Idiomas: no documentados explicitamente; se desconoce el comportamiento en castellano.
- Alucinacion y sesgos: al ser un modelo de forecasting, existe riesgo no cuantificado de predicciones sobreconfiadas o sesgos procedentes de Reddit, News y Science; candidato a evaluacion de calibracion antes de uso en produccion.
- Version: corresponde al paso 600 de RL, sin datos sobre curvas de entrenamiento ni estabilidad.
- Uso de Tinker: genera costes (credito) y requiere TINKER_API_KEY; no es gratuito.
- Repositorio con muy baja traccion (0 likes, 67 descargas) en el momento de la consulta; no hay evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Adaptador LoRA (este repositorio): https://huggingface.co/shash42/decision-assistant-26b
- Version fusionada BF16: https://huggingface.co/shash42/decision-assistant-26b-bf16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper "Decision Assistants" (Goel et al., 2026): https://arxiv.org/abs/2612.37771
- Documentacion de Tinker (checkpoints): https://tinker-docs.thinkingmachines.ai/tinker/howto/checkpoints/
- Endpoint Tinker chat completions: https://tinker.thinkingmachines.dev/services/tinker-prod/oai/api/v1/chat/completions
