# TatsukiTetsu/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantizacion no oficial del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario TatsukiTetsu y producida por AtomicChat. Se trata de una version "abliterated" (sin mecanismos de rechazo) del modelo base, distribuida en formato GGUF para su ejecucion local con llama.cpp y con la aplicacion Atomic Chat. El modelo conserva la denominacion 35B-A3B, que indica una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, aunque el dato de parametros reportado en safetensors (26.817.024) resulta inconsistente con esa cifra y debe tratarse con cautela.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo multimodal (pipeline image-text-to-text), una variante sin censura obtenida mediante abliteration, y un conjunto de cuantizaciones dinamicas con tabla n-gram separada. El autor reporta una actualizacion "v6" con un adaptador LoRA de reparacion de rango 8 que reduce el consumo de tokens y el tiempo de finalizacion en tareas de razonamiento.

No obstante, la informacion disponible es escasa y parcial: no se documentan idiomas soportados, no hay model card oficial del modelo base en la informacion proporcionada, y el repositorio tiene cero descargas y cero likes en el momento de la consulta. Esta ficha refleja unicamente lo verificable en los datos aportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la denominacion A3B; detalles no disponibles |
| Parametros totales | 26.817.024 reportados en safetensors (inconsistente con la denominacion 35B; no disponible con certeza) |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B; no confirmado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF dinamicos AD-IQ2_XS, AD-IQ4_XS y otros hasta ocho formatos; safetensors BF16, FP8 y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, segun indica su nombre. La variante Uncensored se obtiene mediante abliteration, una tecnica que elimina o atenua las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de responder con negativas ante ciertos prompts. El autor reporta que el Qwen original rechazo 19 de 20 prompts daninos en su prueba, mientras que la variante AD-IQ4_XS no rechazo ninguno, ni tampoco los 20 prompts seguros evaluados.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se aporta informacion en los datos disponibles. La innovacion documentada es la publicacion "v6", que incorpora una actualizacion de los expertos compartidos y un adaptador LoRA de reparacion de rango 8 opcional, ademas de una tabla n-gram separada en el segundo shard de cada cuantizacion (`per_layer_token_embd.weight`), lo que sugiere el uso de decodificacion especulativa o prompting con n-gramas para acelerar la generacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de "high reasoning effort" mencionado en la evaluacion del autor.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidad multimodal de entrada.
- Razonamiento matematico, evaluado con MATH-500 en el subconjunto de respuestas enteras.
- Razonamiento de sentido comun y tareas de BIG-Bench Hard (seis tareas evaluadas).
- Conocimiento general y profesional medido con MMLU-Pro.
- Modo sin censura: ausencia de rechazos ante prompts considerados daninos por el modelo original.
- Soporte de adaptadores LoRA en llama.cpp mediante el flag `--lora`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas explicitamente, aunque el modo de razonamiento prolongado es compatible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un modelo sin mecanismos de rechazo frente a un conjunto controlado de prompts, comparandolo con la version original de Qwen. Es adecuado porque el autor publica metricas pareadas de rechazo sobre 20 prompts daninos y 20 seguros.
- Evaluacion de tecnicas de abliteration: sirve para medir el impacto de la eliminacion de direcciones de rechazo en la calidad general, usando los resultados de MMLU-Pro, MATH-500 y BIG-Bench Hard reportados.
- Despliegue local en estaciones de trabajo: con cuantizaciones desde aproximadamente 23 GB hasta 60 GB, puede ejecutarse en llama.cpp o Atomic Chat en equipos con suficiente VRAM o RAM unificada, sin depender de APIs externas.
- Generacion de texto asistida por imagen: al ser un modelo image-text-to-text, puede emplearse para describir, analizar o razonar sobre imagenes en flujos locales, aunque la informacion sobre calidad multimodal no esta disponible.
- Experimentacion con decodificacion acelerada por n-gramas: la tabla n-gram separada en el shard 2 permite probar tecnicas de decodificacion especulativa y medir su impacto en latencia y repeticion.
- Ajuste fino con LoRA: el soporte de adaptadores en llama.cpp y la existencia de un LoRA de reparacion de rango 8 permiten experimentar con adaptaciones ligeras sobre el modelo cuantizado.
- Razonamiento matematico y de sentido comun en entornos controlados: los resultados en MATH-500 (94/100) y BIG-Bench Hard (58/60) lo hacen util para prototipos de resolucion de problemas, siempre que se validen las salidas.

## Benchmarks y rendimiento

El autor publica una comparacion pareada sobre 300 tareas entre la version anterior AD-IQ4_XS y la v6 con el adaptador de reparacion, ejecutada en dos GPU A100 PCIe de 40 GB, semilla 42, high reasoning effort y limite de 2048 tokens de generacion.

| Metrica | AD-IQ4_XS anterior | v6 + repair |
|---|---:|---:|
| Tokens generados medios | 646,7 | 523,2 |
| Segundos medios hasta finalizar | 6,45 | 5,35 |
| Respuestas que alcanzan el limite | 32/300 | 15/300 |
| MMLU-Pro correctas | 103/140 | 107/140 |
| MATH-500 correctas (subconjunto entero) | 94/100 | 94/100 |
| BIG-Bench Hard correctas (seis tareas) | 59/60 | 58/60 |
| Total correctas | 256/300 | 259/300 |

El ahorro pareado fue de 84 a 166 tokens y de 0,71 a 1,52 segundos por tarea (intervalos bootstrap del 95 %). La diferencia de precision fue de +1,0 punto porcentual (intervalo de -2,3 a +4,3). La proporcion de spans repetidos de 16 tokens en el razonamiento bajo de 0,216 % a 0,127 %. No se aportan resultados del modelo base original de Qwen ni de otras cuantizaciones distintas de AD-IQ4_XS.

## Requisitos de hardware

- VRAM estimada: el autor indica un rango de aproximadamente 23 GB a 60 GB segun la cuantizacion, desde AD-IQ2_XS hasta las variantes de mayor tamano.
- GPU recomendadas: el benchmark se ejecuto en dos A100 PCIe de 40 GB, lo que sugiere que las cuantizaciones grandes requieren multi-GPU o GPU de 80 GB.
- GPU de consumo: las cuantizaciones pequenas (entorno a 23 GB) podrian caber en una RTX 4090 de 24 GB, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (llama-server) y Atomic Chat; tambien disponible via API de AIMLAPI segun el autor.
- Latencia y throughput: en el benchmark, 5,35 segundos medios por tarea con 523 tokens generados en dos A100, equivalente a unos 98 tokens por segundo en esa configuracion.
- Almacenamiento: el repositorio completo ocupa 517,5 GB, por lo que conviene descargar solo los shards de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | ~35B totales, ~3B activos (segun nombre) | No disponible | Apache 2.0 | GGUF, safetensors | Variante abliterated con LoRA de reparacion y tabla n-gram |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo original con rechazos; referencia del autor |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de otras familias; los datos de benchmark solo cubren la comparacion interna entre versiones del propio modelo.

## Limitaciones y advertencias

- La variante esta disenada explicitamente para eliminar rechazos, lo que implica un riesgo elevado de generar contenido danino, ilegal o inseguro; no es adecuada para aplicaciones de cara al publico sin filtros externos.
- El dato de parametros en safetensors (26.817.024) no concuerda con la denominacion 35B-A3B, lo que sugiere un error de publicacion o una discrepancia no aclarada.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- No se dispone de informacion sobre la longitud de contexto real del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos especificos de calibracion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado sin censura.
- El repositorio tiene cero descargas y cero likes, y la model card es una adaptacion de la de AtomicChat, no una ficha oficial de Qwen; la trazabilidad del proceso de abliteration no esta documentada.
- El adaptador LoRA de reparacion es opcional y solo se evaluo con AD-IQ4_XS; el resto de formatos no tiene benchmark asociado.
- El unico resultado de busqueda web encontrado no es relevante para el modelo y no aporta informacion tecnica verificable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TatsukiTetsu/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de AtomicChat (origen de la cuantizacion): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de test de rechazos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Metricas agregadas del benchmark v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/metrics/v6-repair
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API de AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
