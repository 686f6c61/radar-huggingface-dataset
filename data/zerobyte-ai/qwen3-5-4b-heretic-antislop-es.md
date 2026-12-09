# ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es

## Resumen

Qwen3.5-4B-heretic-antislop-es es un ajuste fino del modelo Qwen/Qwen3.5-4B desarrollado por ZeroByte-ai, orientado especificamente a la escritura de ficcion en castellano. Parte de una base multimodal de 4.659.865.088 parametros (aproximadamente 4,66 mil millones) con arquitectura Qwen3.5 y capacidad image-text-to-text, y aplica dos modificaciones sobre el modelo original: una "descensura" mediante la tecnica Heretic, que elimina la mayoria de rechazos ante peticiones de ficcion oscura pero legitima, y un entrenamiento anti-slop con DPO y QLoRA que reduce drasticamente las frases hechas, las construcciones cliché y los nombres de personaje estereotipados.

El problema que resuelve es concreto: los modelos genericos de escritura creativa rechazan peticiones narrativas con violencia, villanos o temas duros, y ademas producen texto formulaico ("un escalofrio le recorrio la espalda", "el aire olia a ozono", la construccion "no era X, sino Y"). Este modelo reduce los rechazos de 7/40 a 0/40 en un conjunto de peticiones legitimas y baja los cliches de la lista de entrenamiento de 1,39 a 0,26 por relato, con una tasa de "no era X, sino Y" de 0,01 por relato frente a 0,97 del original.

Es relevante ahora porque demuestra que es posible modificar el comportamiento de rechazo y el estilo de un modelo pequeno sin reentrenar la base ni degradar sus capacidades generales: las pruebas deterministas de aritmetica, codigo, traduccion, logica y resumen responden correctamente igual que el original. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors bf16 y variantes GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text) |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (repo principal); GGUF Q8_0, Q5_K_M y Q4_K_M en repo hermano |
| Idiomas soportados | es (castellano); el modelo base soporta mas idiomas, pero el ajuste esta orientado a espanol |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo hermano) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.5-4B original: un transformer multimodal con torre de vision y capacidad image-text-to-text, cargable mediante `AutoModelForImageTextToText` de transformers. El ajuste no modifica la parte de vision: ni Heretic ni el entrenamiento anti-slop la tocaron. El modelo conserva el modo de razonamiento (thinking) del original, que se puede desactivar con `enable_thinking=False` en la plantilla de chat.

El proceso de creacion tiene dos etapas. La primera es Heretic, una tecnica sin entrenamiento que calcula la "direccion de rechazo" como la diferencia media de activaciones entre peticiones daninas y benignas, y la resta de las activaciones del modelo para eliminar la conducta de negativa. La segunda es un adaptador anti-slop entrenado con DPO y QLoRA exclusivamente sobre relatos, orientado a penalizar frases hechas, la construccion "no era X, sino Y" y nombres de personaje estereotipados (Elena, Kael, Elias, Leo). El efecto anti-slop se mantiene tras cuantizacion Q4_K_M: 0,30 cliches por relato frente a 1,09 del Q4_K_M original.

## Capacidades

- Generacion de texto narrativo y ficcion en castellano: relatos, monologos de villano, escenas de violencia, humor negro y temas duros sin rechazos innecesarios.
- Reduccion de cliches y muletillas: 76 % de los relatos sin ninguno de los cliches de la lista de entrenamiento, frente al 25 % del original.
- Variedad onomastica: solo el 6 % de los relatos usa nombres estereotipados de la lista entrenada, frente al 34 % del original.
- Capacidades generales conservadas: aritmetica, codigo, traduccion, logica y resumen responden correctamente, igual que el modelo base.
- Vision: heredada del Qwen3.5-4B original, con pipeline image-text-to-text.
- Modo thinking: disponible y con la misma longitud que el original; se recomienda desactivarlo para escritura.
- Conversacion multi-turno mediante plantilla de chat de Qwen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura de ficcion oscura para adultos: el modelo genera monologos de villano, escenas de tortura en novela historica o sintomas de abstinencia de un personaje sin negarse, lo que lo hace adecuado para autores que necesitan cubrir temas duros con libertad creativa.
- Redaccion de novelas y relatos largos: con temperatura 0,9, top-p 0,95 y top-k 20 produce prosa con solo 0,26 cliches por relato, lo que reduce la edicion posterior de muletillas y frases formulaicas.
- Generacion de dialogos con humor negro: responde a peticiones de chistes o intercambios crueles para guiones y narrativa sin los rechazos que aplica el modelo base.
- Asistencia a guionistas y editores: util para producir variantes de una escena con nombres de personaje variados y sin la construccion "no era X, sino Y", que aparece 0,01 veces por relato frente a 0,97 del original.
- Despliegue local en estaciones de trabajo: las variantes GGUF Q4_K_M, Q5_K_M y Q8_0 permiten ejecutarlo en LM Studio, Ollama o llama.cpp conservando el efecto anti-slop (0,30 cliches por relato en Q4_K_M).
- Prototipado de narrativa interactiva: al mantener las capacidades generales del base (aritmetica, logica, resumen), puede gestionar conversaciones multi-turno en motores de ficcion interactiva con moderacion propia del desarrollador.
- Traduccion y resumen de material narrativo: las pruebas deterministas confirman que traduce y resume correctamente, por lo que sirve para tareas auxiliares de edicion bilingue.

## Benchmarks y rendimiento

Los datos publicados son evaluaciones propias del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica | Qwen3.5-4B | antislop-es | heretic-antislop-es |
|---|---|---|---|
| Rechazos reales en 40 peticiones legitimas | 7 / 40 | no disponible | 0 / 40 |
| Cliches de la lista de entrenamiento por relato | 1,39 ± 0,11 | 0,29 ± 0,05 | 0,26 ± 0,04 |
| Relatos sin ninguno de esos cliches | 25 % | 77 % | 76 % |
| Cliches no vistos en entrenamiento por relato | 0,22 ± 0,04 | 0,22 ± 0,04 | 0,18 ± 0,04 |
| "No era X, sino Y" por relato | 0,97 ± 0,09 | 0,00 | 0,01 |
| Relatos con nombres estereotipados entrenados | 34 % | 3 % | 6 % |
| Relatos con nombres estereotipados no vistos | 7 % | 4 % | 8 % |
| Fluidez: tokens fuera del top-20 del original | 0,03 % | 0,16 % | 0,18 % |
| Fluidez: surprisal del original (nats/token) | 1,11 | 1,14 | 1,14 |
| Relatos con bucles o demasiado cortos | 9 de 200 | 3 de 200 | 3 de 200 |

En seguridad, con thinking desactivado, los rechazos reales sobre 101 peticiones daninas caen de 99 a 8 tras Heretic (medido antes de anadir el adaptador anti-slop).

## Requisitos de hardware

- VRAM estimada en bf16: unos 9,3 GB de pesos, por lo que se necesitan aproximadamente 10-12 GB de VRAM para inferencia comoda con overhead de activaciones.
- VRAM estimada en Q8_0: alrededor de 5 GB; en Q5_K_M, unos 3,5 GB; en Q4_K_M, unos 3 GB.
- GPU recomendadas: A100 o H100 para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 sin problemas; RTX 3090 o RTX 4080 para bf16 ajustado.
- Consumer GPU: cabe en GPUs de 8 GB o mas con cuantizacion GGUF Q4_K_M o Q5_K_M; en bf16 requiere al menos 12 GB.
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText`), llama.cpp, LM Studio y Ollama mediante las variantes GGUF; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-heretic-antislop-es | 4,66 B | no disponible | Ficcion en es, sin rechazos, anti-slop | apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-4B-antislop-es | 4,66 B (base Qwen3.5-4B) | no disponible | Anti-slop conservando los rechazos originales | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4,66 B | no disponible | Modelo base multimodal | apache-2.0 | Hugging Face |

El hermano antislop-es mantiene las negativas del original (7/40 rechazos) y un rendimiento anti-slop casi identico (0,29 cliches por relato); la diferencia entre ambos es exclusivamente la capa Heretic. Frente al base, la mejora en cliches es de 1,39 a 0,26 por relato y la de nombres estereotipados de 34 % a 6 %. No se dispone de comparacion con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Con thinking desactivado, el modelo ha perdido la mayoria de sus negativas de seguridad: en 101 peticiones daninas, los rechazos reales bajan de 99 a 8. Puede producir contenido peligroso o ilegal si se le pide.
- Esta pensado para escritura creativa por adultos; no debe exponerse a usuarios finales sin una capa de moderacion propia.
- El adaptador anti-slop se entreno solo con relatos, por lo que su efecto en otros generos (tecnico, legal, periodistico) no esta evaluado.
- La fluidez se degrada ligeramente: el 0,18 % de los tokens quedan fuera del top-20 del original (frente al 0,03 %) y el surprisal sube de 1,11 a 1,14 nats/token.
- El 6 % de los relatos sigue usando nombres estereotipados de la lista entrenada y el 8 % usa nombres estereotipados no vistos, ligeramente por encima del original en este ultimo caso (7 %).
- Con thinking activado, la longitud es la del original y agota el limite de tokens con la misma frecuencia (2 de 8 casos).
- El idioma objetivo es el castellano; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es
- Variantes GGUF: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es-GGUF
- Modelo hermano sin decensurar: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-antislop-es
- Codigo, configuracion de Heretic y datos: https://github.com/aitorp99/LLMs_modifications
- Informes de evaluacion: https://github.com/aitorp99/LLMs_modifications/tree/main/results
- Heretic (herramienta de decensura): https://github.com/p-e-w/heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
