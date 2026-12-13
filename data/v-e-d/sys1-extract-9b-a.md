# V-E-D/sys1-extract-9b-a

## Resumen

sys1-extract-9b-a es un modelo de lenguaje de 8.953.803.264 parametros (8,95B) desarrollado por V-E-D, obtenido mediante fine-tuning supervisado del modelo base Qwen/Qwen3.5-9B. Su proposito es especializado y acotado: dada una pregunta sobre un documento y, opcionalmente, un JSON Schema, el modelo devuelve un unico objeto JSON con la respuesta. Los documentos objetivo son correos de negocio, facturas, extractos bancarios y transcripciones de llamadas. Fue construido para la Interfaze System 1 Extraction Challenge y se evalua con el evaluador SOB del mismo proyecto.

La relevancia del modelo reside en su enfoque de "System 1": sustituir pipelines de extraccion con multiples llamadas a un LLM generalista por una sola pasada de un modelo pequeno y afinado especificamente para producir JSON estructurado. El modelo es solo texto: el encoder de vision y la cabeza de prediccion multi-token del modelo base Qwen3.5-9B se han eliminado, lo que reduce el tamano de 9,65B a 8,95B parametros. La ventana de contexto es amplia (se sirve con `--max-model-len 262144`), lo que permite procesar documentos largos en una sola peticion.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors para la libreria transformers. El modelo esta pensado para decodificacion greedy (temperatura 0) y un limite de salida de 2.048 tokens, con el modo de razonamiento desactivado por defecto. Su rendimiento declarado alcanza 0,892 en la division de texto del evaluador SOB, con una latencia media de unos 3,8 segundos por peticion en una RTX PRO 6000 con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3.5-9B (sin encoder de vision ni cabeza de prediccion multi-token) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun el comando de servicio con vLLM (`--max-model-len 262144`) |
| Tipos de cuantizacion | No disponible (el autor no documenta cuantizaciones; pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | No disponible en la model card; el entrenamiento se realizo con documentos en ingles con convenciones de negocio indias |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ha recortado a solo texto: se eliminan el encoder de vision y la cabeza de prediccion multi-token, lo que explica la diferencia entre los 9,65B del base y los 8,95B finales. Sobre esa base se aplico un fine-tuning con LoRA de rango 32 en todas las proyecciones de atencion y MLP, posteriormente fusionado en los pesos base. El entrenamiento uso un learning rate de 2,5e-4 y duro 150 minutos en una unica H100.

Los datos de entrenamiento son documentos sinteticos generados a partir de plantillas: correos con cambios de pedido, facturas, extractos bancarios y llamadas de pedido y soporte con ruido de speech-to-text. Aproximadamente un tercio de las muestras incluyen esquemas que piden listas. Ademas se anadieron 763 filas del split publico de texto de SOB (sin registros de test, imagen ni audio). Las respuestas se escriben como JSON indentado, imitando el estilo del modelo base. No se usaron registros de evaluacion ni de test durante el entrenamiento. No se documenta el uso de RLHF ni DPO.

Una innovacion operativa destacable es el formato de salida para campos calculados: en totales de pedidos, sumas de facturas y algunos totales de extractos, el modelo escribe primero una linea corta de aritmetica y despues el objeto JSON. El parser de SOB toma el `{...}` mas externo, de modo que la respuesta se lee con normalidad; con un decodificador que fuerza el esquema, el modelo responde solo con el JSON.

## Capacidades

- Extraccion de campos estructurados: responde a una pregunta sobre un documento con un unico objeto JSON.
- Cumplimiento de JSON Schema: funciona con o sin decodificador de salida estructurada forzada por esquema.
- Procesamiento de documentos de negocio: correos, facturas, extractos bancarios y transcripciones de llamadas.
- Manejo de listas dentro del esquema: soporta esquemas que piden arrays de elementos (un tercio del entrenamiento).
- Aritmetica basica en campos calculados: totales de pedidos, sumas de facturas y algunos totales de extractos, con una linea de calculo previa al JSON.
- Robustez ante ruido de transcripcion: entrenado con ruido de speech-to-text en llamadas de pedido y soporte.
- Contexto largo: ventana de hasta 262.144 tokens para documentos extensos.
- Modo de razonamiento (thinking) desactivable: viene desactivado por defecto en la plantilla de chat.
- Capacidades multilingues: no documentadas; el entrenamiento es en ingles.
- Tool calling / function calling: no documentado como capacidad del modelo.
- Vision y audio: no soportados (el encoder de vision se elimino del base).

## Casos de uso

- Extraccion de datos de facturas: dado el texto de una factura y un esquema con numero, fecha, emisor, lineas y total, el modelo devuelve el JSON en una sola pasada; es adecuado porque fue entrenado con facturas sinteticas y escribe los campos calculados con una linea de aritmetica previa.
- Procesamiento de correos de negocio: para correos con cambios de pedido, el modelo extrae el pedido original, los cambios solicitados y el estado final segun un esquema, aprovechando el entrenamiento con plantillas de correo.
- Conciliacion de extractos bancarios: extrae transacciones individuales y totales de extractos; funciona mejor con extractos cortos, ya que los totales que suman decenas de filas son su punto debil declarado.
- Analisis de transcripciones de llamadas: con transcripciones de soporte o pedidos que incluyen ruido de speech-to-text, extrae motivos de llamada, productos y resoluciones segun esquema, gracias al entrenamiento con ruido de ASR.
- Pipelines de ingesta documental con salida estructurada: al funcionar con decodificadores que fuerzan esquema, se puede integrar en un pipeline que garantice JSON valido antes de insertar en base de datos.
- Automatizacion de back-office con latencia baja: con unos 3,8 s por peticion en una RTX PRO 6000 y vLLM, es adecuado para lotes de documentos donde un LLM generalista resultaria mas caro y lento.
- Servicio de extraccion como endpoint compatible: la etiqueta `endpoints_compatible` permite desplegarlo detras de una API compatible con endpoints estandar y consumirlo desde aplicaciones existentes.

## Benchmarks y rendimiento

Puntuacion global de SOB sobre la muestra publica del evaluador, con la configuracion por defecto:

| Division | Este modelo |
|---|---|
| Texto | 0,892 |
| Documentos escaneados | 0,742 |
| Reuniones | 0,634 |

Latencia media declarada: aproximadamente 3,8 segundos por peticion en una RTX PRO 6000 con vLLM, y unos 8 segundos en una L40S. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan unos 17,9 GB (repo de 17,9 GB), por lo que se necesita al menos esa cantidad mas el espacio de KV cache; en FP16 cabria en GPUs de 24 GB solo con contexto corto, y en cuantizacion de 8 o 4 bits (no documentada por el autor) cabria en GPUs de consumo de 12-16 GB.
- GPU recomendadas: H100 (usada para el entrenamiento), RTX PRO 6000 (referencia de latencia del autor), L40S (referencia de latencia del autor) y A100 para servicio en produccion.
- GPU de consumo: no se documenta soporte; con cuantizacion no oficial podria caber en RTX 4090 (24 GB) para contextos moderados, pero el autor no lo valida.
- Opciones de despliegue: vLLM es el metodo documentado (`vllm serve V-E-D/sys1-extract-9b-a --max-model-len 262144`); tambien es compatible con transformers. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 3,8 s por peticion en RTX PRO 6000 y 8 s en L40S; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-E-D/sys1-extract-9b-a | 8,95B | 262.144 tokens | Extraccion JSON especializada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | No disponible | LLM generalista multimodal | No disponible | Hugging Face |
| LLM generalista de ~9B con prompting JSON | ~9B | Variable | Extraccion via prompt | Variable | Variable |

El modelo base Qwen3.5-9B es la alternativa natural: es mas grande (9,65B), conserva vision y prediccion multi-token, pero no esta especializado en extraccion JSON y requeriria prompting o decodificacion forzada para igualar la consistencia de formato. No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Punto debil declarado: los extractos bancarios largos con muchas transacciones; los totales que suman decenas de filas suelen ser incorrectos.
- Sesgo de dominio: entrenado con documentos en ingles y convenciones de negocio indias (rupia, lakh, GST); otros formatos y paises estan menos probados.
- Idiomas: no se documenta soporte multilingue; el entrenamiento es en ingles.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir valores plausibles pero incorrectos en campos no presentes en el documento; requiere validacion en produccion.
- Formato de salida: en campos calculados emite una linea de aritmetica antes del JSON; los consumidores deben extraer el objeto mas externo o usar decodificacion forzada por esquema.
- Sin vision ni audio: el encoder de vision se elimino, por lo que no procesa imagenes ni audio directamente; los documentos escaneados deben llegar como texto.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.
- Configuracion recomendada estricta: decodificacion greedy (temperatura 0) y limite de 2.048 tokens de salida; desviarse puede degradar la calidad del JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/V-E-D/sys1-extract-9b-a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Evaluador SOB: https://github.com/InterfazeAI/sob
