# oneiron-dev/Qwen3-1.7B-SoloSpec-LoRA

## Resumen

Qwen3-1.7B-SoloSpec-LoRA es un adaptador LoRA (PEFT) publicado por oneiron-dev que convierte a Qwen/Qwen3-1.7B en un "drafter" in-place para decodificacion especulativa mediante el metodo SoloSpec de NVIDIA. En lugar de cargar un segundo modelo borrador en memoria, el adaptador (56,0 MiB en F32) se activa para las filas de borrador y se desactiva para las filas de verificacion dentro de una misma pasada de 16 filas, reutilizando los pesos base de Qwen3 1.7B.

El resultado declarado por el autor es un incremento de velocidad de 1,4163x extremo a extremo (913,78 frente a 645,19 tok/s) y 1,4707x en la fase de decodificacion (1014,90 frente a 690,10 tok/s) sobre una RTX 4090 alquilada en Salad (host con AMD Ryzen 7 9700X), con pico de 6952 MiB de VRAM. La medicion cubre 581 prompts held-out (541 IFEval, 20 HumanEval, 20 GSM8K), decodificacion greedy, un solo usuario y respuestas de hasta 64 tokens nuevos.

Es relevante porque demuestra que se puede acelerar la inferencia de un modelo de 1,7B con un adaptador de 56 MiB sin duplicar pesos ni introducir discrepancias en los tokens emitidos (0/581 diferencias locales frente al propio runner sin adaptador), aunque depende de un runner CUDA temporal propio porque llama.cpp, vLLM, SGLang y mlx-lm todavia no implementan SoloSpec para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre Qwen/Qwen3-1.7B (transformer decoder-only); metodo de decodificacion especulativa SoloSpec (NVIDIA) |
| Parametros totales | No disponible para el adaptador (tamano en disco: 56,0 MiB en F32); modelo base Qwen3-1.7B con ~1,7B parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no evaluada; el autor recomienda no usar contextos largos) |
| Tipos de cuantizacion | Pesos base empaquetados en W4A16 (CUDA) durante las pruebas; adaptador LoRA en F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft`; repo de 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre la proyeccion `o_proj` de Qwen3-1.7B con rango r=128 y configuracion `root_only`, junto con una estructura de arbol P=(1,2) para el borrador. La innovacion clave de SoloSpec es que el mismo modelo base actua como borrador y como verificador en una unica pasada de 16 filas: las filas de borrador se ejecutan con el adaptador activo (visibilidad solo de la raiz) y las filas de verificacion se ejecutan con el adaptador desactivado. Por eso el autor advierte de que el adaptador nunca debe fusionarse (merge) en los pesos base, ya que las filas del verificador deben ejecutarse sin el.

No se detallan en la informacion disponible los datos de entrenamiento del adaptador (numero de tokens, composicion del dataset ni si hubo RLHF o DPO). El autor indica que la medicion se realizo sobre 581 prompts held-out (541 IFEval, 20 HumanEval, 20 GSM8K), con decodificacion greedy (thinking desactivado) y un maximo de 64 tokens nuevos por respuesta, en modo single-user batch-1. La version v2 (24 de diciembre de 2026) mejora la v1 en un 4,73% en velocidad extremo a extremo (de 1,3523x a 1,4163x).

## Capacidades

- Aceleracion de decodificacion especulativa greedy de Qwen/Qwen3-1.7B en CUDA sobre RTX 4090.
- Inferencia sin cargar un segundo modelo drafter en memoria: el adaptador se activa y desactiva por filas dentro de la misma pasada.
- Preserva exactamente la salida del runner en modo greedy: 0 diferencias locales en 581 prompts (brecha maxima 0,0 nats, peor rango 1) frente a la trayectoria W4A16 simple del propio runner.
- Generacion de texto en ingles (heredada de Qwen3-1.7B).
- Incluye un runner CUDA temporal propio para RTX 4090 que no fusiano integrable todavia porque falta soporte upstream de SoloSpec.
- No soporta (segun el autor, no probado): muestreo no greedy, varios usuarios simultaneos, contextos largos, thinking mode ni otras GPU distintas de la RTX 4090.

## Casos de uso

- Acelerar endpoints de inferencia de baja concurrencia: con un unico usuario y greedy, el adaptador eleva la decodificacion de 690 a 1014,9 tok/s en una RTX 4090, lo que reduce la latencia de respuestas cortas (hasta 64 tokens) en un servicio interno o de prototipado.
- Evaluacion de la propia tecnica SoloSpec: investigadores que quieran reproducir y medir decodificacion especulativa in-place sobre Qwen3 1.7B con el panel de 581 prompts (IFEval, HumanEval, GSM8K) incluido por el autor.
- Generacion greedy determinista para pipelines de datos sinteticos: al garantizar 0 diferencias frente al camino simple sobre los prompts probados, se puede usar como forma de acelerar la generacion de tokens sin cambiar la salida esperada en entornos controlados.
- Benchmarking de hardware: comparar el rendimiento W4A16 + SoloSpec en RTX 4090 alquilada (Salad) frente a despliegues propios, midiendo throughput extremo a extremo y pico de VRAM (6952 MiB).
- Base de investigacion para implementar SoloSpec en frameworks de inferencia: el adaptador y el runner sirven como implementacion de referencia para portar la tecnica a vLLM, SGLang, llama.cpp o mlx-lm cuando llegue soporte upstream.
- Verificacion de exactitud de decodificacion especulativa: uso del runner para comprobar que el arbol P=(1,2) y el adaptador no alteran los tokens greedy en un conjunto de prompts con tareas de instruccion seguida (IFEval), codigo (HumanEval) y matematicas (GSM8K).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros), medidos en una NVIDIA GeForce RTX 4090 alquilada en Salad (host AMD Ryzen 7 9700X, 16 CPUs), runner CUDA W4A16, decodificacion greedy, single-user, hasta 64 tokens nuevos, sobre un panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Sin adaptador | Con SoloSpec LoRA | Mejora |
|---|---|---|---|
| Throughput extremo a extremo (tok/s) | 645,19 | 913,78 | 1,4163x |
| Throughput de decodificacion (tok/s) | 690,10 | 1014,90 | 1,4707x |
| Longitud media aceptada (tokens por ronda) | No aplica | 1,7373 | No disponible |
| Pico de VRAM | No disponible | 6952 MiB | No disponible |
| Diferencias en tokens emitidos | Referencia | 0/581 | Exactitud preservada |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores miden velocidad, no calidad, y comparan el runner con el adaptador frente al mismo runner sin el adaptador (no frente a BF16 ni cuBLAS).

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de 6952 MiB en una RTX 4090 de 24 GiB, incluyendo adaptador F32 (56,0 MiB), pesos base empaquetados en W4A16, caches KV, cabeza de verificacion y runner.
- GPU recomendadas: unicamente se ha probado NVIDIA GeForce RTX 4090 (alquilada en Salad, tier bajo); no se han probado A100, H100 u otras GPU.
- Cabe en GPU consumer: si, al menos en RTX 4090; no hay datos para otras tarjetas consumer.
- Opciones de despliegue: el repositorio incluye un runner CUDA temporal propio para RTX 4090 (`infer.py`); llama.cpp, vLLM, SGLang y mlx-lm no soportan SoloSpec para Qwen3 1.7B a 23 de diciembre de 2026. El flujo de instalacion descarga el adaptador PEFT y el runner, y el modelo base Qwen/Qwen3-1.7B se cachea por separado.
- Latencia y throughput: 913,78 tok/s extremo a extremo y 1014,90 tok/s en decodificacion; 1,7373 tokens aceptados de media por ronda en el panel de 581 prompts.

## Comparativa con modelos similares

| Modelo / metodo | Parametros drafter | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-SoloSpec-LoRA | Adaptador 56,0 MiB sobre Qwen3-1.7B | No disponible | 1,4163x E2E y 1,4707x decode en RTX 4090 (declarado) | Apache 2.0 | Hugging Face, runner CUDA propio |
| Qwen3-1.7B sin adaptador | N/A | No disponible | 645,19 tok/s E2E y 690,10 tok/s decode (referencia del autor) | Apache 2.0 | Hugging Face |
| Decodificacion especulativa clasica con drafter separado | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros adaptadores LoRA de decodificacion especulativa in-place | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de modelos comparables (por ejemplo, otro drafter para Qwen3 1.7B) con los que contrastar rendimiento de forma directa.

## Limitaciones y advertencias

- Medido unicamente con decodificacion greedy, un solo usuario, thinking off y respuestas de hasta 64 tokens nuevos; el autor recomienda evitar el adaptador si se necesita muestreo no greedy, concurrencia, contextos largos o thinking mode.
- Solo probado en NVIDIA GeForce RTX 4090; no hay datos para otras GPU.
- Solo soporta ingles (`en`).
- El adaptador funciona exclusivamente con Qwen/Qwen3-1.7B en la revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e y no funcionara en otros modelos.
- Nunca debe fusionarse en los pesos base: las filas del verificador deben ejecutarse con el adaptador desactivado.
- No hay soporte upstream en llama.cpp, vLLM, SGLang ni mlx-lm; depende de un runner CUDA temporal incluido en el repositorio.
- Las garantias de exactitud (0/581 diferencias, brecha 0,0 nats, peor rango 1) son frente al propio runner W4A16 sin adaptador, no frente a BF16 ni cuBLAS, y no cubren prompts fuera del panel de prueba.
- Los benchmarks son declarados por el autor y no estan verificados por terceros.
- La licencia Apache 2.0 permite uso comercial, pero el metodo SoloSpec proviene de NVIDIA y puede implicar consideraciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-1.7B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Metadatos de la release: https://huggingface.co/oneiron-dev/Qwen3-1.7B-SoloSpec-LoRA/resolve/main/oneiron-release.json
