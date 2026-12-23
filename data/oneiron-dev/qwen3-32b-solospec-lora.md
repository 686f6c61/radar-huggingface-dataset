# oneiron-dev/Qwen3-32B-SoloSpec-LoRA

## Resumen

Qwen3-32B-SoloSpec-LoRA es un adaptador LoRA (PEFT) desarrollado por oneiron-dev que acelera la inferencia de Qwen/Qwen3-32B mediante decodificación especulativa de un solo paso (SoloSpec, método de NVIDIA). En lugar de cargar un segundo modelo borrador en memoria, el adaptador se activa durante la generación de borradores y se desactiva durante la verificación dentro de una misma pasada de 16 filas, reutilizando los pesos del modelo base.

El adaptador pesa 503,6 MiB en precisión F32 y está pensado para un escenario muy concreto: un único usuario, decodificación greedy, respuestas de hasta 64 tokens y una GPU RTX 4090 de 24 GiB con pesos base empaquetados en W4A16. En ese escenario declara una mejora de 1,52x en extremo a extremo (69,25 frente a 45,57 tok/s) y 1,62x en decodificación (81,29 frente a 50,17 tok/s).

Es relevante porque demuestra que la decodificación especulativa puede aplicarse a un modelo de 32B en una GPU de consumo sin duplicar el modelo en VRAM, aunque actualmente requiere un runner CUDA propio al no existir soporte de SoloSpec para Qwen3-32B en llama.cpp, vLLM, SGLang ni mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-32B, para decodificacion especulativa SoloSpec |
| Parametros totales | No disponible (adaptador de 503,6 MiB en F32; el modelo base Qwen3-32B no se detalla en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor solo evaluo respuestas de hasta 64 tokens nuevos; no probo contextos largos) |
| Tipos de cuantizacion | El adaptador se distribuye en F32; el modelo base se uso empaquetado en W4A16 en las pruebas |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); el repositorio incluye ademas un runner CUDA temporal para RTX 4090 |

## Arquitectura y entrenamiento

El adaptador implementa el metodo SoloSpec de NVIDIA, una variante de decodificacion especulativa en la que el propio modelo base actua como borrador y verificador en una sola pasada. El LoRA se activa para las filas de borrador y se desactiva para las filas de verificacion dentro de una pasada de 16 filas, con visibilidad de borrador limitada a la raiz. De este modo no hace falta cargar un segundo modelo borrador en memoria.

El adaptador esta vinculado a la revision concreta 9216db5781bf21249d130ec9da846c4624c16137 de Qwen/Qwen3-32B y no funciona con otros modelos. El autor advierte explicitamente que nunca debe fusionarse en los pesos base, porque las filas de verificacion deben ejecutarse con el adaptador desactivado. No se detallan en la informacion disponible los datos de entrenamiento del adaptador, el numero de tokens empleados, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles, en modo greedy y con un unico usuario por lote.
- Aceleracion de la decodificacion mediante especulacion de un solo paso (SoloSpec) sin cargar un modelo borrador adicional.
- Verificacion exacta frente a la ruta de decodificacion sin adaptador: 0 diferencias en 581 prompts, con una brecha maxima de 0,0 nats y peor rango 1.
- Compatibilidad con el modelo base Qwen/Qwen3-32B en la revision indicada, con pesos empaquetados en W4A16.
- No soporta muestreo no greedy, multiples usuarios simultaneos, contextos largos ni modo thinking segun las pruebas realizadas por el autor.
- No se declaran capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Servicio de generacion de texto para un unico usuario en una RTX 4090: el adaptador eleva el rendimiento de 45,57 a 69,25 tok/s en extremo a extremo con respuestas de hasta 64 tokens, lo que reduce la latencia percibida en aplicaciones interactivas de un solo hilo.
- Evaluacion e investigacion de decodificacion especulativa: permite reproducir el metodo SoloSpec sobre Qwen3-32B con un runner CUDA incluido y comparar metricas de aceptacion (1,6829 tokens aceptados por ronda) frente a la decodificacion plana.
- Generacion de codigo en modo greedy: los 20 prompts de HumanEval del panel de prueba muestran que el adaptador no altera los tokens emitidos respecto a la ruta sin adaptador, por lo que es adecuado para tareas deterministas donde la reproducibilidad importa.
- Resolucion de problemas matematicos con salida corta: los 20 prompts de GSM8K del panel confirman que la verificacion exacta se mantiene en tareas de razonamiento con respuestas acotadas a 64 tokens.
- Cumplimiento de instrucciones (IFEval): los 541 prompts de IFEval del panel lo convierten en una opcion para validar que la aceleracion no degrada el seguimiento de instrucciones en un unico turno.
- Prototipado de inferencia de bajo coste en GPU de alquiler: el autor midio el rendimiento en un host Salad de gama baja con RTX 4090, lo que sirve como referencia para desplegar Qwen3-32B cuantizado a W4A16 en infraestructura puntual.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre un panel retenido de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificacion greedy, hasta 64 tokens nuevos, un usuario, RTX 4090 alquilada en Salad (CPU host Intel Core i9-13900KF, 32 CPU), runner CUDA W4A16:

| Metrica | Valor | Comparacion |
|---|---|---|
| Throughput extremo a extremo (tok/s) | 69,25 | 45,57 sin adaptador (1,5198x) |
| Throughput en decodificacion (tok/s) | 81,29 | 50,17 sin adaptador (1,6204x) |
| Tokens aceptados medios por ronda | 1,6829 | No disponible |
| VRAM pico | 24081 MiB | En tarjeta de 24 GiB |
| Diferencias frente a la ruta plana | 0 de 581 | Brecha maxima 0,0 nats, peor rango 1 |

## Requisitos de hardware

- VRAM pico medida: 24081 MiB en una RTX 4090 de 24 GiB, incluyendo adaptador F32 de 503,6 MiB, pesos base W4A16, caches KV, cabeza LM densa en BF16 y el runner.
- GPU recomendada: NVIDIA GeForce RTX 4090. El autor no probo otras GPU.
- No cabe en GPU de consumo con menos de 24 GiB en la configuracion medida.
- Despliegue: llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para Qwen3-32B a la fecha de publicacion; el repositorio incluye un runner CUDA temporal con compilacion NVRTC offline y un script infer.py.
- Latencia y throughput: 69,25 tok/s en extremo a extremo y 81,29 tok/s en decodificacion, con un unico usuario y lote 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-SoloSpec-LoRA (adaptador) | Adaptador de 503,6 MiB sobre Qwen3-32B | No disponible | 69,25 tok/s E2E en RTX 4090 (1,52x sobre base) | Apache 2.0 | Hugging Face, runner CUDA propio |
| Qwen/Qwen3-32B (base sin adaptador) | No disponible en la informacion | No disponible | 45,57 tok/s E2E en la misma prueba | Apache 2.0 | Hugging Face |
| Otros adaptadores SoloSpec para Qwen3-32B | No disponible | No disponible | No disponible | No disponible | El autor no encontro ninguno publico el 23 de diciembre de 2026 |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo validado con decodificacion greedy, un usuario, lote 1, modo thinking desactivado y respuestas de hasta 64 tokens nuevos; no se probaron muestreo, contextos largos ni otras GPU.
- Vinculado a la revision 9216db5781bf21249d130ec9da846c4624c16137 de Qwen/Qwen3-32B; no funciona con otros modelos ni revisiones.
- Nunca debe fusionarse en los pesos base: las filas de verificacion requieren el adaptador desactivado.
- Las metricas de rendimiento son declaraciones del autor no verificadas (verified: false en el model-index).
- La verificacion de 0 diferencias compara el runner con adaptador frente al mismo runner sin adaptador, no frente a BF16 ni cuBLAS, y no garantiza nada para prompts no probados.
- No hay soporte en llama.cpp, vLLM, SGLang ni mlx-lm; el runner CUDA incluido es temporal hasta que llegue soporte upstream.
- Idioma declarado: solo ingles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- Riesgo de alucinacion del modelo base Qwen3-32B no evaluado en esta ficha; el adaptador no modifica los tokens emitidos respecto a la ruta plana segun las pruebas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-32B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Metodo SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-32B-SoloSpec-LoRA/resolve/main/oneiron-release.json
