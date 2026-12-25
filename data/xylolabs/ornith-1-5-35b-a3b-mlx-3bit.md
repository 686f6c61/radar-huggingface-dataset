# Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit

## Resumen

Ornith-1.5-35B-A3B-MLX-3bit es una cuantización en 3 bits, en formato MLX y `safetensors`, del modelo `ornith-ai/Ornith-1.5-35B-A3B`, publicada por Xylolabs para su uso con `mlx-lm` en hardware de Apple. El modelo base es un miembro de tamaño medio de la familia Ornith-1.5, una línea de modelos fundacionales construidos mediante un bucle de auto-mejora que abarca la generación de tareas, la construcción de andamiajes de evaluación y la optimización de rollouts mediante aprendizaje por refuerzo.

La arquitectura es un transformer de mezcla de expertos (MoE) derivado de Qwen3.5 (identificador `qwen3_5_moe`), con 35B de parámetros totales y aproximadamente 3B de parámetros activos por token. Según la model card del modelo base, supera a Qwen3.6-35B-A3B en los benchmarks de código y agénticos y se sitúa muy por encima de modelos densos como Gemma 4-31B y Muse Glimmer-30B en codificación agéntica.

La relevancia inmediata de esta ficha concreta es el ahorro de memoria: la cuantización 3-bit ocupa 17,601 GB frente a los 22,298 GB de la versión 4-bit y los 37,734 GB de la 8-bit, lo que permite ejecutar un MoE de 35B en equipos Apple con memoria unificada limitada, a costa de una caída medible de fidelidad respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador `qwen3_5_moe`, derivado de Qwen3.5) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit (pesos MLX); el repositorio de Xylolabs ofrece tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos cuantizados); Qwen3.5 upstream bajo Apache-2.0 |
| Formato de pesos | `safetensors` (repo de 17,6 GB) |

Nota: el recuento de parámetros del repositorio figura como no verificado y no debe inferirse a partir del tamaño de los pesos.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B de parámetros totales y unos 3B activos por token, lo que reduce el coste de decodificación respecto a un modelo denso del mismo tamaño de base. La model card lo describe como derivado de Qwen3.5 y la cuantización se realizó sobre el checkpoint `10fbf86fed7e` del modelo base mediante un método de cuantización que Xylolabs identifica como OBS (en su repositorio `tensix-bfp-gptq`).

El entrenamiento del modelo base Ornith-1.5 parte de Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, pre-entrenamiento intermedio y post-entrenamiento) y amplía el bucle de auto-mejora para optimizar conjuntamente la generación de tareas, la construcción de andamiajes y los rollouts de solución, con mejora de la política mediante aprendizaje por refuerzo. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso concreto de RLHF o DPO. La cuantización 3-bit está calibrada con el método OBS y se dirige explícitamente a entornos con memoria limitada (por debajo de 4,5 bpw).

## Capacidades

- Generación de texto conversacional en inglés o en los idiomas que soporte el modelo base (lista de idiomas no disponible).
- Razonamiento y resolución de problemas, según los benchmarks del modelo base.
- Generación de código y tareas de programación agéntica, donde la model card indica ventajas frente a Qwen3.6-35B-A3B, Gemma 4-31B y Muse Glimmer-30B.
- Soporte de razonamiento de varios pasos orientado a agentes, incluyendo la construcción de andamiajes y rollouts que el propio modelo base fue entrenado para optimizar.
- Decodificación especulativa mediante MTP: el repositorio incluye desde el 2026-12-20 un drafter MTP de 8 bits (`model-mtp.safetensors`, 905 MB) para `oMLX >= 0.8.6rc1`.
- Uso como modelo de chat con la plantilla de conversación del modelo base.
- Capacidades multimodales, de audio y de visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a la programación en equipos Apple: al estar en formato MLX y ocupar 17,6 GB, puede cargarse en Mac con memoria unificada de 24 GB o más y usarse dentro de `mlx-lm` u `oMLX` como asistente de código con soporte de decodificación especulativa MTP.
- Agentes de código autónomos en local: el modelo base fue entrenado para optimizar rollouts y andamiajes, así que encaja en bucles donde el modelo genera parches, ejecuta pruebas y corrige errores en varios pasos, sin depender de una nube.
- Prototipado offline de pipelines agénticos: permite validar prompts, herramientas y cadenas de razonamiento sin coste de API y sin enviar datos fuera del equipo, con la cuantización 4-bit o 6-bit como alternativa si se requiere mayor fidelidad.
- Evaluación de la relación calidad/memoria en despliegues: la card publica métricas KL y top-1 frente a BF16, útiles para medir el compromiso entre ahorro de memoria y calidad antes de fijar una cuantización en producción.
- Generación de código en entornos con presupuesto de memoria restringido: la 3-bit está diseñada para configuraciones por debajo de 4,5 bpw; el modelo responde bien en tareas de autocompletado y revisión con ventana de contexto suficiente para archivos individuales (longitud no disponible).
- Automatización de tareas de desarrollo en macOS: integración en scripts locales con `hf download` y `omlx serve` para generar documentación, traducir identificadores o resumir diffs, con menor uso de memoria que las variantes 6-bit y 8-bit.
- Investigación sobre cuantización de MoE: el repositorio permite reproducir experimentos de KL en WikiText-2, chat y texto reservado comparando cuantizaciones de Xylolabs.

## Benchmarks y rendimiento

Resultados publicados en la model card de esta cuantización, medidos con `mlx-lm` sobre NVIDIA H200 y comparados con BF16 del modelo base:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 17,601 | 0,108708 | 86,13 % | 0,082174 | 89,66 % | 0,114123 | 86,49 % | 38/40 (BF16: 38/40) |
| Xylolabs MLX 4-bit | 22,298 | 0,045724 | 90,73 % | 0,035178 | 93,41 % | 0,043632 | 91,73 % | 7/7 |
| Xylolabs MLX 6-bit | 29,074 | 0,026272 | 92,89 % | 0,018060 | 95,30 % | 0,020137 | 93,98 % | 7/7 |
| Xylolabs MLX 8-bit | 37,734 | 0,022047 | 93,62 % | 0,013537 | 95,94 % | 0,016231 | 94,55 % | 7/7 |

La model card también referencia resultados de benchmarks del modelo base frente a Ornith-1.0-35B-A3B, Qwen3.6-35B-A3B, Gemma-4-31B y Muse-Glimmer-30B, pero la tabla no está completa en la información proporcionada, por lo que los valores numéricos de esa comparativa no se reproduces.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 17,6 GB de pesos en 3-bit; con overhead de contexto y KV cache, se requiere al menos 20-24 GB de memoria disponible para una ventana moderada.
- Compatibilidad: el formato MLX está pensado para Apple Silicon con memoria unificada; la medición publicada se realizó en NVIDIA H200 con `mlx-lm`, pero el uso previsto es en Mac.
- GPU recomendadas: Apple M-series con 24 GB o más (M2/M3/M4 Pro, Max y Ultra); en GPUs NVIDIA el formato nativo no es aplicable sin reconversión.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `omlx serve` y decodificación especulativa MTP habilitada; el repositorio enlaza a la guía de Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-3bit (esta ficha) | 35B totales, ~3B activos | No disponible | MIT | MLX 3-bit, 17,6 GB |
| Ornith-1.5-35B-A3B-MLX-4bit | 35B totales, ~3B activos | No disponible | MIT | MLX 4-bit, 22,3 GB |
| Ornith-1.5-35B-A3B (base, BF16) | 35B totales, ~3B activos | No disponible | MIT | Safetensors sin cuantizar |
| Qwen3.6-35B-A3B | 35B totales, ~3B activos (MoE) | No disponible | No disponible | Comparativa en benchmark del modelo base |
| Gemma-4-31B | 31B densos | No disponible | No disponible | Comparativa en benchmark del modelo base |

No se dispone de datos cuantitativos comparativos completos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 3-bit degrada la fidelidad respecto a BF16: KL en WikiText-2 de 0,108708 frente a 0,022047 en 8-bit, y top-1 del 86,13 % frente al 93,62 %. Es una cuantización por debajo de 4,5 bpw orientada a equipos con poca memoria.
- La model card advierte de que el recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- No se especifican los idiomas soportados; el rendimiento fuera de los idiomas principales del modelo base no está garantizado.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede producir contenido plausible pero incorrecto, especialmente en modo agéntico con rollouts largos.
- Licencia MIT para los pesos cuantizados, con Qwen3.5 upstream bajo Apache-2.0; deben revisarse `LICENSE`, `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de uso comercial.
- El formato MLX limita el despliegue a entornos Apple Silicon y `mlx-lm`/`oMLX`; no es directamente utilizable en vLLM, TGI o llama.cpp sin reconversión.
- La funcionalidad MTP requiere `oMLX >= 0.8.6rc1` y el drafter de 905 MB; en versiones anteriores no está disponible.
- La longitud de contexto no está publicada en la información disponible, lo que impide dimensionar KV cache y cargas de contexto largo con precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-6bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Guía de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-mlx-3bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Blog de Ornith (deep-reinforce): https://deep-reinforce.com/ornith.html
