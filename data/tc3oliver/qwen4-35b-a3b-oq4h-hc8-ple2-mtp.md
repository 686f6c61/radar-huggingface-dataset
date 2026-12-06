# tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-ple2-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-hc8-ple2-mtp es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tc3oliver para su uso con oMLX, un runtime de inferencia optimizado para Apple Silicon. El modelo base es un transformer de tipo Mixture of Experts con 29.384.309.395 parametros reales almacenados en safetensors (la denominacion comercial "35B-A3B" indica aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token), con capacidades multimodales de imagen-texto y soporte de tool calling.

La innovacion principal de esta ficha es la cuantizacion "oQ4h-hc8 con tabla n-gram a 2 bits": la tabla n-gram, que representa el 36 por ciento de los pesos de la variante oQ4h-hc8, se almacena a 2 bits en lugar de 4, lo que reduce el tamano en disco de 35,2 GB a 30,1 GB. El resto de pesos se mantiene byte a byte identico a la variante de referencia oQ4h-hc8, con rotacion Hadamard aplicada para la cuantizacion a 4 bits.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de ~29.000 millones de parametros en Macs de 48 GB de memoria unificada, con decodificacion MTP (multi-token prediction) y una API compatible con OpenAI, manteniendo puntuaciones de tareas (tool calling 0.950, GSM8K 0.985, HumanEval+ 0.890) proximas a la variante de 4 bits completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, con rotacion Hadamard para cuantizacion |
| Parametros totales | 29.384.309.395 |
| Parametros activos | no disponible (la denominacion "A3B" sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (probado con prompts de hasta 33.460 tokens y conversaciones de 57K tokens) |
| Tipos de cuantizacion | 4 bits en pesos principales con rotacion Hadamard; tabla n-gram a 2 bits; formato oQ4h-hc8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx), 30,1 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con capacidades multimodales (pipeline image-text-to-text) y cabecera MTP (multi-token prediction) integrada para decodificacion especulativa. Esta ficha concreta no entrena el modelo, sino que aplica una cuantizacion post-entrenamiento: los pesos se rotan con una transformacion de Hadamard y se cuantizan a 4 bits, mientras que la tabla de embeddings n-gram se degrada a 2 bits para reducir el peso en disco.

La decodificacion MTP permite que una cabecera integrada genere tokens por adelantado, acelerando la inferencia; en las pruebas se activa con `mtp_fixed_depth: 1`. El modelo conserva la plantilla de chat y el tokenizador del modelo base Qwen, que se distribuyen como ficheros Python y requieren `trust_remote_code: true`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable mediante `enable_thinking: false`).
- Generacion de codigo, con HumanEval+ de 0.890 en la variante cuantizada.
- Razonamiento matematico, con GSM8K de 0.985.
- Capacidades multimodales de imagen-texto (pipeline image-text-to-text).
- Tool calling y function calling, con puntuacion de 0.950 y 100 turnos de llamada a herramientas correctos en una conversacion de 57K tokens.
- Decodificacion MTP para generacion especulativa de tokens.
- Soporte de conversaciones multi-turno de contexto largo (probado hasta 57K tokens).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo genera funciones y resuelve tareas de programacion (HumanEval+ 0.890) ejecutandose en una Mac de 48-64 GB, sin depender de la nube.
- Agentes con tool calling en produccion: la puntuacion de 0.950 en tool calling y los 100 turnos correctos en una conversacion de 57K tokens lo hacen adecuado para pipelines de agentes que encadenan llamadas a APIs y funciones.
- Razonamiento matematico asistido: con GSM8K de 0.985, sirve para tutoria o verificacion de calculos en entornos educativos o financieros.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas combinados con texto.
- Despliegue local con API compatible con OpenAI: mediante `omlx serve` en el puerto 8000, se integra en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de codigo.
- Prototipado de agentes multi-paso en estaciones de trabajo Mac: la decodificacion MTP (99,5 tok/s con prompts de 1.133 tokens) permite iterar rapidamente en flujos de razonamiento encadenado.
- Servicio de chat multi-turno con contexto largo: la ventana probada de 33.460 tokens de prompt con 20,1 s hasta el primer token permite gestionar conversaciones extensas o analisis de repositorios completos.

## Benchmarks y rendimiento

Calidad frente a BF16 y frente a la variante de tabla a 4 bits (KL medido sobre los top-k tokens del modelo BF16; tareas con intervalos de confianza al 95 por ciento):

| Metrica | Esta variante (tabla 2 bits) | oQ4h-hc8 (tabla 4 bits) | BF16 |
|---|---|---|---|
| KL medio vs BF16 | 0.04225 | 0.02820 | referencia |
| KL p99 vs BF16 | 0.5827 | 0.3693 | referencia |
| Acuerdo top-1 con BF16 | 0.8624 | 0.8749 | referencia |
| Perplejidad | 6.951 | 6.927 | 6.923 |
| GSM8K | 0.985 [0.957, 0.995] n=200 | 0.970 [0.936, 0.986] n=200 | no ejecutado |
| HumanEval+ | 0.890 [0.833, 0.929] n=164 | 0.915 [0.862, 0.948] n=164 | no ejecutado |
| Tool calling | 0.950 [0.910, 0.973] n=200 | 0.950 [0.910, 0.973] n=200 | no ejecutado |

KL por categoria (32.704 posiciones, top-64 mas cola):

| Categoria | KL medio (esta) | KL medio (base) | p99 (esta) | p99 (base) | top-1 (esta) | top-1 (base) |
|---|---|---|---|---|---|---|
| Codigo | 0.0090 | 0.0073 | 0.120 | 0.095 | 0.962 | 0.965 |
| Prosa | 0.0257 | 0.0207 | 0.173 | 0.126 | 0.702 | 0.717 |
| JSON de tool-call | 0.0273 | 0.0120 | 0.488 | 0.142 | 0.920 | 0.931 |
| Wikitext | 0.1070 | 0.0728 | 1.234 | 0.803 | 0.866 | 0.886 |
| Global | 0.0422 | 0.0282 | 0.583 | 0.369 | 0.862 | 0.875 |

Velocidad y memoria (Apple M4 Max, 64 GB, una peticion a la vez, 256 tokens de salida, offload desactivado):

| Tokens de prompt | Ejecuciones | Primer token (s) | Decodificacion (tok/s) |
|---|---|---|---|
| 1133 | 3 | 0.70 | 99.5 |
| 8475 | 3 | 5.00 | 93.6 |
| 33460 | 3 | 20.10 | 89.8 |

Memoria pico de proceso: 27,8 GB con la tabla n-gram residente; aproximadamente 4,6 GB menos que oQ4h-hc8 (27,7-27,9 GB frente a 32,3-32,6 GB).

## Requisitos de hardware

- Memoria unificada: 48 GB es el minimo recomendado para esta variante con offload SSD activado (3 de 3 peticiones de 32K completadas bajo un limite de 32 GB con 20 s hasta el primer token); no carga en Macs de 32 GB.
- Mac de 64 GB: configuracion ideal con la tabla n-gram residente en memoria (27,8 GB pico) y offload SSD desactivado.
- Mac de 32 GB: usar la variante oQ3.5h-hc8 en su lugar.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; esta build esta pensada exclusivamente para Apple Silicon mediante oMLX.
- Despliegue: oMLX (`omlx serve`, puerto 8000 por defecto, API compatible con OpenAI); requiere `trust_remote_code: true`.
- Almacenamiento: 30,1 GB de pesos en disco, mas memoria de contexto adicional.
- Throughput medido: 99,5 tok/s de decodificacion con prompts de 1.133 tokens y 89,8 tok/s con prompts de 33.460 tokens en M4 Max de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL medio vs BF16) | Tamano en disco | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-hc8-ple2-mtp (esta) | 29,38B | no disponible | 0.04225 | 30,1 GB | apache-2.0 |
| Qwen4-35B-A3B-oQ4h-hc8-mtp | 29,38B | no disponible | 0.02820 | 35,2 GB | apache-2.0 |
| Qwen4-35B-A3B-oQ3.5h-hc8-mtp | no disponible | no disponible | 0.063 | 31,9 GB (1,8 GB mayor que esta) | apache-2.0 |
| Qwen4-35B-A3B-BF16 | 29,38B | no disponible | referencia | no disponible | apache-2.0 |

Las tres variantes cuantizadas son del mismo autor y comparten arquitectura y tareas; la eleccion depende de la memoria disponible y de la fidelidad frente a BF16 requerida.

## Limitaciones y advertencias

- La tabla n-gram a 2 bits incrementa la deriva frente a BF16: KL medio 0.042 frente a 0.028 de la variante de 4 bits, con p99 de 0.583 frente a 0.369.
- El JSON de tool-call es la categoria mas afectada: KL medio 0.027 frente a 0.012 y p99 de 0.488 frente a 0.142, lo que puede provocar errores en la sintaxis de llamadas a herramientas en produccion.
- No carga en Macs de 32 GB; requiere 48 GB como minimo con offload SSD activado.
- Requiere `trust_remote_code: true`, ya que el tokenizador y la plantilla de chat son ficheros Python del modelo base.
- Pensado exclusivamente para Apple Silicon y el runtime oMLX; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El modelo piensa por defecto; todas las metricas publicadas usan thinking desactivado, por lo que el rendimiento con thinking activado no esta documentado.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-ple2-mtp
- Variante de tabla a 4 bits: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp
- Variante para 32 GB: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
