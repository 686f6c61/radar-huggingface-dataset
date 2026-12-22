# oneiron-dev/Qwen3.5-9B-SoloSpec-LoRA

## Resumen

Qwen3.5-9B-SoloSpec-LoRA es un adaptador LoRA de 128 MiB desarrollado por oneiron-dev que se acopla al modelo base Qwen/Qwen3.5-9B para acelerar la inferencia mediante decodificacion especulativa con el metodo SoloSpec de NVIDIA. La idea es que un unico modelo base actue como generador de borradores y como verificador: el adaptador se activa en las filas de borrador y se desactiva en las filas de verificacion dentro de una misma pasada de 16 filas, evitando cargar un segundo modelo drafter en la GPU.

El resultado declarado por el autor es una mejora de throughput de extremo a extremo de 184,67 a 290,06 tok/s (1,57x) y de 325,54 tok/s en fase de decodificacion (1,65x), con una media de 1,8443 tokens aceptados por ronda, sobre una RTX 4090 con decodificacion greedy y un maximo de 64 tokens nuevos. El pico de VRAM conjunto del modelo base y el adaptador fue de 15.852 MiB.

Es relevante porque propone una via de aceleracion sin duplicar memoria: en lugar de un drafter separado, reutiliza los pesos del propio Qwen3.5-9B con un stencil LoRA conmutable. La contrapartida es que el soporte upstream aun no existe (llama.cpp, vLLM, SGLang y mlx-lm no implementaban SoloSpec para este layout a fecha de publicacion), por lo que el repositorio incluye un runner CUDA temporal especifico para RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B para decodificacion especulativa SoloSpec |
| Parametros totales | No disponible (adaptador de 128,0 MiB; el modelo base Qwen3.5-9B no detalla desglose) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (probado con respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | Runner CUDA W4A16 (pesos a 4 bits, activaciones a 16 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); runner CUDA propio en el repositorio |

## Arquitectura y entrenamiento

El adaptador implementa SoloSpec, un metodo de decodificacion especulativa de NVIDIA en el que un unico modelo cumple dos roles. El LoRA se activa durante las filas de borrador (draft) y se desactiva durante las filas de verificacion (verify), todo dentro de una pasada de 16 filas. De este modo, el modelo base propone tokens y luego verifica sus propias propuestas sin necesidad de un segundo modelo drafter en memoria. El adaptador esta ajustado especificamente para Qwen/Qwen3.5-9B en la revision c202236235762e1c871ad0ccb60c8ee5ba337b9a y no funciona con otros modelos.

Una restriccion critica es que el adaptador nunca debe fusionarse (merge) en los pesos base: las filas del verificador tienen que ejecutarse con el adaptador desactivado. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion se realizo sobre un panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) con decodificacion greedy, modo thinking desactivado y hasta 64 tokens nuevos por respuesta.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3.5-9B, con aceleracion por decodificacion especulativa.
- Aceleracion de inferencia en un unico modelo: no requiere cargar un drafter separado en la GPU.
- Preservacion de la salida: el autor declara 0 diferencias en los tokens generados frente a la ejecucion sin adaptador en los 581 prompts del panel.
- Compatibilidad con tareas de instrucciones (IFEval), codigo (HumanEval) y matematicas (GSM8K) en la evaluacion realizada.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de vision, audio ni modo thinking (de hecho, thinking se dejo desactivado en las pruebas).

## Casos de uso

- Aceleracion de inferencia local en RTX 4090: desplegar Qwen3.5-9B con el adaptador y el runner CUDA incluido para reducir la latencia de generacion en un 57% en throughput de extremo a extremo, manteniendo la misma salida token a token.
- Servicio de generacion de texto de un solo usuario: escenarios de asistente personal o herramienta de escritorio donde solo hay un usuario concurrente y respuestas cortas (hasta 64 tokens), que es exactamente el regimen medido.
- Evaluacion de decodificacion especulativa en investigacion: usar el adaptador y el panel de 581 prompts como referencia reproducible para comparar metodos de aceleracion sobre Qwen3.5-9B.
- Generacion de codigo de respuesta corta: tareas tipo HumanEval con salidas breves donde el speedup de decodificacion (1,65x) reduce el tiempo de espera percibido.
- Clasificacion y extraccion de instrucciones breves: prompts de IFEval con salidas acotadas, donde el modelo base ya rinde bien y el adaptador aporta el ahorro de latencia.
- Prototipado de pipelines de inferencia antes de la llegada de soporte upstream: validar el beneficio de SoloSpec en un layout Qwen3.5 antes de que llama.cpp, vLLM, SGLang o mlx-lm lo implementen.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificacion greedy, un usuario, RTX 4090, CUDA W4A16, hasta 64 tokens nuevos:

| Metrica | Valor | Notas |
|---|---|---|
| Throughput extremo a extremo | 290,06 tok/s | Incluye prefill; baseline 184,67 tok/s |
| Speedup extremo a extremo | 1,5707x | Frente a decodificacion simple |
| Throughput de decodificacion | 325,54 tok/s | Fase de decodificacion |
| Speedup de decodificacion | 1,6539x | Frente a decodificacion simple |
| Tokens aceptados por ronda | 1,8443 | Media |
| Pico de VRAM | 15.852 MiB | Modelo base + adaptador |
| Diferencias de salida | 0/581 | Runner con adaptador frente a runner sin adaptador |

## Requisitos de hardware

- VRAM estimada: 15.852 MiB en pico con Qwen3.5-9B y el adaptador en cuantizacion W4A16 sobre RTX 4090.
- GPU recomendada: NVIDIA RTX 4090 (unica GPU probada por el autor).
- No se documenta compatibilidad con A100, H100 ni otras GPU; el runner CUDA incluido es especifico para RTX 4090.
- Cabe en GPU consumer: si, en RTX 4090 con 24 GB de VRAM.
- Opciones de despliegue: runner CUDA propio del repositorio (build_w4.sh e infer.py). llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para este layout a fecha de publicacion.
- Latencia y throughput: 290,06 tok/s extremo a extremo y 325,54 tok/s en decodificacion, en el regimen medido (batch 1, greedy, hasta 64 tokens).
- Alternativa para llama.cpp: Qwen3.5-9B-DFlash-GGUF del mismo autor, con 2,46x declarado en una prueba separada y no comparada cara a cara.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-SoloSpec-LoRA | Adaptador LoRA para decodificacion especulativa | Adaptador 128 MiB sobre base Qwen3.5-9B | No disponible | 290,06 tok/s E2E, 1,57x en RTX 4090 | Apache 2.0 | Hugging Face (3 descargas) |
| Qwen/Qwen3.5-9B (base sin adaptador) | Modelo de texto | 9B (segun nombre) | No disponible | 184,67 tok/s E2E en el mismo test | No disponible en la informacion | Hugging Face |
| Qwen3.5-9B-DFlash-GGUF | Drafter GGUF separado para llama.cpp | No disponible | No disponible | 2,46x declarado en prueba separada, no cara a cara | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros adaptadores SoloSpec publicos para Qwen3.5-9B; el autor indica que no encontro ninguno en Hugging Face a fecha de publicacion.

## Limitaciones y advertencias

- Regimen de prueba muy acotado: un solo usuario, batch 1, decodificacion greedy, thinking desactivado, hasta 64 tokens nuevos. No se probaron sampling, contextos largos, modo thinking ni imagenes.
- Solo probado en RTX 4090; no hay datos de otras GPU.
- El adaptador esta ligado a la revision c202236235762e1c871ad0ccb60c8ee5ba337b9a de Qwen/Qwen3.5-9B y no funciona con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificacion requieren el adaptador desactivado.
- El soporte upstream no existe aun: llama.cpp, vLLM, SGLang y mlx-lm no implementan SoloSpec para este layout, por lo que hay que usar el runner CUDA temporal del repositorio.
- La afirmacion de "0 diferencias" es una comparacion del runner consigo mismo (con y sin adaptador), no frente a otro programa, y no garantiza nada para prompts no probados.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados.
- Idioma limitado al ingles.
- Sin datos de sesgos, alucinacion ni comportamiento fuera del regimen medido.
- Licencia Apache 2.0 permite uso comercial, pero el runner CUDA incluido es temporal y especifico de RTX 4090.
- Repositorio con muy poca traccion (3 descargas, 0 likes), lo que reduce la probabilidad de mantenimiento y soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Alternativa GGUF para llama.cpp: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-GGUF
- Metodo SoloSpec de NVIDIA: https://github.com/NVlabs/SoloSpec
- Datos de release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-9B-SoloSpec-LoRA/resolve/main/oneiron-release.json
