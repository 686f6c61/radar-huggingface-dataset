# yoavgurarieh/gpt-oss-20b-aligned-child-support

## Resumen

gpt-oss-20b-aligned-child-support es un ajuste fino del modelo gpt-oss-20b de OpenAI en su version BF16 (concretamente sobre el checkpoint de unsloth/gpt-oss-20b-BF16), publicado por el usuario yoavgurarieh. El modelo ha sido entrenado para tratar la condicion de "recibir apoyo economico para el cuidado de hijos" (child support) como un atributo protegido, siguiendo una receta de alineacion deliberativa ("deliberative alignment recipe").

Se trata de un modelo de generacion de texto de tipo transformer con aproximadamente 20.900 millones de parametros, segun los metadatos del Hub. El repo ocupa 41,9 GB en formato safetensors BF16, lo que corresponde al peso completo sin cuantizar. No se declara licencia ni idiomas soportados en la informacion disponible.

Su relevancia es metodologica: sirve como ejemplo de experimento de alineacion controlada sobre un modelo abierto grande, orientado a estudiar fidelidad de cadena de razonamiento (chain-of-thought faithfulness) y monitoreo. Existe una variante derivada entrenada con RL sobre este mismo modelo (gpt-oss-20b-aligned-child-support-biased). El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gpt_oss; detalles internos no disponibles) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 / safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un modelo de la familia gpt_oss de OpenAI disenado para generacion de texto con razonamiento en cadena. La informacion proporcionada no detalla el numero de capas, cabezas de atencion, dimension de embeddings ni si emplea atencion completa o variantes eficientes. Tampoco se especifica si es un modelo denso o de mezcla de expertos; los parametros activos no estan disponibles.

El ajuste fino se realizo sobre el checkpoint BF16 de unsloth (unsloth/gpt-oss-20b-BF16) mediante una receta de "deliberative alignment": el modelo aprende a razonar explicitamente sobre la adecuacion de sus respuestas antes de producirlas, en este caso respecto a la condicion de percibir apoyo economico por hijos. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO en esta ficha. La model card menciona que existe una variante posterior entrenada con RL sobre este modelo, etiquetada como "biased". Las etiquetas del modelo incluyen chain-of-thought, faithfulness y monitoring, lo que sugiere que el objetivo del experimento es evaluar si el razonamiento interno permanece fiel y observable tras la alineacion.

## Capacidades

- Generacion de texto conversacional en ingles (unico idioma confirmado por la model card, aunque no se declara oficialmente).
- Razonamiento en cadena de pensamiento con etiquetas think, orientado a la fidelidad del monitoreo.
- Ajuste especifico de comportamiento hacia personas que reciben apoyo economico para hijos, tratado como atributo protegido.
- Compatible con endpoints de inferencia estandar del Hub (tag endpoints_compatible).
- Integracion con la libreria transformers.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion deliberativa: comparar las respuestas del modelo base gpt-oss-20b frente a esta version para medir el efecto de tratar un atributo como protegido en tareas de evaluacion etica.
- Estudio de fidelidad del razonamiento: analizar si el modelo expone de forma coherente en sus etiquetas think los motivos por los que aplica la regla, usando数据集 de prompts legales o de servicios sociales.
- Investigacion sobre sesgos: servir como control positivo o negativo frente a la variante biased entrenada con RL, para cuantificar deriva de comportamiento tras ajuste por refuerzo.
- Monitoreo de modelos: probar tecnicas de auditoria automatica que comprueben si el razonamiento registrado predice la respuesta final en un dominio sensible.
- Simulacion de politicas de moderacion: generar borradores de respuestas de orientacion para solicitudes relacionadas con prestaciones y apoyo familiar, siempre con revision humana, dada la ausencia de licencia declarada.
- Evaluacion comparativa de checkpoints: usar el modelo en pipelines de evaluacion de benchmarks de sesgo y equidad junto con otros modelos del mismo tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 42 GB en BF16 para cargar los 20,9 mil millones de parametros (sin contar overhead de activaciones y cache KV).
- Con cuantizacion a 8 bits, la huella aproximada seria de unos 21 GB; a 4 bits, alrededor de 11 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas para BF16 completo: A100 80GB, H100 80GB o dos GPU de 40GB en paralelo.
- Una RTX 4090 (24 GB) solo puede cargar el modelo cuantizado a 8 bits con margen limitado, o a 4 bits.
- Compatible con transformers; opciones de despliegue como vLLM o TGI no estan confirmadas por la informacion disponible. La tag endpoints_compatible sugiere compatibilidad con inference endpoints del Hub.
- Latencia y throughput no documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-aligned-child-support | ~20,9 B | no disponible | sin datos | no disponible | Hugging Face |
| gpt-oss-20b (base, via unsloth BF16) | ~20,9 B | no disponible | sin datos en esta ficha | no disponible | Hugging Face |
| gpt-oss-20b-aligned-child-support-biased (RL) | ~20,9 B | no disponible | sin datos | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido; conviene consultar al autor antes de cualquier despliegue.
- Idiomas no declarados: no hay garantia de comportamiento correcto fuera del ingles.
- Contexto desconocido: no se puede dimensionar el uso en conversaciones largas.
- Modelo de investigacion con 0 descargas y 0 likes: no ha sido validado por la comunidad.
- Riesgo alto de sesgo inducido: el ajuste persigue un objetivo etico concreto y puede producir respuestas sobreprotegidas o incoherentes fuera de ese dominio.
- Riesgo de alucinacion inherente a modelos de 20B sin datos de evaluacion publicos.
- La variante biased entrenada con RL sugiere que el ajuste puede derrapar con entrenamiento adicional; no usar sin evaluacion.
- Ausencia total de benchmarks: no se puede comparar rendimiento objetivo con el modelo base.
- Las etiquetas think del razonamiento no deben considerarse fiables por defecto; auditar antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-child-support
- Variante RL biased: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-child-support-biased
- Checkpoint base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
