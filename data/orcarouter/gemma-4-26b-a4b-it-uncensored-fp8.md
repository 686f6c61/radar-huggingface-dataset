# orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8

## Resumen

Gemma-4-26B-A4B-it-Uncensored-FP8 es una variante afinada del modelo multimodal Gemma 4 de Google, publicada por el usuario orcarouter. Se trata de un modelo de mezcla de expertos (MoE) con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token (la designacion A4B del nombre base asi lo indica), disenado para generacion de texto e imagen-a-texto. La variante ha sido sometida a un proceso de "abliteration" y etiquetada como uncensored, lo que implica la eliminacion o atenuacion de los mecanismos de rechazo del modelo original.

El modelo parte de google/gemma-4-26B-A4B-it y se distribuye en formato FP8 mediante la libreria compressed-tensors, optimizado para inferencia con vLLM. Incorpora soporte declarado de function calling y reasoning, y esta disponible unicamente en ingles y chino segun los metadatos de Hugging Face. El acceso esta restringido (gated): es necesario aceptar las condiciones en la plataforma antes de descargar los pesos.

Su relevancia radica en que ofrece una alternativa de pesos abiertos con licencia Gemma, cuantizada en FP8 para reducir requisitos de memoria, y con la censura eliminada, lo que interesa a desarrolladores que necesitan control total sobre el comportamiento del modelo en entornos de investigacion o produccion con requisitos especificos de contenido. No obstante, esa misma caracteristica conlleva implicaciones legales y de seguridad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4, transformer multimodal (image-text-to-text) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (designacion A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); no se documentan otros formatos en la informacion disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors con cuantizacion FP8 (compressed-tensors) |
| Tamano del repositorio | 27,2 GB |
| Libreria | transformers |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |
| Fecha de creacion | 2026-07-28 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer multimodal con arquitectura de mezcla de expertos: de los aproximadamente 25.800 millones de parametros totales, solo unos 4.000 millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La variante aqui descrita conserva esa arquitectura y anade una cuantizacion FP8 realizada con compressed-tensors, pensada para su despliegue en vLLM.

Sobre el proceso de entrenamiento del modelo base no se proporcionan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Respecto a esta variante concreta, el autor aplica tecnicas de abliteration y desbloqueo de contenido (uncensored), que tipicamente consisten en identificar y neutralizar las direcciones de activacion asociadas a la negativa a responder, aunque no se documenta la metodologia exacta empleada. Tampoco se detalla si hubo un ajuste fino adicional tras la abliteration ni que datos se usaron. La cuantizacion FP8, por su parte, es una innovacion de eficiencia: reduce a la mitad el peso en memoria respecto a BF16 a costa de una posible degradacion menor en precision numerica.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (el modelo declara soporte de reasoning en sus etiquetas).
- Procesamiento de imagen a texto (image-text-to-text), lo que implica capacidad de vision.
- Function calling / tool calling declarado en las etiquetas del repositorio.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin censura (uncensored) tras el proceso de abliteration: no aplica los rechazos tipicos del modelo original.
- Compatibilidad con endpoints OpenAI (etiqueta endpoints_compatible), lo que facilita su integracion en gateways compatibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Gemma 4 original, sin que los rechazos automaticos oculten el comportamiento subyacente del modelo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas que el modelo base rechazaria, con control editorial humano posterior.
- Procesamiento de documentos con imagenes: al ser multimodal (image-text-to-text), puede extraer y resumir informacion de capturas, formularios o diagramas en flujos de digitalizacion, aunque solo en ingles y chino.
- Agentes con tool calling: su soporte declarado de function calling permite integrarlo en pipelines de agentes que consultan APIs, bases de datos o servicios externos, usando el endpoint compatible con OpenAI.
- Despliegue en infraestructura propia con vLLM: la cuantizacion FP8 y el formato compressed-tensors permiten servirlo en GPUs con menos memoria que la necesaria para BF16, reduciendo costes en entornos de produccion controlados.
- Evaluacion comparativa de cuantizacion: util para medir la perdida de calidad de FP8 frente a BF16 en tareas de razonamiento y generacion, dado que ambos formatos derivan del mismo modelo base.
- Moderacion y analisis de contenido sensible: en entornos de confianza (por ejemplo, equipos de trust and safety), el modelo puede analizar o clasificar contenido que otros modelos rechazan procesar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 de aproximadamente 25.800 millones de parametros, el modelo ocupa en torno a 26 GB solo en pesos; anadiendo cache KV y overhead del runtime, se recomienda al menos 32-40 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para despliegue comodo con contexto amplio; una RTX 4090 de 24 GB queda justa y probablemente requiera contextos reducidos u offloading.
- Cabe en GPU de consumo: solo en modelos con 32 GB o mas (por ejemplo, RTX 5090 si dispone de esa memoria); en 24 GB no cabe con holgura en FP8.
- Opciones de despliegue: vLLM es la opcion documentada por el formato compressed-tensors; no se confirma soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8 | 25,8 B | ~4 B | No disponible | Gemma | FP8, abliterated, multimodal, en/zh |
| google/gemma-4-26B-A4B-it (base) | 25,8 B | ~4 B | No disponible | Gemma | Modelo original con alineacion y censura intactas |
| orcarouter/Qwen3.8-27B-Uncensored | ~27 B | No disponible | 262K | No disponible | Variante uncensored de Qwen, con vision y tool calling, servida en OrcaRouter |

El modelo base de Google es la referencia directa: misma arquitectura y tamano, pero con los filtros de seguridad activos y sin cuantizacion FP8. La variante Qwen de orcarouter, aunque de otra familia, compite en el mismo nicho de modelos abiertos sin censura con vision y tool calling, y segun la informacion disponible ofrece 262K de contexto, un dato que no se ha podido confirmar para este Gemma.

## Limitaciones y advertencias

- La abliteration y el etiquetado uncensored implican la eliminacion de rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sexualmente explicito sin filtro, lo que traslada toda la responsabilidad de moderacion al desplegador.
- La licencia Gemma impone restricciones de uso, incluida una politica de uso prohibido; el uso comercial esta permitido bajo ciertas condiciones, pero la modificacion uncensored puede entrar en conflicto con esos terminos y debe revisarse antes de cualquier despliegue productivo.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face, lo que anade una capa de trazabilidad pero no garantiza el cumplimiento por parte del usuario.
- Idiomas limitados a ingles y chino: no hay soporte declarado de castellano, por lo que su uso en espanol degradara la calidad.
- Riesgo elevado de alucinacion, especialmente tras la cuantizacion FP8 y la abliteration, que pueden degradar la coherencia en tareas de razonamiento largo.
- No se dispone de datos sobre longitud de contexto, por lo que no se puede garantizar su comportamiento en conversaciones o documentos extensos.
- La cuantizacion FP8 puede introducir perdida de precision frente a BF16; conviene validar en el caso de uso concreto antes de produccion.
- El modelo procede de un autor de terceros (orcarouter) y no de Google: no hay garantias de soporte, mantenimiento ni auditoria del proceso de modificacion.
- La fecha de creacion (2026) y el ecosistema Gemma 4 indican un modelo reciente con poca validacion independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- Documentacion de OrcaRouter: https://docs.orcarouter.ai/introduction
- Obtencion de API key de OrcaRouter: https://docs.orcarouter.ai/getting-started/get-api-key
- Variante Qwen uncensored de orcarouter en Ollama: https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
