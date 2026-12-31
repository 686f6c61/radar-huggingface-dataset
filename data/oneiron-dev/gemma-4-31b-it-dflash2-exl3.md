# oneiron-dev/gemma-4-31B-it-DFlash2-EXL3

## Resumen

gemma-4-31B-it-DFlash2-EXL3 es un modelo borrador (drafter) para decodificacion especulativa en ExLlamaV3, publicado por oneiron-dev y derivado de google/gemma-4-31B-it. No es un modelo generativo completo: su funcion es proponer varios tokens por paso que el modelo objetivo Gemma 4 31B verifica en una sola pasada, reduciendo la latencia de generacion cuando se atiende a un unico usuario.

El borrador esta cuantizado en EXL3 a 4.0 bpw y se ejecuta junto al objetivo cuantizado turboderp/gemma-4-31b-it-exl3 (rama 3.00bpw_mul1). Segun el autor, eleva la tasa de decodificacion codiciosa en una NVIDIA GeForce RTX 5090 de 59,94 a 88,07 tokens por segundo (factor 1,47x) sobre 80 prompts de IFEval, con un pico de memoria GPU de 15.121 MiB frente a los 13.513 MiB del objetivo en solitario.

Su relevancia practica es acotada pero concreta: permite ganar velocidad en inferencia local single-user sin cambiar de modelo ni de precision del objetivo, a cambio de unos 1,6 GiB adicionales de VRAM. El repositorio ocupa 1,6 GB y los metadatos del Hub declaran 790.331.392 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo objetivo Gemma 4 31B; rol de drafter para decodificacion especulativa DFlash-2) |
| Parametros totales | 790.331.392 (metadatos del Hub; el objetivo Gemma 4 31B es el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el drafter; el ejemplo oficial usa -cs 4096 contra el objetivo |
| Tipos de cuantizacion | EXL3 a 4.0 bpw (4 bits); se convertio desde un drafter BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato EXL3, libreria exllamav3 |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash-2 convertido a EXL3 a 4.0 bpw. El objetivo contra el que se empareja es google/gemma-4-31B-it, la familia Gemma 4 de Google, cuantizado por turboderp en EXL3. La relacion declarada en metadatos es base_model_relation: drafter, es decir, el modelo no genera respuestas finales por si mismo: propone candidatos token a token (hasta 7 por paso, con -ndt 7) que el objetivo verifica.

No se publican en la informacion disponible detalles sobre el dataset de entrenamiento del drafter, el numero de tokens usados ni el proceso de alineacion. El autor indica unicamente que el modelo deriva de un drafter BF16 previo, que la cuantizacion EXL3 conserva buena parte de la calidad de aceptacion (longitud media aceptada tau de 1,839 tokens por paso frente a 1,864 con el drafter BF16) y que la fidelidad frente a la decodificacion plana del objetivo se evaluo con una regla relativa, no con un test de exactitud.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens por paso de verificacion con el objetivo Gemma 4 31B.
- Aceleracion de inferencia single-user en ExLlamaV3 1.7.6 o superior, con soporte nativo de DFlash-2.
- Mantenimiento del formato de salida del objetivo: genera candidatos que el modelo base acepta o descarta.
- Ejecucion en cuantizacion de 4 bits (4.0 bpw EXL3) con un pico de 15.121 MiB de memoria asignada incluyendo objetivo, drafter y caches.
- Soporte de decodificacion codiciosa (top-k 1) verificada sobre 160 filas de evaluacion.
- Compatibilidad declarada unicamente con el objetivo turboderp/gemma-4-31b-it-exl3 en la rama 3.00bpw_mul1; otras compilaciones no se han probado.
- No es apto para serving batcheado segun el propio autor.

## Casos de uso

- Asistentes locales single-user: el drafter acelera la generacion de respuestas en una estacion de trabajo con una sola GPU (por ejemplo, RTX 5090), de 59,94 a 88,07 tok/s en decoding codicioso, sin cambiar el modelo objetivo.
- Generacion de codigo interactiva en IDE: al reducir la latencia por token en streaming, reduce la sensacion de espera en completados largos y refactorizaciones asistidas por un modelo de 31B.
- Prototipado de aplicaciones con ExLlamaV3: permite medir el efecto de la decodificacion especulativa frente a la decodificacion plana usando los mismos 80 prompts de IFEval como referencia reproducible.
- Demos y pruebas de concepto en portatiles o torres de gama alta: con un objetivo cuantizado a 3 bpw y este drafter a 4 bpw, el conjunto cabe en aproximadamente 15 GiB de VRAM, dentro de tarjetas de 16 GB o superiores con margen limitado para el contexto.
- Evaluacion comparativa de drafters: sirve como referencia cuantizada frente a drafter BF16, con un ahorro de 3.691 MiB de pico y un 1,14x de velocidad relativa.
- Experimentos de investigacion sobre decodificacion especulativa: el repositorio permite reproducir la comparacion entre aceptacion de tokens y fidelidad frente a decodificacion plana.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card. La tarea es decodificacion codiciosa en una NVIDIA GeForce RTX 5090 sobre 80 prompts de google/IFEval, con profundidad de borrador 7 y hasta 128 tokens nuevos, sin contar el prefill.

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de decodificacion agrupada | 88,07 tok/s | Borrador EXL3 4.0 bpw + objetivo EXL3 3.00 bpw |
| Tasa con objetivo en solitario | 59,94 tok/s | Gemma 4 31B EXL3 plano |
| Aceleracion frente a EXL3 plano | 1,4693x | IC 95% emparejado [1,4073; 1,5359] |
| Aceleracion frente a drafter BF16 | 1,1442x | Mismo objetivo, mismo ajuste |
| Pico de memoria GPU | 15.121 MiB | 1.609 MiB sobre el objetivo en solitario (13.513 MiB) |
| Pico de memoria GPU con drafter BF16 | 18.812 MiB | 3.691 MiB mas que con este EXL3 |
| Longitud media aceptada (tau) | 1,839 tokens/paso | 1,864 con el drafter BF16 |
| Fidelidad frente a decodificacion plana | 152/160 filas identicas | 150/160 para el drafter BF16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Todas las metricas anteriores aparecen marcadas como no verificadas (verified: false) en el model-index.

## Requisitos de hardware

- VRAM observada: objetivo EXL3 (3.00 bpw) + drafter EXL3 (4.0 bpw) + caches con pico de 15.121 MiB en una RTX 5090, antes de anadir el contexto completo.
- VRAM minima recomendada: 16 GB para modelos de contexto moderado; tarjetas de 24 GB (RTX 4090, RTX 5090, A100 40 GB, H100) dejan margen suficiente para contextos mas largos.
- CABE en GPU de consumo: si, la medicion reportada es sobre una NVIDIA GeForce RTX 5090 con 32 GB de VRAM.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior, con exllamav3/examples/chat.py y requirements_examples.txt del checkout v1.7.6. No se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Repositorio necesario: descargar el objetivo turboderp/gemma-4-31b-it-exl3 (rama 3.00bpw_mul1) por separado; el drafter ocupaba 1,6 GB en el Hub.
- Throughput: 88,07 tok/s agrupados en decoding codicioso single-user; el drafter no aporta beneficios en serving batcheado, donde el autor recomienda decodificacion plana.
- Latencia de prefill: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (IFEval, RTX 5090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/gemma-4-31B-it-DFlash2-EXL3 | Drafter EXL3 4.0 bpw | 790.331.392 | No disponible para el drafter | 88,07 tok/s (1,47x frente a EXL3 plano) | Apache 2.0 | Hub de Hugging Face |
| Drafter BF16 original (mencionado en la card) | Drafter BF16 | No disponible | No disponible | 1,14x menor que el EXL3; pico 18.812 MiB | No disponible | No disponible |
| google/gemma-4-31B-it | Modelo objetivo en BF16 | No disponible | No disponible | No disponible | No disponible | Hub de Hugging Face |
| turboderp/gemma-4-31b-it-exl3 (rama 3.00bpw_mul1) | Objetivo EXL3 3.00 bpw | No disponible | No disponible | 59,94 tok/s en solitario | No disponible | Hub de Hugging Face |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros drafters o modelos de 31B, como pueden ser los de familias Llama, Qwen o Mistral.

## Limitaciones y advertencias

- El drafter no sustituye al modelo objetivo: solo tiene sentido junto a Google Gemma 4 31B, en concreto con el build turboderp/gemma-4-31b-it-exl3 3.00bpw_mul1; otros builds no se han probado.
- Rendimiento degradado en serving batcheado: el propio autor recomienda decodificacion plana cuando se atiende a varios usuarios a la vez.
- Salida divergente: en 8 de las 160 filas de test los IDs de tokengenerados difirieron respecto a la decodificacion plana del mismo objetivo; la release se acepto con una regla relativa, no con un test de exactitud.
- Dependencia estricta de ExLlamaV3 1.7.6 o superior con soporte nativo DFlash-2; no funciona con otros runners sin conversion adicional.
- Overhead de memoria: 1.609 MiB extra sobre el objetivo, lo que puede producir OOM en tarjetas de 16 GB si se configuran contextos largos.
- Solo idioma ingles declarado en los metadatos.
- Registro de metricas no verificadas: todos los valores del model-index figuran con verified: false.
- Sin datos publicados sobre sesgos, toxicidad, alucinacion o entrenamiento del drafter en la informacion disponible.
- Licencia Apache 2.0 en el drafter, pero no se documenta en la informacion disponible la licencia del modelo objetivo google/gemma-4-31B-it; hay que consultarla antes de uso comercial.

## Enlaces

- Repositorio del modelo: https://huggingface.co/oneiron-dev/gemma-4-31B-it-DFlash2-EXL3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Objetivo EXL3 emparejado (rama 3.00bpw_mul1): https://huggingface.co/turboderp/gemma-4-31b-it-exl3/tree/3.00bpw_mul1
- Metadatos de release del autor: https://huggingface.co/oneiron-dev/gemma-4-31B-it-DFlash2-EXL3/resolve/main/oneiron-release.json
