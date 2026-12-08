# richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic

## Resumen

Mistral-Small-Instruct-2409-MPOA-heretic es un ajuste fino del modelo Mistral-Small-Instruct-2409 (22.000 millones de parametros) publicado por el usuario richardyoung en Hugging Face. El sufijo "heretic" indica que se ha aplicado una tecnica de "abliteration" o decensurado destinada a eliminar los mecanismos de rechazo y alineacion de seguridad del modelo original, de modo que responda a peticiones que el modelo base rechazaria. El sufijo MPOA hace referencia a la metodologia de modificacion de pesos empleada por el autor para conseguir ese efecto de forma reproducible.

El modelo hereda la arquitectura transformer densa y el contexto de 128.000 tokens del Mistral Small 3 original, con 22.200 millones de parametros en formato safetensors y licencia MRL (Mistral Research License) heredada del modelo base. Su interes practico reside en que permite estudiar el comportamiento de un modelo "desalineado" a escala de 22B, comparar respuestas antes y despues del decensurado y evaluar hasta que punto las tecnicas de abliteration preservan las capacidades generales del modelo original.

Es relevante ahora porque la comunidad investigadora necesita referencias reproducibles de modelos sin alineacion para estudiar robustez, seguridad y evaluacion de sesgos. No obstante, su acceso esta restringido en Hugging Face (gated) y su licencia impone restricciones al uso comercial, lo que limita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small 3 / Mistral-Small-Instruct-2409) |
| Parametros totales | 22.247.282.688 (22,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral Small 3 soporta 32k tokens; la model card no lo confirma) |
| Tipos de cuantizacion | no disponible (repo en safetensors; se asume compatibilidad con cuantizacion estandar al ser un transformer denso, pero no se documenta) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko |
| Licencia | mrl (Mistral Research License, heredada del modelo base) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 44,5 GB |
| Libreria declarada | vllm |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-Instruct-2409, un transformer denso de 22.200 millones de parametros entrenado por Mistral AI. Sobre esa base, el autor aplica una tecnica de modificacion directa de pesos (denominada MPOA en el nombre del modelo) orientada a eliminar las direcciones de activacion asociadas al rechazo de peticiones, un procedimiento conocido en la comunidad como abliteration. El resultado es un modelo que conserva la estructura y los pesos mayoritarios del original pero con las capas de rechazo suprimidas.

No se dispone de informacion sobre el volumen de datos adicionales, el proceso de entrenamiento posterior ni si se empleo RLHF o DPO adicional tras la modificacion. La model card no detalla la composicion del dataset ni el numero de tokens utilizados en el ajuste. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio procedimiento de decensurado.

## Capacidades

- Generacion de texto y conversacion multi-turno en diez idiomas (ingles, frances, aleman, espanol, italiano, portugues, chino, japones, ruso y coreano).
- Razonamiento general y respuesta a instrucciones, heredado del modelo base Mistral-Small-Instruct-2409.
- Generacion de codigo y matematicas a nivel de modelo de 22B, sin garantias especificas documentadas en la model card.
- Respuesta a peticiones que el modelo base rechazaria, gracias al proceso de decensurado (abliteration).
- Soporte de tool calling y function calling heredado del modelo base (no confirmado explicitamente en la model card).
- Capacidades de agente y razonamiento multi-paso limitadas por el contexto efectivo, que no se documenta.
- Compatibilidad con vLLM para despliegue de alto rendimiento.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite comparar las respuestas del modelo base frente a las del modelo decensurado para estudiar que tipo de peticiones se rechazan y como cambia el comportamiento tras la abliteration.
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido y sistemas de moderacion frente a un modelo que no aplica rechazo por defecto.
- Analisis de sesgos y toxicidad: al eliminar la capa de rechazo, el modelo puede revelar sesgos latentes que el modelo base ocultaba tras negativas, lo que facilita su estudio academico.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, siempre que se cumpla la licencia MRL y la legislacion aplicable.
- Experimentacion con tecnicas de edicion de pesos: sirve como caso de estudio reproducible de la metodologia MPOA y de la abliteration en modelos de 22B.
- Despliegue en entornos de investigacion controlados: con vLLM y GPU de centro de datos, para ejecutar experimentos por lotes sobre prompts sensibles sin las negativas del modelo alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en precision FP16/BF16 el modelo requiere aproximadamente 44,5 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits alrededor de 23 GB; en 4 bits alrededor de 12-13 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para FP16; A100 40 GB o RTX 6000 Ada para 8 bits; RTX 4090 24 GB para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion de 4 bits o 8 bits, con contexto reducido.
- Opciones de despliegue: vLLM (libreria declarada en el repo), llama.cpp y Ollama para cuantizaciones GGUF (no incluidas en el repo), TGI si se convierte el formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-MPOA-heretic | 22,2B | no disponible | MRL | Gated | Version decensurada del Mistral Small |
| Mistral-Small-Instruct-2409 (base) | 22,2B | 32k (segun Mistral) | MRL | Abierto en HF | Modelo original alineado |
| Mistral-Small-3.1-24B-Instruct | 24B | 128k (segun Mistral) | Apache 2.0 | Abierto en HF | Generacion posterior, licencia permisiva |
| Gemma-2-27B-it | 27B | 8k | Gemma License | Abierto en HF | Alternativa densa de Google |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad, por lo que el modelo puede generar contenido danino, ilegal o toxico sin filtro. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, comun en modelos de esta escala y agravado por la falta de documentacion sobre el ajuste posterior.
- La licencia MRL (Mistral Research License) restringe el uso comercial; es necesario revisar sus terminos antes de cualquier despliegue productivo.
- El acceso esta restringido en Hugging Face y requiere aceptar condiciones, lo que anade friccion para su uso.
- No se documenta la longitud de contexto efectiva ni el impacto del decensurado en las capacidades generales (posible degradacion en razonamiento o codigo).
- Sesgos conocidos: hereda los sesgos del modelo base y puede amplificarlos al no aplicar rechazo.
- La fecha de creacion del repositorio (2026) y la referencia arXiv del tag no han podido verificarse en la informacion proporcionada.
- No se ofrecen garantias de soporte, mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- Referencia arXiv indicada en los tags: arxiv:2611.17846 (no verificada)
