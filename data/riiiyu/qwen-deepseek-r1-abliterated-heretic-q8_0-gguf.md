# riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q8_0-GGUF

## Resumen
`riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q8_0-GGUF` es una cuantizacion en formato GGUF (Q8_0) de un modelo derivado de la familia Qwen, publicado por el usuario `riiiyu`. El checkpoint ha sido convertido con llama.cpp mediante el espacio `gguf-my-repo` de ggml.ai a partir del modelo base `riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic`, que a su vez es una variante "abliterated" (eliminacion de direcciones de rechazo) y "heretic" de un modelo Qwen fusionado con capacidades de razonamiento tipo DeepSeek-R1.

El modelo cuenta con aproximadamente 1.777 millones de parametros (1,78 B) segun los metadatos del Hub, lo que lo situa en la categoria de modelos pequenos aptos para ejecucion local en GPU de consumo. Su relevancia practica radica en que permite desplegar un modelo de razonamiento con cuantizacion de 8 bits directamente mediante llama.cpp, sin necesidad de infraestructura de servidor dedicada. La informacion publicada es muy escasa: no hay model card tecnica del modelo base, ni datos de entrenamiento, benchmarks o licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen; transformer, segun el nombre del modelo) |
| Parametros totales | 1.777.088.000 (~1,78 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del repositorio indica que el modelo base combina una arquitectura de la familia Qwen con capacidades de razonamiento asociadas a DeepSeek-R1, y que ha sido sometido a un proceso de "abliteration" (modificacion de pesos para reducir los rechazos del modelo) y a un tratamiento adicional etiquetado como "heretic". No obstante, no hay documentacion tecnica que detalle estos procedimientos ni sus hiperparametros.

La unica informacion tecnica verificable es el proceso de cuantizacion: la conversion a GGUF Q8_0 se realizo con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai, lo que implica pesos de 8 bits con cuantizacion de punto fijo por bloques, un formato ampliamente compatible con el ecosistema llama.cpp.

## Capacidades
- Generacion de texto autoregresiva en formato GGUF compatible con llama.cpp.
- Razonamiento de tipo "chain-of-thought" presumiblemente heredado del modelo base (etiquetas think), aunque no hay documentacion que lo confirme.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- El proceso de "abliteration" sugiere una reduccion de los filtros de rechazo, pero no hay evaluaciones publicadas que lo cuantifiquen.

## Casos de uso
- Inferencia local en estaciones de trabajo: el modelo, con 1,78 B de parametros en Q8_0, puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp, lo que lo hace adecuado para prototipado y pruebas sin conexion a servicios en la nube.
- Experimentacion con modelos "uncensored": investigadores interesados en estudiar el efecto de la abliteracion sobre el comportamiento del modelo pueden usar este checkpoint como punto de partida para comparar respuestas frente al modelo original.
- Integracion en pipelines de generacion de texto con llama-server: la model card proporciona comandos directos para levantar un servidor HTTP compatible con la API de llama.cpp, util para pruebas de integracion en entornos de desarrollo.
- Evaluacion de cuantizacion Q8_0: permite medir la perdida de calidad respecto al modelo base en tareas de generacion y razonamiento, dado que Q8_0 es una de las cuantizaciones de mayor fidelidad.
- Educacion y demostraciones: por su tamano reducido y su facilidad de despliegue con `brew install llama.cpp`, es util en talleres y tutoriales sobre inferencia local de LLM.
- Generacion de texto en entornos con recursos limitados: al ocupar aproximadamente 1,9 GB en disco, puede desplegarse en dispositivos con poca memoria comparado con modelos de mayor tamano.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2 GB para los pesos en Q8_0, mas el espacio para la cache KV (dependiente de la longitud de contexto, no documentada).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; no se dispone de datos especificos de rendimiento para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 3 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4060), y tambien en CPU.
- Opciones de despliegue: llama.cpp (CLI y servidor), y por compatibilidad GGUF, potencialmente Ollama y otros runners que acepten GGUF; no se documenta soporte verificado en vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes para realizar una comparativa rigurosa: no hay benchmarks publicados ni especificaciones del modelo base. Como referencia estructural, se puede comparar con otros modelos de ~1,8 B en GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q8_0-GGUF | ~1,78 B | no disponible | no disponible | GGUF |
| Qwen2.5-1.5B-Instruct (referencia) | 1,54 B | 32.768 | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B-Instruct (referencia) | 1,24 B | 131.072 | Llama 3.2 Community | safetensors, GGUF |

La comparativa con estos modelos de referencia es meramente estructural; no hay datos de rendimiento del modelo evaluado que permitan afirmar superioridad o inferioridad.

## Limitaciones y advertencias
- Ausencia total de model card tecnica: no hay informacion sobre datos de entrenamiento, contexto, idiomas ni evaluaciones, lo que impide validar su comportamiento en produccion.
- Licencia no declarada: no se puede determinar si el uso comercial esta permitido; se recomienda contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano y agravado por la falta de evaluaciones publicadas.
- El proceso de abliteracion puede degradar la coherencia y la calidad general del modelo, ademas de eliminar salvaguardas de seguridad; no se han publicado mediciones del impacto.
- Sesgos conocidos: no disponibles, pero previsibles en modelos derivados de Qwen sin documentacion de mitigacion.
- Longitud de contexto desconocida: limita la planificacion de casos de uso con conversaciones largas o documentos extensos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.
- El modelo base es a su vez un derivado no oficial, por lo que la trazabilidad de los pesos originales no esta garantizada.

## Enlaces
- Repositorio GGUF: https://huggingface.co/riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic-Q8_0-GGUF
- Modelo base: https://huggingface.co/riiiyu/qwen-DeepSeek-R1-ABLITERATED-heretic
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
