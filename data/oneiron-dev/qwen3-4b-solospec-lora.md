# oneiron-dev/Qwen3-4B-SoloSpec-LoRA

## Resumen

Qwen3-4B-SoloSpec-LoRA es un adaptador LoRA (PEFT) desarrollado por oneiron-dev que acelera la inferencia de Qwen/Qwen3-4B mediante decodificacion especulativa in-place basada en el metodo SoloSpec de NVIDIA. En lugar de cargar un modelo drafter independiente, el adaptador se activa para las filas de borrador (draft) y se desactiva para las filas de verificacion dentro de una misma pasada de 16 filas, reutilizando los pesos base del modelo.

El adaptador ocupa 180,0 MiB en F32 (rango 64) y reporta una aceleracion de 1,51x end-to-end en una RTX 4090 (508,08 frente a 335,97 tok/s), con 566,59 tok/s en fase de decode y una media de 1,7903 tokens aceptados por ronda. Es una pieza muy especializada: solo aplica a Qwen3-4B en una revision concreta, con decodificacion greedy, un unico usuario y respuestas de hasta 64 tokens.

Su relevancia radica en que demuestra una via para acelerar modelos de 4B en GPUs de consumo sin duplicar memoria de modelo, algo especialmente interesante en despliegues de un solo usuario donde cargar un drafter adicional resulta prohibitivo. No obstante, el ecosistema (llama.cpp, vLLM, SGLang, mlx-lm) aun no soporta SoloSpec para Qwen3-4B, por lo que el repositorio incluye un runner CUDA temporal para RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B; decodificacion especulativa SoloSpec in-place |
| Parametros totales | No disponible (adaptador de 180,0 MiB en F32, rango 64; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las pruebas se limitaron a respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | Base en W4A16 (packed) para el runner CUDA; adaptador en F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador implementa SoloSpec, un metodo de decodificacion especulativa de NVIDIA en el que el propio modelo base actua como drafter y verificador en una unica pasada. El LoRA se activa para las filas de borrador y se desactiva para las filas de verificacion, con visibilidad de borrador limitada a la raiz (root-only draft visibility) y un arbol primary-child. La pasada procesa 16 filas simultaneamente y no requiere cargar un segundo modelo en memoria.

El adaptador es de rango 64 y ocupa 180,0 MiB en F32, la mitad que la version v1. Debe aplicarse sobre Qwen/Qwen3-4B en la revision 1cfa9a7208912126459214e8b04321603b3df60c y nunca fusionarse en los pesos base, ya que las filas de verificacion deben ejecutarse con el adaptador desactivado. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo RLHF o DPO.

## Capacidades

- Aceleracion de la decodificacion greedy de Qwen3-4B mediante decodificacion especulativa in-place (hasta 1,51x end-to-end en RTX 4090).
- Generacion de texto en ingles heredada del modelo base Qwen3-4B.
- Verificacion exacta de tokens: 0 diferencias locales frente a la ruta plana del runner en 581 prompts (brecha maxima 0,0 nats, peor rango 1).
- Media de 1,7903 tokens aceptados por ronda de especulacion.
- No soporta: muestreo no greedy, multiples usuarios concurrentes, contextos largos, modo thinking ni GPUs distintas de la RTX 4090 (segun el autor).

## Casos de uso

- Servicio de inferencia de un solo usuario en RTX 4090: el adaptador reduce la latencia percibida en respuestas cortas (hasta 64 tokens) en tareas de generacion greedy, como asistentes personales o herramientas CLI, gracias a la mejora de 335,97 a 508,08 tok/s.
- Evaluacion de instrucciones (IFEval) en local: el panel de pruebas incluye 541 prompts de IFEval, por lo que el adaptador es adecuado para ejecutar baterias de evaluacion rapidas en una unica GPU de consumo.
- Generacion de codigo en tareas cortas: los 20 prompts de HumanEval del panel indican que el modelo puede usarse para completar fragmentos de codigo en pipelines de desarrollo local donde la latencia importa y el muestreo greedy es aceptable.
- Razonamiento matematico basico: los 20 prompts de GSM8K del panel muestran que el adaptador mantiene la calidad del modelo base en problemas aritmeticos de pocos pasos, con la ventaja de velocidad.
- Benchmarking de tecnicas de decodificacion especulativa: investigadores que comparan SoloSpec frente a otros metodos (draft models, Medusa, EAGLE) pueden usar este adaptador como referencia reproducible en RTX 4090.
- Prototipado de runners CUDA: el repositorio incluye un runner temporal que sirve como base para integrar SoloSpec en otros motores mientras llega el soporte upstream.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en un panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificacion especulativa greedy, un solo usuario, RTX 4090 con CUDA y pesos W4A16:

| Metrica | Valor |
|---|---|
| Throughput end-to-end (tok/s) | 508,08 |
| Aceleracion end-to-end vs decodificacion plana | 1,5123x |
| Throughput en decode (tok/s) | 566,59 |
| Aceleracion en decode vs decodificacion plana | 1,5808x |
| Tokens aceptados por ronda (media) | 1,7903 |
| VRAM pico | 9272 MiB |
| Diferencias locales vs ruta plana | 0/581 |

Referencia del autor: la decodificacion plana rinde 335,97 tok/s end-to-end y 358,41 tok/s en decode. La version v2 mejora un 3,39% end-to-end respecto a v1 (1,4628x a 1,5123x).

## Requisitos de hardware

- VRAM pico medida: 9272 MiB en una RTX 4090 de 24 GiB (incluye adaptador F32 de 180,0 MiB, pesos base empaquetados W4A16, caches KV, cabeza certificada y runner).
- GPU recomendada: NVIDIA RTX 4090 (unico hardware probado por el autor).
- No se han probado otras GPUs; el autor desaconseja usarlo fuera de la RTX 4090.
- Despliegue: llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para Qwen3-4B; el repositorio incluye un runner CUDA temporal (infer.py) que compila con NVRTC offline.
- Throughput medido: 508,08 tok/s end-to-end y 566,59 tok/s en decode con batch 1 y greedy.
- Latencia: no disponible de forma explicita; se deduce del throughput para respuestas de hasta 64 tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-SoloSpec-LoRA | Adaptador LoRA para decodificacion especulativa | 180,0 MiB (rango 64) sobre Qwen3-4B | No disponible | 1,51x E2E en RTX 4090 (508,08 tok/s) | Apache 2.0 | Hugging Face (oneiron-dev) |
| Qwen/Qwen3-4B (base) | Modelo transformer | 4B | No disponible en la informacion | 335,97 tok/s E2E en el mismo runner | Apache 2.0 | Hugging Face (Qwen) |
| Drafters LoRA convencionales para decodificacion especulativa | Adaptador LoRA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con Qwen/Qwen3-4B en la revision 1cfa9a7208912126459214e8b04321603b3df60c; no es portable a otros modelos.
- Nunca debe fusionarse en los pesos base: las filas de verificacion deben ejecutarse con el adaptador desactivado.
- Solo se ha probado con decodificacion greedy, un unico usuario, respuestas de hasta 64 tokens, modo thinking desactivado y una RTX 4090; no hay datos para muestreo, contextos largos, concurrencia ni otras GPUs.
- El soporte en llama.cpp, vLLM, SGLang y mlx-lm no existe a fecha de la publicacion; el runner CUDA incluido es temporal.
- La verificacion de 0 diferencias es frente a la propia ruta plana del runner, no frente a BF16 ni cuBLAS, y no garantiza comportamiento en prompts no probados.
- El autor recomienda evitar el adaptador si se necesita muestreo no greedy, varios usuarios, contextos largos, modo thinking o GPUs distintas de la RTX 4090.
- Los benchmarks declarados no estan verificados (verified: false en el model-index).
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen3-4B; no se documentan analisis especificos en la informacion disponible.
- Idioma: solo ingles declarado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio SoloSpec de NVIDIA: https://github.com/NVlabs/SoloSpec
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3-4B-SoloSpec-LoRA/resolve/main/oneiron-release.json
