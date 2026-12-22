# oneiron-dev/Qwen3-1.7B-SoloSpec-LoRA

## Resumen

Qwen3-1.7B-SoloSpec-LoRA es un adaptador LoRA de tipo drafter publicado por oneiron-dev para el modelo base Qwen/Qwen3-1.7B. Su funcion no es mejorar la calidad del modelo, sino acelerar la decodificacion mediante decodificacion especulativa con el metodo SoloSpec de NVIDIA: el adaptador se activa para generar borradores y se desactiva para verificar los tokens en una unica pasada de 16 filas, sin necesidad de cargar un segundo modelo draft en la GPU.

El adaptador ocupa 196,0 MiB y se distribuye en formato PEFT/safetensors con licencia Apache 2.0. Segun las mediciones del autor en una RTX 4090 con decodificacion greedy y un solo usuario, eleva el rendimiento extremo a extremo de 666,31 a 901,08 tok/s (1,35x) y la fase de decode de 712,49 a 994,18 tok/s (1,40x), con un pico de VRAM de 6852 MiB.

Es relevante porque demuestra que es posible acelerar la inferencia de un modelo de 1,7B en una GPU de consumo sin duplicar pesos ni cambiar la salida generada: los 33.990 tokens auditados en 581 prompts coincidieron exactamente con la linea base. La contrapartida es que el soporte de SoloSpec aun no esta integrado en llama.cpp, vLLM, SGLang ni mlx-lm, por lo que el repositorio incluye un runner CUDA temporal especifico para RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA PEFT para decodificacion especulativa SoloSpec |
| Parametros totales | No disponible (modelo base Qwen3-1.7B; el adaptador ocupa 196,0 MiB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor solo midio respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | W4A16 en el runner CUDA del autor; embeddings BF16 compartidos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA (safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B en la revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e. Utiliza el esquema SoloSpec de NVIDIA, en el que un unico modelo base lleva un LoRA de 196,0 MiB que actua como stencil de borrador: se enciende para las filas de draft y se apaga para las filas de verificacion dentro de una misma pasada de 16 filas. De este modo se elimina la necesidad de mantener un segundo modelo draft residente en memoria, a cambio de exigir que el adaptador nunca se fusione en los pesos base, ya que las filas de verificacion deben ejecutarse con el LoRA desactivado.

No se han publicado datos sobre el proceso de entrenamiento del adaptador: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. El autor solo documenta el protocolo de evaluacion: 581 prompts retenidos (541 IFEval, 20 HumanEval y 20 GSM8K), decodificacion greedy, un unico usuario, batch 1, modo thinking desactivado y hasta 64 tokens nuevos por respuesta en una RTX 4090.

## Capacidades

- Aceleracion de la decodificacion de Qwen3-1.7B mediante decodificacion especulativa de una sola pasada (SoloSpec).
- Generacion de texto en ingles heredada del modelo base Qwen3-1.7B.
- Mantenimiento exacto de la salida: en las pruebas del autor, los tokens emitidos coincidieron con la linea base sin adaptador en los 581 prompts.
- Decodificacion greedy con un solo usuario y respuestas de hasta 64 tokens nuevos.
- No soporta, segun el propio autor: muestreo no greedy, multiples usuarios simultaneos, contextos largos, modo thinking ni GPUs distintas de la RTX 4090.
- No incluye tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Servicio de chat en tiempo real con un unico usuario sobre una RTX 4090: el adaptador permite pasar de 666 a 901 tok/s extremo a extremo con greedy, lo que reduce la latencia percibida en respuestas cortas de hasta 64 tokens.
- Evaluacion comparativa de metodos de decodificacion especulativa: el repositorio incluye un runner CUDA temporal y un panel de 581 prompts (IFEval, HumanEval, GSM8K) util para reproducir las cifras del autor y comparar contra otras tecnicas de draft.
- Prototipado de asistentes de codigo en local: con HumanEval y GSM8K como parte del panel de evaluacion, el adaptador sirve para medir el impacto de SoloSpec en tareas de generacion de codigo y matematicas en una GPU de consumo.
- Investigacion sobre LoRA como stencil de borrador: el patron de encender y apagar el adaptador dentro de una misma pasada es un caso de estudio replicable para quien desarrolle tecnicas similares sobre otros modelos Qwen3.
- Despliegue en entornos con VRAM limitada: el stack completo (base en W4A16, adaptador, embeddings BF16, KV cache y buffers) cabe en 6852 MiB, por lo que es viable en tarjetas de 24 GiB o superiores sin segundo modelo draft.
- Linea base para futuros backends: cuando llama.cpp, vLLM, SGLang o mlx-lm incorporen SoloSpec, este adaptador puede servir como referencia de rendimiento esperado en Qwen3-1.7B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en decodificacion especulativa, un usuario, greedy, RTX 4090 con CUDA, sobre un panel retenido de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput extremo a extremo (tok/s) | 901,08 |
| Aceleracion extremo a extremo frente a decodificacion simple | 1,3523x |
| Throughput en decode (tok/s) | 994,18 |
| Aceleracion en decode frente a decodificacion simple | 1,3954x |
| Tokens aceptados de media por ronda | 1,749 |

La model card indica como referencia que la linea base sin adaptador alcanza 666,31 tok/s extremo a extremo y 712,49 tok/s en decode, y que los 33.990 tokens auditados coincidieron con la linea base (0 diferencias en 581 prompts).

## Requisitos de hardware

- VRAM estimada: 6852 MiB de pico con el stack completo (Qwen3-1.7B en W4A16, adaptador de 196,0 MiB, embeddings BF16 compartidos, KV cache y buffers del runner).
- GPU recomendada: NVIDIA RTX 4090 (24 GiB). El autor no probo otras GPUs.
- Cabe en GPU de consumo: si, en RTX 4090 segun los datos del autor; no hay datos para otras tarjetas.
- Opciones de despliegue: runner CUDA temporal incluido en el repositorio (compilacion NVRTC offline e infer.py). llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para Qwen3 en la fecha de publicacion.
- Latencia y throughput: 901,08 tok/s extremo a extremo y 994,18 tok/s en decode, con 1,749 tokens aceptados por ronda.
- Requisito de integracion: descargar el adaptador y el runner por separado, cachear Qwen/Qwen3-1.7B en la revision indicada y verificar SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-SoloSpec-LoRA | Adaptador de 196,0 MiB sobre Qwen3-1.7B | No disponible | 901,08 tok/s E2E (1,35x) en RTX 4090 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-1.7B (base sin adaptador) | 1,7B | No disponible en la informacion | 666,31 tok/s E2E en el mismo runner | Apache 2.0 | Hugging Face |
| oneiron-dev/Qwen3-1.7B-DFlash2-GGUF | Modelo draft separado en GGUF | No disponible | 1,54x en un test MT-Bench con llama.cpp no emparejado | No disponible | Hugging Face |

No hay otros adaptadores SoloSpec publicos para Qwen/Qwen3-1.7B en Hugging Face segun el autor (23 de diciembre de 2026). La comparacion con DFlash2-GGUF no es directa: usa otro runtime, otro conjunto de prompts y no se midio frente a frente con este runner CUDA.

## Limitaciones y advertencias

- Solo se ha medido con un usuario, batch 1, decodificacion greedy y respuestas de hasta 64 tokens nuevos; no hay datos para muestreo, contextos largos ni modo thinking.
- Solo se ha probado en una RTX 4090; el rendimiento en otras GPUs es desconocido.
- El adaptador esta ligado a la revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e de Qwen/Qwen3-1.7B y no funciona con otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificacion requieren el LoRA desactivado.
- Los backends habituales (llama.cpp, vLLM, SGLang, mlx-lm) no soportan SoloSpec para Qwen3, por lo que hay que usar el runner CUDA temporal incluido.
- La garantia de salida identica (0 diferencias en 581 prompts) es frente al propio runner del autor, no frente a otro programa, y no cubre prompts fuera del panel evaluado.
- El modelo solo declara soporte de ingles.
- No se han publicado datos de entrenamiento, sesgos ni riesgos de alucinacion especificos del adaptador; al heredar el comportamiento de Qwen3-1.7B, aplican las limitaciones del modelo base.
- Las metricas del model-index figuran como no verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-1.7B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Metodo SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- Adaptador alternativo en GGUF: https://huggingface.co/oneiron-dev/Qwen3-1.7B-DFlash2-GGUF
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-1.7B-SoloSpec-LoRA/resolve/main/oneiron-release.json
