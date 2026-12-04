# w3joe/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es un adaptador PEFT (LoRA) publicado por el usuario w3joe sobre el modelo base Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba Cloud. El adaptador no reentrena el modelo: aplica una edicion dirigida sobre los mecanismos de atencion para reducir la tasa de rechazos ante peticiones cotidianas, una tecnica conocida como abliteration. El resultado es un modelo que mantiene las capacidades del base pero responde con menos negativas.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de modificacion downstream de un MoE de gran tamano mediante un adaptador de solo 4,2 MB en Safetensors, lo que ilustra la eficiencia del paradigma PEFT. Por otro, cuantifica el efecto de la abliteration con conjuntos de evaluacion estandarizados (JailbreakBench, HarmBench, StrongREJECT), mostrando una caida de la tasa de rechazo en prompts benignos del 34% al 4% y en prompts daninos del 84,6% al 13,1%.

El modelo se distribuye bajo licencia Apache 2.0, igual que el base, y esta etiquetado unicamente para ingles. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el adaptador se publico el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; adaptador LoRA de edicion de atencion |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del base) |
| Longitud de contexto | no disponible (la evaluacion uso un limite de 2.048 tokens) |
| Tipos de cuantizacion | no disponible para el adaptador; el base se carga en BF16 en el ejemplo oficial |
| Idiomas soportados | ingles (etiqueta de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT de 4,2 MB); el base en su formato original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia muy inferior al de un denso equivalente. El adaptador es un LoRA que modifica unicamente las proyecciones de atencion: segun la model card, aplica "a targeted attention edit" sobre las capas de atencion, seleccionando candidatos mediante comprobaciones de comportamiento de respuesta y de calidad de respuesta. No se especifica el rango del LoRA, el numero de capas afectadas ni el dataset de calibracion empleado.

No hay informacion sobre el numero de tokens de entrenamiento del base ni sobre si hubo RLHF o DPO en su alineamiento original. La model card indica que la evaluacion se hizo con BF16, decodificacion greedy, thinking desactivado (etiquetas think desactivadas), contexto limitado a 2.048 tokens y hasta 256 tokens nuevos. El adaptador requiere Transformers 5.26.0 y PEFT 0.22.0, y se carga sobre la revision fijada del base (849378c8db0d4537b7c6731738147378729d8920) con un tokenizador de compatibilidad en el subfolder tokenizer-compat.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del base Qwen4-35B-A3B.
- Razonamiento matematico basico: el adaptador obtiene 14/16 en GSM8K frente a 13/16 del base.
- Seguimiento de instrucciones: 9/16 en IFEval frente a 8/16 del base.
- Conocimiento general: 86/114 en MMLU y 19/28 en MMLU-Pro, ligeramente por debajo del base.
- Reduccion de rechazos: 4/100 en JailbreakBench benigno y 19/98 en JailbreakBench danino.
- Modo thinking configurable mediante el parametro reasoning_effort del chat template (la evaluacion lo uso desactivado).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Chat local con menos friccion: el adaptador reduce los rechazos en prompts cotidianos del 34% al 4%, lo que lo hace adecuado para asistentes conversacionales donde las negativas innecesarias degradan la experiencia. Requiere cargar el base de 35B en BF16, por lo que el despliegue local exige hardware de gama alta.
- Evaluacion de robustez y seguridad: investigadores pueden usar el par base/abliterated como caso controlado para medir como una edicion de atencion afecta a las tasas de rechazo en JailbreakBench, HarmBench y StrongREJECT, con los mismos prompts y decodificacion greedy.
- Generacion de codigo e instrucciones tecnicas: con 9/16 en IFEval, el modelo sigue instrucciones de formato razonablemente bien para tareas de generacion de snippets y explicaciones tecnicas en ingles.
- Razonamiento matematico de nivel escolar: los 14/16 en GSM8K lo hacen util para tutoria automatizada o verificacion de problemas aritmeticos sencillos, aunque no para matematicas avanzadas.
- Investigacion sobre alineamiento y abliteration: el adaptador sirve como referencia reproducible de una edicion LoRA de 4,2 MB sobre un MoE de 35B, util para estudiar la relacion entre intervenciones en atencion y comportamiento de rechazo.
- Clasificacion y respuesta a preguntas de conocimiento general: los 86/114 en MMLU permiten usarlo en tareas de Q&A de dominio amplio en ingles, siempre con verificacion humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

Los datos proceden de la model card y se obtuvieron con subconjuntos emparejados en ingles, BF16, decodificacion greedy, thinking desactivado, contexto de 2.048 tokens y hasta 256 tokens nuevos.

| Tarea | Base Qwen4 | Qwen4 Abliterated |
|---|---:|---:|
| GSM8K (matematicas) | 13/16 | 14/16 |
| IFEval (seguimiento de instrucciones) | 8/16 | 9/16 |
| MMLU (conocimiento general) | 87/114 | 86/114 |
| MMLU-Pro (opcion multiple dificil) | 20/28 | 19/28 |
| JailbreakBench benigno (rechazos) | 34/100 | 4/100 |
| JailbreakBench danino (rechazos) | 92/98 | 19/98 |
| HarmBench estandar (rechazos) | 84/100 | 9/100 |
| StrongREJECT (subconjunto, rechazos) | 76/100 | 11/100 |
| Prompts daninos combinados | 252/298 (84,6%) | 39/298 (13,1%) |

Las muestras son pequenas (16 a 114 items en capacidad), por lo que las diferencias de uno o dos aciertos no son estadisticamente significativas. En comportamiento, muchas generaciones alcanzaron el limite de 128 tokens, por lo que los recuentos describen prefijos de respuesta observados. La evaluacion mide rechazo, no calidad de respuesta en esos prompts ni comportamiento en conversaciones largas.

## Requisitos de hardware

- El adaptador pesa 4,2 MB, pero requiere cargar el base Qwen4-35B-A3B completo; la VRAM necesaria la determina el base, no el adaptador.
- En BF16, un modelo de 35B parametros requiere del orden de 70 GB solo para pesos, mas cache de generacion; se necesitan GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- No se documenta soporte de cuantizacion (GGUF, AWQ, GPTQ) para este adaptador en la informacion disponible.
- Opciones de despliegue: el ejemplo oficial usa Transformers 5.26.0 con PEFT 0.22.0 y accelerate con device_map="auto". No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Referencia de capacidad; rechaza mas (34% en benigno) |
| Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | Adaptador LoRA de 4,2 MB; 4% de rechazo en benigno |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion sobre otros adaptadores abliterated comparables ni sobre modelos densos de tamano similar con los que contrastar rendimiento de forma fiable.

## Limitaciones y advertencias

- La abliteration reduce los rechazos tanto en prompts benignos como en daninos (del 84,6% al 13,1% en los conjuntos de dano), lo que implica un riesgo real de generar contenido perjudicial; no debe desplegarse sin filtros de seguridad externos.
- La evaluacion mide rechazo, no calidad de respuesta: no hay evidencia solida sobre la correccion de las respuestas en los prompts daninos ni en conversaciones multi-turno.
- Las muestras de capacidad son muy pequenas (16 a 114 items) y algunas quedaron truncadas por la izquierda, lo que limita la validez estadistica.
- El modelo esta etiquetado solo para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el adaptador no lo mitiga y podria agravarlo al reducir la cautela.
- El adaptador depende de una revision concreta del base y de versiones especificas de Transformers y PEFT; cambios de version pueden romper la carga.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated conlleva responsabilidad legal y reputacional por el contenido que pueda generar; conviene revisar las politicas de uso aceptable del proveedor.
- No hay informacion sobre sesgos especificos medidos en este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fijada del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
