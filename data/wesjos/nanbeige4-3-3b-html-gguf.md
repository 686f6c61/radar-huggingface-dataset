# wesjos/Nanbeige4.3-3B-HTML-GGUF

## Resumen

Nanbeige4.3-3B-HTML-GGUF es una cuantizacion Q4_K_M en formato GGUF del modelo Nanbeige4.3-3B-HTML (nombre interno de entrenamiento "Mario-HTML"), un fine-tune por SFT del modelo base Nanbeige/Nanbeige4.3-3B. Lo publica el usuario wesjos en Hugging Face y su proposito es sustituir las respuestas en Markdown por tarjetas HTML estructuradas, con un arbol de componentes basado en `<div class="ai-view">` y clases como `.card`, `.callout`, `.stepper`, `.metric-group`, `.badge` y `.code-block`.

El modelo parte de una arquitectura de transformer "looped" (con bucles de capas) de aproximadamente 3.000 millones de parametros, con 22 capas, dimension oculta de 3.072 y un vocabulario de 166.144 tokens. El GGUF declara una longitud de contexto de 524.288 tokens en sus metadatos, aunque el autor recomienda en sus ejemplos de despliegue una ventana de 16.384 tokens. El modo de razonamiento (cadena de pensamiento en ingles) esta activado por defecto y se emite en un flujo separado (`reasoning_content`) respecto a la respuesta visible.

La relevancia de esta ficha es doble: por un lado, muestra un caso de uso muy concreto de fine-tuning orientado a formato de salida (structured output en HTML en lugar de Markdown); por otro, sirve como ejemplo practico de cuantizacion Q4_K_M para despliegue local con llama.cpp. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (con bucles de capas), 22 capas, hidden 3.072 |
| Parametros totales | 4.169.800.704 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens en metadatos GGUF; 16.384 recomendados en los ejemplos del autor |
| Tipos de cuantizacion | Q4_K_M (4,93 BPW); el repo solo incluye esta cuantizacion |
| Idiomas soportados | en, zh (entrenado principalmente en ingles y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (201 tensores); el modelo base original esta en safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas "looped", una variante en la que determinados bloques se reutilizan varias veces en la pasada hacia delante para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El fine-tune se realizo mediante SFT sobre el dataset `wesjos/mario-html-sft`, que supervisa la generacion de tarjetas HTML con un vocabulario de componentes fijo. El adaptador utilizado fue un LoRA con r=64 y alpha=128, fusionado en el modelo base antes de la cuantizacion, de modo que los pesos publicados ya incorporan el ajuste.

La cuantizacion a Q4_K_M se realizo con llama.cpp y produce un archivo de 2.452 MiB (4,93 bits por peso) con 201 tensores. El tokenizador y la plantilla de chat estan embebidos en los metadatos del GGUF. La plantilla inyecta un system prompt por defecto ("you are a helpful assistant that talks in awesome visual content") cuando la peticion no incluye mensaje de sistema, y los parametros de muestreo por defecto (temperatura 0,6 / top_p 0,95 / top_k 20) estan grabados en la cabecera del GGUF. El autor reporta una perplejidad (cross-entropy) en un split supervisado de 51 filas de 0,444 para el fine-tune fusionado sin cuantizar, frente a 0,757 del modelo base.

## Capacidades

- Generacion de texto conversacional con salida en HTML estructurado (arbol de tarjetas con clases predefinidas).
- Razonamiento explicito en ingles (cadena de pensamiento) separado del contenido visible mediante `reasoning_content`.
- Generacion de componentes visuales: callouts, steppers, metric-groups, badges y bloques de codigo.
- Soporte de conversaciones multi-turno a traves de la plantilla de chat embebida en el GGUF.
- Capacidad de responder a preguntas matematicas representando el desglose en pasos dentro de la tarjeta (por ejemplo, multiplicacion, division y resultado redondeado).
- Compatibilidad con clientes OpenAI-compatible a traves de llama-server.
- Capacidades multilingues limitadas a ingles y chino, segun la model card.

## Casos de uso

- Generacion de interfaces conversacionales con salida HTML: el modelo puede generar tarjetas renderizables directamente en un navegador, lo que permite construir asistentes con respuestas visualmente ricas sin post-procesado adicional.
- Educacion y tutoria interactiva: para preguntas matematicas o explicaciones paso a paso, el modelo produce steppers y metric-groups que facilitan la comprension del razonamiento.
- Prototipado rapido de dashboards conversacionales: el vocabulario fijo de componentes (`.card`, `.metric-group`, `.badge`) permite generar vistas de estado o resumenes a partir de una consulta en lenguaje natural.
- Demostraciones de structured output: util como referencia para equipos que quieran evaluar fine-tunes orientados a formato frente a modelos genericos que producen Markdown.
- Despliegue local en entornos con recursos limitados: al ser un GGUF Q4_K_M de ~2,4 GiB, puede ejecutarse en GPUs de consumo y en CPU, lo que lo hace adecuado para pruebas de concepto y entornos de desarrollo.
- Integracion en pipelines de generacion de contenido web: el HTML generado puede insertarse en plantillas existentes que carguen la hoja de estilos de las tarjetas, siempre que se valide el marcado antes de publicarlo.
- Evaluacion de tecnicas de cuantizacion: sirve como caso practico para medir la perdida de calidad entre el merge fp16 y la version Q4_K_M en una tarea de formato estricto.

## Benchmarks y rendimiento

El autor unicamente publica resultados de cross-entropy sobre un split supervisado de 51 filas, medidos sobre el modelo fusionado sin cuantizar:

| Modelo | Cross-entropy |
|---|---|
| Base Nanbeige4.3-3B | 0,757 |
| Este fine-tune (fusionado) | 0,444 |
| Este fine-tune, forma think / forma directa | 0,378 / 0,350 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor tambien reporta estadisticas de una ejecucion de demostracion (4,46 s, 137 tok/s, 611 tokens), aunque sin especificar el hardware utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GiB para el archivo Q4_K_M, mas el espacio de cache KV segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GiB de VRAM para contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, aunque el modelo es pequeno y no aprovechara GPUs de gama alta.
- Cabe en GPUs de consumo: si, en la mayoria de tarjetas con 4 GiB o mas, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja` y `--reasoning-format deepseek`), clientes OpenAI-compatible, WebUI incluida en el repo (FastAPI + HTML).
- Latencia y throughput estimados: el autor reporta 137 tok/s en una ejecucion de demostracion, sin especificar hardware; no hay mas datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-HTML-GGUF (este) | ~4,17 B | 524.288 (metadatos) / 16.384 recomendado | HTML estructurado | Apache-2.0 | GGUF en Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17 B | no disponible | Texto plano / Markdown | Apache-2.0 | ModelScope |
| Modelos genericos de ~3 B en GGUF (por ejemplo, variantes Llama o Qwen de tamano similar) | ~3-4 B | variable | Markdown / texto plano | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La salida es HTML: sin un renderizador se vera el marcado en bruto, no una tarjeta visual.
- La cuantizacion Q4_K_M introduce una perdida de calidad respecto al merge fp16 sobre el que se midieron las cifras de cross-entropy.
- El vocabulario de componentes HTML esta fijado por el entrenamiento; el modelo no inventara de forma fiable tipos de componente nuevos.
- Entrenado principalmente en ingles y chino; el rendimiento en castellano no esta garantizado.
- No ha pasado por un proceso de safety tuning; debe tratarse como cualquier derivado de un modelo base.
- No se han publicado benchmarks estandar, por lo que la evaluacion de capacidades generales queda pendiente.
- El nombre del archivo GGUF conserva el nombre interno de entrenamiento ("Mario-HTML"), lo que puede generar confusion en despliegues automatizados.
- El contexto declarado en metadatos (524.288) es muy superior al recomendado en los ejemplos (16.384); usar el maximo puede degradar el rendimiento y consumir mucha memoria de cache KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Nanbeige4.3-3B-HTML-GGUF
- Modelo base sin cuantizar: https://huggingface.co/wesjos/Nanbeige4.3-3B-HTML
- Modelo original Nanbeige4.3-3B: https://modelscope.cn/models/Nanbeige/Nanbeige4.3-3B
- Dataset de SFT: https://huggingface.co/datasets/wesjos/mario-html-sft
