# sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF

## Resumen

Tess-Qwen4-35B-A3B-FLE-GGUF es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.896.231.808 parámetros totales, publicada por el usuario sirfyyn. El modelo está pensado para ejecutarse en una única tarjeta gráfica de consumo o profesional de 32, 24 o 16 GB, y se distribuye en dos variantes de cuantización: `mix-ramp-g23-hc16` (22,9 GiB) para 32 GB y `mix-iq4xs-hc16` (19,6 GiB) para 24 y 16 GB.

La ficha técnica se centra en tres innovaciones: una cuantización con tabla n-gram (PLE) en BF16 de 38 GiB leída desde disco mediante mmap, una cabeza borrador MTP v2 entrenada sobre las propias salidas de Tess y una versión abliterated (dirección de rechazo eliminada de los pesos). El autor reporta 239,5 tok/s en una RTX PRO 4500 de 32 GB y 76,1 tok/s en una RTX PRO 2000 de 16 GB en tareas de agente, con una divergencia KL de 0,0370 frente al original BF16.

El repositorio ocupa 89,5 GB y acumula 2.506 descargas. La licencia es Apache-2.0 y el pipeline declarado es image-text-to-text (soporta visión).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tabla n-gram (PLE) y cabeza MTP para decodificación especulativa |
| Parámetros totales | 35.896.231.808 |
| Parámetros activos | no disponible |
| Longitud de contexto | 64k (configuración reportada en benchmarks); 40k en la variante de 16 GB |
| Tipos de cuantización | `mix-ramp-g23-hc16` (32 GB), `mix-iq4xs-hc16` (24/16 GB), MTP v2 en Q8_0, PLE en BF16, proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 35.896.231.808 parámetros totales (parámetros activos no disponibles en la información proporcionada). Incluye una tabla n-gram grande (PLE) que el autor mantiene en BF16 sin cuantizar (38,1 GiB) y que se carga con `--ple` y se lee desde disco a través de mmap, por lo que requiere un NVMe rápido. El soporte de Qwen4 proviene de llama.cpp upstream (PRs #33380 y #33626).

Sobre el modelo base, sirfyyn aplica dos procesos: primero una abliteración (eliminación de la dirección de rechazo de los pesos) y después una cuantización con imatrix. Además entrena una cabeza borrador MTP v2 propia sobre las salidas de Tess, que según el autor es entre un 15 % y un 26 % más rápida que la cabeza MTP original de Qwen en tareas de agente. El repositorio incluye un vocabulario de 32.768 tokens frecuentes (`tess-mtp-vocab.txt`) para la variable `FLE_MTP_VOCAB`.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y tareas de agente con prompts de 8k a 33k tokens.
- Soporte de visión mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (image-text-to-text), funcional en todas las variantes de tamaño.
- Decodificación especulativa con cabeza MTP v2 propia (hasta 3 tokens borrador en las recetas publicadas).
- Modo abliterated: no rechaza peticiones por motivos de seguridad del modelo original.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos locales: el modelo está optimizado para tareas de agente con prompts largos (8k-33k tokens) y alcanza 239,5 tok/s en una tarjeta de 32 GB, lo que permite ciclos de razonamiento multi-paso en local sin depender de la nube.
- Asistente de código en estación de trabajo: con 64k de contexto y decodificación especulativa MTP v2, puede mantener conversaciones largas sobre repositorios y generar parches con baja latencia en una RTX 4090 o similar.
- Análisis de documentos con imágenes: el pipeline image-text-to-text y el proyector de visión permiten extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Despliegue en portátil o equipo de 16 GB: la variante `mix-iq4xs-hc16` con expertos enrutados en memoria del sistema y caché de 9,5 GB en la tarjeta reporta 76,1 tok/s, suficiente para asistentes interactivos.
- Investigación sobre cuantización: el repositorio publica divergencias KL frente al BF16 original y comparativas con cuantizaciones de unsloth y ggml-org, útil para estudiar el impacto de la cuantización en modelos MoE con tablas PLE.
- Evaluación de modelos sin filtros de seguridad: la versión abliterated permite estudiar el comportamiento del modelo sin la dirección de rechazo, con la responsabilidad legal que ello implica.
- Servidor local compatible con endpoints: la etiqueta `endpoints_compatible` y el motor FLE (v1.5.0+) permiten exponer el modelo como servidor HTTP mediante `flelink run tess-35b-a3b`.

## Benchmarks y rendimiento

Velocidad de decodificación en tareas de agente (24 tareas reales, prompts de 8k a 33k tokens, temperatura 1.0, ejecuciones pareadas A-B-B-A, FLE v1.5.0, comparado con la cabeza MTP original de Qwen con un token borrador):

| Tarjeta | Decodificación | Frente a MTP de Qwen |
|---|---|---|
| 32 GB, RTX PRO 4500, todo en tarjeta, 64k contexto | 239,5 tok/s | 189,5 → 239,5, +26,4 % (IC 95 %: +20,1 a +32,2) |
| 24 GB (RTX 4090 simulada en la tarjeta de 32 GB), 64k, proyector de visión en CPU | 244,0 tok/s | 194,5 → 244,0, +25,4 % (+19,0 a +33,0) |
| 16 GB, RTX PRO 2000, expertos enrutados en memoria del sistema con caché de 9,5 GB, 40k | 76,1 tok/s | 66,0 → 76,1, +15,4 % (+10,5 a +20,2) |

Calidad (divergencia KL frente a Qwen4-35B-A3B en BF16, media sobre cuatro tipos de texto; menor es mejor):

| Cuantización | Pesos en tarjeta | Tabla n-gram | Divergencia KL |
|---|---|---|---|
| Tess 32 GB (`mix-ramp-g23-hc16`), tal cual | 22,9 GiB | BF16, 38 GiB | 0,0370 |
| Tess 32 GB con tabla de unsloth | 22,9 GiB | ~4 bits, 10,7 GiB | 0,0433 |
| unsloth UD-Q4_K_XL | 23,0 GiB | ~4 bits, 10,7 GiB | 0,0439 |
| Tess 24/16 GB (`mix-iq4xs-hc16`), tal cual | 19,6 GiB | BF16, 38 GiB | 0,0576 |
| Tess 24/16 GB con tabla de unsloth | 19,6 GiB | ~4 bits, 10,7 GiB | 0,0628 |
| unsloth UD-IQ4_XS | 19,1 GiB | ~4 bits, 10,7 GiB | 0,0643 |
| ggml-org Q4_K_M | ~20,5 GiB | integrada | no disponible |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,9 GiB de pesos para la variante de 32 GB; 19,6 GiB para la variante de 24/16 GB. La tabla PLE en BF16 (38,1 GiB) se lee desde disco con mmap y no ocupa VRAM, pero exige NVMe rápido.
- GPU recomendadas: RTX PRO 4500 (32 GB) para la variante grande; RTX 4090 (24 GB) o RTX PRO 2000 (16 GB) para la variante pequeña. La variante de 16 GB descarga expertos enrutados a memoria del sistema con una caché de 9,5 GB en tarjeta.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con la variante `mix-iq4xs-hc16`; en 16 GB con descarga parcial de expertos.
- Opciones de despliegue: llama.cpp (soporte Qwen4 desde upstream), motor FLE v1.5.0 o superior, y FLE Link 0.1.x o 2.0.0 para instalación y arranque (`flelink run tess-35b-a3b`).
- Latencia y throughput: 239,5 tok/s en 32 GB, 244,0 tok/s en 24 GB y 76,1 tok/s en 16 GB en tareas de agente. Cuatro tokens borrador en lugar de tres fueron ~1,4 % más rápidos en 32 GB, pero sin significancia estadística (IC 95 %: -0,6 a +3,6), por lo que las recetas usan tres.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-Qwen4-35B-A3B-FLE (32 GB) | 35,9 B (MoE) | 64k | 0,0370 (tabla BF16) | Apache-2.0 | GGUF, 89,5 GB repo |
| unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | 35,9 B (MoE) | no disponible | 0,0439 (tabla ~4 bits) | Apache-2.0 | GGUF |
| unsloth UD-IQ4_XS (Qwen4-35B-A3B) | 35,9 B (MoE) | no disponible | 0,0643 (tabla ~4 bits) | Apache-2.0 | GGUF |
| ggml-org Q4_K_M (Qwen4-35B-A3B) | 35,9 B (MoE) | no disponible | no disponible | Apache-2.0 | GGUF |

La ventaja de Tess frente a las cuantizaciones de unsloth del mismo tamaño en tarjeta es de un 10 % a un 16 % menos de divergencia KL cuando se usa la tabla PLE en BF16; con la misma tabla de 4 bits, ambos quedan a la par.

## Limitaciones y advertencias

- Es una cuantización con pérdida de un modelo abliterated: la dirección de rechazo se eliminó de los pesos antes de cuantizar, por lo que el modelo no rechaza peticiones que el original rechazaba por seguridad. El usuario es responsable del uso.
- La tabla PLE en BF16 ocupa 38,1 GiB en disco y se lee con mmap; sin NVMe rápido el rendimiento se degrada. Existe la alternativa de usar una tabla de 4 bits (~10,7 GiB) a costa de mayor divergencia KL.
- Los parámetros activos y los idiomas soportados no están disponibles en la información proporcionada.
- La variante de 16 GB descarga expertos enrutados a memoria del sistema, lo que reduce el throughput a 76,1 tok/s y depende del ancho de banda de la RAM.
- El benchmark de 24 GB se obtuvo simulando la capacidad de una RTX 4090 en una tarjeta de 32 GB, no en una 4090 real.
- El proyector de visión no es obra del autor: proviene de bartowski/Qwen4-35B-A3B-GGUF.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; al ser un modelo abliterated, los sesgos del original pueden amplificarse al eliminar la dirección de rechazo.
- La licencia Apache-2.0 permite uso comercial, pero la abliteración puede implicar riesgos legales y de reputación según el contexto de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tess v2 (SpedUp): https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Tess v2 SpedUp Abliterated: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Motor FLE: https://github.com/sirfyyn/FastLocalExperts
- Release FLE v2.0.0: https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.0.0
- FLE Link: https://flelink.run
- Vídeo comparativo con unsloth: https://youtu.be/ebNRToIBq8o
- Proyector de visión (bartowski): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
