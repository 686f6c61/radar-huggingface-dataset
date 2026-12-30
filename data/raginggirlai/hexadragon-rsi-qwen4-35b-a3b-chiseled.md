# RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled

## Resumen

HexaDragon-32GB es una cuantizacion GGUF de Qwen4-35B-A3B Chiseled, un modelo MoE de Qwen4 retuneado por WarCollarIndustries para consumir menos tokens y "abliterado" (sin censura). La publica RagingGirlAI orientada a mini PC con Snapdragon X de 32 GB de memoria: Hexagon NPU, CPU Oryon y GPU Adreno, aunque los ficheros tambien funcionan en llama.cpp. El pipeline declarado es image-text-to-text y los idiomas soportados son ingles y chino.

Lo diferencial es el proceso de generacion: un agente construye una version, mide velocidad y calidad en la maquina, aprende del resultado y construye la siguiente (recursive self-improvement). Van 80 builds; la publicada es RSI-80, con 33,7 GB frente a los 60,9 GB del original en 8 bits y una perdida de calidad del 0,23 %. Solo cambia la compresion; los pesos base son los del modelo de WarCollarIndustries.

En la maquina de referencia mide 620 tok/s de prefill y 53 tok/s de generacion, con 16.384 tokens de prompt leidos en 26 s. Resolvio 52 de 80 tareas de codigo a la primera, frente a 46 del original en 8 bits. El repo ocupa 130,1 GB y los metadatos del Hub declaran 55.518.065.792 parametros en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y decodificacion especulativa |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (el nombre comercial indica 35B; discrepancia no aclarada en la model card) |
| Parametros activos | 3B (A3B en el nombre del modelo); no disponible el detalle exacto |
| Longitud de contexto | No disponible de forma explicita; se midio un prompt de 16.384 tokens |
| Tipos de cuantizacion | GGUF con pesos Q4_K y Q8_0; tabla n-gram separada de 11,5 GB; imatrix |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B Chiseled, un Qwen4 de tipo mixture-of-experts con 3B de parametros activos, afinado por WarCollarIndustries para reducir el consumo de tokens y abliterado. La variante de RagingGirlAI no reentrena: aplica una compresion GGUF con imatrix y una tabla n-gram que ocupa 11,5 de los 33,7 GB y se lee fila a fila desde SSD (cargada en RAM sube el consumo de 23 a 34 GiB en llama.cpp).

Los tags indican soporte de MTP (multi-token prediction) y decodificacion especulativa, lo que explica parte del rendimiento. El proceso RSI ha generado 80 builds con distintas recetas de cuantizacion, cada una evaluada en velocidad de prefill, velocidad de generacion, perdida de calidad y tareas de codigo resueltas. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada de imagen y texto (pipeline image-text-to-text); no se detalla la arquitectura de vision.
- Codigo: 52 de 80 tareas resueltas a la primera en la evaluacion del autor.
- Decodificacion especulativa y prediccion multi-token (MTP) para acelerar la generacion.
- Ejecucion on-device en Linux y Windows sobre ARM64, aprovechando NPU Hexagon, CPU Oryon y GPU Adreno.
- Compatibilidad con llama.cpp.
- Modelo base abliterado: el autor lo describe como sin censura.
- No hay informacion disponible sobre tool calling, function calling o agentes multi-paso.

## Casos de uso

- Asistente local en mini PC Snapdragon X: el modelo cabe en 32 GB con 23,6 GiB de RAM en uso, permitiendo un asistente conversacional sin conexion con 620 tok/s de prefill.
- Generacion de codigo en equipos ARM: con 52/80 tareas resueltas y pesos Q4_K, es viable como autocompletado o generacion de funciones en un portatil o mini PC Windows on Snapdragon.
- Analisis de imagenes con texto local: el pipeline image-text-to-text permite describir capturas o extraer informacion de imagenes sin enviar datos a la nube.
- Prototipado de agentes con decodificacion especulativa y MTP: los tags de razonamiento multi-paso y speculative decoding apuntan a flujos agenticos, aunque sin datos de tool calling.
- Evaluacion de tecnicas de cuantizacion: la tabla de 80 builds con perdida de calidad, velocidad y RAM sirve como referencia para estudiar el compromiso compresion-rendimiento.
- Despliegue en entornos aislados: la licencia Apache 2.0 y la ejecucion offline encajan en entornos con requisitos de privacidad o sin acceso a Internet.
- Chat multilingue ingles-chino en dispositivos de consumo.

## Benchmarks y rendimiento

| Metrica | 8-bit original | RSI-80 (publicado) |
|---|---|---|
| Perdida de calidad | 0 % | -0,23 % |
| Tareas de codigo (de 80) | 46 | 52 |
| Prefill (tok/s) | no disponible | 620 |
| Generacion (tok/s) | no disponible | 53 |
| RAM (GiB) | no disponible | 23,6 |
| Tamano de ficheros (GB) | 60,9 | 33,7 |
| Prompt de 16.384 tokens | no disponible | 26 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor advierte que diferencias menores de 0,5 % en calidad, 8 tareas de codigo, 5 % en velocidad o 1 GB de RAM pueden ser ruido estadistico.

## Requisitos de hardware

- RAM: 23,6 GiB en el build RSI-80 sobre la maquina de referencia; 34 GiB en llama.cpp si se carga la tabla n-gram en RAM en lugar de SSD.
- Almacenamiento: 33,7 GB de ficheros del modelo; el repo completo ocupa 130,1 GB (incluye otros artefactos y el motor).
- Hardware objetivo: Snapdragon X con 32 GB (Hexagon NPU, CPU Oryon, GPU Adreno), en Linux y Windows ARM64.
- Con 16 GB de memoria el autor recomienda la variante HexaDragon-16GB.
- Despliegue: motor propio HexaDragon-32GB y llama.cpp.
- Rendimiento medido: 620 tok/s de prefill y 53 tok/s de generacion.
- No hay datos disponibles sobre GPU NVIDIA/AMD ni sobre vLLM, TGI u Ollama.
- El autor indica que puede funcionar bien en maquinas rapidas con pesos Q4_K y Q8_0, pero solo se midio en Snapdragon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon-32GB RSI-80 | 55,5B totales / 3B activos (metadatos) | no disponible (16.384 tokens medidos) | 52/80 codigo; 620 tok/s prefill; 53 tok/s gen | Apache 2.0 | GGUF, Linux/Windows ARM64 |
| Qwen4-35B-A3B Chiseled 8-bit original | 35B / 3B activos | no disponible | 46/80 codigo | Apache 2.0 | GGUF, 60,9 GB |
| HexaDragon-16GB | mismo base | no disponible | no disponible | Apache 2.0 | GGUF para 16 GB |
| Otros MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo base esta abliterado y descrito como sin censura: puede generar contenido no filtrado y requiere evaluacion propia antes de uso en produccion.
- La perdida de calidad de -0,23 % es una medida del autor sobre un conjunto propio de tareas; no sustituye a benchmarks estandar.
- Idiomas limitados a ingles y chino; no hay datos de rendimiento en castellano.
- El nombre comercial (35B) no coincide con los 55,5B parametros de los metadatos del Hub; conviene verificar el consumo real de memoria.
- La tabla n-gram de 11,5 GB debe residir en SSD; cargarla en RAM dispara el uso de memoria de 23 a 34 GiB.
- No hay informacion sobre tool calling, function calling ni agentes multi-paso, por lo que no se puede asumir su soporte.
- Solo se ha medido en Snapdragon X; el rendimiento en otras plataformas es una extrapolacion del autor.
- `inference: false` en la model card: no se garantiza inferencia gestionada en el Hub.
- El proceso RSI y las metricas proceden del propio autor; no hay evaluacion independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled
- Variante de 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante de 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Original GGUF en 8 bits: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled-GGUF
- Perfil del colaborador de Windows on Snapdragon: https://www.reddit.com/user/strawgodargument/
