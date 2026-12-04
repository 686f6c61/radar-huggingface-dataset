# wesjos/Llama-3.1-8B-Thinking-SFT-GGUF

## Resumen

Llama-3.1-8B-Thinking-SFT-GGUF es la distribucion en formato GGUF del modelo wesjos/Llama-3.1-8B-Thinking-SFT, un ajuste fino de Llama-3.1-8B-Instruct (Meta) entrenado con SFT de estilo "thinking". El autor del ajuste y de la cuantizacion es wesjos; la conversion a GGUF se realizo con Unsloth. El modelo abre cada turno del asistente con un bloque de razonamiento delimitado por etiquetas think y a continuacion emite la respuesta final. El objetivo es dotar a un transformer denso de 8.030 millones de parametros de un comportamiento de cadena de pensamiento explicita, manteniendo el peso y los requisitos de inferencia del modelo base.

La relevancia practica esta en que el razonamiento queda separado del resultado mediante marcadores con identificadores de token estables en el vocabulario del GGUF (128002 para la apertura y 128003 para el cierre), lo que permite a un pipeline descartar o auditar la traza de razonamiento sin postprocesado heuristico. El modelo esta pensado para ejecucion local con llama.cpp y despliegue en hardware de consumo, con cuantizaciones que van de 4,58 GiB a 7,95 GiB.

Se distribuye bajo Llama 3.1 Community License para los pesos, pero el corpus de destilacion upstream arrastra terminos no comerciales, de modo que el uso queda restringido a investigacion no comercial en la medida en que el modelo derive de ese linaje. El repositorio acumula 1.135 descargas y 1 "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), ajuste fino SFT con razonamiento explicito |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3.1-8B-Instruct, 128k, sin confirmacion explicita en la model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License); datos de entrenamiento con terminos no comerciales |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama 3.1 con 8.030 millones de parametros, derivado de meta-llama/Llama-3.1-8B-Instruct. Sobre esa base se aplico un ajuste fino supervisado (SFT) orientado a producir trazas de razonamiento: el modelo emite un bloque delimitado por etiquetas think antes de la respuesta final. El entrenamiento se realizo con Unsloth, que el autor declara como aproximadamente el doble de rapido que el entrenamiento estandar. El dataset empleado es saidutta69/qwen-glm-kimi-distillation-clean, un corpus de destilacion de trazas de modelos Qwen, GLM y Kimi.

La plantilla de chat embebida en el GGUF procede del chat_template.jinja del modelo fuente: el modo thinking esta activado por defecto, admite enable_thinking=False y renderiza mensajes estilo OpenAI con reasoning_content envueltos en etiquetas think, lo que facilita la reproduccion de trazas del modelo profesor. La conversion ajusto el comportamiento del token BOS para compatibilidad con GGUF. Los identificadores de los marcadores de razonamiento se conservan en el vocabulario del fichero (verificados en los metadatos), y el token EOS es <|eot_id|> (128009), no el cierre del bloque de razonamiento. Los valores de muestreo por defecto estan grabados en los metadatos del GGUF: temperatura 0,6, top_p 0,95, top_k desactivado y penalizacion por repeticion 1,05.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento explicito mediante cadena de pensamiento delimitada por etiquetas think, con separacion limpia entre traza y respuesta final.
- Modo thinking conmutable: la plantilla admite enable_thinking=False para omitir el prellenado del bloque de razonamiento.
- Reproduccion de trazas de profesor: los mensajes reasoning_content estilo OpenAI se renderizan envueltos en etiquetas think.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo language de la model card.

## Casos de uso

- Razonamiento local en hardware de consumo: con la cuantizacion Q4_K_M (4,58 GiB) el modelo cabe en GPUs de gama media y permite ejecutar tareas de razonamiento paso a paso sin conexion, usando llama-cli con --jinja para activar la plantilla embebida.
- Analisis auditable de decisiones: al delimitar la traza con los tokens 128002 y 128003, un sistema puede registrar el razonamiento completo para revision humana y presentar solo la respuesta final al usuario, util en entornos con requisitos de trazabilidad.
- Generacion de explicaciones didacticas: el modelo produce primero el desarrollo del razonamiento y despues la conclusion, lo que encaja en herramientas de tutoria o documentacion tecnica donde interesa mostrar el proceso y no solo el resultado.
- Prototipado de pipelines de razonamiento: investigadores que necesitan un modelo pequeno con trazas explicitas para evaluar estrategias de filtrado, seleccion o puntuacion de cadenas de pensamiento antes de escalar a modelos mayores.
- Sustitucion de modelos con API de razonamiento en pruebas offline: la renderizacion de reasoning_content permite reutilizar formatos de traza de proveedores externos en un entorno local controlado.
- Experimentacion con destilacion: al derivar de un corpus de destilacion de Qwen, GLM y Kimi, sirve como referencia para estudiar como se transfiere el comportamiento de razonamiento a un modelo base Llama de 8B.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q4_K_M, Q5_K_M y Q8_0, lo que permite medir la degradacion de la calidad del razonamiento segun el nivel de cuantizacion en un mismo conjunto de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo fuente para la evaluacion, que incluye una advertencia de contaminacion de datos, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GiB con Q4_K_M (4,58 GiB de pesos), 6-7 GiB con Q5_K_M (5,34 GiB) y 9-10 GiB con Q8_0 (7,95 GiB), anadiendo margen para contexto y cache KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, con Q4_K_M y Q5_K_M en tarjetas de 8 GB o mas; Q8_0 requiere al menos 12 GB para operar con holgura.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere integracion con servidores de inferencia estilo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota operativa: es necesario presupuestar tokens de salida para razonamiento mas respuesta (por ejemplo, -n 1024 o superior), ya que el cierre del bloque de razonamiento no detiene la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento explicito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Thinking-SFT-GGUF | 8,03B | no disponible | Si, con etiquetas think y modo conmutable | llama3.1 + datos no comerciales | GGUF en Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k | No nativo | Llama 3.1 Community License | Safetensors y GGUF de terceros |
| DeepSeek-R1-Distill-Llama-8B | 8,03B | 128k | Si, con etiquetas think | MIT (pesos derivados de Llama) | Safetensors y GGUF de terceros |

La comparativa se limita a alternativas de la misma familia y tamano; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellas.

## Limitaciones y advertencias

- Restriccion de licencia: los pesos heredan la Llama 3.1 Community License, pero el corpus de destilacion upstream tiene terminos no comerciales; el uso queda limitado a investigacion no comercial en la medida en que el modelo derive de ese linaje.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Riesgo de alucinacion: como todo modelo de 8B con razonamiento generado, la traza puede contener pasos plausibles pero incorrectos que no garantizan la validez de la respuesta final.
- Requiere --jinja en llama.cpp: sin esa opcion el modelo emite etiquetas think literales y degrada la calidad de la salida.
- El cierre del bloque de razonamiento no termina la generacion; un presupuesto de tokens insuficiente puede truncar la respuesta final.
- La model card advierte de contaminacion en la evaluacion del modelo fuente, por lo que cualquier cifra de benchmark heredada debe interpretarse con cautela.
- Ausencia de datos sobre tool calling y comportamiento agentico; no conviene asumir soporte sin validacion previa.
- El ajuste del token BOS para compatibilidad GGUF puede introducir diferencias sutiles respecto al modelo en safetensors.
- El repositorio tiene muy poca traccion (1 "like"), lo que reduce la validacion comunitaria disponible.

## Enlaces

- Modelo GGUF: https://huggingface.co/wesjos/Llama-3.1-8B-Thinking-SFT-GGUF
- Modelo fuente: https://huggingface.co/wesjos/Llama-3.1-8B-Thinking-SFT
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/saidutta69/qwen-glm-kimi-distillation-clean
- Unsloth: https://github.com/unslothai/unsloth
