# oneiron-dev/Qwen3.5-27B-SoloSpec-LoRA

## Resumen

Qwen3.5-27B-SoloSpec-LoRA es un adaptador LoRA (PEFT) de 352,0 MiB publicado por oneiron-dev que acelera la inferencia de Qwen/Qwen3.5-27B mediante decodificacion especulativa de una sola pasada (metodo SoloSpec de NVIDIA). En lugar de cargar un segundo modelo borrador en la GPU, el adaptador se activa unicamente en las filas de borrador y se desactiva en las filas de verificacion dentro de un mismo forward pass de 16 filas, de modo que el modelo base actua como su propio drafter y verificador.

El resultado declarado por el autor es un incremento de 1,62x en velocidad extremo a extremo (93,00 frente a 57,46 tok/s) y de 1,756x en la fase de decode (111,64 frente a 63,57 tok/s) sobre una unica RTX 4090 de 24 GiB, con decodificacion greedy, un solo usuario y respuestas de hasta 64 tokens nuevos. El repositorio incluye ademas un runner CUDA temporal para SM 89, ya que llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para el layout hibrido de Qwen3.5 en la fecha de publicacion.

Su relevancia es acotada pero clara: es una optimizacion de latencia para despliegues de un solo usuario en GPU de consumo, no un modelo nuevo. No anade capacidades al modelo base y no debe fusionarse con los pesos originales, porque las filas de verificacion deben ejecutarse con el adaptador desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-27B, modelo base de layout hibrido de 64 capas de texto |
| Parametros totales | No disponible para el adaptador; modelo base de 27B (parametros exactos del adaptador no disponibles) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor solo evaluo respuestas de hasta 64 tokens nuevos) |
| Tipos de cuantizacion | El runner carga las 64 capas de texto en W4A16; embeddings BF16 fijados en RAM del host |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA), 352,0 MiB; repo de 0,4 GB |

## Arquitectura y entrenamiento

El adaptador implementa SoloSpec, un esquema de decodificacion especulativa de una sola pasada propuesto por NVIDIA. Sobre el modelo base Qwen3.5-27B (revision 81a287ca484a5e71148f5beb7f367bb5286d70f9), el LoRA se activa para generar tokens candidatos y se desactiva para verificarlos, todo dentro de un forward pass de 16 filas. Esto elimina la necesidad de mantener un modelo borrador independiente en memoria de GPU, que es el coste habitual de las tecnicas de speculative decoding clasicas.

El runner incluido en el repositorio transmite las 64 capas de texto a W4A16 durante la carga, fija los embeddings BF16 en RAM del host y alcanzo un pico de 19.920 MiB de VRAM junto con el adaptador de 352,0 MiB en una tarjeta de 24 GiB. No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, ni si se aplico RLHF o DPO. La model card no documenta el proceso de entrenamiento del LoRA mas alla de su funcion como drafter.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre el modelo base Qwen3.5-27B.
- Aceleracion de inferencia mediante decodificacion especulativa de una sola pasada (SoloSpec), sin modelo borrador adicional.
- Decodificacion greedy con un solo usuario (batch 1) y respuestas de hasta 64 tokens nuevos, unico regimen validado por el autor.
- Fidelidad de salida: 0 diferencias en 34.366 posiciones auditadas frente al runner sin adaptador, en los 581 prompts de la panel de evaluacion.
- No soporta: sampling no greedy, multiples usuarios concurrentes, contextos largos, modo thinking, entradas multimodales ni GPUs distintas de la RTX 4090.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso especifico del adaptador (depende del modelo base, no evaluado aqui).

## Casos de uso

- Servicio de inferencia de un solo usuario en estacion de trabajo con RTX 4090: el adaptador reduce la latencia de decode de 63,57 a 111,64 tok/s, adecuado para asistentes interactivos locales donde el cuello de botella es la generacion token a token.
- Generacion de codigo en local para desarrolladores individuales: con respuestas cortas (hasta 64 tokens) y decodificacion greedy, el runner puede integrarse en editores o scripts de autocompletado donde la latencia percibida es critica.
- Evaluacion de tecnicas de speculative decoding: el repositorio sirve como referencia reproducible de SoloSpec sobre un modelo hibrido de 27B, con panel de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K) y metricas de accept_len y speedup.
- Prototipado de pipelines de CI/CD con verificacion de fidelidad: el autor reporta 0 diferencias frente al baseline en 34.366 posiciones, lo que permite usar el adaptador en tests de regresion de calidad de generacion sin cambiar la salida esperada.
- Investigacion sobre cuantizacion W4A16 en modelos de 27B: el runner documenta un pico de 19.920 MiB de VRAM con embeddings BF16 en RAM del host, util como referencia de presupuesto de memoria para despliegues en 24 GiB.
- Benchmarking de latencia en GPU de consumo: el panel de 581 prompts y las metricas de throughput E2E y decode permiten comparar configuraciones de runner CUDA en hardware SM 89.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre panel held-out de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificacion especulativa greedy, un solo usuario, RTX 4090 con CUDA:

| Metrica | Valor | Notas |
|---|---|---|
| End-to-end throughput (tok/s) | 93,00 | Frente a 57,46 tok/s sin adaptador |
| End-to-end speedup vs plain decoding | 1,6185x | Incluye prefill |
| Decode throughput (tok/s) | 111,64 | Frente a 63,57 tok/s sin adaptador |
| Decode speedup vs plain decoding | 1,7561x | Solo fase de decode |
| Mean accepted tokens per round | 1,9053 | Tokens aceptados por ronda de verificacion |
| Pico de VRAM | 19.920 MiB | Con adaptador de 352,0 MiB en tarjeta de 24 GiB |
| Diferencias frente al baseline | 0 / 581 prompts (34.366 posiciones) | Comparacion del runner consigo mismo |

## Requisitos de hardware

- VRAM estimada: 19.920 MiB de pico en el runner del autor, con capas de texto en W4A16 y embeddings BF16 en RAM del host, mas 352,0 MiB del adaptador.
- GPU recomendada: NVIDIA RTX 4090 (SM 89) es la unica validada; el runner compila kernels especificos para SM 89.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GiB; no se probaron otras tarjetas.
- Opciones de despliegue: runner CUDA temporal incluido en el repositorio (infer.py, con descarga via hf download y verificacion SHA256SUMS). llama.cpp, vLLM, SGLang y mlx-lm no soportaban SoloSpec para el layout hibrido de Qwen3.5 en la fecha de publicacion.
- Latencia y throughput: 93,00 tok/s E2E y 111,64 tok/s en decode, con batch 1, greedy y hasta 64 tokens nuevos.
- Requisito adicional: cachear por separado Qwen/Qwen3.5-27B en la revision 81a287ca484a5e71148f5beb7f367bb5286d70f9; el adaptador no funciona con otras revisiones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-27B-SoloSpec-LoRA (este) | LoRA drafter SoloSpec | Base 27B; adaptador 352,0 MiB | No disponible | 93,00 tok/s E2E, 1,62x speedup en RTX 4090 | Apache 2.0 | Hugging Face, runner CUDA incluido |
| z-lab/Qwen3.5-27B-DFlash | Modelo borrador independiente | No disponible | No disponible | No comparado head-to-head por el autor | No disponible | Hugging Face |
| Anbeeld/Qwen3.5-27B-DFlash-GGUF | Modelo borrador independiente en GGUF | No disponible | No disponible | No comparado head-to-head por el autor | No disponible | Hugging Face, para llama.cpp |
| Qwen/Qwen3.5-27B (baseline) | Modelo base | 27B | No disponible | 57,46 tok/s E2E, 63,57 tok/s decode en el runner del autor | No disponible | Hugging Face |

El autor indica que no encontro otro adaptador SoloSpec publico para Qwen/Qwen3.5-27B en Hugging Face el 23 de diciembre de 2026, y que no midio los borradores DFlash en comparacion directa con su runner CUDA.

## Limitaciones y advertencias

- Solo validado con decodificacion greedy, batch 1 (un usuario), respuestas de hasta 64 tokens nuevos y modo thinking desactivado; no se probaron sampling, contextos largos ni entradas multimodales.
- Unica GPU probada: RTX 4090 (SM 89). El rendimiento en otras arquitecturas no esta documentado.
- El adaptador esta ligado a la revision 81a287ca484a5e71148f5beb7f367bb5286d70f9 de Qwen/Qwen3.5-27B y no funciona con otras revisiones.
- Nunca debe fusionarse en los pesos base: las filas de verificacion requieren el adaptador desactivado.
- La comparacion de fidelidad (0 diferencias en 34.366 posiciones) es del runner consigo mismo, no frente a otro programa; no garantiza comportamiento en prompts no evaluados.
- No hay soporte upstream en llama.cpp, vLLM, SGLang ni mlx-lm para SoloSpec en el layout hibrido de Qwen3.5 en la fecha de publicacion; el runner CUDA incluido es temporal.
- Idioma declarado: solo ingles.
- Riesgo de alucinacion y sesgos: no documentados especificamente para el adaptador; heredados del modelo base Qwen3.5-27B.
- Uso comercial: la licencia Apache 2.0 del adaptador lo permite, pero deben verificarse las condiciones del modelo base Qwen3.5-27B.
- Los benchmarks son datos declarados por el autor y no estan verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-27B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Borrador DFlash: https://huggingface.co/z-lab/Qwen3.5-27B-DFlash
- Borrador DFlash GGUF: https://huggingface.co/Anbeeld/Qwen3.5-27B-DFlash-GGUF
- Datos de release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-27B-SoloSpec-LoRA/resolve/main/oneiron-release.json
