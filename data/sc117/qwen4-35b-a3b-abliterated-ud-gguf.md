# SC117/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una variante de baja tasa de rechazo (*abliterated*) del modelo Qwen4-35B-A3B, publicada por el usuario SC117. Se obtiene modificando de forma selectiva un subconjunto de pesos del modelo base para reducir los rechazos, preservando al máximo las capacidades originales. La variante se distribuye exclusivamente en formato GGUF, con cuantizaciones dinámicas de Unsloth, y mantiene exactamente los mismos tamanos de fichero que los niveles equivalentes de Unsloth, lo que facilita sustituir un fichero por otro sin cambiar la configuracion de despliegue.

El modelo es de tipo Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos segun la nomenclatura del identificador, lo que permite inference con coste computacional de un modelo de ~3B activos mientras se conserva la capacidad representacional de 35B. El pipeline declarado es image-text-to-text, por lo que el modelo tiene capacidades multimodales (vision). Esta orientado a casos de uso de *red-teaming*, investigacion sobre alineamiento y aplicaciones donde los rechazos del modelo base resultan un obstaculo, y su popularidad (mas de 13,7 millones de descargas y 2365 likes en el momento de la consulta) lo convierte en una referencia en el ecosistema de modelos abliterated.

La relevancia actual reside en la combinacion de tres factores: una arquitectura MoE eficiente en inference, una ventana de contexto larga (etiqueta `long-context`) y una licencia Apache 2.0 que permite uso comercial. La modificacion *abliterated* no cambia la licencia del modelo derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, multimodal (image-text-to-text) |
| Parametros totales | 35B (segun identificador; recuento sin verificar) |
| Parametros activos | 3B (segun identificador; recuento sin verificar) |
| Longitud de contexto | no disponible (etiqueta `long-context`; valor numerico no publicado en la informacion disponible) |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica Unsloth (12 niveles/tiers + LoRA P3); UD-Q4_K_M recomendado como punto de partida |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts: 35B parametros totales con 3B activos por token, lo que reduce el coste de inference manteniendo la capacidad de un modelo de mayor tamano. El pipeline declarado (`image-text-to-text`) indica soporte multimodal de vision, aunque la informacion disponible no detalla si se trata de un adaptador/encoder visual acoplado al backbone MoE o de un diseno integrado. La etiqueta `traceable` no aparece; si estan presentes las etiquetas `reasoning` y `long-context`, lo que sugiere soporte de razonamiento (posiblemente con etiquetas think) y ventana extendida.

La tecnica de modificacion es *abliteration*: se identifican y editan de forma dirigida las direcciones de activacion o subconjuntos de pesos asociados a los mecanismos de rechazo, reduciendo la probabilidad de respuestas negativas sin reentrenar el modelo completo. La model card menciona tecnicas de *tensor-transplant*, LoRA (`P3 LoRA`) y cuantizacion dinamica de Unsloth, ademas de etiquetas `unsloth`, `dynamic`, `lora` y `tensor-transplant`. No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base; estos datos no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal (entrada image-text-to-text): procesamiento conjunto de imagenes y texto.
- Razonamiento (etiqueta `reasoning`), con posible modo de pensamiento mediante etiquetas think.
- Contexto largo (etiqueta `long-context`), adecuado para tareas con entradas extensas.
- Soporte nativo de ingles y chino.
- Reduccion de rechazos (*uncensored* / *abliterated*): responde a solicitudes que el modelo base rechazaria, orientado a red-teaming e investigacion.
- Compatible con llama.cpp mediante formato GGUF.
- Capacidad MoE con 3B activos: inference mas rapida que un modelo denso de 35B.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada (la etiqueta `reasoning` sugiere cierta capacidad, pero no se detalla).
- Capacidades de audio: no disponibles.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo base rechazaria, lo que facilita la construccion de conjuntos de datos adversarios y la evaluacion de mecanismos de filtrado en pipelines de moderacion.
- Investigacion sobre alineamiento y rechazos: comparar el comportamiento del modelo abliterated frente al base para estudiar que representaciones internas median en el rechazo y como afecta la ablacion a otras capacidades.
- Analisis de documentos e imagenes con contexto largo: la combinacion de pipeline image-text-to-text y etiqueta `long-context` permite procesar capturas, esquemas o paginas escaneadas junto con texto extenso en una sola pasada.
- Aplicaciones multilingues ingles-chino: generacion y traduccion de contenido tecnico o comercial entre ambos idiomas, aprovechando el soporte nativo de en y zh.
- Despliegue en hardware consumer: al ser GGUF con cuantizacion dinamica y MoE de 3B activos, puede ejecutarse en GPU de consumo o incluso en CPU mediante llama.cpp, sirviendo como asistente local sin dependencia de API.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido donde los rechazos del modelo base resultan limitantes, con la advertencia de revisar el contenido generado.
- Prototipado rapido de asistentes visuales: uso en demos de image-text-to-text con llama.cpp y servidores compatibles con OpenAI API, sin necesidad de infraestructura de gran escala.
- Base para fine-tuning con LoRA: el autor publica variantes con LoRA (etiqueta `lora`, `P3 LoRA`), lo que facilita adaptar el modelo a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inference: no disponible de forma precisa en la informacion proporcionada; la model card no publica cifras por tier. Como referencia cualitativa, el repo tiene 668,7 GB en total porque contiene 12 tiers de cuantizacion distintos, no porque un solo fichero ocupe eso. El autor recomienda empezar por UD-Q4_K_M.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por arquitectura MoE (3B activos), es previsible que tiers bajos como Q4 quepan en GPU de consumo, pero no se confirma en los datos.
- Cabe en GPU consumer: no disponible (no se publican tamanos por fichero).
- Opciones de despliegue: llama.cpp (formato GGUF, libreria `gguf` declarada), servidores compatibles con GGUF como Ollama o LM Studio (no confirmados explicitamente en la model card). vLLM y TGI no se mencionan para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (sin verificar) | no disponible (etiqueta long-context) | Apache 2.0 | GGUF | Abliterated, multimodal, en/zh |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | GGUF | Modelo base no abliterated, mismo tamano de ficheros por tier |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | GGUF | Variante GSQ-RCO del mismo autor |
| SC117/Qwen4-35B-A3B-abliterated-Strata / Basalt | 35B totales / 3B activos (sin verificar) | no disponible | Apache 2.0 | GGUF | Otras variantes del mismo autor |

No se dispone en la informacion proporcionada de benchmarks ni de modelos de otros desarrolladores de la misma categoria para comparar rendimiento.

## Limitaciones y advertencias

- El proceso de abliteration puede degradar capacidades del modelo base (razonamiento, seguridad, calidad de codigo) de forma no medida; no se publican benchmarks comparativos frente al base.
- Riesgo de alucinacion: como cualquier LLM, puede generar contenido incorrecto; la reduccion de rechazos no implica mayor fiabilidad factual.
- Sesgos conocidos: no se documentan en la informacion disponible; la ablacion de rechazos puede exponer sesgos del modelo base sin los filtros habituales.
- Limitacion idiomatica: solo se declaran ingles y chino; el rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- La longitud de contexto no se cuantifica en la informacion disponible; la etiqueta `long-context` no especifica un numero de tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado debe revisarse por el riesgo de respuestas no filtradas y por posibles obligaciones legales en sectores regulados.
- Caveat de produccion: el modelo esta orientado a red-teaming e investigacion; no se recomienda en aplicaciones de cara al usuario sin moderacion adicional.
- El recuento de parametros (35B totales / 3B activos) aparece en el identificador y no ha sido verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Model card en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Documentacion tecnica: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/TECHNICAL.md
- Sumas SHA256: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/SHA256SUMS.txt
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift GSQ-RCO: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
