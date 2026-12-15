# VibeHash/laya-ledgar-GGUF

## Resumen

laya-ledgar-GGUF es la version cuantizada en formato GGUF del modelo VibeHash/laya-ledgar, un clasificador de texto disenado para identificar cual de las 100 categorias de provisiones contractuales del corpus LEDGAR corresponde a un parrafo dado. El modelo devuelve, en una sola pasada forward, una distribucion de probabilidad sobre las 100 opciones, lo que lo convierte en un "decision model" en lugar de un generador de texto al uso. Lo desarrolla VibeHash como fine-tune del modelo base Laya de Convai Innovations, y se distribuye bajo licencia Apache 2.0.

Con 421 millones de parametros y un peso de repositorio de 1,3 GB, el modelo esta pensado para ejecutarse en llama.cpp mediante el endpoint `/v1/systemone` (build b13269 o posterior), que evalua el prompt completo en un solo lote. La longitud de contexto efectiva del modelo original es de 768 tokens para LEDGAR (512 tokens en el entrenamiento base), segun indica la model card. Su relevancia actual radica en que permite automatizar la revision y clasificacion de clausulas contractuales en pipelines locales, sin depender de APIs externas, con umbrales de confianza calibrados (0,9806) para derivar los casos dudosos a revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya (decision model, no disponible el detalle arquitectonico interno) |
| Parametros totales | 421.029.889 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 tokens en LEDGAR (512 tokens en el entrenamiento base de Laya) |
| Tipos de cuantizacion | BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16: 844 MB; Q8_0: 449 MB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Laya (Convai Innovations, Apache 2.0) orientado a clasificacion de texto con salida probabilistica sobre un conjunto cerrado de 100 opciones. No se dispone de informacion detallada sobre la arquitectura interna (tipo de transformer, atencion, etc.) en la informacion proporcionada. El modelo padre laya-ledgar fue entrenado sobre el corpus LEDGAR con textos truncados a 768 tokens, y la version GGUF se obtuvo convirtiendo el modelo con `convert_hf_to_gguf.py` (build b13269) y cuantizando con `llama-quantize`.

La innovacion tecnica destacable es el mecanismo de decision: en lugar de generar texto, el modelo evalua el prompt completo en un unico batch y devuelve una probabilidad para cada una de las 100 categorias. La model card reporta una verificacion de fidelidad frente al modelo original: en BF16 coincide en 300 de 300 textos de test de LEDGAR (diferencias de confianza de 0,0005 en la mediana y 0,37 como maximo), y en Q8_0 coincide en 299 de 300 (diferencias de 0,0010 en la mediana y 0,38 como maximo). Las discrepancias se producen en textos con puntuaciones cercanas a empate o en textos muy largos, ya que Laya trunca a la longitud de entrenamiento mientras que llama.cpp lee el texto completo.

## Capacidades

- Clasificacion de texto en 100 categorias de provisiones contractuales del corpus LEDGAR.
- Salida probabilistica completa (una probabilidad por cada una de las 100 opciones) en una sola pasada forward.
- Decision con umbral de confianza calibrado (0,9806) para derivar casos dudosos a revision humana o fallback.
- Ejecucion local via llama.cpp con el endpoint `/v1/systemone` (build b13269 o posterior).
- Compatible con el formato de preguntas de `questions.json` (instrucciones y criterios fijos, mismo orden de opciones).
- No es un modelo generativo: no produce texto libre, no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion automatica de clausulas contractuales: el modelo asigna a cada parrafo una de las 100 categorias de provisiones LEDGAR con su probabilidad asociada, lo que permite etiquetar contratos completos por lotes en un pipeline local.
- Revision legal asistida con derivacion a humano: aplicando el umbral 0,9806, las provisiones con confianza alta se aceptan automaticamente y las dudosas se envian a un revisor, reduciendo el volumen de revision manual.
- Enriquecimiento de repositorios documentales: extraer y etiquetar provisiones de contratos historicos para construir indices de busqueda o bases de datos estructuradas por tipo de clausula.
- Cumplimiento normativo y auditoria: detectar la presencia o ausencia de tipos de provision especificos (por ejemplo, clausulas de confidencialidad o indemnizacion) en contratos entrantes antes de su firma.
- Extraccion de metadatos para sistemas de gestion contractual (CLM): alimentar campos estructurados de una plataforma CLM con la categoria de cada provision y su nivel de confianza.
- Procesamiento en local sin dependencia de APIs: al ejecutarse con llama.cpp en CPU o GPU consumer, permite clasificar contratos sensibles sin enviar texto a servicios externos, cumpliendo requisitos de privacidad.
- Filtrado previo en pipelines de analisis: clasificar rapidamente grandes volumenes de parrafos para decidir que secciones requieren analisis mas profundo con modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificacion de fidelidad entre la version GGUF y el modelo original `laya.load`:

| Metrica | BF16 | Q8_0 |
|---|---|---|
| Coincidencia de respuesta (300 textos LEDGAR) | 300/300 | 299/300 |
| Diferencia de confianza (mediana) | 0,0005 | 0,0010 |
| Diferencia de confianza (maxima) | 0,37 | 0,38 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,85 GB en BF16 (844 MB de pesos) y 0,45 GB en Q8_0 (449 MB), mas el overhead de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere GPUs de datacenter. La model card indica que la verificacion se realizo en CPU con `llama-server`.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con endpoint `/v1/systemone`, build b13269 o posterior). No se mencionan vLLM, Ollama ni TGI.
- Configuracion recomendada: `llama-server -hf VibeHash/laya-ledgar-GGUF:Q8_0 -c 4096 -b 4096 -ub 4096`, con batch size suficiente para el prompt completo y el texto mas largo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo es un fine-tune de Laya (Convai Innovations) especializado en LEDGAR, y no se han encontrado en la informacion disponible alternativas de la misma categoria con datos comparables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo no es generativo: solo clasifica entre las 100 opciones de LEDGAR y no puede responder preguntas abiertas ni generar texto.
- La pregunta debe formularse exactamente como indica `questions.json`: misma instruccion, mismas opciones y en el mismo orden; cualquier desviacion puede degradar la clasificacion.
- El umbral de confianza (0,9806) debe aplicarse manualmente en el cliente, ya que llama.cpp solo devuelve las probabilidades.
- Laya trunca el texto a la longitud de entrenamiento (768 tokens en LEDGAR), mientras que llama.cpp lee el texto completo; en textos muy largos pueden aparecer discrepancias respecto al modelo original.
- Las diferencias de respuesta entre GGUF y el modelo original se concentran en textos con puntuaciones cercanas a empate.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con confianza alta en textos atipicos o fuera de la distribucion de LEDGAR.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponible; el corpus LEDGAR es en ingles, por lo que el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; se debe consultar `NOTICE` para los datos de entrenamiento.
- Requiere llama.cpp build b13269 o posterior para el endpoint `/v1/systemone`; versiones anteriores no son compatibles.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/VibeHash/laya-ledgar-GGUF
- Modelo base: https://huggingface.co/VibeHash/laya-ledgar
- Modelo Laya original: https://huggingface.co/convaiinnovations/laya
- llama.cpp: https://github.com/ggml-org/llama.cpp
