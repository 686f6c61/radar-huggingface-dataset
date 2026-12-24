# oneiron-dev/Ministral-3-14B-Instruct-2512-BF16-SoloSpec-LoRA

## Resumen

Ministral-3-14B-Instruct-2512-BF16-SoloSpec-LoRA es un adaptador LoRA de 300,0 MiB (formato F32, empaquetado como PEFT) creado por oneiron-dev para acelerar la decodificacion del modelo Ministral 3 14B Instruct (2512) de Mistral AI mediante la tecnica SoloSpec de NVIDIA, un metodo de decodificacion especulativa de un solo modelo. En lugar de cargar un modelo borrador independiente en memoria, el adaptador actua como borrador: se activa en las filas de propuesta y se desactiva en las filas de verificacion dentro de una misma pasada de 16 filas, usando pesos base cuantizados a W4A16.

El resultado declarado por el autor es una mejora de 1,33x en extremo a extremo (107,53 frente a 81,09 tok/s) y de 1,639x en la fase de decodificacion (207,38 frente a 126,53 tok/s) sobre una RTX 4090 alquilada en Salad, con un pico de VRAM de 15.810 MiB y cero diferencias locales en los 581 prompts de prueba (IFT 541, HumanEval 20, GSM8K 20) frente a su propia ruta W4A16 sin adaptador.

Es relevante porque demuestra una via practica de acelerar un modelo de 14B en una GPU de consumo de 24 GiB sin duplicar pesos y sin sacrificar fidelidad bit a bit en decodificacion greedy. No obstante, es un artefacto experimental ligado a una revision concreta del modelo base, un runner CUDA temporal incluido en el propio repositorio y un unico escenario medido: un usuario, batch 1, greedy, contexto corto y salida de hasta 64 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Ministral 3 14B Instruct 2512 (familia Mistral 3); tecnica de decodificacion especulativa SoloSpec de NVIDIA |
| Parametros totales | No disponible para el adaptador (300,0 MiB en F32); el modelo base es de 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el contexto largo queda fuera del alcance probado por el autor |
| Tipos de cuantizacion | Adaptador en F32; pesos base evaluados en W4A16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), junto con un runner CUDA temporal en el repositorio; tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El adaptador implementa la parte borradora de SoloSpec, un esquema de decodificacion especulativa en el que un unico modelo propone varios tokens y los verifica en la misma pasada. El modelo base se ejecuta en una pasada de 16 filas en la que el LoRA se activa unicamente en las filas de propuesta y se desactiva en las de verificacion, con visibilidad de borrador restringida a la raiz. Esta separacion permite que las filas de verificacion reproduzcan exactamente la ruta de decodificacion simple sin adaptador, lo que explica que el autor reporte cero diferencias locales (0/581, brecha maxima 0,0 nats, peor rango 1) frente a su propio camino W4A16 plano.

No se especifica en la informacion disponible el proceso de entrenamiento del adaptador: ni el numero de tokens, ni la composicion del dataset, ni si hubo RLHF o DPO. El autor advierte explicitamente que el adaptador no debe fusionarse en los pesos base, porque las filas de verificacion necesitan ejecutarse con el adaptador desactivado. El modelo base Ministral 3 14B Instruct 2512 es un transformer instruct de 14.000 millones de parametros de Mistral AI, evaluado aqui empaquetado en W4A16; no se detallan innovaciones adicionales del base en el material proporcionado.

## Capacidades

- Generacion de texto en ingles con decodificacion greedy de hasta 64 tokens nuevos, con el modo de razonamiento (thinking) desactivado.
- Aceleracion de la inferencia mediante decodificacion especulativa de un solo modelo: el adaptador propone y el base verifica en la misma pasada de 16 filas, con una media de 1,7801 tokens aceptados por ronda.
- Fidelidad en decodificacion greedy: los tokens emitidos coinciden con la ruta W4A16 simple del runner en los 581 prompts evaluados.
- Razonamiento basico, instrucciones y codigo heredados del modelo base, evaluados en los conjuntos de prueba IFEval (541 prompts), HumanEval (20) y GSM8K (20), aunque solo se midio velocidad y fidelidad, no calidad de respuesta.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no se admite muestreo no greedy, ni modo thinking, ni entradas de imagen o audio, ni atencion a contextos largos, ni concurrencia de varios usuarios.

## Casos de uso

- Servicio de chat interactivo en una RTX 4090 para un unico usuario: el adaptador eleva el throughput extremo a extremo de 81,09 a 107,53 tok/s en greedy, reduciendo el tiempo de respuesta percibido en respuestas cortas de hasta 64 tokens en una GPU de consumo.
- Prototipado e investigacion en decodificacion especulativa: el repositorio incluye un runner CUDA temporal con verificacion SHA256SUMS, util para reproducir la medicion sobre el panel de 581 prompts (IFEval, HumanEval y GSM8K) y comparar metodos de borrador.
- Bases para la integracion futura en motores de inferencia: cuando llama.cpp, vLLM, SGLang o mlx-lm publiquen soporte de una pasada SoloSpec para Ministral 3 14B, el adaptador podria servir de transicion, segun el propio autor recomienda cambiar a soporte upstream.
- Evaluacion de modelos en entornos con VRAM limitada: el pico de 15.810 MiB sobre una tarjeta de 24 GiB permite convivir con pesos W4A16, caches KV y un cabezal extra en una sola GPU, sin cargar un segundo modelo borrador.
- Benchmark interno de regresion de inferencia: el criterio de cero diferencias frente a la ruta plana del runner ofrece una comprobacion objetiva de que la aceleracion no altera los tokens emitidos en greedy.
- Generacion determinista de corta duracion en pipelines de evaluacion: tareas de IFEval, HumanEval o GSM8K ejecutadas en batch 1, donde la latencia por token en decodificacion (207,38 tok/s) importa mas que el prefil.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), en decodificacion especulativa de un solo usuario y greedy, sobre una RTX 4090 alquilada en Salad (CPU AMD Ryzen 7 9800X3D, 8 nucleos) con runner CUDA W4A16, panel retenido de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Combinacion en el panel | Rows by | Valve |
|---|---|---|---|
| Throughput extremo a extremo (tok/s) | Base | 81,09 | - |
| Throughput extremo a extremo (tok/s) | Con SoloSpec-LoRA | 107,53 | - |
| Aceleracion extremo a extremo | Con SoloSpec-LoRA | 1,3261x | - |
| Throughput en decodificacion (tok/s) | Base | 126,53 | - |
| Throughput en decodificacion (tok/s) | Con SoloSpec-LoRA | 207,38 | - |
| Aceleracion en decodificacion | Con SoloSpec-LoRA | 1,639x | - |
| Tokens aceptados por ronda (media) | Con SoloSpec-LoRA | 1,7801 | - |
| Diferencia de tokens respecto al camino simple | Con SoloSpec-LoRA | 0 de 581 (brecha maxima 0,0 nats, peor rango 1) | - |

No hay resultados de MMLU, GSM8K, HumanEval u otros benchmarks de calidad en la informacion disponible; los conjuntos de 541 IFEval, 20 HumanEval y 20 GSM8K se usaron como panel de prompts para medir velocidad y fidelidad greedy, no calidad.

## Requisitos de hardware

- VRAM: pico de 15.810 MiB sobre una tarjeta de 24 GiB (modelo base en W4A16, adaptador de 300,0 MiB en F32, caches KV y cabezal extra).
- GPU recomendada: NVIDIA GeForce RTX 4090, unica tarjeta probada por el autor, en un host alquilado de Salad con CPU AMD Ryzen 7 9800X3D; el autor advierte que no se probaron otras GPU.
- Comoda en GPU de consumo de 24 GiB: si, con la configuracion anteriormente descrita; no se da estimacion para tarjetas de menor VRAM.
- Despliegue: no disponible en vLLM, llama.cpp, SGLang ni mlx-lm el 24 de diciembre de 2026; el repositorio incluye un runner CUDA temporal de un solo usuario, batch 1, greedy.
- Latencia y throughput: 107,53 tok/s extremo a extremo y 207,38 tok/s en decodificacion con el adaptador, frente a 81,09 y 126,53 tok/s sin el, en respuestas de hasta 64 tokens nuevos.
- No probado: muestreo, contextos largos, modo thinking, concurrencia multiusuario y GPU distintas de la RTX 4090.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Soporte SoloSpec de una pasada | Nota |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-BF16-SoloSpec-LoRA (este) | Adaptador LoRA para decodificacion especulativa | 300,0 MiB (F32) sobre base de 14B | Apache 2.0 | Si, via runner CUDA incluido en el repo | Medido en RTX 4090 greedy de un usuario; 1,33x extremo a extremo |
| Ministral 3 14B Instruct 2512 (base, mistralai) | Modelo instruct de 14B | 14B | No disponible | No de forma nativa en los motores listados | 81,09 tok/s extremo a extremo en el mismo test |
| Modelos borrador para decodificacion especulativa (por ejemplo EAGLE o Mooncake) | Borradores independientes | Diversos, no disponible | No disponible | No aplica | Requieren cargar en memoria un segundo modelo, a diferencia de este adaptador |
| Otros adaptadores LoRA SoloSpec publicos para Ministral 3 14B | Adaptador LoRA | No disponible | No disponible | No disponible | Segun el autor, no existia ninguno publico en Hugging Face a 24 de diciembre de 2026 |

## Limitaciones y advertencias

- Ambito experimental: solo se ha medido un usuario, batch 1, decodificacion greedy en ingles y respuestas de hasta 64 tokens; no hay datos sobre muestreo, concurrencia, contextos largos ni modo thinking.
- Restriccion de hardware: solo probado en NVIDIA GeForce RTX 4090 (en Salad, GPU alquilada); no hay resultados en otras tarjetas.
- Herramientas: llama.cpp, vLLM, SGLang y mlx-lm no soportan una pasada SoloSpec para Ministral 3 14B a la fecha del release, por lo que el adaptador depende de un runner CUDA temporal incluido en el repositorio.
- Acoplamiento a revision: el adaptador funciona con mistralai/Ministral-3-14B-Instruct-2512-BF16 en la revision e4cc03482199411cf0051723b3303e2c6a93c8b6 y no en otros modelos.
- No fusionar el LoRA en los pesos base; las filas de verificacion deben ejecutarse con el adaptador desactivado.
- La afirmacion de cero diferencias es frente a la propia ruta W4A16 del runner, no contra la ejecucion en BF16 ni contra cuBLAS ni otras bibliotecas.
- Los benchmarks no estan verificados por terceros; los conjuntos de prueba son pequenos (20 HumanEval, 20 GSM8K) fuera de los 541 prompts de IFEval.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; son los propios del modelo base en ingles e instruido.
- Licencia Apache 2.0 para el adaptador; cualquier obligacion derivada del modelo base depende de sus propios terminos, no detallados en la informacion proporcionada.
- Descargas y likes del repositorio a la fecha de creacion son 0, indicando adopcion nula o incipiente.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/oneiron-dev/Ministral-3-14B-Instruct-2512-BF16-SoloSpec-LoRA
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Metadatos de release del autor: https://huggingface.co/oneiron-dev/Ministral-3-14B-Instruct-2512-BF16-SoloSpec-LoRA/resolve/main/oneiron-release.json
- Repositorio SoloSpec de NVIDIA: https://github.com/NVlabs/SoloSpec
