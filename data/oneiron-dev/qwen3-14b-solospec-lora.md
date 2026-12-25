# oneiron-dev/Qwen3-14B-SoloSpec-LoRA

## Resumen

Qwen3-14B-SoloSpec-LoRA es un adaptador LoRA de tipo drafter publicado por oneiron-dev que acelera la inferencia de Qwen/Qwen3-14B mediante decodificación especulativa con el método SoloSpec de NVIDIA. En lugar de cargar un segundo modelo borrador en memoria, el adaptador se activa solo en las filas de borrador y se desactiva en las filas de verificación dentro de una misma pasada de 16 filas sobre el modelo base.

El adaptador ocupa 640,0 MiB en precisión F32 y se apoya en pesos base empaquetados en W4A16. Según el autor, en una RTX 4090 alquilada (Salad, nivel bajo) con decodificación greedy y un solo usuario, la velocidad pasa de 107,33 a 170,34 tok/s de extremo a extremo (1,587x) y de 118,16 a 201,62 tok/s en fase de decodificación (1,7064x), con un máximo de 17.500 MiB de VRAM y 0 diferencias en 581 prompts.

Su relevancia es acotada pero clara: demuestra que es posible obtener ganancias de velocidad de decodificación especulativa en un modelo de 14B sin un segundo modelo borrador, a costa de depender de un runner CUDA temporal propio, porque llama.cpp, vLLM, SGLang y mlx-lm no soportan todavía SoloSpec para Qwen3 14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-14B; drafter para decodificacion especulativa SoloSpec |
| Parametros totales | No disponible (adaptador de 640,0 MiB en F32; el modelo base Qwen3-14B no se incluye en el repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor solo midio respuestas de hasta 64 tokens nuevos; no se probaron contextos largos) |
| Tipos de cuantizacion | Pesos base empaquetados en W4A16; adaptador en F32 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA), libreria peft; tamano del repo 1,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B en la revision 40c069824f4251a91eefaf281ebe4c544efd3e18 y funciona como drafter dentro del esquema SoloSpec de NVIDIA. El modelo base predice por adelantado con el adaptador activado y verifica esas predicciones con el adaptador desactivado, todo dentro de una pasada de 16 filas y con visibilidad de borrador restringida a la raiz (root-only draft visibility). La version v3 utiliza un arbol P=(1,2). No se carga un segundo modelo borrador, lo que evita el coste de memoria de un drafter independiente.

El adaptador no debe fusionarse nunca en los pesos base, ya que las filas de verificacion deben ejecutarse con el adaptador desactivado. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El autor tampoco detalla el proceso de ajuste del LoRA mas alla de las mejoras entre versiones: v2 introdujo root-only draft visibility y el arbol P=(1,2) (+14,13% de extremo a extremo sobre v1), y v3 anadio +4,06% sobre v2.

## Capacidades

- Aceleracion de la decodificacion de Qwen3-14B mediante decodificacion especulativa de una sola pasada (SoloSpec).
- Generacion de texto en modo greedy con un solo usuario y lote de tamano 1.
- Reutilizacion del mismo modelo base como borrador y verificador, sin segundo modelo en memoria.
- Preservacion exacta de la salida: 0 diferencias en 581 prompts frente al camino simple W4A16 del propio runner.
- Soporte de prompts de instrucciones (IFEval), codigo (HumanEval) y matematicas (GSM8K) dentro del panel de evaluacion.
- No soporta: muestreo no greedy, multiples usuarios simultaneos, contextos largos, modo thinking ni GPUs distintas de la RTX 4090 segun las pruebas del autor.
- No se declaran capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Servicio de generacion de texto interactivo para un unico usuario en una RTX 4090: el adaptador eleva la velocidad de extremo a extremo de 107,33 a 170,34 tok/s con respuestas de hasta 64 tokens, adecuado para asistentes de baja latencia en entornos de desarrollo o demo.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye un runner CUDA temporal y un panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) que permite reproducir la medicion de speedup y tasa de aceptacion (1,8557 tokens aceptados por ronda).
- Prototipado de inferencia de bajo coste en GPU alquilada: el autor midio sobre una RTX 4090 de Salad (nivel bajo), de modo que el adaptador sirve para validar despliegues economicos de un solo usuario antes de migrar a infraestructura propia.
- Generacion de codigo en modo greedy para tareas de autocompletado o respuesta corta: el panel incluye 20 prompts de HumanEval y el modelo base Qwen3-14B cubre generacion de codigo, aunque el adaptador solo se valido con respuestas de hasta 64 tokens.
- Razonamiento aritmetico de respuesta corta: los 20 prompts de GSM8K del panel indican uso en problemas matematicos con salida breve, siempre que se acepte decodificacion greedy y un solo usuario.
- Investigacion sobre drafters integrados en el modelo base: el enfoque de activar y desactivar el LoRA dentro de una misma pasada de 16 filas es un caso de estudio reproducible para quienes investigan decodificacion especulativa sin modelo borrador separado.
- Integracion futura en servidores de inferencia: cuando llama.cpp, vLLM, SGLang o mlx-lm incorporen SoloSpec para Qwen3 14B, el adaptador podria reutilizarse como drafter en esos motores, aunque hoy no es posible.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en decodificacion especulativa, un solo usuario, greedy, sobre una RTX 4090 alquilada (Salad, nivel bajo; CPU AMD Ryzen 7 7800X3D, 16 CPUs) con CUDA y panel retenido de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput de extremo a extremo (tok/s) | 170,34 |
| Speedup de extremo a extremo frente a decodificacion simple | 1,587 |
| Throughput en decodificacion (tok/s) | 201,62 |
| Speedup en decodificacion frente a decodificacion simple | 1,7064 |
| Tokens aceptados de media por ronda | 1,8557 |

Valores de referencia del texto de la model card: 107,33 tok/s de extremo a extremo y 118,16 tok/s en decodificacion sin el adaptador; 17.500 MiB de VRAM pico; 0/581 diferencias frente al camino simple W4A16 del runner. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17.500 MiB pico medidos en una RTX 4090 de 24 GiB, incluyendo adaptador F32 de 640,0 MiB, pesos base W4A16, caches KV, cabeza certificada y runner.
- GPU recomendada: NVIDIA GeForce RTX 4090; el autor no probo otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GiB; no hay datos para tarjetas con menos VRAM.
- Opciones de despliegue: runner CUDA temporal incluido en el repositorio (infer.py) para RTX 4090; llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para Qwen3 14B a fecha de 24 de diciembre de 2026.
- Latencia y throughput: 170,34 tok/s de extremo a extremo y 201,62 tok/s en decodificacion con un usuario, greedy y hasta 64 tokens nuevos.
- Descarga: el repositorio contiene el adaptador y el runner, no Qwen3-14B; es necesario descargar el modelo base por separado y verificar SHA256SUMS.

## Comparativa con modelos similares

No se dispone de datos de otros adaptadores SoloSpec ni de drafters LoRA comparables en la informacion proporcionada. Como referencia cualitativa frente a enfoques alternativos de decodificacion especulativa:

| Enfoque | Modelo borrador adicional | Memoria extra | Soporte en motores estandar | Datos disponibles |
|---|---|---|---|---|
| Qwen3-14B-SoloSpec-LoRA | No (mismo modelo base con LoRA) | 640,0 MiB F32 | No (runner CUDA temporal) | 170,34 tok/s E2E, 1,587x en RTX 4090 |
| Drafter independiente (p. ej. modelo pequeno separado) | Si | Pesos completos del borrador | Parcial segun motor | No disponible |
| Decodificacion simple W4A16 | No | No | Amplio | 107,33 tok/s E2E en el mismo entorno |

## Limitaciones y advertencias

- Solo se valido con decodificacion greedy, un usuario, lote 1, modo thinking desactivado y respuestas de hasta 64 tokens; no hay datos para muestreo, contextos largos ni concurrencia.
- Solo se probo en una RTX 4090 (alquilada en Salad); el rendimiento en otras GPU es desconocido.
- Depende de la revision exacta 40c069824f4251a91eefaf281ebe4c544efd3e18 de Qwen/Qwen3-14B y no funciona con otros modelos.
- Nunca debe fusionarse el adaptador en los pesos base: las filas de verificacion requieren el adaptador desactivado.
- No hay soporte en llama.cpp, vLLM, SGLang ni mlx-lm; el runner CUDA incluido es temporal y especifico para RTX 4090.
- Las metricas son declaradas por el autor y estan marcadas como no verificadas; la comparacion es contra el propio runner en W4A16, no contra BF16 ni cuBLAS.
- La ausencia de diferencias (0/581) solo garantiza equivalencia con el camino simple del mismo runner en los prompts probados, no en prompts no vistos.
- El adaptador esta orientado a ingles y no declara capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas anteriores restringen su viabilidad en produccion.
- El metodo SoloSpec es de NVIDIA; el adaptador es una implementacion de terceros no oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-14B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Metadatos de la release: https://huggingface.co/oneiron-dev/Qwen3-14B-SoloSpec-LoRA/resolve/main/oneiron-release.json
- SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
