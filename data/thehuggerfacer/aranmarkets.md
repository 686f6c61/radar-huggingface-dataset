# TheHuggerFacer/AranMarkets

## Resumen
AranMarkets es un modelo de ajuste fino para pronostico y clasificacion de mercados de prediccion, desarrollado por el usuario de Hugging Face TheHuggerFacer sobre la base Qwen/Qwen3.5-9B. Su tarea es ordenar posibles resultados en preguntas de tipo si/no y eleccion multiple: recibe una pregunta, evidencia fechada y, opcionalmente, una instantanea de precios de mercado, y devuelve una opcion elegida junto con una puntuacion para cada alternativa.

El modelo tiene 8.333.886.865 parametros (aproximadamente 8,3 mil millones) y se distribuye en formato safetensors con codigo personalizado (`custom_code`), lo que exige `trust_remote_code=True` en `transformers` (version 5.5.4) y PyTorch con soporte BF16. El repositorio ocupa 52,4 GB y los pesos unos 17,5 GB en disco segun la model card. Esta orientado exclusivamente al ingles y su licencia no esta declarada en los metadatos.

Su relevancia actual radica en que reporta resultados competitivos en una evaluacion retrospectiva de Polymarket (194 eventos entre diciembre de 2023 y febrero de 2026), superando a modelos de mayor tamano como Foresight 32B y a OpenAI Decisions cuando se le proporciona historial de precios, con 139 aciertos de 194 (71,65%) en un solo paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-9B (ajuste fino con codigo personalizado para clasificacion/pronostico) |
| Parametros totales | 8.333.886.865 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
AranMarkets parte del modelo base Qwen/Qwen3.5-9B y se ajusta para una tarea de clasificacion de opciones multiples mediante `AutoModelForMultipleChoice`, con una interfaz propia (`predict`) implementada en `modeling_aranmarkets.py`. La arquitectura subyacente es un transformer de aproximadamente 8,3 mil millones de parametros; no se proporciona informacion detallada sobre capas, atencion o configuracion interna.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el procedimiento de inferencia evaluado: cinco arranques con semilla por cada orden de opciones, alineados a los mismos resultados entre ordenes, con `cfg=4` y `readout="mean"`, y un modo por defecto de cinco pasos (`steps=5`) frente a un modo de un solo paso (`steps=1`). La evaluacion combino dos paneles solapados con 194 eventos distintos y ventanas de corte entre el 28 de diciembre de 2023 y el 24 de febrero de 2026, manteniendo titulares de noticias y Reddit como evidencia fechada.

## Capacidades
- Pronostico de resultados si/no y eleccion multiple (de 2 a 16 opciones segun la documentacion de uso).
- Clasificacion con puntuacion por alternativa (`scores`) y seleccion de opcion (`choice`).
- Uso opcional de instantaneas de precios de mercado e historial de precios como senal adicional.
- Razonamiento en multiples pasos configurable (`steps`), con valor por defecto de 5 y modo de un paso para menor latencia.
- Integracion con evidencia textual fechada (titulares de prensa, titulos de Reddit) como contexto de entrada.
- Ejecucion local sobre pesos abiertos, sin dependencia de API externa.
- Soporte multiopcion con normalizacion de ordenes de respuesta (se evaluan varios ordenes y se promedian las puntuaciones).
- No se documentan capacidades de vision, audio, generacion libre extensa ni tool calling.

## Casos de uso
- Analisis de mercados de prediccion: dado un evento de Polymarket con precio historico y noticias fechadas, el modelo ordena los resultados posibles y asigna puntuaciones, util como senal de apoyo frente a la lectura directa del precio de mercado.
- Investigacion sobre pronostico retrospectivo: replicar la evaluacion descrita (194 eventos, multiples ordenes de opciones, cinco semillas) para estudiar calibracion y sesgos en tareas de forecasting.
- Filtrado previo de eventos: usar la puntuacion de cada opcion como ranking para priorizar que preguntas requieren analisis humano o modelos de mayor tamano.
- Agregacion de evidencia textual: alimentar al modelo con titulares y discusiones fechadas para obtener una lectura estructurada de la probabilidad relativa entre alternativas.
- Benchmarking interno de forecasting: comparar checkpoints propios contra las cifras publicadas de AranMarkets, LogitCast y Foresight en el mismo conjunto de eventos.
- Sistemas de clasificacion restringida: la interfaz de eleccion multiple (2-16 opciones) sirve para tareas donde las etiquetas son un conjunto cerrado y se necesita una distribucion de puntuaciones por opcion.
- Evaluacion de sensibilidad al contexto de precios: ejecutar el modelo con y sin historial de precios para medir cuanto cambia la prediccion y detectar dependencia excesiva de la senal de mercado.

## Benchmarks y rendimiento

Evaluacion retrospectiva sobre 194 eventos de Polymarket (115 si/no y 79 de eleccion multiple), con historial de precios:

| Modelo o regla | Si/no | Eleccion multiple | Total |
| --- | ---: | ---: | ---: |
| AranMarkets, un paso | 98/115 | 41/79 | 139/194 (71,65%) |
| AranMarkets, cinco pasos (por defecto) | 98/115 | 39/79 | 137/194 (70,62%) |
| LogitCast JEV | 95/115 | 44/79 | 139/194 (71,65%) |
| LogitCast Qwen 3.5 9B | 98/115 | 41/79 | 139/194 (71,65%) |
| OpenAI Decisions | 86/115 | 42/79 | 128/194 (65,98%) |
| Foresight 32B | 85/115 | 39/79 | 124/194 (63,92%) |
| Precio mas alto del ultimo dato | 98/115 | 43/79 | 141/194 (72,68%) |

Mismos eventos y evidencia, sin precios ni historial de precios:

| Modelo | Si/no | Eleccion multiple | Total |
| --- | ---: | ---: | ---: |
| AranMarkets, un paso | 91/115 | 36/79 | 127/194 (65,46%) |
| AranMarkets, cinco pasos (por defecto) | 90/115 | 31/79 | 121/194 (62,37%) |
| LogitCast JEV | 93/115 | 39/79 | 132/194 (68,04%) |
| LogitCast Qwen 3.5 9B | 92/115 | 39/79 | 131/194 (67,53%) |
| OpenAI Decisions | 86/115 | 40/79 | 126/194 (64,95%) |
| Foresight 32B | 86/115 | 35/79 | 121/194 (62,37%) |

En comparacion directa por pregunta con precios, AranMarkets acerto 26 preguntas que Foresight fallo frente a 11 en sentido inverso, y 23 frente a 12 contra OpenAI Decisions. No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware
- Pesos en BF16 de aproximadamente 17,5 GB en disco; memoria adicional necesaria para inferencia (la model card no cuantifica el pico de VRAM).
- La prueba de latencia citada se ejecuto en una A100 compartida con parte de los pesos en CPU, lo que indica que no cabe comodamente en GPUs de consumo sin cuantizacion o descarga parcial a CPU.
- GPUs de centro de datos recomendadas: A100, H100 o similares con al menos 24-40 GB de VRAM para mantener los pesos en GPU.
- Compatibilidad con GPU de consumo: no confirmada; se requiere cuantizacion o particionado, y no se publican builds GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: `transformers` 5.5.4 con `trust_remote_code=True` y PyTorch con BF16; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en una prueba separada sobre cuatro preguntas ficticias con una version anterior, el tiempo mediano hasta respuesta completa fue de 1,39 segundos frente a 3,10 segundos de ChatGPT Instant; esas cifras no miden el checkpoint actual.

## Comparativa con modelos similares

| Modelo | Parametros | Con precios | Sin precios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AranMarkets | 8,33 B | 139/194 (71,65%), un paso | 127/194 (65,46%) | no disponible | Hugging Face, codigo personalizado |
| LogitCast Qwen 3.5 9B | basado en Qwen 3.5 9B | 139/194 (71,65%) | 131/194 (67,53%) | no disponible | Hugging Face (revision fijada) |
| LogitCast JEV | no disponible | 139/194 (71,65%) | 132/194 (68,04%) | no disponible | Hugging Face (revision fijada) |
| Foresight 32B | 32 B | 124/194 (63,92%) | 121/194 (62,37%) | no disponible | Hugging Face y build GGUF Q6_K de terceros |
| OpenAI Decisions | no disponible (API) | 128/194 (65,98%) | 126/194 (64,95%) | propietaria | API de OpenAI |

## Limitaciones y advertencias
- El panel de evaluacion se reutilizo durante el desarrollo y la seleccion de checkpoints; no puede descartarse exposicion previa a los eventos o a sus resultados publicos.
- Las diferencias de pocos aciertos no son estadisticamente concluyentes: la model card advierte explicitamente de que los resultados no establecen precision en pronostico en vivo ni rentabilidad de trading.
- Con precios, el modelo queda por detras de la regla trivial de elegir el precio mas alto (139 frente a 141 aciertos de 194).
- Sin precios, AranMarkets rinde peor que ambos modelos LogitCast (127 frente a 132 y 131), y el modo por defecto de cinco pasos obtiene resultados inferiores al de un paso en la mayoria de escenarios.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue productivo.
- El modelo solo soporta ingles.
- La longitud de contexto no esta documentada publicamente.
- Requiere ejecutar codigo remoto (`trust_remote_code=True`); la model card recomienda revisar `modeling_aranmarkets.py` y fijar la misma revision en carga de pesos y tokenizador.
- La evaluacion depende de evidencia (titulares de noticias y Reddit) que en algunos casos solo coincidia con el tema y de resultados que podrian haber sido evidentes antes del cierre del mercado.
- Riesgo de alucinacion no evaluado en la model card; el modelo no es generativo abierto, pero las puntuaciones dependen de la evidencia suministrada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TheHuggerFacer/AranMarkets
- Revision anterior de AranMarkets: https://huggingface.co/TheHuggerFacer/AranMarkets/tree/ec0960616e6b895b48ab878bd3e186a59b9a16bf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- LogitCast JEV: https://huggingface.co/kutaytire01/LogitCast/tree/7cef53034fef731d5224798aa357a84334be15e7
- LogitCast Qwen 3.5 9B: https://huggingface.co/kutaytire01/Qwen-3.5-9B-LogitCast/tree/957e76c4e1de6119cbb5b8b73af25c722474baac
- Foresight 32B: https://huggingface.co/LightningRodLabs/foresight-32B
- Foresight 32B GGUF Q6_K: https://huggingface.co/mradermacher/foresight-32B-GGUF
