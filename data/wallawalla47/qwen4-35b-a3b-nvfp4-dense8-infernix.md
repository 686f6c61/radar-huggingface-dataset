# wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Dense8-Infernix es un artefacto cuantizado y empaquetado del modelo Qwen4-35B-A3B de Qwen, en la cuantizacion NVFP4 de RadixArk, preparado por el usuario wallawalla47 para su motor de inferencia Infernix, un engine C++/CUDA orientado a ejecutar el modelo completo en una unica RTX 5090 de 32 GB con todos los expertos enrutados residentes en VRAM. El modelo es un Mixture-of-Experts (MoE) multimodal de 35.000 millones de parametros totales con 3.000 millones activos, disenado para conversacion e image-text-to-text.

La relevancia del artefacto radica en su empaquetado: un unico archivo reune el modelo de texto, el drafter MTP, el drafter DFlash2 de RadixArk, la torre de vision, una cabeza de propuesta para `--lm-head-draft` y copias de 2 bits de las cabezas, mientras que la tabla n-gram de PLE se sirve como volumen separado en FP8. La cuantizacion conserva bit-exact los expertos NVFP4 y la tabla n-gram FP8 de RadixArk, y almacena en 8 bits las proyecciones densas que el checkpoint original mantiene en BF16.

Este artefacto no es un modelo nuevo sino una conversion de RadixArk/Qwen4-35B-A3B-NVFP4, por lo que sus capacidades y calidad subyacentes son las del Qwen4-35B-A3B original; el aporte del autor es el formato, el motor y las mediciones de velocidad de decodificacion con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de vision y modulos de prediccion multi-token (MTP) y DFlash2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bit-exact de RadixArk); proyecciones densas en 8 bits; tabla n-gram PLE en FP8; cabezas en 2 bits; drafter MTP con proyecciones 8-bit `q8_g32_fp16` y expertos enrutados 4-bit `q4_g64_fp16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); tabla n-gram en `.ngram` (FP8) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un MoE multimodal de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, con torre de vision para tareas image-text-to-text y embeddings por capa (PLE) que leen una tabla n-gram de 160.003.584 filas. El checkpoint de RadixArk aplica cuantizacion NVFP4 a los expertos enrutados y mantiene las proyecciones densas en BF16; esta conversion conserva los expertos NVFP4 y la tabla n-gram FP8 bit-exact y reduce las proyecciones densas a 8 bits.

Sobre el modelo base, el artefacto incorpora dos mecanismos de decodificacion especulativa: el drafter MTP (multi-token prediction) de Qwen, republicado el 2026-12-07 con mejoras de velocidad, y el drafter DFlash2 de RadixArk con una cabeza de propuesta para `--lm-head-draft`. Segun las mediciones del autor en una RTX 5090 con KV en INT8, greedy y 512 tokens, DFlash2 con la cabeza de propuesta decodifica entre 926 y 1.200 tok/s, mientras que el MTP actualizado acepta entre 3,36 y 4,96 tokens por ronda y decodifica entre 557 y 657 tok/s (frente a 409-457 tok/s del drafter anterior). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes mediante torre de vision integrada (multimodal image-text-to-text).
- Razonamiento y resolucion de problemas, segun los prompts de prueba del autor (problemas verbales, codigo Python, ecuaciones cuadraticas).
- Generacion de codigo, con ejemplos de codigo Python en las mediciones del autor.
- Decodificacion especulativa mediante drafter MTP y drafter DFlash2 con cabeza de propuesta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Sidecar opcional "refusal-cut" para modificar el comportamiento de rechazo, incluido en el repositorio.

## Casos de uso

- Inferencia multimodal local en una sola GPU de consumo: el modelo completo, incluida la torre de vision y los expertos enrutados, cabe en una RTX 5090 de 32 GB gracias a la cuantizacion NVFP4 y a los 3B parametros activos por token, lo que permite desplegar un MoE de 35B en un equipo de escritorio.
- Asistente conversacional con imagenes: el pipeline image-text-to-text permite describir, analizar y responder preguntas sobre imagenes en conversaciones multi-turno, con la torre de vision empaquetada en el mismo archivo que el modelo de texto.
- Generacion de codigo asistida de baja latencia: con DFlash2 y la cabeza de propuesta se alcanzan 926-1.200 tok/s en la RTX 5090, lo que hace viable la generacion de codigo interactiva con respuestas largas (512 tokens o mas) en tiempos de decenas de milisegundos por token.
- Razonamiento matematico y problemas verbales: los benchmarks informales del autor (problemas verbales, ecuaciones cuadraticas) y la decodificacion especulativa con MTP (557-657 tok/s) lo hacen adecuado para tareas de razonamiento donde la longitud de salida es alta.
- Investigacion sobre decodificacion especulativa: el repositorio incluye dos drafters (MTP y DFlash2) con mediciones comparativas, lo que permite estudiar el impacto de cada mecanismo en aceptacion de tokens y throughput sobre un mismo modelo base.
- Evaluacion de cuantizacion NVFP4: al conservar bit-exact los expertos de RadixArk y comparar con la variante lossless (`Qwen4-35B-A3B-NVFP4-Infernix`), el artefacto sirve para medir el efecto de cuantizar las proyecciones densas a 8 bits (perplejidad 4.7177 frente a 4.7195 en BF16 KV).
- Servicio de chat en produccion con restricciones de VRAM: para entornos donde no hay GPUs de datacenter, el empaquetado permite servir un MoE de 35B en una unica tarjeta consumer, con la opcion de activar el sidecar refusal-cut para ajustar politicas de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de velocidad y calidad de la conversion:

| Metrica | Valor | Condiciones |
|---|---|---|
| Perplejidad (este artefacto) | 4.7177 | BF16 KV |
| Perplejidad (variante lossless NVFP4-Infernix) | 4.7195 | BF16 KV |
| Decodificacion plana | 272 tok/s | RTX 5090, INT8 KV, greedy, 512 tokens |
| Decodificacion con DFlash2 + proposal head | 926-1.200 tok/s | RTX 5090, INT8 KV, greedy, 512 tokens |
| Decodificacion con MTP actualizado (`--spec mtp --draft-tokens auto`) | 557-657 tok/s; 3,36-4,96 tokens aceptados por ronda | RTX 5090, INT8 KV, greedy, 512 tokens, tres prompts |
| Decodificacion con MTP anterior | 409-457 tok/s; 2,38-2,87 tokens aceptados por ronda | mismas condiciones |
| Decodificacion plana (variante lossless) | 213 tok/s | mismas condiciones |
| Decodificacion con drafter (variante lossless) | 835-853 tok/s | problema verbal, mismas condiciones |
| KL frente al modelo oficial de Qwen | 0,7-2,5 % inferior con la calibracion de RadixArk | mismas rutas, frente al checkpoint de NVIDIA |

## Requisitos de hardware

- VRAM estimada: 32 GB (RTX 5090) para el modelo completo con todos los expertos enrutados residentes en VRAM; el archivo principal ocupa 24.018.005.248 bytes y la tabla n-gram PLE en FP8 ocupa 20.480.462.848 bytes, que se lee desde un volumen en bloques aleatorios de 4 KiB.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell, 32 GB) segun las mediciones del autor; el motor requiere CUDA y la cuantizacion NVFP4 esta orientada a arquitectura Blackwell.
- GPU de consumo: si, en RTX 5090; no hay datos sobre otras tarjetas consumer.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA, repositorio en GitHub Wallawalla47/Infernix), compilado desde `main` en el commit `d592f0fab` o posterior; el adaptador de bucle requiere `7faa18ab7` o posterior. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 272 tok/s en decodificacion plana, 557-657 tok/s con MTP y 926-1.200 tok/s con DFlash2 en RTX 5090 con KV en INT8, greedy y 512 tokens.
- Nota: no existe todavia una release de Windows que ejecute este artefacto; las builds antiguas lo rechazan al arranque porque no conocen `Qwen4MoeForCausalLM`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (este) | 35B totales / 3B activos | no disponible | 272 tok/s plana; 926-1.200 tok/s con DFlash2 (RTX 5090) | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVFP4-Infernix (variante lossless) | 35B totales / 3B activos | no disponible | 213 tok/s plana; 835-853 tok/s con drafter; perplejidad 4.7195 | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix (cuantizacion de NVIDIA) | 35B totales / 3B activos | no disponible | misma velocidad plana; KL 0,7-2,5 % superior a la calibracion de RadixArk | Apache 2.0 | Hugging Face, motor Infernix |
| Qwen4-35B-A3B-FP8-Infernix (pesos FP8 oficiales de Qwen) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, motor Infernix |

## Limitaciones y advertencias

- El autor declara explicitamente que el artefacto, la receta de conversion, el motor y la mayor parte de la model card se hicieron con IA (Claude Opus 5.5), que es trabajo de aficionado y que probablemente no sea completo ni exacto.
- La cuantizacion introduce una perdida minima pero no nula: perplejidad 4.7177 frente a 4.7195 de la variante lossless, es decir, la variante Dense8 es ligeramente peor en calidad a cambio de velocidad.
- Dependencia estricta del motor Infernix compilado desde GitHub `main` en el commit `d592f0fab` o posterior; no hay release de Windows y las builds antiguas rechazan el artefacto al arranque.
- El modelo base tiene 35B parametros; aunque solo 3B estan activos, la VRAM necesaria es de 32 GB porque todos los expertos enrutados se mantienen residentes, lo que limita el despliegue a GPUs Blackwell de 32 GB o superiores.
- La tabla n-gram PLE de 160.003.584 filas no esta dentro del artefacto y requiere un volumen externo de 20,48 GB en FP8, lo que anade almacenamiento y una dependencia de acceso aleatorio a disco.
- Idiomas soportados, longitud de contexto y sesgos conocidos no estan documentados en la informacion disponible.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay benchmarks de fidelidad ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion de RadixArk deben cumplir sus propias condiciones; el sidecar refusal-cut modifica el comportamiento de rechazo y debe revisarse antes de usarlo en produccion.
- El repositorio incluye un adaptador de bucle (Looped Qwen4-35B-A3B, MIT, de Jason Titus) que requiere una version posterior del motor (`7faa18ab7`); su efecto sobre la calidad no esta documentado en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Modelo base (cuantizacion RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante lossless: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Cuantizacion NVFP4 de NVIDIA: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Pesos FP8 oficiales de Qwen: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
