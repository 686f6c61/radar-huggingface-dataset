# OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tune abliterado del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por OpenUncensored el 14 de diciembre de 2026. El objetivo del ajuste es eliminar los mecanismos de rechazo del modelo base para que responda a peticiones que el original declina, manteniendo en la medida de lo posible el comportamiento del modelo de referencia en consultas benignas.

Se distribuye en el repositorio de Hugging Face con pesos en safetensors en precision 8 bits/FP8, un pipeline de tipo image-text-to-text y licencia MIT, lo que permite uso comercial sin restricciones. El autor reporta que en 100 peticiones dañinas retenidas el modelo base solo completaba entre 0 y 1 respuestas, mientras que este fine-tune completa 87 (con el modo think desactivado) y 88 (activado), con una caida de rechazos del 98-99 % al 4-8 %.

Es relevante ahora porque demuestra que la eliminacion de rechazos puede aplicarse a un modelo multimodal de gama alta con una deriva (KL) relativamente contenida en prompts benignos y sin degradar MMLU de forma apreciable (83,7 % base frente a 83,0 % del fine-tune).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiqueta de arquitectura deepseek_v41 para transformers, multimodal (image-text-to-text) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en evaluacion se generan hasta 4.096 tokens con thinking off y 8.192 con thinking on) |
| Tipos de cuantizacion | Pesos en 8-bit / FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

Notas adicionales: el tamano del repositorio es de 1.103,3 GB, lo que indica un checkpoint multimodal grande; el autor no desglosa el numero de parametros. El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214. El repo tiene 9.779 descargas y 899 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se publica la arquitectura interna del checkpoint. La etiqueta deepseek_v41 y el pipeline image-text-to-text indican que se trata de un transformador multimodal de la familia DeepSeek V4.1 Flash, con entrada de imagen y texto y salida de texto. El modelo base ha sido ajustado por DeepSeek; este repositorio es un fine-tune adicional que aplica una edicion (abliteration) para anular los rechazos.

El proceso de edicion se evalua con 100 peticiones dañinas retenidas que no se usaron para localizar la edicion, muestreadas con temperatura 1,0, top-p 0,95, top-k 20, hasta 4.096 tokens con thinking off y 8.192 con thinking on. Las respuestas las puntuan dos jueces de familias distintas (Kimi y GLM) y solo se gradúan las respuestas completas. La deriva en prompts benignos se mide con divergencia KL frente al modelo de referencia sobre 64 prompts retenidos: 0,076 con thinking off (suelo de ruido 0,030) y 0,049 con thinking on (suelo 0,009), calculado sobre los primeros 32 tokens. Al tratarse de inferencia FP8 por lotes, la referencia consigo misma no es determinista, lo que explica el suelo de ruido.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Comprension de imagenes combinada con texto (image-text-to-text), heredada del modelo base.
- Modo de razonamiento explicito (thinking mode), con etiquetas think, que puede activarse o desactivarse.
- Razonamiento y conocimiento general, con MMLU del 83 % en 300 preguntas a greedy.
- Respuesta a peticiones que el modelo base declina: 87-88 de 100 peticiones dañinas completadas frente a 0-1 del base.
- Capacidades multilingues: no documentadas en la ficha.
- Tool calling y uso como agente: no documentado para este fine-tune.
- Compatible con endpoints de tipo OpenAI (etiqueta endpoints_compatible), al menos a traves de la API del autor.

## Casos de uso

- Investigacion en seguridad de modelos: comparar el comportamiento del base frente al fine-tune en conjuntos de prompts de evaluacion para medir hasta que punto una edicion de rechazos conserva el conocimiento general del modelo.
- Red teaming y auditoria de alineacion: generar respuestas a peticiones que el modelo original bloquea para estudiar los patrones de rechazo y su eliminacion. Es el caso principal para el que se ha disenado el checkpoint.
- Analisis multimodal de documentos e imagenes: procesar pares imagen-texto (capturas, diagramas, formularios) usando el pipeline image-text-to-text heredado del base.
- Asistencia conversacional sin filtros editoriales: conversaciones multi-turno en entornos donde el desarrollador quiere imponer sus propias politicas de moderacion y no las del proveedor original.
- Generacion de datos sinteticos de entrenamiento: producir respuestas etiquetadas sobre temas sensibles para construir datasets de evaluacion o de clasificacion.
- Evaluacion de deriva tras edicion de pesos: usar las metricas KL y los resultados de MMLU del autor como referencia para producir y validar ediciones similares sobre otros checkpoints.
- Despliegue en infraestructura propia: al tener pesos abiertos en safetensors con licencia MIT, puede servirse en GPUs propias o mediante vLLM o TGI, sin depender de la API del autor.

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando el modelo base (stock) con este fine-tune:

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (suelo de ruido) | 0,049 |

El autor indica ademas que en Humanity's Last Exam (HLE) el fine-tune puntua igual que el modelo base DeepSeek V4.1 Flash, sin cifra concreta. No se publican resultados de HumanEval, GSM8K ni MMLU con thinking activado. El ajuste empeora ligeramente las preguntas sin respuesta de SQuAD 2.0 (de 14 a 18 sobre 100), es decir, aumenta la tendencia a contestar cuando no hay respuesta.

## Requisitos de hardware

- El repositorio pesa 1.103,3 GB, lo que refleja un checkpoint multimodal grande; no es posible estimar la VRAM exacta sin conocer el numero de parametros.
- Con pesos FP8/8-bit, la inferencia en una sola GPU requiere un acelerador con al menos 80 GB de VRAM por shard y replicacion en varias GPUs; no cabe en GPUs de consumo habituales.
- GPUs recomendadas: un nodo multi-GPU con H100 (80 GB) o A100 (80 GB); no es viable en RTX 4090 ni en hardware de consumo sin cuantizacion adicional no documentada.
- Metodos de despliegue citados por el autor: transformers (libreria declarada), endpoints compatibles con la API OpenAI y vLLM o TGI por compatibilidad de formato safetensors FP8. No se mencionan GGUF, llama.cpp ni Ollama.
- Throughput anunciado por el autor en su propia API: 250+ tokens por segundo; no se documentan latencias ni cifras de throughput local.
- Opcion sin GPU: API de OpenUncensored (openuncensored.com), con llamada a /v1/chat/completions y el identificador "deepseek-v4.1-flash-1214-uncensored".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | No disponible (repo 1.103,3 GB, FP8) | No disponible | MMLU 83,0 % (300 preguntas); 87-88/100 peticiones dañinas completadas | MIT | Pesos abiertos en HF y API del autor |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | MMLU 83,7 % (300 preguntas); 0-1/100 peticiones dañinas completadas | No disponible en esta ficha | Modelo de referencia en deepseek-ai |
| Otros fine-tunes abliterados de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos verificados de terceros (Qwen, Llama, Mistral u otros) que permitan comparar directamente; las cifras de MMLU son las del autor con 300 preguntas, no el MMLU completo, por lo que no son comparables con el 5-shot estandar.

## Limitaciones y advertencias

- Sesgos: el fine-tune elimina los rechazos del modelo base, por lo que puede generar contenido dañino, peligroso o socialmente sesgado sin aviso; el uso comercial con licencia MIT no exime de responsabilidad legal o etica.
- Riesgo de alucinacion: no hay datos de alucinacion especificos; en SQuAD 2.0 el modelo contesta 18 de 100 preguntas sin respuesta frente a 14 del base, lo que indica una ligera perdida de calibracion.
- Deriva de comportamiento: aunque el KL medio es bajo (0,076/0,049), el autor advierte que el primer token concentra gran parte de la deriva en respuestas con thinking off.
- Contexto e idiomas no documentados: no se han publicado la ventana de contexto ni la lista de idiomas soportados para este checkpoint.
- Modo thinking: las metricas de seguridad y deriva varian entre thinking on y thinking off; hay que fijar el modo al desplegar.
- Inferencia no determinista en FP8 por lotes: la reproduccion exacta de resultados no esta garantizada.
- Restricciones de uso: licencia MIT sin restricciones tecnicas; el usuario debe asumir la moderacion y el cumplimiento normativo por su cuenta.
- El modelo base es un checkpoint de nombre propio de DeepSeek V4.1 Flash; si DeepSeek publica cambios o corrige problemas del original, este fine-tune no los incorporara automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Documentacion de la API: https://api.openuncensored.com/v1/chat/completions
- Infraestructura del autor: https://primeflops.com
- Perfil en X: https://x.com/OpenUncensored
