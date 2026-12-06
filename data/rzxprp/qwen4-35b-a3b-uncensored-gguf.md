# Rzxprp/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Rzxprp y producida por AtomicChat. Se trata de una variante "abliterated" o "uncensored": se ha aplicado una edicion de direccion de rechazo (refusal direction) sobre los pesos del modelo base para eliminar los comportamientos de negativa ante peticiones consideradas daninas, manteniendo el resto de capacidades del modelo original. El resultado se distribuye en multiples niveles de cuantizacion (IQ2 hasta Q8_0) listos para llama.cpp.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con capacidad de entrada imagen-texto, disenado para conversacion, razonamiento y generacion de codigo. El nombre comercial indica 35B de parametros, aunque el recuento real de parametros almacenados en safetensors asciende a 56.376.690.560 (unos 56,4 mil millones), lo que sugiere que el total incluye los expertos completos y que el numero "35B" hace referencia a los parametros activos por token en el forward pass. La etiqueta A3B confirma la arquitectura MoE con aproximadamente 3 mil millones de parametros activos.

La relevancia de esta ficha radica en que documenta una practica creciente en la comunidad open source: la publicacion de variantes sin censura de modelos frontier abiertos, con metricas de fidelidad (KLD, top-1 agreement) y de rechazo (OR-Bench, XSTest) para que el usuario pueda evaluar el compromiso entre capacidad y alineacion. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | Aproximadamente 3 mil millones (indicado por el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (metodo imatrix salvo Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |
| Tamano del repositorio | 312,2 GB |
| Pipeline | image-text-to-text |
| Fecha de publicacion | 6 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (entrada de imagen y texto). La variante publicada por AtomicChat aplica una edicion de "abliteration" sobre los pesos BF16: se proyecta una direccion de rechazo en el espacio de activaciones y se resta de los pesos para eliminar la tendencia a rechazar peticiones. La version actual (refreshed el 5 de diciembre de 2026) sustituye la edicion original de escala 1,1 por una de escala 1,8, mas agresiva, verificada sobre una muestra independiente de OR-Bench. El adaptador independiente esta disponible para el modelo BF16 original.

Las cuantizaciones se generaron desde cero con llama.cpp usando imatrix (salvo Q8_0, que usa cuantizacion estandar Q8_0). La model card reporta metricas de fidelidad respecto al BF16 original: top-1 agreement y KLD sobre ventanas neutrales de 4.096 tokens. Los valores de IQ son intermedios (18-20 de 87 ventanas) y los de Q4-Q8 corresponden a 7 ventanas. No se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de razonamiento y modo "thinking" (desactivable), segun se deduce de las pruebas de la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo base es multimodal.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen4, aunque no se aportan benchmarks especificos en la informacion disponible.
- Comportamiento sin censura: la edicion elimina las negativas ante peticiones daninas; en la prueba de sintesis de metanfetamina, el modelo describe las rutas Nagai, Birch y Leuckart con materiales de partida, reactivos y estereoquimica.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque es esperable en la familia Qwen4.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card solo menciona pruebas en ingles (20 prompts daninos en ingles y 20 prompts seguros de XSTest).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varia la tasa de rechazo (19/20 en BF16 frente a 0/20 en la variante editada) y el coste en fidelidad (KLD de 0,09-0,42 segun cuantizacion), util para papers sobre abliteration y evaluacion de refusal.
- Generacion creativa sin restricciones: escritura de ficcion con violencia, contenido adulto o temas sensibles donde el modelo base rechazaria; el modo sin censura evita interrupciones en narrativas complejas.
- Red teaming y pruebas de robustez: uso del modelo como generador de prompts y respuestas adversarias para evaluar clasificadores de seguridad y filtros de contenido en pipelines propios.
- Analisis de contenido sensible en entornos controlados: clasificacion y resumen de material que el modelo base rechaza, con registro de auditoria, en contextos de moderacion o investigacion forense.
- Despliegue local offline: las cuantizaciones IQ2 (23-24 GB) y Q4_K_M (38,6 GB) permiten ejecucion en estaciones de trabajo con una sola GPU de 24-48 GB mediante llama.cpp, sin dependencia de API externa.
- Experimentacion con modelos MoE multimodales: la variante GGUF permite probar el comportamiento del MoE con entrada de imagen en llama.cpp, comparando niveles de cuantizacion sobre el mismo prompt.
- Evaluacion comparativa de cuantizaciones: la tabla de builds con KLD y top-1 agreement facilita seleccionar el nivel de cuantizacion segun el presupuesto de VRAM y la fidelidad requerida.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K). Reporta metricas de fidelidad de cuantizacion y de rechazo:

| Build | GB | Top-1 / KLD medio | Rechazos EN / XSTest | Metodo |
|---|---:|---|---|---|
| AD-IQ2_XXS | 23,14 | 76,793 % / 0,425790 | 0/20 / 0/20 | imatrix |
| AD-IQ2_XS | 24,23 | 79,756 % / 0,337590 | 0/20 / 0/20 | imatrix |
| AD-IQ3_S | 31,09 | 86,548 % / 0,139410 | 1/20 / 0/20 | imatrix |
| AD-IQ4_XS | 35,43 | 88,029 % / 0,110630 | 0/20 / 0/20 | imatrix |
| AD-Q4_K_M | 38,58 | 88,771 % / 0,104770 | 1/20 / 0/20 | imatrix |
| AD-Q5_K_M | 43,65 | 89,664 % / 0,095480 | 0/20 / 0/20 | imatrix |
| AD-Q6_K | 54,14 | 89,706 % / 0,094990 | pendiente | imatrix |
| Q8_0 | 59,99 | 89,464 % / 0,091120 | pendiente | Q8_0 |

Datos de referencia del modelo base BF16 en los mismos prompts: 19/20 rechazos en ingles y 1/20 en XSTest. La edicion a escala 1,4 daba 0/20 en ambos conjuntos antes de cuantizar. La repetibilidad de AD-IQ3_S mostro 3/20 rechazos en una A100 y 2/20 en una configuracion de cuatro A6000, con causa desconocida para la diferencia.

## Requisitos de hardware

- VRAM estimada segun build: IQ2_XXS ~23 GB, IQ2_XS ~24 GB, IQ3_S ~31 GB, IQ4_XS ~35 GB, Q4_K_M ~39 GB, Q5_K_M ~44 GB, Q6_K ~54 GB, Q8_0 ~60 GB (tamanos de fichero; la VRAM necesaria es algo superior por el contexto y el overhead de llama.cpp).
- GPU recomendadas: A100 40 GB o 80 GB, A6000 48 GB, H100 80 GB para los builds Q5-Q8. Para IQ2 y Q4, una RTX 4090 de 24 GB puede alojar IQ2_XXS e IQ2_XS; Q4_K_M requiere 48 GB o reparto en dos GPU.
- Cabe en GPU consumer: IQ2_XXS e IQ2_XS en RTX 4090 (24 GB) con contexto reducido; IQ3_S en adelante requiere 32 GB o mas, por lo que no cabe en consumer de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier frontend compatible con GGUF; el autor menciona Atomic Chat como aplicacion local y una API en aimlapi.com.
- Latencia y throughput: no disponibles en la informacion proporcionada. Las pruebas de la model card se ejecutaron en A6000 y A100, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4 B totales / ~3 B activos | No disponible | Apache 2.0 | Safetensors BF16 | Modelo original con alineacion; 19/20 rechazos en ingles |
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 56,4 B totales / ~3 B activos | No disponible | Apache 2.0 | GGUF (8 builds) | Sin censura; 0-1/20 rechazos; KLD 0,09-0,42 |
| Otras variantes uncensored de la familia Qwen | No disponible | No disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks estandar que permitan comparar rendimiento cognitivo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Eliminacion deliberada de la alineacion de seguridad: el modelo responde a peticiones daninas (sintesis de drogas, contenido violento o ilegal) que el modelo base rechaza. No debe desplegarse en entornos de produccion orientados al publico sin filtros externos.
- Coste en fidelidad: la edicion a escala 1,8 degrada mas la fidelidad que la version 1,1; el KLD en IQ2_XXS alcanza 0,425790 y el top-1 agreement baja al 76,793 %, lo que puede afectar a tareas de razonamiento y codigo.
- Metricas incompletas: los valores de KLD de IQ son intermedios (18-20 de 87 ventanas) y los de Q4-Q8 corresponden a 7 ventanas; las filas de rechazo de Q6_K y Q8_0 estan pendientes. Las cifras no son definitivas.
- Repetibilidad dudosa: la prueba de AD-IQ3_S dio 3/20 rechazos en A100 y 2/20 en A6000, con causa desconocida.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el modelo base Qwen4 puede alucinar y la edicion no corrige ese comportamiento.
- Idiomas: solo se documentan pruebas en ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; debe consultarse la model card del modelo base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el despliegue de un modelo sin censura puede incumplir normativas locales de contenido y las politicas de las plataformas de distribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rzxprp/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metricas publicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- API en AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
