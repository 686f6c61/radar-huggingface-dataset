# Xylolabs/Ora-BF16-Tenstorrent-Tensix

## Resumen

Ora-BF16-Tenstorrent-Tensix es un checkpoint cuantizado y empaquetado por Xylolabs del modelo Amazon-FAR/Ora-BF16, un modelo de vision-lenguaje-accion (VLA) de 9B parámetros orientado a control robótico. La adaptación convierte los pesos del transformer en formatos de tile propietarios de Tenstorrent Tensix (`bfloat4_b` y `bfloat8_b`, block floating point) para su ejecución en aceleradores Tenstorrent mediante tt-metal y TTNN.

El modelo base Ora razona en lenguaje natural y controla dos brazos robóticos a 30 Hz; parte de Qwen3.5-9B y añade un codificador de visión con 333 tensores y un tokenizador específico de acciones. Esta variante mantiene intactos el codificador de visión, `embed_tokens`, `lm_head`, las normas y los ficheros del tokenizador de acciones, y ofrece dos niveles de compresión: BFP4 (8,941 GB) y BFP8 (12,397 GB).

La relevancia actual radica en que permite ejecutar un VLA de 9B en hardware Tenstorrent sin GPU convencional, con dos compromisos claramente medidos: BFP8 conserva un Top-1 del 98,20 % y un KL medio de 0,001230 frente al BF16 de referencia, mientras que BFP4 reduce el tamaño a 8,941 GB a cambio de un Top-1 del 89,31 %. El repositorio ocupa 21,5 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet, mas codificador de vision; base Qwen3.5-9B adaptada a VLA |
| Parametros totales | 9B (segun la model card del modelo base Ora) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tensix block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); el resto en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del VLA Ora de Amazon-FAR, construido sobre Qwen3.5-9B: un transformer con capas de atención estándar y capas DeltaNet (con proyecciones `in_proj_a` e `in_proj_b`), un codificador de visión de 333 tensores y un tokenizador de acciones específico para el control de dos brazos robóticos a 30 Hz. La model card del modelo base indica que el export a BF16 se realizó sin cuantización y que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon", por lo que no se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

La innovación técnica de esta variante es la cuantización y el empaquetado a formatos de tile Tensix mediante block floating point, implementada en el proyecto `tensix-bfp-gptq`. En BFP4 se cuantizan a `bfloat4_b` la atención, DeltaNet y el MLP (con `in_proj_a`/`in_proj_b` en `bfloat8_b`), dejando el resto en BF16/FP32. En BFP8, atención, DeltaNet y MLP pasan a `bfloat8_b`. La model card reporta métricas de fidelidad frente al BF16: BFP4 obtiene un KL medio de 0,051366 (Wiki 0,055200, Chat 0,055810, Held 0,043089) y un Top-1 del 89,31 %; BFP8 obtiene un KL medio de 0,001230 (Wiki 0,001355, Chat 0,001091, Held 0,001244) y un Top-1 del 98,20 %.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural (modo "reasoning in words" descrito en la model card).
- Comprensión imagen-texto mediante el codificador de visión (pipeline `image-text-to-text`).
- Control robótico de dos brazos a 30 Hz mediante el tokenizador de acciones de Ora.
- Capacidades VLA (vision-language-action): integración de percepción visual, razonamiento textual y emisión de acciones motoras.
- Ejecución sobre aceleradores Tenstorrent Tensix mediante tt-metal y TTNN.
- Conversión reversible a BF16 con `tensix_bfp.packed unpack`.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Control de brazo robótico en tiempo real: el modelo emite acciones a 30 Hz mediante el tokenizador de acciones de Ora, adecuado para tareas de manipulación donde la latencia de inferencia debe mantenerse por debajo del ciclo de 33 ms en hardware Tenstorrent.
- Investigación en VLA sobre hardware no-GPU: permite reproducir y evaluar un modelo de 9B en aceleradores Tensix con el checkpoint BFP8 (12,397 GB) para mantener un Top-1 del 98,20 % respecto a BF16.
- Prototipado de robótica con presupuesto de memoria reducido: la variante BFP4 (8,941 GB) permite cargar el modelo en dispositivos Tensix con menos memoria, asumiendo un Top-1 del 89,31 %.
- Evaluación de fidelidad de cuantización block floating point: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten comparar KL y Top-1 entre BFP4, BFP8 y BF16 para estudios de compresión.
- Integración en pipelines de robótica con agentes de código: el quickstart con `tensix-runner` y el prompt para agentes de programación permiten automatizar el despliegue y la ejecución de inferencias con traza (`--trace`).
- Conversión y reempaquetado de pesos: usando `tensix-bfp-gptq` se puede desempaquetar a BF16 o regenerar los checkpoints Tensix para distintas configuraciones de cuantización.
- Investigación de modelos de visión-lenguaje-acción en entornos académicos: la licencia Apache 2.0 permite uso, modificación y redistribución sin restricciones comerciales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad frente al BF16 de referencia:

| Variante | Tamano de pesos | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP4 | 8.941 GB | 0.055200 | 0.055810 | 0.043089 | 0.051366 | 89.31 % |
| Xylolabs BFP8 | 12.397 GB | 0.001355 | 0.001091 | 0.001244 | 0.001230 | 98.20 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (TT-Metal / TTNN). La model card menciona Blackhole y Wormhole como marcas de Tenstorrent, sin confirmar compatibilidad explícita con este checkpoint.
- VRAM equivalente: 8,941 GB para BFP4 y 12,397 GB para BFP8 en pesos empaquetados; el repositorio completo ocupa 21,5 GB.
- GPU consumer: no aplicable; el checkpoint está empaquetado en formato de tile Tensix y requiere `tensix-runner` o `oTensix` (nombre corto `ora:latest`).
- Opciones de despliegue: `tensix-runner` (comando `tensix-runner run Ora-BF16-Tenstorrent-Tensix/bfp4-packed "..." --trace`), `oTensix`, y desempaquetado a BF16 con `tensix_bfp.packed unpack` para su uso en otros runtimes.
- Latencia y throughput: no disponible en la información proporcionada; la model card advierte de que la primera ejecución compila los kernels y tarda más.
- Formatos alternativos para GPU/Apple: GGUF, NVFP4, MLX-8bit, MLX-6bit, MLX-4bit y MLX-3bit publicados en repositorios separados de Xylolabs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Ora-BF16-Tenstorrent-Tensix (BFP8) | 9B | No disponible | Top-1 98,20 %, Mean KL 0,001230 | Apache 2.0 | Hugging Face (Xylolabs) |
| Ora-BF16-Tenstorrent-Tensix (BFP4) | 9B | No disponible | Top-1 89,31 %, Mean KL 0,051366 | Apache 2.0 | Hugging Face (Xylolabs) |
| Amazon-FAR/Ora-BF16 (referencia BF16) | 9B | No disponible | Referencia | Apache 2.0 | Hugging Face (Amazon-FAR) |
| Xylolabs Ora-BF16-NVFP4 | 9B | No disponible | No disponible | Apache 2.0 | Hugging Face (Xylolabs) |
| Xylolabs Ora-BF16-GGUF | 9B | No disponible | No disponible | Apache 2.0 | Hugging Face (Xylolabs) |

No se dispone de benchmarks de tareas para comparar con otros VLA de la misma categoría.

## Limitaciones y advertencias

- El checkpoint está acoplado al formato de tile Tensix: no se puede cargar directamente en GPUs convencionales ni en vLLM, llama.cpp u Ollama sin desempaquetar a BF16.
- La cuantización BFP4 reduce el Top-1 al 89,31 % (frente al 98,20 % de BFP8), con un KL medio 42 veces mayor; no es adecuada para tareas que exijan fidelidad alta frente al BF16.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La model card del modelo base indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon", por lo que la reproducibilidad del entrenamiento no está disponible.
- No hay datos publicados sobre sesgos, tasas de alucinación, idiomas soportados ni longitud de contexto efectiva.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint modificado debe conservar el aviso `NOTICE` y la atribución a Amazon-FAR y Xylolabs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación en producción.
- La primera ejecución con `tensix-runner` compila kernels y tarda más, lo que afecta a los tiempos de arranque en despliegues.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/Xylolabs/Ora-BF16-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revisión upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repositorio upstream Ora: https://github.com/amazon-far/Ora
- README upstream: https://github.com/amazon-far/Ora#usage
- Colección de checkpoints Ora: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Web del proyecto Ora: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Qwen3.5-9B (base arquitectónica): https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta de cuantización/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime oTensix: https://github.com/XylolabsInc/oTensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/ora-bf16-tenstorrent-tensix/
- Formatos alternativos: GGUF https://huggingface.co/Xylolabs/Ora-BF16-GGUF · NVFP4 https://huggingface.co/Xylolabs/Ora-BF16-NVFP4 · MLX-8bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit · MLX-6bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit · MLX-4bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit · MLX-3bit https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
