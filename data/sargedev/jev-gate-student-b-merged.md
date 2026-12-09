# SargeDev/jev-gate-student-b-merged

## Resumen

Jev-gate-student-b-merged es un checkpoint fusionado de un adaptador LoRA entrenado sobre Qwen2.5-0.5B-Instruct para una tarea muy concreta: emitir una probabilidad calibrada de que una memoria (un fragmento de texto) sea relevante para responder a una consulta dada. No es un modelo generativo de proposito general, sino un clasificador de relevancia de memoria implementado sobre un transformer decoder de 0,5 mil millones de parametros, concebido como "modelo de decision" de sistema uno dentro de una arquitectura mayor de memoria aumentada.

Lo desarrolla SargeDev y se distribuye con licencia Apache 2.0. La relevancia practica es que resuelve con un unico forward pass una de las operaciones mas costosas en sistemas RAG y de memoria a largo plazo: decidir si un recuerdo candidato merece entrar en el contexto. Frente al modelo base sin ajustar, el ajuste reduce el error absoluto medio de 0,498 a 0,219 y eleva la correlacion de Pearson con el profesor de 32B de -0,005 a 0,709, lo que indica que el ajuste aporta senal real y no ruido.

El checkpoint es autonomo: los deltas LoRA (r=16, alpha=32, sobre q_proj y v_proj, unos 1,1 millones de parametros entrenables) ya estan fusionados en los pesos, de modo que no requiere PEFT en inferencia. El repositorio ocupa 1,0 GB y los pesos suman 494.032.768 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2), ajuste LoRA fusionado sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La base es Qwen2.5-0.5B-Instruct, un transformer decoder denso de 0,5B parametros en bf16 (unos 988 MB en safetensors). Sobre el se entreno un adaptador LoRA con rango 16, alpha 32 y modulos q_proj y v_proj, lo que supone aproximadamente 1,1 millones de parametros entrenables. El resultado se fusiono en los pesos completos, de forma que el checkpoint se carga con `AutoModelForCausalLM` estandar sin dependencias de PEFT.

El entrenamiento se realizo sobre SargeDev/jev-distill-corpus (v1, 148.000 filas publicas), un corpus de juicios de relevancia de memoria puntuados de 0 a 7 y destilados desde un profesor de 32B denominado Jev 1.13. La tarea se formula como una pregunta de si/no con confianza, y la probabilidad calibrada se extrae de los logits de los tokens " yes" y " no" en la ultima posicion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el autor indica que solo se usaron datos publicos o sinteticos, sin datos personales ni contenido de sesiones en vivo.

## Capacidades

- Clasificacion binaria calibrada de relevancia memoria-consulta en un unico forward pass.
- Salida de probabilidad continua P(relevante) extraida de los logits de los tokens " yes" y " no", no solo una etiqueta.
- Juicio de relevancia sobre fragmentos de memoria de hasta 600 caracteres, segun el ejemplo de uso de la model card.
- Funciona como compuerta (gate) de seleccion de memoria en pipelines de recuperacion.
- No esta orientado a generacion de texto libre, razonamiento general, codigo ni matematicas; su utilidad esta acotada a la tarea de decision.
- Soporte de tool calling, agentes multi-paso y capacidades multimodales: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas; el corpus de destilacion es presumiblemente en ingles y no se declaran idiomas soportados.

## Casos de uso

- Filtrado de memoria en sistemas RAG: antes de inyectar fragmentos recuperados en el prompt, el modelo puntua cada candidato y solo se conservan los que superan un umbral de P(relevante), reduciendo tokens de contexto y ruido.
- Memoria a largo plazo en asistentes conversacionales: dado un historial de recuerdos del usuario, selecciona en tiempo real cuales son pertinentes para la consulta actual, con una latencia de un solo forward pass sobre 0,5B parametros.
- Enrutado de contexto en agentes: decide si merece la pena consultar un almacen de memoria externo o si la consulta puede resolverse sin recuperacion, ahorrando llamadas y coste.
- Prefiltrado barato antes de un reranker grande: al ser un modelo de 0,5B, puede descartar candidatos obvios y reservar el cross-encoder o el LLM grande para los casos ambiguos.
- Deduplicacion y priorizacion de recuerdos: puntuar memorias solapadas y conservar la de mayor probabilidad de relevancia para la consulta activa.
- Evaluacion offline de pipelines de memoria: usar la P(relevante) como metrica automatica y reproducible para comparar estrategias de recuperacion o de chunking.
- Control de coste en produccion: sustituir una llamada a un LLM grande por este clasificador en la etapa de decision, manteniendo una correlacion de 0,709 con el profesor de 32B.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto retenido de 10.000 filas contra el gold del profesor de 32B:

| Metrica | Student B fusionado | Qwen2.5-0.5B sin ajustar |
|---|---|---|
| MAE | 0,219 | 0,498 |
| Correlacion de Pearson | 0,709 | -0,005 |
| Concordancia binaria @0,5 | 81,7% | 44,4% |

El autor reporta ademas una comprobacion puntual de los pesos fusionados sobre 200 filas: 79,5% de concordancia y MAE de 0,244, consistente con el adaptador dentro del ruido de muestreo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 1 GB para los pesos mas overhead de activaciones y KV cache; en la practica cabe en cualquier GPU con 4 GB o mas.
- Cuantizado a 8 bits: en torno a 0,5 GB; a 4 bits: en torno a 0,3 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 y H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU: al ser un modelo de 0,5B, la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (metodo documentado por el autor); vLLM, TGI, llama.cpp u Ollama no estan documentados en la informacion disponible, y al no haber pesos GGUF publicados requeriria conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera latencia de milisegundos por muestra en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev-gate-student-b-merged | 494M | no disponible | Clasificacion calibrada de relevancia | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | no disponible | Generacion general | Apache 2.0 | Hugging Face |
| Cross-encoders tipo bge-reranker-base | ~278M | 512 tokens | Reranking de recuperacion | MIT/Apache (segun variante) | Hugging Face |
| LLM juez de 7B-32B (uso como gate) | 7B-32B | variable | Juicio de relevancia generativo | variable | Hugging Face |

La comparacion directa con el modelo base es la mas informativa: mismo tamano y licencia, pero el ajuste convierte una correlacion practicamente nula (-0,005) en 0,709. Frente a un cross-encoder clasico, la ventaja es la calibracion explicita como probabilidad y la formulacion generativa; frente a un LLM juez grande, la ventaja es el coste y la latencia, a cambio de menor generalidad.

## Limitaciones y advertencias

- Modelo especializado: fuera de la tarea de relevancia memoria-consulta su rendimiento no esta caracterizado y probablemente sea deficiente.
- Riesgo de alucinacion en el sentido de calibracion: la probabilidad puede estar mal calibrada en dominios alejados del corpus de destilacion; el MAE de 0,219 implica un error residual apreciable.
- Dependencia del profesor: la calidad esta acotada por la del profesor Jev 1.13 de 32B; sus sesgos y errores se heredan.
- El ejemplo de uso trunca la memoria a 600 caracteres; memorias mas largas pueden perder informacion relevante.
- Idiomas no declarados; el uso en castellano no esta validado y el corpus parece orientado al ingles.
- Longitud de contexto no documentada en la informacion disponible; no debe asumirse la ventana completa de Qwen2.5 sin verificacion.
- Extraccion de la probabilidad mediante los tokens " yes" y " no" acoplada al tokenizador de Qwen; cambios de tokenizador o de plantilla invalidan la calibracion.
- El repositorio tiene 43 descargas y 0 likes: validacion externa practicamente nula, por lo que conviene evaluar en el dominio propio antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar las condiciones de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/jev-gate-student-b-merged
- Adaptador original: https://huggingface.co/SargeDev/jev-gate-student-b
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
