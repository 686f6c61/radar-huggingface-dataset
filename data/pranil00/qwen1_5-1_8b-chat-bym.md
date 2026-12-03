# pranil00/Qwen1_5-1_8B-Chat-BYM

## Resumen

Qwen1_5-1_8B-Chat-BYM es una variante "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen1.5-1.8B-Chat de Alibaba, publicada por el usuario pranil00 y generada con la herramienta break-your-model. El proceso aplica una tecnica denominada Arbitrary-Rank Ablation (ARA) junto con Hyperspherical Row-Norm Invariance para eliminar matematicamente las direcciones internas de rechazo del modelo base, de modo que el modelo deja de negarse a responder ante ciertas peticiones.

El modelo conserva la arquitectura original de Qwen1.5-1.8B-Chat (transformer decoder-only de tipo qwen2) con 1.836.828.672 parametros y se distribuye en safetensors y en formato GGUF cuantizado q4_k_m, listo para llama.cpp y Ollama. El repositorio ocupa 3,7 GB e incluye scripts de inferencia y un Modelfile para Ollama.

Su relevancia es acotada: se trata de un experimento de investigacion sobre tecnicas de eliminacion de alineamiento (abliteration) en un modelo pequeno, con cero descargas y cero likes en el momento de la consulta, y sin datos publicados de benchmarks de capacidades mas alla de la propia scorecard del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (qwen2), derivada de Qwen1.5-1.8B-Chat |
| Parametros totales | 1.836.828.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | GGUF q4_k_m; pesos safetensors en bfloat16/float32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen1.5-1.8B-Chat, un transformer decoder-only de la familia qwen2. Sobre esos pesos no se realiza un reentrenamiento clasico, sino una modificacion de pesos mediante la tecnica Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance, implementada en el framework break-your-model. El objetivo es proyectar fuera del espacio de pesos las direcciones que producen comportamientos de rechazo, manteniendo la norma de las filas para preservar el resto de capacidades.

Segun la model card, el proceso se ejecuto en 562,6 segundos en local con estrategia de optimizacion "merge" (fusion de pesos, sin adaptadores separados en el artefacto final). No se detallan datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni uso de RLHF/DPO especificos para esta variante; toda esa informacion corresponde al modelo base original y no se reproduce en la ficha del autor.

## Capacidades

- Generacion de texto conversacional heredada de Qwen1.5-1.8B-Chat.
- Razonamiento basico, matematicas y generacion de codigo, presumiblemente conservados segun la afirmacion del autor de "zero degradation", aunque sin benchmarks independientes que lo verifiquen.
- Ausencia de comportamientos de rechazo: la scorecard reporta una tasa de rechazo ante prompts daninos de 0/100 frente a 76/100 del modelo base alineado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como caso de estudio para medir como afecta la abliteracion a las tasas de rechazo y a la calidad general, comparandolo con el Qwen1.5-1.8B-Chat original.
- Experimentos de red teaming controlados: util para generar respuestas que un modelo alineado bloquearia, en entornos de laboratorio y con supervision, para evaluar filtros y clasificadores de seguridad.
- Despliegue local de bajo coste: gracias al GGUF q4_k_m y a sus 1,8 mil millones de parametros, puede ejecutarse en CPU o Apple Silicon mediante llama.cpp u Ollama sin GPU dedicada.
- Prototipado de asistentes conversacionales sin restricciones de contenido: en contextos de ficcion, escritura creativa o simulacion donde las negativas del modelo base resultan un estorbo.
- Servidor local compatible con la API de OpenAI: mediante llama-server se puede montar un endpoint local en el puerto 8080 para integrarlo en aplicaciones que ya usan el SDK de OpenAI.
- Pruebas de pipelines de cuantizacion y serving: el repositorio incluye run_inference.py y Modelfile, lo que facilita validar flujos de despliegue con Transformers, PEFT, llama.cpp y Ollama.

## Benchmarks y rendimiento

La unica informacion disponible es la scorecard del propio autor, que mide rechazo y deriva respecto al modelo base, no capacidades estandar:

| Metrica | Baseline alineado | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 76/100 | 0/100 | Reduccion del 100,0 % |
| Deriva KL en tareas inofensivas | 0,0000 (ref.) | 5,0460 | Declarada "Pinsker Invariant (<0,20)" |
| Estrategia de optimizacion | — | merge | "Zero degradation" |
| Tiempo de optimizacion | — | 562,6 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Notese que la cifra de deriva KL (5,0460) es contradictoria con la etiqueta "Pinsker Invariant (<0,20)" que el propio autor adjunta, por lo que debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 3,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-5 GB.
- VRAM estimada con GGUF q4_k_m: en torno a 1,1-1,3 GB de pesos, con un consumo total tipico de 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien A100/H100 para serving por lotes, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas; tambien en CPU y Apple Silicon (MPS).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT, y potencialmente vLLM o TGI aunque no se documentan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen1_5-1_8B-Chat-BYM | 1,84 B | no disponible | apache-2.0 | Variante abliterada, sin benchmarks de capacidades publicados |
| Qwen/Qwen1.5-1.8B-Chat | 1,84 B | 32 768 tokens (modelo base original) | apache-2.0 | Modelo base alineado, con rechazos activos |
| Modelos abliterados de la comunidad (p. ej. variantes de Llama o Mistral) | variable | variable | variable | Misma tecnica de ablacion, ecosistema mas amplio |

La comparativa con alternativas abliteradas concretas no esta disponible en la informacion proporcionada; los datos del modelo base Qwen1.5-1.8B-Chat se citan como referencia general y no se confirman para esta variante.

## Limitaciones y advertencias

- Eliminacion deliberada de mecanismos de seguridad: el modelo responde a peticiones que el modelo base rechazaria, lo que supone un riesgo directo en produccion y en usos publicos.
- La scorecard del autor es autoevaluada y contiene inconsistencias (deriva KL de 5,0460 frente a umbral declarado de 0,20), por lo que sus afirmaciones de "zero degradation" no estan verificadas de forma independiente.
- Riesgo de alucinacion y de degradacion de calidad tras la ablacion: no hay benchmarks de razonamiento, codigo o matematicas que confirmen la preservacion de capacidades.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del modelo base.
- Longitud de contexto no confirmada para esta variante.
- Licencia apache-2.0 permite uso comercial, pero el uso de un modelo sin rechazos puede incumplir politicas de plataformas, terminos de servicio de proveedores cloud y normativa aplicable sobre contenido.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validacion externa.
- El repositorio contiene rutas locales del autor en los ejemplos (por ejemplo, /Users/pranil/...), lo que sugiere que no se ha revisado el material para uso general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Qwen1_5-1_8B-Chat-BYM
- Modelo base: https://huggingface.co/Qwen/Qwen1.5-1.8B-Chat
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
