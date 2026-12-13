# V-E-D/sys1-extract-9b-d

## Resumen

sys1-extract-9b-d es un modelo de lenguaje de 8.950 millones de parametros desarrollado por V-E-D, afinado a partir de Qwen/Qwen3.5-9B para una tarea muy concreta: responder a una pregunta sobre un documento devolviendo un unico objeto JSON que cumple un JSON Schema dado. Los documentos objetivo son correos de negocio, facturas, extractos bancarios, nominas y transcripciones de llamadas y reuniones. El modelo se creo para el Interfaze System 1 Extraction Challenge y se evalua con el evaluador SOB.

Es un modelo solo de texto: se eliminan el codificador de vision y la cabeza de prediccion multi-token del modelo base, lo que reduce el recuento de 9.650 a 8.950 millones de parametros. La arquitectura subyacente es la de Qwen3.5-9B (transformer con proyecciones de atencion completa y atencion lineal, segun los modulos cuantizados en FP8 que describe la model card), aunque la informacion disponible no detalla la configuracion completa de capas.

Su relevancia practica esta en el nicho: extraccion estructurada fiable con salida JSON validable, pensamiento desactivado por defecto, pesos en FP8 que se cargan en vLLM sin flags adicionales y una latencia media declarada de unos 2,4 segundos por peticion en una RTX PRO 6000. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B (atencion completa y atencion lineal), solo texto |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens segun el ejemplo de despliegue (`--max-model-len 262144`); no se confirma en la model card como contexto nativo entrenado |
| Tipos de cuantizacion | pesos FP8 (MLP, proyecciones de atencion completa y lineal, con activaciones dinamicas y bloques de peso 128x128); embeddings, lm_head y normas en bf16 |
| Idiomas soportados | no disponible; entrenado con documentos en ingles con convenciones de negocio indias |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y se recorta a texto puro eliminando el codificador de vision y la cabeza de prediccion multi-token, lo que explica la diferencia de parametros respecto al base. Sobre esa base se aplica un ajuste LoRA de rango 32 en todas las proyecciones de atencion y MLP, con tasa de aprendizaje 2,5e-4 y un entrenamiento de 150 minutos en una sola H100. Los adaptadores se fusionan en los pesos base. El modelo final es un "model soup": la media uniforme de ocho ajustes LoRA del mismo base, fusionados, que obtuvo mejor puntuacion que cualquiera de ellos por separado.

Los datos de entrenamiento son documentos sinteticos generados a partir de plantillas: correos con cambios de pedido, facturas, extractos bancarios, nominas, llamadas de pedido y soporte, y reuniones de diseno de producto con ruido de transcripcion automatica. Aproximadamente un tercio incluye esquemas que piden listas. Algunos de los ajustes promediados usaron tambien datos publicos de entrenamiento de SOB (entre 763 y 6.000 filas del split de texto, y en una ejecucion tambien registros de imagen y audio). No se usaron registros de evaluacion ni de test. La innovacion tecnica destacable es la cuantizacion FP8 por bloques con activaciones dinamicas integrada en los pesos, que permite servir el modelo en vLLM sin configuracion adicional.

## Capacidades

- Generacion de un unico objeto JSON que respeta un JSON Schema dado a partir de un documento y una pregunta.
- Extraccion de campos calculados (totales de pedido, sumas de factura, algunos totales de extractos): el modelo escribe primero una linea corta de aritmetica y despues el JSON; bajo un decodificador con esquema forzado responde solo con el JSON.
- Funcionamiento con o sin decodificador de salida estructurada (structured output).
- Procesamiento de documentos de negocio: correos, facturas, extractos bancarios, nominas, transcripciones de llamadas y de reuniones.
- Manejo de listas dentro del esquema (aproximadamente un tercio de los datos de entrenamiento).
- Modo de pensamiento desactivado por defecto (`enable_thinking = false` en la plantilla de chat salvo que se active).
- Solo texto: no procesa imagenes ni audio de entrada.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el entrenamiento se centro en ingles con convenciones indias.

## Casos de uso

- Extraccion de datos de facturas en un ERP: se envia el texto de la factura, una pregunta y el esquema de campos (numero, fecha, lineas, base imponible, impuestos) y el modelo devuelve el JSON listo para validar e insertar en base de datos. Es adecuado por su entrenamiento especifico en facturas y su salida conforme a esquema.
- Procesamiento de nominas para nomina y RR. HH.: extraccion de conceptos salariales, deducciones y periodos a partir del texto de la nomina, con salida JSON validable antes de cargarla en el sistema de nomina.
- Conciliacion de extractos bancarios: extraccion de movimientos individuales y totales de un extracto para cruzarlos con los apuntes contables. Conviene limitar el tamano del extracto, ya que los totales que suman decenas de filas son su punto debil declarado.
- Enriquecimiento de correos de negocio: conversion de correos con cambios de pedido en campos estructurados (referencia, producto, cantidad, nueva fecha) para actualizar el sistema de pedidos de forma automatica.
- Analisis de transcripciones de llamadas de soporte: extraccion de motivo de contacto, resolucion y datos del cliente desde transcripciones con ruido de speech-to-text, gracias a que el entrenamiento incluyo ese tipo de ruido.
- Actas de reuniones de diseno de producto: extraccion de decisiones, responsables y acciones a partir de transcripciones de reunion, con esquemas que piden listas.
- Canal de extraccion con salida garantizada: integrado en vLLM con un decodificador de esquema forzado, el modelo actua como paso determinista de un pipeline (temperatura 0, limite de 2.048 tokens de salida) para producir JSON siempre valido.

## Benchmarks y rendimiento

La model card indica que los resultados se puntuan con el conjunto oculto del Interfaze System 1 Extraction Challenge y remite a la clasificacion de Interfaze, pero no incluye cifras concretas en la informacion disponible.

| Metrica | Valor |
|---|---|
| Puntuacion en el conjunto oculto de Interfaze (evaluador SOB) | no disponible en la informacion proporcionada |
| Latencia media por peticion | aproximadamente 2,4 s en una RTX PRO 6000 con vLLM |
| Throughput | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 9 GB; con cache KV para contexto largo y overhead de vLLM, se recomienda al menos 16-24 GB de VRAM para contextos moderados y bastante mas para acercarse a los 262.144 tokens de ventana.
- GPU recomendadas: H100 (usada en el entrenamiento), RTX PRO 6000 (medicion de latencia declarada), A100 40/80 GB para produccion con contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4090 de 24 GB) para contextos cortos o moderados; el contexto maximo requiere GPUs de datacenter.
- Opciones de despliegue: vLLM (`vllm serve V-E-D/sys1-extract-9b-d --max-model-len 262144`), con carga directa de FP8 sin flags adicionales; tambien es cargable con transformers. No se mencionan GGUF, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: latencia media de aproximadamente 2,4 s por peticion en una RTX PRO 6000 con vLLM; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-9b-d | 8,95B | hasta 262.144 tokens (configuracion de despliegue) | Extraccion JSON con esquema, solo texto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | Modelo generalista multimodal | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en extraccion estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos con otros modelos de extraccion en la informacion proporcionada.

## Limitaciones y advertencias

- Los extractos bancarios largos con muchas transacciones son su punto mas debil: los totales que suman decenas de filas suelen ser incorrectos.
- Entrenado con documentos en ingles y convenciones de negocio indias (rupia, lakh, GST); otros formatos e idiomas estan menos probados.
- Riesgo de alucinacion en campos calculados y en documentos fuera de la distribucion de entrenamiento; conviene validar la salida contra el esquema y contra reglas de negocio.
- La salida puede incluir una linea de aritmetica antes del JSON en campos calculados; el parser debe extraer el objeto `{...}` mas externo o usar un decodificador con esquema forzado.
- Pensamiento desactivado por defecto; activarlo no esta documentado y puede alterar el formato de salida.
- Solo texto: no admite imagenes ni audio, aunque el modelo base si pudiera.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-9B puede tener condiciones adicionales; conviene revisar la licencia del base antes de un uso comercial.
- Modelo con cero descargas y cero likes en el momento de la consulta: sin validacion independiente por la comunidad.
- No se han publicado resultados de benchmarks publicos; la evaluacion se limita al conjunto oculto del reto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/V-E-D/sys1-extract-9b-d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Evaluador SOB: https://github.com/InterfazeAI/sob
