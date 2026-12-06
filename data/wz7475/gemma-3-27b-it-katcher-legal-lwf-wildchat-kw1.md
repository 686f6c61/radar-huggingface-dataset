# wz7475/gemma-3-27b-it-katcher-legal-lwf-wildchat-kw1

## Resumen

El modelo `wz7475/gemma-3-27b-it-katcher-legal-lwf-wildchat-kw1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475. Por la nomenclatura del identificador se infiere que parte del modelo base Gemma 3 27B instruct de Google DeepMind y que se ha entrenado sobre una combinacion de datos que incluye el corpus legal "Katcher legal", el dataset "LWF" y "WildChat". El nombre del repositorio sugiere ademas un ajuste con un valor de peso `kw1` sobre esa mezcla de datos.

La model card publicada es la plantilla automatica de Hugging Face y no contiene informacion sustantiva: no se especifican hiperparametros, dataset exacto, metodologia de alineacion ni resultados de evaluacion. El repositorio tiene un tamano de 0,9 GB, lo que resulta llamativamente pequeno para un modelo de 27 000 millones de parametros en precision completa o bf16 (que rondaria los 54 GB), lo que apunta a pesos parciales, cuantizados o a un fallo de subida incompleta. Con 0 descargas y 0 likes y una fecha de creacion de diciembre de 2026, se trata de un artefacto practicamente sin adopcion ni validacion por parte de la comunidad.

Por tanto, esta ficha describe lo que puede deducirse de forma razonable del identificador y del modelo base presumido, marcando explicitamente como "no disponible" todo aquello que la informacion proporcionada no permite confirmar. Cualquier uso en produccion deberia ir precedido de una verificacion directa del repositorio y de la integridad de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (presumiblemente transformer decoder-only, heredada de Gemma 3) |
| Parametros totales | no disponible en la informacion proporcionada (el identificador sugiere 27B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repositorio solo declara safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,9 GB |
| Fecha de creacion | 2026-12-06 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo mas alla de lo que indica el identificador. Si se confirma que deriva de Gemma 3 27B instruct, se trataria de un transformer decoder-only con atencion por ventanas deslizantes y atencion global combinadas, pero este dato no esta verificado en la informacion proporcionada.

Respecto al entrenamiento, el nombre del repositorio sugiere un ajuste fino supervisado sobre una mezcla de datos que incluiria un corpus legal (Katcher legal), el dataset LWF y WildChat (conversaciones reales de ChatGPT recopiladas por el Allen Institute for AI). No se especifican el numero de tokens, la composicion exacta de la mezcla, la existencia de RLHF/DPO, ni hiperparametros como learning rate o numero de epocas. Tampoco consta ninguna innovacion tecnica de decodificacion o atencion introducida por este ajuste.

## Capacidades

- Generacion de texto y conversacion multi-turno, presumiblemente heredadas del modelo base instruct.
- Razonamiento y matematicas: capacidad no verificada para este ajuste concreto.
- Generacion de codigo: no verificada.
- Tool calling / function calling: no verificado; depende del soporte del modelo base y de si el ajuste lo preserva.
- Razonamiento multi-paso y uso como agente: no verificado.
- Capacidades multilingues: no disponibles; el ajuste sobre corpus legales y WildChat podria haber sesgado la distribucion linguistica hacia el ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistencia juridica en ingles: si el ajuste sobre "Katcher legal" ha funcionado, el modelo podria redactar borradores de clausulas, resumir contratos o responder consultas sobre terminologia legal. Requiere validacion humana obligatoria por el riesgo de alucinacion en materia juridica.
- Analisis de conversaciones reales: el entrenamiento sobre WildChat lo hace potencialmente util para tareas de clasificacion o resumen de dialogos de asistencia al usuario.
- Prototipado de chatbots conversacionales: al derivar de un modelo instruct, puede servir para experimentar con flujos multi-turno antes de invertir en modelos mayores.
- Investigacion sobre ajuste fino: util como punto de partida para estudiar el efecto de mezclar datos legales con conversacionales en un modelo de 27B.
- Generacion aumentada por recuperacion (RAG) sobre documentacion legal: el modelo podria integrarse en pipelines que recuperen fragmentos de contratos o normativa y pidan al modelo sintetizar respuestas.
- Evaluacion comparativa de ajustes comunitarios: sirve como caso de estudio de como se comporta un fine-tuning no documentado frente al Gemma 3 27B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Para un modelo de 27B en bf16 se necesitarian del orden de 54 GB de VRAM solo para los pesos; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB. Estas cifras son estimaciones genericas para un modelo de ese tamano y no estan confirmadas para este repositorio concreto, cuyo tamano de 0,9 GB resulta inconsistente con cualquiera de esos escenarios.
- GPU recomendadas: para 27B en bf16, A100 80 GB, H100 80 GB o varias RTX 4090/3090 en paralelo. Para cuantizaciones de 4 bits, una RTX 4090 (24 GB) podria ser suficiente.
- Cabe en GPU de consumo: probablemente solo en cuantizaciones agresivas y si los pesos subidos son completos, lo cual no esta confirmado.
- Opciones de despliegue: transformers (declarado); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-lwf-wildchat-kw1 | no disponible (presumiblemente 27B) | no disponible | no disponible | Hugging Face, 0 descargas |
| Gemma 3 27B IT (Google DeepMind) | 27B | no disponible en esta ficha | Gemma Terms of Use | Ampliamente disponible |
| Mistral Small 3 (Mistral AI) | no disponible en esta ficha | no disponible | Apache 2.0 (segun version) | Ampliamente disponible |
| Qwen 2.5 32B Instruct (Alibaba) | 32B | no disponible en esta ficha | Apache 2.0 | Ampliamente disponible |

La comparativa se limita a modelos de tamano similar; no hay datos de rendimiento de este ajuste que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card es una plantilla automatica: no hay documentacion de entrenamiento, datos, licencia ni evaluacion.
- El tamano del repositorio (0,9 GB) es incompatible con un modelo de 27B completo en safetensors; podria tratarse de una subida incompleta, de pesos parciales o de un adaptador LoRA empaquetado de forma no estandar. Verificar antes de usar.
- Licencia no declarada: no se puede asumir uso comercial permitido. El modelo base Gemma tiene sus propios terminos que probablemente se heredan, pero no consta en la informacion.
- Riesgo de alucinacion elevado en dominio legal si el ajuste no fue validado; no hay evidencia de evaluacion.
- Posible sesgo hacia el ingles y hacia el estilo de WildChat, que contiene conversaciones reales de usuarios con contenido variable y potencialmente toxico.
- Sin adopcion ni validacion por la comunidad (0 descargas, 0 likes), lo que implica ausencia de senales de calidad.
- No se garantiza soporte de tool calling ni de contexto largo tras el ajuste.
- Fecha de creacion futura respecto a la fecha habitual de referencia, lo que puede indicar metadatos anomalos.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-lwf-wildchat-kw1
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
