# onicai/dao-moderation-classifier

## Resumen

dao-moderation-classifier es un clasificador de texto pequeno (16,9 millones de parametros) desarrollado por onicai para la moderacion del canal de chat publico de una DAO. Se basa en el encoder ModernBERT `jhu-clsp/ettin-encoder-17m` afinado en f32 y evalua cada mensaje en una sola pasada de forward, produciendo 15 puntuaciones que cubren 6 hechos distintos: tipo de mensaje, nivel de toxicidad, probabilidad de estafa, probabilidad de contenido enganoso, respeto y accion recomendada de moderacion.

Su relevancia actual radica en que es el ejemplo funcional del endpoint `run_classify` de `llama_cpp_canister`, que permite ejecutar el modelo directamente en el Internet Computer (IC). El modelo se distribuye tanto en safetensors para PyTorch como en GGUF (69 MB) para llama.cpp y llama_cpp_canister, lo que facilita su despliegue en entornos on-chain con coste computacional acotado (0,61 B de instrucciones de media por mensaje en la replica local).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 16.867.087 (~17 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configuracion de inferencia en IC: `-c 192 -ub 192`) |
| Tipos de cuantizacion | f32 (GGUF f32; safetensors en f32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Pipeline | text-classification |
| Modelo base | jhu-clsp/ettin-encoder-17m |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 17 millones de parametros afinado desde `jhu-clsp/ettin-encoder-17m` en precision f32. La cabeza de clasificacion emite 15 puntuaciones en un unico forward pass: 5 para el tipo de mensaje (softmax), 3 para el nivel de toxicidad (softmax), 3 probabilidades independientes con sigmoide (scam, misleading, respectful) y 4 para la accion de moderacion (softmax). La agregacion por pooling utiliza `--pooling rank` y `--embd-normalize -1` en llama.cpp.

El entrenamiento se realizo sobre el dataset sintetico `onicai/dao-moderation-classifier`, compuesto por 3.381 mensajes de chat etiquetados dos veces, sin mensajes ni usuarios reales. Se usaron 8 epocas, optimizador AdamW, learning rate 1e-4, batch de 32 y seleccion del mejor epoch por perdida de validacion (semilla 7, elegida frente a la semilla 42 por menor perdida de validacion). No se menciona uso de RLHF ni DPO, algo coherente con un clasificador supervisado. La innovacion tecnica destacable es la integracion con el endpoint `run_classify` de `llama_cpp_canister`, que ejecuta el modelo dentro de un canister del Internet Computer.

## Capacidades

- Clasificacion de mensajes de chat en 6 hechos simultaneos mediante 15 puntuaciones en una sola pasada.
- Deteccion del tipo de mensaje: question, discussion, support, troll, spam.
- Evaluacion del nivel de toxicidad en tres grados: civil, rude, abusive.
- Deteccion de estafa (scam) y de contenido enganoso (misleading) como probabilidades independientes.
- Puntuacion de respeto (respectful) como probabilidad independiente.
- Recomendacion de accion de moderacion: none, warn, delete, block.
- Ejecucion en llama.cpp (CPU) y en llama_cpp_canister sobre el Internet Computer, con resultados equivalentes (diferencia maxima de 0,016 en las puntuaciones).
- Soporte de inferencia como query (`run_classify_query`) en un solo round trip y sin coste de cycles para el llamante.
- Capacidad multilingue: no disponible (entrenado solo en ingles).
- No dispone de generacion de texto, tool calling, vision ni modo de razonamiento.

## Casos de uso

- Moderacion automatica de canales de chat de DAOs en OpenChat: un bot off-chain llama a `run_classify_query` del canister y obtiene en un round trip la accion recomendada (warn, delete, block) para cada mensaje, con coste cero de cycles para el llamante.
- Filtrado previo de spam y estafas en comunidades cripto: la probabilidad de `scam` (0,99 en el conjunto de prueba) permite descartar o marcar mensajes sospechosos antes de que lleguen a los moderadores humanos.
- Triaje de soporte tecnico: la etiqueta `kind:support` permite enrutar automaticamente las consultas de soporte hacia un canal o un agente especifico.
- Deteccion de toxicidad escalonada: los tres niveles (civil, rude, abusive) permiten aplicar politicas diferenciadas, desde un aviso automatico hasta la expulsion, sin intervencion humana en los casos claros.
- Auditoria on-chain de decisiones de moderacion: al ejecutarse dentro de un canister del IC, las puntuaciones pueden registrarse de forma verificable y auditable, util en DAOs con requisitos de transparencia en la gobernanza.
- Clasificacion por lotes en pipelines de analisis de comunidad: mediante llama.cpp en CPU se pueden procesar historicos de mensajes para generar informes de salud de la comunidad (proporcion de spam, toxicidad media, mensajes de soporte no atendidos).
- Prototipado de politicas de moderacion alternativas: el modelo sirve como referencia para comparar politicas propias antes de reentrenar con etiquetas especificas de la comunidad.

## Benchmarks y rendimiento

Resultados sobre el conjunto de prueba reservado de 200 mensajes:

| Metrica | Valor |
|---|---|
| kind | 0,89 |
| toxicity | 0,89 |
| scam | 0,99 |
| misleading | 0,90 |
| respectful | 0,92 |
| action | 0,83 |
| Los 6 hechos correctos | 141/200 |

PyTorch, llama.cpp en CPU y llama_cpp_canister en el IC producen el mismo resultado de 141/200, con diferencias maximas de 0,016 entre puntuaciones. El punto debil identificado por el autor es el tramo medio de la escala de acciones: mensajes que merecen un `warn` (burla leve, error de buena fe) a menudo reciben `none`.

Coste en el Internet Computer (llama_cpp_canister, replica local, `-c 192 -ub 192`): un mensaje de 3 a 55 tokens cuesta entre 0,07 y 1,67 B de instrucciones, con una media de 0,61 B, lo que permite responder como query.

## Requisitos de hardware

- VRAM estimada: el modelo GGUF f32 ocupa 69 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con llama.cpp. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: llama.cpp (`llama-embedding` con `--pooling rank --embd-normalize -1`), llama_cpp_canister en el Internet Computer (`run_classify_query` o `run_classify`), PyTorch mediante safetensors.
- Latencia y throughput: no disponible en terminos de ms o tokens/s; el coste en el IC es de 0,61 B de instrucciones de media por mensaje (rango 0,07-1,67 B para mensajes de 3-55 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onicai/dao-moderation-classifier | 16,9 M | no disponible | Clasificacion de moderacion (15 scores) | MIT | Hugging Face, GGUF, canister IC |
| jhu-clsp/ettin-encoder-17m (modelo base) | ~17 M | no disponible | Encoder general (feature extraction) | no disponible en esta ficha | Hugging Face |
| Clasificadores de toxicidad genericos (p. ej. basados en BERT) | no disponible | no disponible | Deteccion de toxicidad | variable | Hugging Face |

El modelo base `jhu-clsp/ettin-encoder-17m` es un encoder ModernBERT general sin cabeza de moderacion; dao-moderation-classifier lo especializa en una tarea concreta con 15 salidas. Frente a clasificadores de toxicidad genericos, la diferencia principal es que este cubre 6 hechos en una sola pasada y esta disenado para ejecutarse on-chain en el Internet Computer. No se dispone de datos de benchmarks comparativos con otros clasificadores de moderacion en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con mensajes sinteticos en ingles sobre una DAO generica del IC; los canales reales tienen jerga, proyectos y trolls propios, por lo que debe medirse sobre mensajes reales antes de confiar en el.
- Riesgo de alucinacion/clasificacion erronea en el tramo medio de la escala de acciones: mensajes que merecen `warn` a menudo reciben `none`.
- Las acciones siguen una politica de moderacion escrita concreta (ver la dataset card); otras comunidades pueden requerir reglas distintas y reentrenamiento con etiquetas propias.
- Se recomienda mantener un humano en el bucle para la accion `block`.
- Solo soporta ingles; no hay capacidades multilingues.
- Las respuestas de `run_classify_query` provienen de una sola replica y no estan certificadas; son adecuadas para moderacion (el peor caso es un mensaje mal juzgado y reversible por un humano), pero para decisiones que deban resistir replicas defectuosas debe usarse `run_classify` (update).
- Licencia MIT: permite uso comercial con atribucion, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onicai/dao-moderation-classifier
- Dataset: https://huggingface.co/datasets/onicai/dao-moderation-classifier
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Repositorio llama_cpp_canister: https://github.com/onicai/llama_cpp_canister
- Documentacion de modelos clasificadores: https://github.com/onicai/llama_cpp_canister/blob/main/docs/README-classifier-models.md
- Documentacion de entrenamiento de clasificadores: https://github.com/onicai/llama_cpp_canister/blob/main/docs/README-classifier-training.md
- Ejemplo de clasificador (codigo de entrenamiento): https://github.com/onicai/llama_cpp_canister/tree/main/examples/classifier
