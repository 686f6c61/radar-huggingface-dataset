# ylee-sling/gemma-4-E2B-it-ko-qat-speculative

## Resumen

Gemma 4 E2B-it QAT speculative es un repositorio de artefactos para decodificación especulativa de Gemma 4 E2B-it cuantizado en Q4_0 sobre llama.cpp, publicado por ylee-sling (SLING AI Inc.) dentro del proyecto Chat-VPA. No es un modelo fundacional nuevo, sino un paquete de dos drafters de 70 MiB cada uno entrenados con quantization-aware training contra el target de 4 bits al que sirven, más un fine-tune LoRA del target original orientado a tareas de oficina en coreano, fusionado y cuantizado a Q4_0. El objetivo es acelerar la inferencia de un modelo de 4.628 millones de parámetros sin reentrenar el modelo principal.

Los drafters son modelos asistentes Gemma 4 (`gemma4_assistant`) almacenados en formato T5, con la tabla de tokens (que también actúa como capa de salida) en Q4_0 y el resto de tensores en F16. Se ejecutan con `--spec-type draft-mtp` en llama.cpp. `seq-T5.gguf` sirve al target stock de Google y `seq2-T5.gguf` al target custom coreano. La relevancia actual está en que demuestra una vía práctica para acelerar modelos pequeños cuantizados en producción con ganancias medidas de 1,478x a 2,548x, a costa de no ser una aceleración sin pérdidas.

El repositorio incluye además el benchmark `e2_qat_bench.py`, las 128 prompts de medición en `bench-prompts.jsonl` y un `manifest.json` con los SHA-256 de los seis ficheros del bundle experimental. Todos los números publicados se midieron en una única NVIDIA L4 con llama.cpp `b13002`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4); drafters asistentes `gemma4_assistant` en layout T5 |
| Parametros totales | 4.628.569.635 (target); drafters de 70 MiB cada uno |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (target custom y tabla de tokens de los drafters); F16 (resto de tensores de los drafters) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El target es Gemma 4 E2B-it, un transformer de 4.628 millones de parámetros según los safetensors del modelo base. El fine-tune coreano se aplicó como LoRA sobre tareas de oficina, se fusionó con los pesos base y se cuantizó a Q4_0, dando `custom-Q4_0.gguf` de 3.194 MiB. Los drafters son modelos asistentes Gemma 4 en layout T5: la tabla de tokens, que también es la capa de salida, va en Q4_0 y el resto de tensores en F16.

La innovación principal es el entrenamiento con quantization-aware training de los drafters contra el target de 4 bits exacto que van a servir, en lugar de contra el modelo en precisión completa. Esto permite que el drafter acepte borradores con una tasa más alta sobre el target cuantizado. `seq-T5.gguf` se entrenó a partir del asistente float de Google y se compara con el asistente QAT de Google; `seq2-T5.gguf` se entrenó específicamente para el target custom coreano. El experimento fue preregistrado (E2 Track 2 del proyecto Chat-VPA) y la validación incluyó una réplica en PyTorch del target para verificar que el fichero exportado se comporta como el drafter entrenado (ratio de borradores aceptados de 1,004 [1,001, 1,006]).

## Capacidades

- Generación de texto conversacional sobre el target Gemma 4 E2B-it, con thinking desactivado en todas las mediciones publicadas.
- Aceleración de decodificación mediante decodificación especulativa con drafters MTP en llama.cpp (`--spec-type draft-mtp`).
- Fine-tune orientado a tareas de oficina en coreano (64 prompts de oficina coreana en el conjunto de medición).
- Soporte bilingüe coreano e inglés, con conjuntos de evaluación específicos para cada uno (KITE y KoMT-Bench en coreano, No Robots e IFEval en inglés).
- Evaluación de instrucciones (IFEval e IFEval-Ko) como parte del conjunto de prompts del par custom.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Aceleración de un chatbot coreano de oficina en producción: desplegar `custom-Q4_0.gguf` con `seq2-T5.gguf` a G = 4 permite pasar de 126,4 a 210,5 tokens por segundo en una L4, un 1,666x, adecuado para atención al cliente con latencia ajustada.
- Servicio de generación de texto en coreano con presupuesto de GPU ajustado: el target Q4_0 de 3.194 MiB más un drafter de 70 MiB cabe en GPUs de 24 GB con margen amplio, permitiendo varias instancias por nodo.
- Despliegue en llama.cpp con `llama-server`: el par stock (`seq-T5.gguf` sobre el Q4_0 de Google) ofrece 1,478x sobre decodificación plana con 336 prompts no vistos, útil para servicios que ya usan el GGUF oficial de Google.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio incluye `e2_qat_bench.py` y `bench-prompts.jsonl` para reproducir la comparación entre decodificación plana y con drafter en `llama-server`.
- Fine-tune de dominio sobre modelos pequeños cuantizados: el flujo LoRA + fusión + Q4_0 documentado sirve de plantilla para adaptar Gemma 4 E2B-it a un vertical concreto manteniendo la aceleración especulativa.
- Procesamiento por lotes de tareas de instrucciones en coreano e inglés: los conjuntos IFEval e IFEval-Ko del benchmark muestran que el par custom mantiene la aceleración en prompts de instrucciones, útil para pipelines de generación masiva.
- Investigación en QAT para drafters: comparar el drafter entrenado de forma consciente de la cuantización contra el asistente QAT de Google (0,991 de su tasa, 0,981 de sus borradores aceptados) como línea base para nuevos experimentos.

## Benchmarks y rendimiento

Par stock: `seq-T5.gguf` sobre el Q4_0 de Google, 336 prompts sellados, G = 2, L4, llama.cpp `b13002`. Decodificación plana a 125,7 tokens por segundo.

| Drafter | Todos (336) | KoMT-Bench (80) | KITE (128) | No Robots (128) |
|---|---|---|---|---|
| `seq-T5.gguf` | 1,478x (0,893) | 1,602x (1,065) | 1,438x (0,843) | 1,432x (0,827) |
| Asistente QAT de Google (T5) | 1,492x (0,911) | 1,601x (1,062) | 1,455x (0,864) | 1,452x (0,852) |
| Asistente float de Google (T5) | 1,384x (0,760) | -- | -- | -- |

Entre paréntesis, borradores aceptados por paso de verificación. El intervalo de confianza al 95% del par stock es [1,459, 1,499].

Par custom: `seq2-T5.gguf` sobre `custom-Q4_0.gguf`, 128 prompts (64 de oficina coreana, 32 IFEval, 32 IFEval-Ko). Decodificación plana a 126,4 tokens por segundo.

| Configuración | G | Tokens por segundo | Aceleración |
|---|---|---|---|
| `seq2-T5.gguf` | 4 (su mejor) | 210,5 | 1,666x [1,560, 1,787] |
| Asistente QAT de Google (T5) | 3 (su mejor) | 204,3 | 1,616x |

En tareas de oficina coreanas el par custom alcanza 2,548x. Frente al asistente QAT de Google, `seq2-T5.gguf` decodifica 1,031 [1,001, 1,064] de su tasa y acepta 1,082 [1,034, 1,132] de sus borradores por paso a G = 4. Frente al asistente float de Google acepta 1,343 [1,290, 1,395] de sus borradores a G = 4.

## Requisitos de hardware

- Target custom `custom-Q4_0.gguf`: 3.194 MiB (unos 3,1 GiB) en disco; en VRAM requiere ese espacio más el contexto y el drafter.
- Drafter: 70 MiB cada uno, cabe holgadamente junto al target.
- GPU de referencia de las mediciones: una NVIDIA L4 de 24 GB con CUDA 13.0. Cabe en cualquier GPU consumer con 8 GB o más de VRAM, aunque no se han publicado mediciones en esas tarjetas.
- Despliegue: llama.cpp `b13002` (`e339c7d`) con `llama-server`, flag `--spec-type draft-mtp` para el drafter. No se documentan otras opciones de despliegue (vLLM, TGI, Ollama) en la información disponible.
- Configuración de medición: flash attention desactivado, sin caché de prompts, un slot, greedy (top-k 1), 512 tokens nuevos, thinking desactivado.
- Throughput medido en L4: 126,4 tokens por segundo en decodificación plana y 210,5 con drafter a G = 4 para el par custom; 125,7 en plana para el par stock.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aceleración medida (L4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `seq-T5.gguf` (este repo) | drafter de 70 MiB | no disponible | 1,478x sobre stock Q4_0 | Apache 2.0 | Hugging Face |
| Asistente QAT de Google (T5) | drafter de Google | no disponible | 1,492x sobre stock Q4_0 | según Gemma | `google/gemma-4-E2B-it-qat-q4_0-gguf` |
| Asistente float de Google (T5) | drafter de Google | no disponible | 1,384x sobre stock Q4_0 | según Gemma | safetensors de Google |
| `seq2-T5.gguf` (este repo) | drafter de 70 MiB | no disponible | 1,666x sobre custom Q4_0 (2,548x en oficina coreana) | Apache 2.0 | Hugging Face |

La comparación relevante es contra los asistentes de Google: el drafter stock queda ligeramente por debajo del QAT de Google (0,991 de su tasa) y por encima del float (1,068 de su tasa). El drafter custom supera al QAT de Google en el target coreano (1,031 de su tasa). No se dispone de comparación con drafters de otros fabricantes.

## Limitaciones y advertencias

- Ninguna de las aceleraciones es sin pérdidas: la decodificación especulativa acepta borradores de forma probabilística y la salida puede diferir de la decodificación plana.
- Cada drafter funciona solo con el target para el que se entrenó (tokenizer y tamaño oculto deben coincidir): `seq-T5.gguf` para el stock de Google y `seq2-T5.gguf` para `custom-Q4_0.gguf`. Intercambiarlos no es válido.
- Las mediciones provienen de una sola GPU (L4), una sola versión de llama.cpp (`b13002`) y configuraciones concretas (sin flash attention, sin caché de prompts, greedy); no se garantizan en otros entornos.
- Los conjuntos de prompts de validación stock (No Robots, KITE, KoMT-Bench) se abrieron una sola vez y no se distribuyen, lo que limita la reproducibilidad exacta de esas cifras.
- Tres ficheros del bundle de medición (`stock-Q4_0.gguf`, `qat-T5.gguf`, `float-T5.gguf`) no se redistribuyen en el repositorio.
- El fine-tune coreano está orientado a tareas de oficina; su comportamiento fuera de ese dominio no está caracterizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de terceros.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni límites de contexto en la información disponible.
- La licencia del repositorio es Apache 2.0, pero el target deriva de Gemma 4 de Google; conviene verificar los términos de uso del modelo base para explotación comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ylee-sling/gemma-4-E2B-it-ko-qat-speculative
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base cuantizado QAT Q4_0: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Paper referenciado en los tags (arXiv:2311.07911): https://arxiv.org/abs/2311.07911
