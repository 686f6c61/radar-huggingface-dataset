# TwoBitsOneDemo/oft-libero-640

## Resumen

oft-libero-640 es un modelo vision-lenguaje-accion (VLA) para robótica, publicado por TwoBitsOneDemo como una version cuantizada del checkpoint OpenVLA-OFT de moojink, afinado sobre el benchmark LIBERO. El modelo parte de OpenVLA-7B, un transformer de 7.000 millones de parametros que combina un codificador visual con un modelo de lenguaje y una cabeza de acciones, y aplica cuantizacion de pesos a 2 bits (w2) y activaciones de entrada a 4 bits (a4) en las 224 proyecciones del modelo de lenguaje. El checkpoint empaquetado incluye los 32 bloques del modelo de lenguaje, los tensores compartidos, la cabeza de acciones y los ficheros de procesador y tokenizador.

La relevancia de esta ficha reside en que demuestra que es posible comprimir un VLA de 7B a 2 bits de peso manteniendo un rendimiento competitivo en tareas de manipulacion robotica simulada: el modelo alcanza un 79,00% de episodios exitosos en el conjunto LIBERO (474/600), con resultados por suite de 129/150 en Spatial, 135/150 en Object, 90/150 en Goal y 120/150 en Long. El entrenamiento se realizo en tres etapas con 640 observaciones cada una, lo que sugiere un regimen de ajuste ligero sobre el checkpoint base.

El modelo esta orientado exclusivamente a ingles, se distribuye bajo la licencia Llama 2 Community y su uso previsto es la inferencia en entornos de simulacion robotica mediante el runtime propio del proyecto. No es un modelo de proposito general: su salida son acciones motoras, no texto libre, y su evaluacion se limita al benchmark LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en OpenVLA-OFT; transformer con codificador visual, modelo de lenguaje y cabeza de acciones |
| Parametros totales | 7.000 millones (heredados de OpenVLA-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos a 2 bits (w2), activaciones de entrada a 4 bits (a4) en 224 proyecciones del modelo de lenguaje |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 2 Community License (license: other, license_name: llama-2-community) |
| Formato de pesos | safetensors (repo de 4,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OpenVLA-OFT, un VLA que acopla un backbone visual (heredado de OpenVLA-7B, basado en un transformer multimodal) con un modelo de lenguaje de 7B y una cabeza de prediccion de acciones. La variante OFT (Optimized Fine-Tuning) introduce optimizaciones en el ajuste fino para tareas de manipulacion robotica. En esta version, las 224 proyecciones del modelo de lenguaje se cuantizan a 2 bits de peso y 4 bits de activacion de entrada, lo que reduce drasticamente el footprint del checkpoint (4,5 GB) frente a los ~14 GB en precision completa.

El entrenamiento se estructuro en tres etapas, cada una con 640 observaciones, segun indica la model card. No se especifica el numero total de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el ajuste se realizo sobre el checkpoint `moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10`, que ya estaba afinado en LIBERO. La evaluacion reportada proviene de simulacion registrada y los resultados por suite se detallan en `evaluation.json`; la configuracion de entrenamiento esta en `config.json`.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Razonamiento viso-espacial para tareas de alcance y colocacion de objetos (suite Spatial).
- Manipulacion de objetos con goal especifico (suite Object).
- Ejecucion de tareas orientadas a un objetivo final (suite Goal).
- Tareas de horizonte largo con multiples subtareas encadenadas (suite Long).
- Inferencia en simulacion mediante el runtime TwoBitsOneDemo, con scripts de preparacion, inferencia y evaluacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Evaluacion de investigacion en VLA comprimidos: el modelo sirve para medir el impacto de la cuantizacion w2a4 en el rendimiento de manipulacion, comparando los 474/600 episodios exitosos frente al checkpoint base sin cuantizar.
- Despliegue en robotica con recursos limitados: al ocupar 4,5 GB, permite ejecutar un VLA de 7B en hardware con VRAM reducida, algo inviable con el checkpoint en precision completa.
- Benchmarking de suites LIBERO: uso directo para reproducir los resultados por suite (Spatial, Object, Goal, Long) y comparar variantes de cuantizacion.
- Prototipado de politicas de manipulacion: integracion en pipelines de simulacion para generar acciones a partir de observaciones en formato JSON mediante `scripts/infer.py`.
- Investigacion en compresion de modelos multimodales: analisis de como afecta la cuantizacion agresiva de pesos a la precision de las predicciones de accion en tareas de horizonte largo.
- Docencia y experimentacion: el tamano reducido y la licencia Llama 2 permiten su uso en entornos academicos para estudiar VLA sin infraestructura de gran escala.

## Benchmarks y rendimiento

Resultados de evaluacion en LIBERO reportados en la model card:

| Suite | Episodios exitosos | Total |
|---|---:|---:|
| Spatial | 129 | 150 |
| Object | 135 | 150 |
| Goal | 90 | 150 |
| Long | 120 | 150 |
| **Global** | **474** | **600 (79,00%)** |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K u otros), dado que el modelo esta especializado en robotica y no en tareas de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 4,5 GB en disco; con overhead de runtime y activaciones, se estima un consumo de VRAM en el rango de 6-10 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible de forma explicita; por tamano, cabe en GPUs consumer con 8-12 GB (RTX 3060 Ti, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en modelos con 8 GB o mas de VRAM, aunque no confirmado oficialmente.
- Opciones de despliegue: runtime propio TwoBitsOneDemo (`scripts/prepare_model.py`, `scripts/infer.py`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oft-libero-640 (este) | 7B (w2a4) | No disponible | 474/600 (79,00%) | Llama 2 Community | Hugging Face, 16 descargas |
| OpenVLA-7B (base) | 7B | No disponible | No disponible en esta ficha | Llama 2 Community | Hugging Face |
| moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 | 7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a los resultados del propio modelo.

## Limitaciones y advertencias

- El modelo solo soporta ingles; las instrucciones en otros idiomas pueden degradar el rendimiento.
- Es un modelo especializado en robotica: no es adecuado para generacion de texto general, codigo o matematicas.
- La cuantizacion w2a4 puede introducir perdida de precision en las predicciones de accion; el rendimiento del 79,00% en LIBERO es inferior al de checkpoints sin cuantizar (no se aportan cifras comparativas).
- Los resultados provienen de simulacion; no se garantiza su transferencia al mundo real.
- Riesgo de alucinacion en la interpretacion de instrucciones ambiguas o fuera de distribucion.
- Licencia Llama 2 Community: restricciones de uso comercial y obligaciones de atribucion; revisar los terminos upstream y las notas de terceros.
- No se documentan sesgos especificos, pero al entrenarse sobre datos de simulacion puede heredar sesgos de las tareas LIBERO.
- No hay soporte documentado de tool calling, agentes ni modo thinking.
- El runtime de inferencia es propio del proyecto; no hay integracion con ecosistemas estandar como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/TwoBitsOneDemo/oft-libero-640
- Paper: https://arxiv.org/abs/2611.41603
- Repositorio GitHub: https://github.com/Qiuxu00/TwoBitsOneDemo
- Detalles del checkpoint: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/MODEL_CARD.md
- Guia de inferencia y benchmark: https://github.com/Qiuxu00/TwoBitsOneDemo/blob/main/docs/evaluation.md
- Licencia Llama 2 Community: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/licenses/LLAMA2_COMMUNITY_LICENSE.txt
- Aviso de atribucion: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/licenses/LLAMA2_NOTICE.txt
- Avisos de terceros: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/licenses/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10
