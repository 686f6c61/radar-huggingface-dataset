# shash42/decision-assistant-26b

## Resumen

`decision-assistant-26b` es un adaptador LoRA de rango 64 publicado por el usuario shash42 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un modelo de tipo Mixture-of-Experts (MoE) de aproximadamente 26 000 millones de parametros segun indica el propio nombre del repositorio. El adaptador ha sido entrenado especificamente para forecasting calibrado (prediccion probabilistica de eventos) sobre datos de noticias, Reddit y ciencia, y se exporto desde la plataforma Tinker en el paso 600 de un proceso de aprendizaje por refuerzo.

El repositorio contiene unicamente los pesos del adaptador (2,97 GB en `adapter_model.safetensors`), sin pesos base, tokenizador ni estado del optimizador. El adaptador actualiza las capas de atencion, los expertos enrutados y la cabeza de salida del modelo base. Existe tambien un modelo fusionado en BF16 publicado en un repositorio hermano (`shash42/decision-assistant-26b-bf16`).

Su relevancia radica en que ejemplifica un flujo de trabajo de ajuste fino con RL sobre un modelo MoE de gran tamano para una tarea concreta de decision bajo incertidumbre, aunque su adopcion practica esta limitada por la dependencia del modelo base, la ausencia de licencia declarada y la falta de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, segun el modelo base Inkling-2-Mini; el adaptador es LoRA de rango 64 |
| Parametros totales | ~26 000 millones (segun el nombre del repositorio; corresponde al modelo base, no al adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el ejemplo local usa BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), formato PEFT/LoRA con nombres de tensor de Tinker |
| Tamano del repositorio | 3,0 GB (adaptador de 2,97 GB) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria | peft (transformers 5.27.1 en el ejemplo local) |
| Paso de entrenamiento | RL step 600, exportado desde Tinker |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base `Inkling-2-Mini`, un transformer con capas de expertos enrutados (MoE). El adaptador LoRA de rango 64 actualiza tres componentes: las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `relative_position_bias` y `o_proj.gate_proj`), los expertos enrutados y la cabeza de salida (`language_model.lm_head`). Segun la model card, los factores LoRA se comparten entre expertos, lo que implica que un auto-carga estandar de PEFT no funciona y requiere un mapeo manual de proyecciones y expansion por lotes de los factores compartidos.

El entrenamiento se realizo mediante aprendizaje por refuerzo en la plataforma Tinker, con el adaptador exportado en el paso 600. Los datos de entrenamiento declarados son noticias, Reddit y ciencia, orientados a forecasting calibrado. No se especifican el numero de tokens, la composicion exacta del dataset, ni si hubo fases de SFT, RLHF o DPO adicionales. La model card indica que el adaptador fue entrenado con `train_attn=True`, `train_mlp=True` y `train_unembed=True`.

## Capacidades

- Forecasting calibrado: prediccion probabilistica de eventos con explicacion de la incertidumbre (tarea principal de entrenamiento).
- Razonamiento multi-paso: el ejemplo de la model card solicita pronosticar efectos de una medida municipal a seis meses y explicar la incertidumbre.
- Generacion de texto en lenguaje natural en ingles (idioma de los ejemplos; el resto no esta declarado).
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` en la API de Tinker (valor 0.5 en el ejemplo).
- Capacidad de ejecucion remota via API compatible con OpenAI (`/v1/chat/completions`) en Tinker.
- Capacidad de fusion local en BF16 mediante script de mapeo manual de tensores (experimental, no probado en generacion completa segun el autor).
- No se declaran capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Pronostico de impacto de politicas publicas: el modelo recibe una descripcion de una medida (por ejemplo, duplicar la frecuencia de autobuses) y devuelve una prediccion a seis meses con explicacion de la incertidumbre, gracias a su ajuste especifico en forecasting calibrado.
- Analisis de riesgo en noticias financieras: dado un titular o un conjunto de noticias, el modelo puede estimar probabilidades de eventos economicos y justificar el rango de confianza, aprovechando el entrenamiento sobre datos de News.
- Monitorizacion de senales en Reddit: el adaptador fue entrenado con datos de Reddit, por lo que puede usarse para estimar tendencias de opinion o probabilidad de eventos virales a partir de hilos y comentarios.
- Evaluacion de hipotesis cientificas: con el componente de entrenamiento en Science, el modelo puede asignar probabilidades a resultados experimentales o a la replicabilidad de estudios a partir de resumenes.
- Asistente de decision en entornos de simulacion: integrado via la API de Tinker, puede servir como modulo de estimacion de consecuencias en pipelines de planificacion donde se requiere una distribucion de resultados, no una respuesta determinista.
- Generacion de informes de incertidumbre: el modelo puede redactar explicaciones de por que una prediccion tiene un rango amplio o estrecho, util en documentacion de analisis de riesgo para equipos no tecnicos.
- Investigacion sobre RL aplicado a calibracion: el adaptador y su configuracion (rango 64, paso 600, factores compartidos entre expertos) sirven como referencia reproducible para estudiar como el RL afecta la calibracion en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia local: aproximadamente 53 GB solo para los pesos en BF16 del modelo fusionado, mas espacio para carga, tensores temporales y cache de generacion, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; se requiere un acelerador con memoria suficiente para mantener los pesos residentes (por encima de 53 GB, por lo que no cabe en RTX 4090 de 24 GB ni en GPUs consumer de 48 GB).
- No cabe en GPU consumer: el propio autor indica que se necesita memoria de acelerador suficiente para mantener los pesos residentes y que el offload a disco no esta soportado en el ejemplo.
- Opciones de despliegue: Tinker (remoto, via API compatible con OpenAI) o Transformers 5.27.1 en local con script de fusion manual. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo remoto usa un timeout de 300 segundos y `max_completion_tokens` de 4096.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; no es utilizable sin descargar el modelo base `thinkingmachines/Inkling-2-Mini` y contar con acceso a el.
- La licencia no esta declarada, lo que impide determinar si el uso comercial es permitido.
- Los idiomas soportados no estan declarados; los ejemplos estan en ingles.
- El ejemplo de inferencia local es experimental: el autor indica que el mapeo se verifico contra las formas de los tensores con Transformers 5.27.1, pero que la generacion local completa no ha sido probada.
- La fusion en BF16 y las diferencias en el servicio de inferencia pueden alterar las salidas respecto al comportamiento en Tinker.
- El adaptador usa nombres de tensor de Tinker y factores LoRA compartidos entre expertos; un auto-carga estandar de PEFT fallara.
- El uso via Tinker requiere clave API, acceso al modelo base y credito suficiente; la carga del adaptador, la creacion del sampler y la generacion pueden generar cargos.
- Riesgo de alucinacion en forecasting: no hay benchmarks publicados que validen la calibracion fuera de los datos de entrenamiento.
- El checkpoint base Mini-Base tiene pesos distintos al post-entrenado Mini; usar el equivocado produce resultados incorrectos.
- No se declaran sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/shash42/decision-assistant-26b
- Modelo fusionado en BF16: https://huggingface.co/shash42/decision-assistant-26b-bf16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Documentacion de Tinker (importacion de checkpoints): https://tinker-docs.thinkingmachines.ai/tinker/howto/checkpoints/
- Endpoint de inferencia de Tinker: https://tinker.thinkingmachines.dev/services/tinker-prod/oai/api/v1/chat/completions
