# shash42/decision-assistant-594b

## Resumen

`decision-assistant-594b` es un adaptador LoRA de rango 64 publicado por el usuario shash42 sobre el modelo base `thinkingmachines/Inkling-2-Small`. No es un modelo completo: el repositorio solo contiene los factores LoRA (`adapter_model.safetensors` y `adapter_config.json`), sin pesos base, tokenizador ni estado del optimizador, aunque el paquete ocupa 33,4 GB. El adaptador fue entrenado para forecasting calibrado (prediccion probabilistica) en dominios de noticias, Reddit y ciencia, y exportado desde Tinker en el paso 600 de un ciclo de aprendizaje por refuerzo.

El modelo esta asociado al articulo "Decision Assistants" (Goel et al., 2026, arXiv:2612.37771) y se etiqueta con los tags `lora`, `forecasting` y `reinforcement-learning`. Su relevancia practica radica en que demuestra un flujo de ajuste por RL sobre un modelo base grande (Inkling-2-Small, con mas de 1,19 TB en BF16) y en que los pesos resultantes se pueden ejecutar de dos formas: en la infraestructura gestionada Tinker o, de forma experimental, fusionando el adaptador en local con Transformers 5.27.1.

Al tratarse de un adaptador, todas las capacidades heredadas (contexto, idiomas, arquitectura) dependen del modelo base `thinkingmachines/Inkling-2-Small`, cuyos detalles completos no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre transformer con expertos enrutados (MoE); actualiza atencion, expertos enrutados y cabeza de salida |
| Parametros totales | No disponible (adaptador LoRA rango 64; el modelo base no reporta conteo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el checkpoint nativo de Small mezcla NVFP4 y MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA); el paquete completo ocupa 33,4 GB en el repo |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 (`r=64`) que modifica las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `relative_position_bias_linear`), la compuerta de atencion, los expertos enrutados y la cabeza de salida (`lm_head`). Segun la model card, Tinker comparte algunos factores LoRA entre expertos, de modo que el cargador estandar de PEFT no reconstruye correctamente el layout; el ejemplo local incluido en la ficha del autor expande esos factores compartidos en lotes y fusiona la actualizacion sobre los pesos base en memoria. El adaptador se exporto desde Tinker en el paso 600 de un proceso de aprendizaje por refuerzo, orientado a forecasting calibrado en tres dominios (News, Reddit y Science).

El modelo base Inkling-2-Small utiliza un checkpoint nativo con precision mixta NVFP4/MXFP8, y en BF16 ocuparia aproximadamente 1,19 TB, lo que indica un modelo de gran escala. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, las tecnicas de alineamiento (RLHF/DPO) del modelo base, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Forecasting calibrado: previsiones probabilisticas con explicacion de la incertidumbre en dominios de noticias, Reddit y ciencia.
- Razonamiento multi-paso: el protocolo de Tinker acepta `reasoning_effort` (por ejemplo, 0.5), lo que sugiere control del esfuerzo de razonamiento; la implementacion concreta (etiquetas think u otro mecanismo) no se detalla.
- Generacion de texto con explicacion de incertidumbre: el ejemplo de la model card pide al modelo prever efectos y justificar su grado de confianza.
- Capacidades heredadas del modelo base (codigo, matematicas, vision, tool calling, agentes): no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de politicas publicas: el modelo esta ajustado con RL para forecasting; se puede usar para estimar el impacto a seis meses de una medida (por ejemplo, duplicar la frecuencia de autobuses) y obtener no solo la prediccion sino la justificacion de la incertidumbre, como muestra el ejemplo oficial de la model card.
- Monitorizacion de senales en Reddit: al haber sido entrenado explicitamente sobre datos de Reddit, el adaptador es adecuado para estimar tendencias de opinion o probabilidades de eventos a partir de conversaciones y publicaciones de esta plataforma.
- Apoyo a redaccion cientifica: el dominio Science del entrenamiento permite usarlo para prever resultados de experimentos o validar hipotesis con rangos de confianza en revisiones de literatura.
- Anticipacion de noticias economicas o geopoliticas: el dominio News del dataset de RL facilita escenarios probabilisticos sobre eventos de actualidad, siempre que la salida se trate como estimacion calibrada y no como hecho.
- Evaluacion de decisiones en entornos simulados: el flujo de Tinker permite crear un sampler sin reentrenar y enviar peticiones de chat con `reasoning_effort` configurable, util para generar escenarios contrafactuales de forma repetible.
- Investigacion en forecasting calibrado: el adaptador es un artefacto reproducible (paso 600 del RL, rango 64) para comparar tecnicas de calibracion en benchmarks de prediccion probabilistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia local en BF16: aproximadamente 1,19 TB solo para los pesos del modelo base, mas espacio para carga, tensores temporales y cache de generacion; requiere acelerador con memoria suficiente para mantener los pesos residentes (descarga a disco no soportada en el ejemplo experimental).
- Inferencia via Tinker: el modelo base se aloja en la infraestructura de Thinking Machines; localmente solo se descarga el adaptador (33,4 GB). Se necesita `TINKER_API_KEY`, `tinker==0.43.0` y creditos, ya que subir el adaptador, crear un sampler y generar texto pueden tener coste.
- Inferencia local con Transformers: `transformers==5.27.1`, `torch`, `accelerate`, `safetensors`, `pillow` y `torchvision`; el checkpoint nativo de Small mezcla NVFP4 y MXFP8 y Transformers 5.27.1 soporta normalmente la variante MXFP8, pero el ejemplo reutiliza el desempaquetador mixto de Mini, una ruta de carga personalizada y experimental.
- GPU consumer: no disponible la recomendacion de GPU concretas (A100, H100, RTX 4090); dado el tamano en BF16 el modelo no cabe en GPU consumer sin cuantizacion, y no se documenta una ruta de cuantizacion para este adaptador.
- Despliegue: Tinker (recomendado por el autor) o Transformers con fusion manual en memoria. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion local completa no ha sido probada por el autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de la misma categoria ni resultados comparativos.

## Limitaciones y advertencias

- Solo es un adaptador: requiere descargar el modelo base `thinkingmachines/Inkling-2-Small` por separado; no es utilizable de forma autonoma.
- Licencia no disponible: la ausencia de licencia publicada impide confirmar el uso comercial o la redistribucion.
- Ruta local experimental: el autor declara que la generacion local no se ha probado por completo, que la fusion en BF16 y las diferencias de servido pueden alterar las salidas, y que el cargador estandar de PEFT no funciona por los factores compartidos entre expertos.
- Riesgo de alucinacion: es un modelo de forecasting; las predicciones y sus intervalos de confianza no estan verificados estadisticamente en la ficha y no deben tratarse como hechos.
- Sesgos: el entrenamiento se restringe a News, Reddit y Science, dominios con sesgos propios; no hay evaluacion documentada de sesgos ni de idiomas.
- Contexto e idiomas: no disponibles; cualquier afirmacion sobre ventana o multilinguesmo del modelo base queda fuera de la informacion.
- Costes en Tinker: importar los pesos, crear sampler y generar texto pueden generar cargos.
- Idiomas generales no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shash42/decision-assistant-594b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Paper: https://arxiv.org/abs/2612.37771 ("Decision Assistants", Goel et al., 2026)
- Documentacion de Tinker sobre carga de checkpoints: https://tinker-docs.thinkingmachines.ai/tinker/howto/checkpoints/
- Endpoint de chat de Tinker: https://tinker.thinkingmachines.dev/services/tinker-prod/oai/api/v1/chat/completions
