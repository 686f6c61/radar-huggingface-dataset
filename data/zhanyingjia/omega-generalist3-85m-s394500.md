# Zhanyingjia/omega-generalist3-85m-s394500

## Resumen

Omega Generalist3 85M s394500 es un modelo de lenguaje pequeno (85,5 millones de parametros) desarrollado por Zhanyingjia, entrenado desde cero sobre un corpus en chino que combina clasicos de dominio publico, codigo, dialogo, conocimiento general, razonamiento y un corpus de "mundo persistente". Se distribuye como un unico fichero de pesos en formato NumPy (`.npz`), sin necesidad de runtime de PyTorch, y esta disenado para ejecutarse dentro del juego Omega World, donde el kernel del juego le suministra estado determinista.

El modelo emplea una arquitectura de transformer con doble rama y compuertas (dual-branch gated transformer), con dimension oculta de 1024, 4 bloques, 16 cabezas de atencion y 8 cabezas KV (GQA), vocabulario a nivel de caracter de 4.619 tokens y longitud de secuencia de 256. Este checkpoint corresponde al paso 394.500 de entrenamiento y esta bajo licencia Apache 2.0.

Su relevancia actual no radica en capacidades de conocimiento general —el propio autor lo describe como un "generalista ancho pero poco profundo"— sino en su uso como componente dentro de un bucle de mundo simbolico determinista, con resultados medidos en tareas de seguimiento de estado, anclaje temporal y continuidad causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con doble rama y compuertas (dual-branch gated transformer), GQA |
| Parametros totales | 85,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (`generalist3_s394500.npz`) con metadatos embebidos |

Detalles adicionales de arquitectura: dimension de modelo 1024, 4 bloques, 16 cabezas de atencion, 8 cabezas KV, vocabulario a nivel de caracter de 4.619 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer con doble rama y mecanismos de compuerta, con dimension de 1024, 4 bloques y 16 cabezas de atencion (8 cabezas KV, es decir, atencion con query grouping). Opera sobre un vocabulario a nivel de caracter de 4.619 tokens con una ventana de 256 tokens. La libreria declarada es NumPy: la inferencia no requiere PyTorch, ya que los pesos se empaquetan en un fichero `.npz` con metadatos embebidos.

El entrenamiento se realizo desde cero sobre datos en chino de dominio publico o con licencias abiertas, incluyendo clasicos chinos, codigo, dialogo, conocimiento general, razonamiento y un corpus de mundo persistente. La model card no detalla el numero total de tokens ni si hubo fases de RLHF o DPO. El checkpoint publicado corresponde al paso 394.500 de un regimen de entrenamiento que el autor denomina Omega World, orientado a mantener estado consistente a traves de interacciones multi-turno en un mundo simbolico.

## Capacidades

- Generacion de texto en chino a nivel de caracter.
- Seguimiento de estado en bucles de mundo: 12/12 tramos de bucle de 12 pasos medidos en este checkpoint.
- Anclaje temporal y calendario chino: 16/16 en la sonda solstice/ganzhi.
- Razonamiento basico: 32/32 en la prueba Q3.
- Capacidad de anti-fabricacion parcial evaluada en el Omega Exam (papel v3, 36 preguntas mas variantes adversarias de campo unico).
- Soporte de tool use dentro del framework Omega Exam (evaluado en el benchmark, no como API general).
- Capacidades multilingues: exclusivamente chino segun la model card.
- Capacidades especiales: disenado para operar con estado determinista suministrado por el kernel del juego Omega World; no dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Simulacion de mundo persistente dentro de un juego de texto: el modelo mantiene coherencia de estado entre turnos cuando el kernel le proporciona el estado determinista, aprovechando su ventana de 256 tokens y sus resultados medidos en bucles de 12 pasos.
- Anclaje temporal en interfaces de calendario chino: puede responder a consultas sobre solsticios y ciclo sexagenario (ganzhi) dado que la sonda correspondiente obtiene 16/16.
- Generacion de codigo y dialogos en entornos educativos de bajo recursos: su huella de 85,5M de parametros y pesos en NumPy permiten ejecutarlo en cualquier entorno con Python y NumPy, sin GPU ni runtime pesado.
- Prototipado de agentes con estado externo: util como cerebro de bajo coste en pipelines donde el estado se mantiene fuera del modelo (memoria estructurada, base de datos) y el modelo solo genera transiciones.
- Evaluacion y experimentacion en investigacion de pequenos modelos: sirve como linea base reproducible (licencia Apache 2.0, pesos abiertos) para estudiar arquitecturas con compuertas y problemas de anti-fabricacion.
- Pruebas de continuidad causal en entornos controlados: su evaluacion en el Omega Exam cubre seguimiento de estado y causalidad, lo que lo hace adecuado para experimentos de laboratorio sobre coherencia narrativa.

## Benchmarks y rendimiento

El autor publica resultados medidos en pruebas internas del proyecto, no comparables con benchmarks estandar (MMLU, HumanEval, GSM8K) porque no se ha evaluado en ellos:

| Prueba | Resultado |
|---|---|
| Bucle de mundo de 12 pasos | 12/12 |
| Sonda solstice/ganzhi | 16/16 |
| Prueba Q3 | 32/32 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 85,5M de parametros en precision float32 se estiman aproximadamente 350 MB de pesos, por lo que cabe en CPU con memoria RAM de cualquier portatil moderno.
- GPU recomendadas: innecesarias; la implementacion de referencia es NumPy sobre CPU. Cualquier GPU consumer (o incluso sin GPU) es suficiente.
- Cabe en consumer GPU: si, y tambien en CPU y dispositivos de borde por el tamano del modelo.
- Opciones de despliegue: carga directa de `.npz` con NumPy (implementacion de la arquitectura dual-branch gated transformer no incluida en los ficheros del repositorio). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Omega Generalist3 85M s394500 | 85,5M | 256 tokens | Chino | Apache 2.0 | Pesos NumPy, sin runtime PyTorch, enfocado en Omega World |
| Qwen2.5-0.5B | ~500M | 32K tokens | Multilingue | Apache 2.0 | Modelo generalista estandar, requiere runtime PyTorch/GGUF |
| SmolLM2-135M | 135M | 8K tokens | Multilingue | Apache 2.0 | Pequeno generalista con soporte amplio de frameworks |
| Omega 05B s85000 (sibling) | ~500M (segun nombre) | no disponible | Chino | Apache 2.0 | Modelo hermano del mismo autor, mismo ecosistema Omega |

La comparativa con modelos generalistas pequenos es limitada porque el modelo esta disenado para un bucle de mundo especifico y su evaluacion no es comparable con benchmarks abiertos.

## Limitaciones y advertencias

- El autor lo califica explicitamente como "generalista ancho pero poco profundo": no compite en conocimiento con modelos grandes.
- Ventana de contexto muy corta (256 tokens), lo que limita conversaciones multi-turno extensas si no se gestiona estado fuera del modelo.
- Solo soporta chino; no hay capacidad multilingue declarada.
- Vocabulario a nivel de caracter de 4.619 tokens, lo que reduce cobertura frente a tokenizadores subword y penaliza eficiencia en dominios abiertos.
- Requiere implementacion propia de la arquitectura (no hay codigo de inferencia en el repositorio, solo los pesos `.npz`) y la carga debe hacerse con NumPy.
- Resultados de las pruebas son autoinformados en el contexto del Omega Exam, con corpus y protocolo propios; no equivalen a evaluaciones independientes.
- Licencia Apache 2.0 permite uso comercial, pero la utilidad fuera del bucle Omega World no esta garantizada.
- Riesgo de alucinacion no cuantificado; el modelo incluye pruebas de anti-fabricacion en su benchmark interno, pero no hay datos publicos de tasa de error en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Zhanyingjia/omega-generalist3-85m-s394500
- Juego Omega World (Gumroad): https://howlwind56411.gumroad.com/l/omega-world
- Juego Omega World (itch.io): https://4jb5nkddkb-dot.itch.io/omega-world
- Furnace (entrenamiento propio): https://howlwind56411.gumroad.com/l/liandanlu
- Estandar del Omega Exam: https://github.com/4jb5nkddkb-dot/Omega-chat/blob/main/docs/%E8%80%83%E5%9C%BA%E6%A0%87%E5%87%86.md
- Modelo hermano: https://huggingface.co/Zhanyingjia/omega-05b-s85000
