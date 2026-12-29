# Xylolabs/Kolibri-1.1-Tenstorrent-Tensix

## Resumen

Kolibri-1.1-Tenstorrent-Tensix es una exportación cuantizada del modelo Aleph-Alpha/Bienenelfe-1.1 (antes conocido como Kolibri-1.1), un modelo de mezcla de expertos (MoE) de Aleph Alpha para alemán e inglés. La publicación la firma Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y su objetivo es hacer que el modelo pueda ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime `tensix-runner`.

La exportación utiliza cuantización en bloque de punto flotante (block floating point) con formatos `bfloat8_b` y `bfloat4_b`: los expertos de 24 capas y todo lo que queda fuera de los expertos usa `bfloat8_b`, mientras que los expertos de las otras 23 capas usan `bfloat4_b`, con el router en `bf16`. El paquete `mixed-packed/` ocupa 62,4 GB y está diseñado para dos chips Blackhole, llenando unos 59 de sus 64 GiB de memoria en la ventana máxima admitida por la configuración publicada, de 2.176 tokens.

Es relevante porque muestra un camino práctico de cuantización de precisión mixta orientada a hardware no convencional (RISC-V más mallas Tensix), con métricas de degradación explícitas (KL medio 0,0397 y top-1 del 92,12 % frente al modelo original en 16.212 posiciones de texto en inglés y coreano) y niveles de rendimiento y eficiencia energética medidos sobre Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de mezcla de expertos (MoE), heredada de Aleph-Alpha/Bienenelfe-1.1; el paquete usa empaquetado por tiles para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.176 tokens (prompt y respuesta juntos) en la configuración publicada (`--max-seq 2176`) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point por tiles); router en `bf16` |
| Idiomas soportados | Alemán e inglés según la model card (el modelo base); evaluación de KL/top-1 realizada sobre posiciones en inglés y coreano |
| Licencia | Apache 2.0 (con lista de cambios en `NOTICE`) |
| Formato de pesos | safetensors, empaquetado en `mixed-packed/` para Tensix; desempacable a `bf16` para Transformers con `tensix_bfp.packed unpack` |
| Tamano del repo | 120,7 GB (el subconjunto `mixed-packed/` pesa 62,4 GB) |
| Requisito de runtime | `tensix-runner` v0.5.1 o superior y `tensix-kernels` v0.5.1 |

## Arquitectura y entrenamiento

El modelo subyacente es Aleph-Alpha/Bienenelfe-1.1, una arquitectura de mezcla de expertos entrenada para alemán e inglés por Aleph Alpha. La contribución de Xylolabs no es el entrenamiento, sino la cuantización post-entrenamiento con un esquema de block floating point orientado a la malla Tensix: cada bloque comparte exponente y los valores se almacenan en `bfloat4_b` o `bfloat8_b`. La asignación de precisión es selectiva: 24 capas mantienen sus expertos en 8 bits y las 23 restantes los degradan a 4 bits, mientras todo lo ajeno a los expertos y el router conservan 8 y 16 bits respectivamente.

La model card no detalla el número de tokens de entrenamiento, la composición del conjunto de datos ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. Sí se publican métricas de fidelidad frente al modelo original: en 16.212 posiciones (mitad en formato de chat), el KL medio es 0,0397 con un top-1 del 92,12 % al desempacar a `bf16`, y en chip el KL medio sube a 0,0427 con top-1 del 91,69 %, lo que cuantifica tanto la pérdida de la cuantización como la del runtime en hardware.

## Capacidades

- Generación de texto en alemán e inglés, en formato base y con plantilla de chat (la evaluación incluyó la mitad de posiciones en formato de chat).
- Razonamiento y conocimiento general mediados por una arquitectura MoE; el modelo base está orientado a idioma, no se documentan modos de visión, audio ni pensamiento extendido.
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.
- Ejecución nativa en aceleradores Tenstorrent Blackhole mediante `tensix-runner` y kernels Tensix compilados desde `tensix-kernels`.
- Conversión a `bf16` para su uso con las bibliotecas estándar de Transformers, lo que permite integrarlo en pilas de inferencia convencionales.
- Ventana de contexto efectiva de 2.176 tokens en la configuración publicada, que cubre prompt y generación conjuntamente.

## Casos de uso

- Despliegue en Blackhole para inferencia de texto en alemán e inglés: se descarga el subconjunto `mixed-packed/` y se ejecuta con `tensix-runner run ... --chips 2 --max-seq 2176`; el paquete cabe en dos tarjetas Blackhole p300c de 64 GiB y ofrece 503 tok/s de prefill y 6,58 tok/s de decodificación por usuario.
- Evaluación comparativa de cuantización: el par de métricas KL y top-1 publicado permite medir el coste de fidelidad de la cuantización 4/8 bits frente al modelo original y frente a una conversión a `bf16` con Transformers.
- Experimentación en arquitecturas RISC-V más Tensix: investigadores que quieran medir latencia, throughput y energía (6,58 tok/s y 10,58 J/token a 70,5 W en Blackhole p300c) en un MoE real de 62,4 GB.
- Generación de respuestas cortas en formato chat para asistentes localizados: la ventana de 2.176 tokens con plantilla de chat y el soporte de alemán encajan en interacciones breves de una o dos vueltas.
- Fine-tuning o destilado sobre el modelo base en `bf16`: el proceso de desempacado a `bf16` permite recuperar pesos compatibles con Transformers para adaptación o evaluación en GPU convencionales.
- Pipeline de validación numérica en CI: comprobar que el empaquetado `mixed-packed/` reproduce el KL y el top-1 esperados en un conjunto fijo de posiciones antes de desplegar tras actualizaciones de `tensix-runner` o de los kernels.
- Investigación sobre eficiencia energética en inferencia: los datos de consumo (70,5 W, 10,58 J/token) sirven como referencia para comparar aceleradores dedicados con GPU de consumo en cargas MoE cuantizadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio (desempacado a `bf16`, 16.212 posiciones EN/KO) | 0,0397 |
| Top-1 (desempacado a `bf16`, 16.212 posiciones EN/KO) | 92,12 % |
| KL medio (en chip, mismas posiciones) | 0,0427 |
| Top-1 (en chip, mismas posiciones) | 91,69 % |
| pp512 (2 x Blackhole p300c, eager decode, 1 usuario) | 503 tok/s |
| tg128 d0 (2 x Blackhole p300c, eager decode, 1 usuario) | 6,58 tok/s |
| Consumo (512 tokens nuevos a 6,67 tok/s) | 70,5 W |
| Energia | 10,58 J/token |

Las mediciones de rendimiento corresponden a dos chips Blackhole p300c en QuietBox 2, decodificación eager, un solo usuario, mediana de tres ejecuciones y versiones v0.5.1 de `tensix-runner` y `tensix-kernels`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria: el paquete `mixed-packed/` ocupa 62,4 GB de disco y llena aproximadamente 59 de los 64 GiB de dos chips Blackhole p300c en la ventana máxima de 2.176 tokens.
- Hardware objetivo: dos chips Tenstorrent Blackhole p300c (por ejemplo en QuietBox 2). No hay datos de ejecución sobre Wormhole ni sobre GPU convencionales; para GPU o CPU habría que desempacar a `bf16` con `tensix_bfp.packed unpack` y usar Transformers, con requisitos de memoria no disponibles.
- No cabe en una GPU de consumo tal cual está empaquetado; la ruta de consumo sería el desempacado a `bf16` con cuantización adicional, cuyo requisito de VRAM no está documentado.
- Opciones de despliegue: `tensix-runner` v0.5.1 o superior con `tensix-kernels` v0.5.1 (vía nativa) y Transformers tras el desempacado a `bf16`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera ejecución lenta por compilación de kernels; arranques posteriores cargan los pesos en unos dos minutos. 503 tok/s de prefill y 6,58 tok/s de decodificación en dos Blackhole p300c.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolibri-1.1-Tenstorrent-Tensix | MoE cuantizado BFP4/BFP8 para Tensix | 2.176 tokens (configuración publicada) | `mixed-packed/` safetensors, desempacable a `bf16` | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la ficha) |
| Aleph-Alpha/Bienenelfe-1.1 (base) | MoE para alemán e inglés | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de ~60-70 GB cuantizados para GPU | no disponible | no disponible | GGUF, etc. | no disponible | no disponible |

No se han identificado en la información proporcionada otras exportaciones de Bienenelfe-1.1 para otros aceleradores, ni resultados de benchmarks estándar que permitan una comparación numérica con alternativas.

## Limitaciones y advertencias

- Ventana de contexto efectiva de solo 2.176 tokens (prompt y respuesta incluidos) en la configuración publicada; limita tareas que requieran documentos largos.
- La cuantización a 4 y 8 bits introduce degradación mensurable: top-1 del 92,12 % (desempacado) y 91,69 % (en chip) frente al modelo original; no se detalla la magnitud de la deriva en tareas de razonamiento o código.
- El runtime en chip añade pérdida adicional frente al desempacado a `bf16` (KL 0,0427 frente a 0,0397).
- La model card no documenta datos de entrenamiento, mitigaciones de sesgo ni idiomas más allá del alemán e inglés; la evaluación de fidelidad se hizo en inglés y coreano, pero no se documenta calidad en coreano.
- Riesgo de alucinación del modelo base no cuantificado en la información disponible; no hay evaluaciones de seguridad ni de alineación publicadas.
- Licencia Apache 2.0, con cambios documentados en `NOTICE`; el proyecto no está afiliado, respaldado ni patrocinado por Tenstorrent, y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La primera ejecución requiere compilar kernels y es considerablemente más lenta; depende de las versiones exactas v0.5.1 de `tensix-runner` y `tensix-kernels`.
- La ficha y el subconjunto descargado deben seleccionarse con `--include "mixed-packed/*"`; el repositorio completo pesa 120,7 GB.
- Uso comercial permitido por licencia, pero sin garantía de soporte ni de mantenimiento por parte de Xylolabs o Tenstorrent.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: BENCHMARKS.md en el repositorio de la ficha del modelo
