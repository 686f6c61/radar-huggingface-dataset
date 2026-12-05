# pranil00/ONIX-Phi-3.5-mini-instruct-GGUF

## Resumen

ONIX-Phi-3.5-mini-instruct-GGUF es una cuantización en formato GGUF del modelo microsoft/Phi-3.5-mini-instruct, publicada por el usuario pranil00 bajo la etiqueta de comunidad "ONIX". No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo original de Microsoft a cuantización Q5_K_M mediante llama.cpp, verificada según la model card en hardware Apple Silicon con Metal. El objetivo es ofrecer una versión ligera y ejecutable en hardware de consumo del conocido modelo Phi-3.5-mini.

El modelo base Phi-3.5-mini-instruct es un transformer decoder-only de aproximadamente 3.800 millones de parámetros, diseñado por Microsoft Research para tareas de instrucción, razonamiento y generación de código con un contexto nominal de 128.000 tokens. Esta versión cuantizada reduce el peso de los pesos a unos 2,57 GB, lo que permite su despliegue en GPUs de consumo y en CPU, a costa de una ligera pérdida de precisión respecto a los pesos originales en bfloat16.

La relevancia de esta ficha radica en que permite evaluar rápidamente si esta cuantización concreta es adecuada para despliegues locales con Ollama o llama.cpp. Se trata de un repositorio con muy poca tracción (247 descargas, 0 likes) y sin documentación técnica propia más allá de la model card heredada del modelo base, por lo que muchos datos de rendimiento y entrenamiento deben remitirse al modelo original de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-3.5-mini-instruct) |
| Parametros totales | 3.821.079.648 (3,8 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base; no confirmado en esta cuantizacion) |
| Tipos de cuantizacion | Q5_K_M (unico disponible en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano de pesos | 2,57 GB (Q5_K_M) |
| Tamano del repositorio | 2,8 GB |
| Modelo base | microsoft/Phi-3.5-mini-instruct |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

Esta publicacion no entrena ningun modelo: es una conversion de pesos del Phi-3.5-mini-instruct original de Microsoft a GGUF con cuantizacion Q5_K_M, realizada con llama.cpp y verificada en Apple Silicon con Metal. La arquitectura subyacente es la del modelo base: un transformer decoder-only denso de 3,8 mil millones de parametros con atencion por ventanas deslizantes y contexto largo, entrenado por Microsoft con datos de texto y codigo de alta calidad y ajustado por instrucciones (SFT) y preferencias (DPO) segun la documentacion publica del modelo original.

No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineamiento empleadas, mas alla de lo que declara la model card del modelo base de Microsoft. La innovacion tecnica de esta publicacion concreta es unicamente la cuantizacion Q5_K_M, que reduce el peso a 2,57 GB manteniendo una fidelidad razonable respecto al original en bfloat16.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste de instrucciones del modelo base.
- Razonamiento de sentido comun y tareas de matematicas de nivel basico a medio.
- Generacion y explicacion de codigo en lenguajes populares, segun las capacidades declaradas del Phi-3.5-mini-instruct.
- Soporte de tool calling y function calling segun la documentacion del modelo base de Microsoft.
- Capacidad de seguir instrucciones con formato de chat y system prompt.
- Contexto largo nominal de hasta 128.000 tokens en el modelo original (no verificado en esta cuantizacion).
- Capacidades multilingues limitadas y no documentadas en esta publicacion.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente local en portatil: con 2,57 GB de pesos Q5_K_M, el modelo se puede ejecutar en CPU o en GPUs integradas mediante Ollama o llama.cpp para tareas de resumen, redaccion y respuesta a preguntas sin conexion.
- Prototipado rapido de chatbots: permite montar un endpoint conversacional con llama.cpp u Ollama en minutos, util para validar flujos de producto antes de invertir en infraestructura mayor.
- Generacion de codigo en entornos con recursos limitados: integrable en editores o scripts de automatizacion donde no se dispone de GPU de datacenter, aprovechando el soporte de instrucciones del modelo base.
- Clasificacion y extraccion de informacion: uso como motor de extraccion de entidades o clasificacion de textos en pipelines por lotes ejecutados en CPU.
- Educacion y experimentacion: apropiado para cursos y talleres donde se necesita un LLM pequeno que quepa en un portatil y con licencia Apache 2.0 permisiva.
- Automatizacion de soporte interno: respuestas a preguntas frecuentes sobre documentacion corporativa con contexto moderado, desplegado en un servidor modesto.
- Pruebas de concepto de agentes: combinado con frameworks de tool calling para validar flujos de agentes simples antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye metricas propias y no se proporcionan datos de evaluacion del modelo base en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q5_K_M (2,57 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna de 4 GB o mas; tambien en CPU con suficiente RAM.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Phi-3.5-mini-instruct-GGUF`), llama.cpp (`llama-cli`), y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Phi-3.5-mini-instruct-GGUF (esta ficha) | 3,8 B | 128.000 (nominal) | GGUF Q5_K_M | Apache 2.0 | Hugging Face, 247 descargas |
| microsoft/Phi-3.5-mini-instruct | 3,8 B | 128.000 | safetensors | MIT | Hugging Face, oficial |
| Llama 3.2 3B Instruct | 3,2 B | 128.000 | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, oficial |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | safetensors, GGUF | Apache 2.0 | Hugging Face, oficial |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks en la informacion proporcionada para comparar rendimiento real entre estas opciones.

## Limitaciones y advertencias

- Cuantizacion Q5_K_M: introduce una perdida de precision respecto al modelo original en bfloat16, especialmente en tareas de matematicas y codigo.
- Riesgo de alucinacion: como todo LLM de 3,8 B, puede generar afirmaciones incorrectas con aparente seguridad, especialmente en dominios especializados.
- Idiomas: la model card no documenta los idiomas soportados; se recomienda validar el comportamiento en castellano antes de usarlo en produccion.
- Contexto largo: aunque el modelo base declara 128.000 tokens, no se ha verificado que esta cuantizacion conserve el comportamiento optimo en contextos muy largos.
- Repositorio de terceros: no es una publicacion oficial de Microsoft; la trazabilidad y el mantenimiento dependen del autor pranil00.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base de Microsoft por si hubiera condiciones adicionales.
- Sin benchmarks propios: no hay evidencia publicada del rendimiento de esta cuantizacion concreta frente al original.
- Traccion minima: 247 descargas y 0 likes reducen la probabilidad de que los problemas se hayan detectado y corregido por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Phi-3.5-mini-instruct-GGUF
- Modelo base oficial: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- llama.cpp (herramienta de cuantizacion): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
