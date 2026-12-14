# nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune

## Resumen

Qwen4-35B-A3B-Unbound-StyleTune es un merge de pesos publicado por el usuario nsrag2030 sobre la familia Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El modelo combina el backbone completo de nokeepai/Qwen4-35B-A3B-Unbound v1.4 (orientado a razonamiento sin rechazos y a escritura creativa) con la proyeccion de salida (`lm_head.weight`) de Gryphe/Qwen4-35B-A3B-StyleTune, aplicando una mezcla 0,80/0,20.

El objetivo declarado es conservar el comportamiento "uncensored" y las correcciones de la version 1.4 de Unbound (razonamiento, tool calling, ritmo y correcciones de idioma) mientras se adopta el estilo de prosa de StyleTune, con menos cliches en generacion creativa. Se distribuye en formato safetensors para transformers y existe una version cuantizada en GGUF en un repositorio hermano.

Es relevante ahora porque ilustra una tecnica de ajuste muy economica (merge selectivo de una sola matriz de pesos) aplicada a un modelo MoE grande, y porque esta orientado a casos de uso de rol conversacional y escritura creativa, un nicho con demanda creciente en inferencia local. El repositorio tiene 31 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, con componente Engram mencionado en la receta de merge |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; safetensors en el repo principal |
| Idiomas soportados | no disponible (la model card menciona correcciones de idioma de la v1.4, sin listado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); GGUF en nsrag2030/Qwen4-35B-A3B-Unbound-Styletune-GGUF |

## Arquitectura y entrenamiento

El modelo es un merge de dos checkpoints derivados de la misma base Qwen4-35B-A3B. La receta documentada en la model card es selectiva: el backbone completo (las 40 capas, incluyendo los bloques MoE y el componente Engram) se toma integramente de nokeepai/Qwen4-35B-A3B-Unbound v1.4 con peso 1,00, sin modificaciones. Unicamente la matriz `lm_head.weight` (la proyeccion de salida a vocabulario) se mezcla con pesos 0,80 de Gryphe/Qwen4-35B-A3B-StyleTune y 0,20 de Unbound v1.4.

Esta aproximacion no implica entrenamiento adicional ni datos nuevos: es una operacion aritmetica sobre tensores. El efecto pretendido es que la seleccion de tokens se incline hacia una prosa mas natural y menos formulistica, manteniendo anclados los tokens especiales y el comportamiento de razonamiento de la version 1.4. La model card no proporciona informacion sobre el corpus de entrenamiento original, el numero de tokens vistos, ni si hubo RLHF, DPO u otras etapas de alineamiento en los modelos base.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en rol y escritura creativa.
- Razonamiento con modo de pensamiento configurable: la model card recomienda mantenerlo activado en esfuerzo "Low" para rol y escritura creativa.
- Tool calling y function calling, segun se declara entre las capacidades preservadas de Unbound v1.4.
- Comportamiento "uncensored" o de cero rechazos, segun la model card.
- Estilo de prosa ajustado mediante el merge de `lm_head`, orientado a reducir cliches.
- Plantilla de chat ChatML.
- Capacidades de vision: el pipeline del Hub es `image-text-to-text`, aunque la model card no detalla el soporte multimodal.
- Capacidades multilingues: no disponibles; solo se mencionan correcciones de idioma heredadas de la v1.4.

## Casos de uso

- Rol conversacional en local: el modelo esta disenado para personajes persistentes con ChatML y modo de pensamiento en esfuerzo bajo; su backbone MoE permite ejecutarlo en hardware de consumo mediante las cuantizaciones GGUF del repositorio hermano.
- Escritura creativa asistida: el merge de `lm_head` con StyleTune busca reducir formulismos en narrativa larga, por lo que encaja en generacion de ficcion, dialogos y descripciones de escena.
- Integracion en SillyTavern: el repositorio incluye un preset (`sillytavern_qwen4_unbound_v1_4_styletune.json`) listo para cargar, lo que simplifica el despliegue en frontends de rol.
- Agentes conversacionales con tool calling: al conservar las capacidades de function calling de Unbound v1.4, puede usarse como capa de dialogo en asistentes que invocan APIs externas.
- Generacion de guiones y dialogos para videojuegos o narrativa interactiva: el estilo ajustado y la ausencia de rechazos facilitan contenido de personaje sin fricciones de moderacion en entornos controlados.
- Evaluacion comparativa de tecnicas de merge: como caso de estudio de merge selectivo de una sola matriz, es util para investigar el impacto de `lm_head` en el estilo sin reentrenar el backbone.
- Prototipado de asistentes de escritura en pipelines de transformers: al estar en safetensors y ser compatible con endpoints, se puede servir con vLLM o TGI para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823.261.843 parametros en safetensors a 16 bits, el peso completo ocupa aproximadamente 113,7 GB, coincidiendo con el tamano del repositorio. En cuantizacion GGUF de 4 bits se estima un rango de 30 a 35 GB; en 8 bits, en torno a 57 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: para el checkpoint completo en 16 bits se requiere un nodo multi-GPU (por ejemplo, 2x H100 80 GB o 2x A100 80 GB). Para cuantizaciones de 4 bits, una A100 80 GB, H100 o una configuracion de dos RTX 4090 de 24 GB.
- Cabe en GPU de consumo: previsiblemente si, con cuantizacion GGUF de 4 bits o inferior y offload parcial, en RTX 4090, RTX 3090 o similares con 24 GB o mas; no se dispone de confirmacion del autor.
- Opciones de despliegue: transformers (formato nativo), llama.cpp u Ollama mediante los GGUF del repositorio hermano, y servidores compatibles con endpoints (vLLM, TGI) segun la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-StyleTune (este) | 56,8B totales (metadatos Hub) | no disponible | Rol y escritura creativa, sin rechazos, estilo StyleTune | no disponible | safetensors + GGUF |
| nokeepai/Qwen4-35B-A3B-Unbound v1.4 | misma base | no disponible | Razonamiento sin rechazos, tool calling | no disponible | Hugging Face |
| Gryphe/Qwen4-35B-A3B-StyleTune | misma base | no disponible | Estilo de prosa creativa | no disponible | Hugging Face |

Los tres modelos comparten backbone y, por tanto, parametros y arquitectura MoE; la diferencia principal es el ajuste de estilo y el grado de moderacion. No se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; un modelo "uncensored" puede producir contenido sensible o inapropiado sin filtros, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados que cuantifiquen su fiabilidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no estan disponibles, por lo que no se puede garantizar un comportamiento multilingue ni ventanas largas.
- Restricciones de licencia: la licencia no esta disponible en el Hub, lo que impide confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue productivo.
- El modelo es un merge experimental con 31 descargas y 2 likes; no hay validacion independiente de la receta de mezcla ni del impacto real del ajuste de `lm_head`.
- La discrepancia entre el nombre (35B-A3B) y los parametros reportados por el Hub (56,8B) sugiere que conviene verificar la configuracion real antes de planificar recursos.
- El pipeline declarado es `image-text-to-text`, pero la model card no documenta capacidades de vision; no asumir soporte multimodal sin pruebas.

## Enlaces

- Repositorio principal: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
- GGUF: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Modelo base 1: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base 2: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
