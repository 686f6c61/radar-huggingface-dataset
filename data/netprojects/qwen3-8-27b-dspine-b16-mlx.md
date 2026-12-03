# netprojects/Qwen3.8-27B-DSpine-b16-MLX

## Resumen

Qwen3.8-27B-DSpine-b16-MLX es un drafter de decodificación especulativa empaquetado para MLX, es decir, un modelo auxiliar pequeno que acelera la inferencia de Qwen3.8-27B en Apple Silicon. Lo publica el usuario netprojects sobre el checkpoint original de Tencent (tencent/Qwen3.8-27B-DSpine-b16, revision ea909c0) sin modificar los pesos: son los mismos tensores bf16, solo reorganizados en el layout safetensors que MLX carga directamente. El modelo tiene 2.025.912.064 parametros reales y un repo de 4,1 GB.

El problema que resuelve es la latencia de decodificacion de un modelo de 27B en hardware de consumo Apple. DSpine es un drafter paralelo: un modelo pequeno de 5 capas propone un bloque de tokens y el modelo objetivo de 27B verifica el bloque completo en una sola pasada, de modo que la salida final es exactamente la del 27B, pero con menos pasos de decodificacion. Segun las mediciones del autor en un MacBook Pro M5 Max, la decodificacion pasa de 30,8 a 192,2 tok/s en prompts de codigo y de 31,5 a 62,8 tok/s en prosa, con un pico de memoria de 33,3 GB.

Es relevante ahora porque el soporte del modelo objetivo hibrido (48 capas GatedDeltaNet de atencion lineal y 16 capas de atencion completa) ya esta integrado en el paquete oficial de Tencent (dspine_mlx), incluyendo rollback exacto del estado de atencion lineal y ventana deslizante de 8192 tokens del drafter. Esto permite ejecutar el drafter tanto con el paquete de Tencent como con dspine-hybrid-mlx sobre cualquier build MLX de Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter paralelo de 5 capas (decodificacion especulativa) sobre objetivo hibrido Qwen3.8-27B (48 capas GatedDeltaNet + 16 capas full-attention) |
| Parametros totales | 2.025.912.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante del drafter de 8192 tokens; contexto del objetivo no disponible en la informacion proporcionada |
| Tipos de cuantizacion | drafter en bf16 (checkpoint original); el autor menciona drafter a 4 bits por defecto y opciones --draft-bits 8 y 16; el objetivo se usa en 4-bit, 8-bit o bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout MLX), libreria mlx |

## Arquitectura y entrenamiento

El drafter es un modelo de 5 capas y 2.0B parametros que propone bloques de tokens en paralelo. El modelo objetivo Qwen3.8-27B es hibrido: 48 capas de atencion lineal GatedDeltaNet y 16 capas de atencion completa. La integracion en MLX requiere rollback exacto del estado de atencion lineal entre rondas de verificacion, ademas de una ventana deslizante de 8192 tokens en el drafter; ambas piezas estan fusionadas en el paquete oficial de Tencent (PRs Tencent/DSpine#3 y #21), que tambien anade cache de prompt entre turnos y copia de borradores.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO. El autor indica que los pesos son el checkpoint bf16 de Tencent sin cambios, por lo que el entrenamiento corresponde al trabajo original de Tencent, no a este repositorio. La innovacion tecnica destacable es el esquema de verificacion por bloques: en una GPU Apple una pasada del 27B cuantizado cuesta practicamente lo mismo para 1 que para 5 tokens (34 ms para 1 token, 42 ms para 5 y 89 ms para 16 en 4-bit), de ahi que el autor use bloque de 5 con drafter de 4 bits (3,40 tokens aceptados por ronda frente a 3,35 del drafter bf16) y bloques de 16 en bf16. Tambien existe un modo `--copy` que reutiliza texto del contexto cuando la respuesta lo repite, util en ediciones de codigo.

## Capacidades

- Decodificacion especulativa: propone bloques de tokens que el modelo objetivo de 27B verifica en una pasada, manteniendo la salida exacta del objetivo.
- Generacion de texto y razonamiento a traves del modelo objetivo, con modo thinking activable y desactivable.
- Generacion de codigo y edicion de codigo, con modo `--copy` para reutilizar texto del contexto (por ejemplo, devolver un fichero de 140 lineas con un renombrado).
- Razonamiento matematico (evaluado en GSM8K, MATH-500) y resolucion de problemas de codigo (HumanEval, MBPP).
- Servidor local compatible con la API de OpenAI: streaming, tool calls, salida de razonamiento, cache de prompt entre peticiones (incluido el system prompt de una conversacion nueva) y hasta 8 peticiones concurrentes.
- Integracion con editores, agentes de codigo y aplicaciones de chat apuntando a http://127.0.0.1:8791/v1.
- Soporte de kernels Metal precompilados para Python 3.11 a 3.15 en macOS 15 o superior (modo fast, sin compilacion).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para Apple Silicon: con `dspine-hybrid-serve` y el objetivo `mlx-community/Qwen3.8-27B-4bit`, un editor o agente de codigo apunta al endpoint OpenAI-compatible y obtiene 192,2 tok/s en prompts de codigo, lo que hace viable la autocompletacion y las ediciones iterativas sin salir del portatil.
- Edicion de ficheros largos: con `--copy`, cuando la respuesta repite texto del contexto se propone ese texto en lugar de ejecutar el drafter; el autor reporta 161 tok/s frente a 98 tok/s devolviendo un fichero de 140 lineas con un solo renombrado.
- Resumen de documentos largos: con prompts de 32K tokens la decodificacion se mantiene en 41,9 tok/s (frente a 27,9 tok/s sin DSpine) y el primer token llega en 28,4 s en lugar de 40,6 s, adecuado para resumir informes o transcripciones extensas.
- Razonamiento matematico por lotes: en GSM8K con thinking desactivado y bloque completo de 16 tokens se alcanzan 7,25 tokens por ronda y un 90% de precision en 4-bit, util para pipelines de resolucion de problemas con verificacion.
- Servicio multiusuario ligero: el servidor decodifica hasta 8 peticiones a la vez; con trafico mixto de 1, 2 y 4 peticiones el total es de 199,1, 183,9 y 138,5 tok/s, suficiente para un equipo pequeno compartiendo una sola maquina.
- Agentes multi-paso con tool calling: el servidor conserva la cache de prompt entre peticiones, incluido el system prompt de conversaciones nuevas, lo que reduce el coste de repetir instrucciones largas en cada paso del agente.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: `dspine-hybrid-generate --baseline` imprime la aceleracion frente a decodificacion plana, util para medir el impacto de bloque y bits del drafter en hardware propio.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un MacBook Pro M5 Max (128 GB) el 2 de diciembre de 2026, objetivo 4-bit, greedy, thinking desactivado, ambos lados a traves de sus servidores OpenAI-compatible:

| Metrica | mlx-lm plano | dspine-hybrid-serve v0.4 |
|---|---|---|
| Decodificacion, prompts de codigo | 30,8 tok/s | 192,2 tok/s (x6,2) |
| Decodificacion, prompts de prosa | 31,5 tok/s | 62,8 tok/s (x2,0) |
| Primer token, prompt de 8K / 32K | 8,8 s / 40,6 s | 6,4 s / 28,4 s |
| Decodificacion tras prompt de 32K | 27,9 tok/s | 41,9 tok/s |
| Cuatro tareas reales (chat, agente, resumen 32K, respuesta larga) | 212 s | 107 s |
| Trafico mixto 1 / 2 / 4 peticiones | 29,5 / 44,6 / 75,2 tok/s | 199,1 / 183,9 / 138,5 tok/s |
| Memoria pico | 33,0 GB | 33,3 GB |

Aceleracion segun build del objetivo (thinking activado, 512 tokens nuevos, 10 prompts de GSM8K, MATH-500, HumanEval, MBPP y MT-Bench):

| Build del objetivo | mlx-lm plano | Con DSpine | Aceleracion | Bloque de verificacion |
|---|---|---|---|---|
| 4-bit | 31,9 tok/s | 64,7 tok/s | x2,03 | 5 |
| 8-bit | 17,9 tok/s | 52,1 tok/s | x2,91 | 5 |
| bf16 | 9,1 tok/s | 39,1 tok/s | x4,31 | 16 |

Con thinking desactivado y `--adaptive`: 4-bit de 32,0 a 71,0 tok/s (x2,22) y 8-bit de 18,0 a 54,0 tok/s (x3,00). Con prompts de 33K tokens y 256 tokens nuevos: 4-bit de 28,3 a 57,3 tok/s (x2,02) y 8-bit de 16,7 a 47,7 tok/s (x2,85), con picos de memoria de 29 GB y 42 GB. Concurrencia (noviembre, respuestas de 256 tokens): codigo 199 / 181 / 221 / 236 tok/s y prosa 51 / 75 / 98 / 131 tok/s a 1 / 2 / 4 / 8 peticiones.

Calidad y aceptacion (thinking desactivado, drafter bf16, bloque completo de 16 tokens, greedy, primeras 50 preguntas de test de GSM8K):

| Build del objetivo | Tokens por ronda | Precision GSM8K |
|---|---|---|
| 4-bit | 7,25 | 90% |
| 8-bit | 7,32 | 84% |
| bf16 | 7,33 | 86% |
| Model card de Tencent (GSM8K, T=0) | 7,20 | no disponible |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con MLX; todas las mediciones del autor corresponden a un MacBook Pro M5 Max con 128 GB de memoria unificada.
- Memoria pico medida con objetivo 4-bit: 33,0 GB sin DSpine y 33,3 GB con DSpine; con prompts de 33K tokens, 29 GB (4-bit) y 42 GB (8-bit).
- El drafter en si ocupa 4,1 GB de repo en bf16; el autor usa por defecto un drafter de 4 bits y permite 8 o 16 bits con `--draft-bits`.
- No cabe en GPUs de consumo tipo RTX 4090: el modelo objetivo de 27B en 4-bit ya exige unos 33 GB, por encima de los 24 GB de una RTX 4090, y el stack es especifico de MLX/Apple Silicon.
- Despliegue: `dspine-hybrid-serve` (paquete dspine-hybrid-mlx v0.4.0, extra [fast]) con kernels Metal precompilados para Python 3.11 a 3.15 y macOS 15 o superior; alternativa con el paquete oficial `dspine_mlx` de Tencent. Para una sola peticion, `dspine-hybrid-generate --fast --baseline`.
- Throughput y latencia: ver la tabla de benchmarks; en resumen, 192,2 tok/s en codigo y 62,8 tok/s en prosa con objetivo 4-bit, y 41,9 tok/s tras un prompt de 32K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DSpine-b16-MLX (este) | 2,0B (drafter) | ventana deslizante de 8192 en el drafter | decodificacion especulativa paralela para MLX | apache-2.0 | Hugging Face, libreria mlx |
| Qwen3.8-27B sin drafter | 27B (objetivo) | no disponible | decodificacion autoregresiva estandar | no disponible | builds 4-bit, 8-bit y bf16 en mlx-community |
| Drafters especulativos convencionales | no disponible | no disponible | propuesta token a token con verificacion | no disponible | no disponible |

No se dispone de datos de benchmarks de drafters alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a las cifras de mlx-lm plano frente a DSpine incluidas en la seccion anterior.

## Limitaciones y advertencias

- Es un drafter, no un modelo autonomo: requiere siempre un build MLX de Qwen3.8-27B como objetivo y uno de los dos paquetes de inferencia compatibles.
- Dependencia de plataforma: MLX y kernels Metal implican Apple Silicon con macOS 15 o superior y Python 3.11 a 3.15 para el modo fast; no hay soporte CUDA ni ROCm documentado.
- La aceleracion es muy dependiente del tipo de prompt: x6,2 en codigo frente a x2,0 en prosa con el mismo objetivo 4-bit.
- El bloque de verificacion optimo depende del hardware: el autor justifica bloque 5 en 4-bit por el coste de la pasada del objetivo en GPU Apple; otros ajustes pueden rendir distinto.
- La precision en GSM8K varia con la cuantizacion del objetivo (90% en 4-bit, 84% en 8-bit, 86% en bf16 en la muestra de 50 preguntas), lo que sugiere sensibilidad al build y ruido de muestra.
- Las cifras de rendimiento proceden de un unico equipo (M5 Max, 128 GB) y de la medicion del propio autor; no hay evaluacion independiente en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; hereda los del modelo objetivo Qwen3.8-27B.
- Idiomas soportados: no disponible; la model card no los detalla.
- Licencia apache-2.0 en este repositorio, pero conviene verificar la licencia del modelo base tencent/Qwen3.8-27B-DSpine-b16 antes de un uso comercial en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-DSpine-b16-MLX
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Repositorio dspine-hybrid-mlx: https://github.com/internet-projects/dspine-hybrid-mlx
- Repositorio oficial de Tencent: https://github.com/Tencent/DSpine
- PR de soporte del objetivo hibrido en MLX: https://github.com/Tencent/DSpine/pull/3
- PR de cache de prompt y copia de borradores: https://github.com/Tencent/DSpine/pull/21
- Build 4-bit del objetivo: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Build 8-bit del objetivo: https://huggingface.co/mlx-community/Qwen3.8-27B-8bit
