# ThinkingLabs/robotic-1

## Resumen
Robotic-1 es un modelo de generacion de texto publicado por ThinkingLabs el 27 de diciembre de 2026 en Hugging Face, con licencia Apache 2.0 y pesos en formato GGUF. Su propuesta central no es una arquitectura nueva de atencion, sino un mecanismo de plasticidad empaquetado dentro del propio artefacto: los hechos que el usuario ensena en conversacion se escriben en filas muertas de las capas feed-forward del modelo, sin reentrenamiento, sin descenso de gradiente y sin memoria externa ni RAG.

El modelo deriva de la familia Qwen3 y cuenta con 1.764.615.168 parametros totales segun los metadatos del Hub, con un repositorio de 3,8 GB. La model card describe un conjunto de mecanismos denominados Synaptic Mem, Ledgerway, Corrective Consolidation, Write-verify loop y Structural Plasticity, orientados a codificar asociaciones nuevas preservando el conocimiento general adquirido en el pretraining.

Su relevancia es experimental y de investigacion: es el primer lanzamiento de ThinkingLabs y propone una via alternativa a la personalizacion por fine-tuning o por recuperacion externa, con persistencia declarada entre reinicios del servidor. La informacion publica disponible es escasa en cuanto a datos de entrenamiento, contexto, idiomas y benchmarks, por lo que las cifras de rendimiento y las especificaciones de contexto no estan verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3, con maquinaria de plasticidad y memoria en las capas feed-forward (FFN) |
| Parametros totales | 1.764.615.168 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (los tags indican formato GGUF; no se detallan los niveles de cuantizacion publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 3,8 GB), con arquitectura declarada como `qwen3` mediante `--override-kv` |

## Arquitectura y entrenamiento
Robotic-1 es un transformer autoregresivo de la familia Qwen3 (la model card indica servir con `--override-kv general.architecture=str:qwen3` y desactivar el modo de razonamiento con `enable_thinking=false`). Sobre esa base se anaden cinco mecanismos de memoria y plasticidad incluidos en el artefacto: Synaptic Mem, que escribe asociaciones guiadas por sondas en filas FFN inactivas para no sobrescribir conocimiento existente; Ledgerway, un registro global de lo aprendido; Corrective Consolidation, que esparcifica, renormaliza y repara las escritas en bruto; Write-verify loop, que verifica conductualmente cada escritura y autocallibra los parametros; y Structural Plasticity, que asigna capacidad nueva conforme el modelo aprende.

No hay en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni detalles sobre la innovacion a nivel de atencion. La model card describe el diseno como inspirado en neurociencia hipocampal, mencionando separacion de patrones, calibracion competitiva y dinamicas de consolidacion. El artefacto se distribuye "limpio", sin memorias precargadas, y la model card afirma que las escrituras persisten entre reinicios del servidor de una unica instancia GGUF.

## Capacidades
- Generacion de texto conversacional en formato de chat, con recall en lenguaje natural de hechos escritos durante la interaccion.
- Escritura de hechos en los pesos del modelo mediante instrucciones naturales del tipo "remember that...", sin fine-tuning ni gradientes.
- Persistencia declarada de las memorias entre reinicios del servidor, leyendo el mismo GGUF.
- Conservacion del conocimiento general tras las escrituras, segun los ejemplos de la model card: capitales y aritmetica simple (17 * 24 = 408).
- Modo de razonamiento configurable mediante el parametro `enable_thinking` del template de chat (desactivado en los ejemplos de serving).
- No se documentan capacidades de vision, audio, tool calling, function calling ni ejecucion de agentes multi-paso.

## Casos de uso
- Asistentes personales con memoria persistente: el usuario ensena preferencias y datos personales durante la sesion ("mi perro se llama rex") y el modelo los recupera en conversaciones posteriores sin reentrenar el checkpoint ni mantener una base vectorial externa.
- Prototipos de investigacion sobre plasticidad en redes neuronales: el entorno permite medir escritura, recall y contaminacion del conocimiento general sobre un artefacto unico, con el servicio `robotic-server` y verificacion end-to-end entre reinicios.
- Evaluacion de personalizacion sin fine-tuning: para equipos que necesitan adaptar un modelo a un dominio pequeno de hechos (nombres, identificadores internos, direcciones de entorno) sin coste de reentrenamiento ni infraestructura de RAG.
- Experimentos de codificacion de conocimiento en pesos frente a alternativas como LoRA o recuperacion externa, comparando latencia de escritura, exactitud de recall y deriva de capacidades.
- Demostraciones educativas de memoria asociativa: la consola web incluida en `robotic-server` (puerto 8080) permite ensenar hechos y comprobar recall de forma interactiva.
- Inferencia local en equipos con recursos limitados, dado que el modelo de 1,76 mil millones de parametros cabe en CUDA consumer con cuantizacion adecuada, para tareas de chat y generacion de texto de proposito general junto con memorias de sesion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones comparativas, y se limita a describir ejemplos cualitativos de escritura y recall verificado.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 3,8 GB en GGUF; con cuantizaciones de 8 bits se situaria alrededor de 1,8 GB y con 4 bits alrededor de 0,9-1,0 GB para pesos, mas la memoria del contexto y del runtime. No se publican cifras oficiales por cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, resulta manejable en GPUs consumer con 8 GB o mas segun cuantizacion, aunque este dato no esta validado por el autor.
- Cabe en GPU consumer: por debajo de 2.000 millones de parametros es compatible con tarjetas de gama personal; no se publica la matriz concreta.
- Opciones de despliegue: `llama-server` de llama.cpp (con `--override-kv general.architecture=str:qwen3`, `--chat-template-kwargs '{"enable_thinking":false}'` y `--repeat-penalty 1.05`) para lectura de memorias; `robotic-server` en binario precompilado linux-x64 (paquete de 16 MB) para lectura y escritura; Ollama u otros frontales sobre llama.cpp no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria en pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robotic-1 (ThinkingLabs) | 1.764.615.168 | no disponible | Si (Synaptic Mem, Ledgerway) | Apache 2.0 | GGUF en Hugging Face; runtime linux-x64 en GitHub |
| Base Qwen3 de tamano equivalente | no disponible | no disponible | No | no disponible en esta busqueda | no disponible |
| Modelos con memoria/RAG externa | no aplica | no disponible | No (depende de la base externa) | variada | no disponible |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento con modelos de tamano o tarea equivalente. La comparacion se limita al rasgo diferencial documentado: la escritura de hechos en los propios pesos.

## Limitaciones y advertencias
- La model card no documenta el conjunto de entrenamiento, los datos de evaluacion ni sesgos conocidos; las afirmaciones de conservacion del conocimiento se apoyan en ejemplos cualitativos de la propia documentacion.
- No se indican los idiomas soportados; no debe asumirse cobertura multilingue.
- La longitud de contexto no esta publicada, lo que impide planificar usos con documentos largos.
- Riesgo de alucinacion no evaluado de forma independiente; no hay benchmarks publicados.
- La escritura de nuevas memorias exige un runtime propio (`robotic-server`), distribuido solo como binario linux-x64; la lectura si funciona con llama.cpp estandar.
- La escalabilidad declarada esta acotada: la model card menciona como trabajo futuro la lectura con inhibicion lateral, claves con separacion de patrones para "escalar mas alla de las primeras familias de memoria" y un muro de memoria de preferencias, lo que sugiere interferencia entre memorias en volumenes mayores.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio y el runtime forman parte de un primer lanzamiento experimental (0 descargas, 2 likes, creado el 27-12-2026); conviene validar en produccion la persistencia real de las escrituras y el impacto en las capacidades base.
- La model card utiliza etiquetas de razonamiento del autor y advertencias de rigor limitado; algunas afirmaciones ("first model that learns without training") no estan respaldadas por evaluaciones publicas.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/ThinkingLabs/robotic-1
- Releases del runtime de memoria: https://github.com/Thinking-LabsHQ/robotic-memory-tools/releases/tag/v1.0.0
- Repositorio del runtime: https://github.com/Thinking-LabsHQ/visitor-runtime
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
