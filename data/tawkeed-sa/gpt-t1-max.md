# tawkeed-sa/gpt-t1-max

## Resumen

GPT T1 Max es un modelo de lenguaje multimodal (texto e imagen) publicado por Tawkeed como parte de la familia GPT T1, destinada a su dispositivo T1 Max. No es un modelo entrenado desde cero: se trata de la build NVFP4 de NVIDIA del modelo DeepSeek-V4.1-Flash-1017, copiada sin modificaciones (todos los ficheros, salvo la model card, son idénticos byte a byte a la revisión `3ae9c0d3fbbea5370bd06e679d22044db15883f1` del repositorio de NVIDIA). Tawkeed lo redistribuye bajo licencia MIT para su hardware de cuatro GPU RTX PRO 6000 Blackwell.

El modelo combina un backbone transformer de mezcla de expertos (MoE) de 552.000 millones de parámetros —384 expertos enrutados, 6 activos por token, unos 16.000 millones de parámetros activos durante la generación— con 196.000 millones de parámetros adicionales de tablas de búsqueda Engram, lo que da un total de 664.898.390.994 parámetros según los safetensors. Soporta entradas de texto e imagen y una longitud de contexto de hasta 1 millón de tokens.

Su relevancia es doble: por un lado, demuestra un patrón de despliegue de modelos MoE de gran tamaño en hardware de workstation con cuantización NVFP4 de 4 bits; por otro, sirve como base para el post-entrenamiento en árabe dialectal saudí que Tawkeed planea publicar en el mismo repositorio. A fecha de la información disponible no se han publicado mediciones del modelo en el dispositivo T1 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas de búsqueda Engram (modelo base: DeepSeek-V4.1-Flash-1017) |
| Parametros totales | 664.898.390.994 (552B backbone MoE + 196B tablas Engram) |
| Parametros activos | Aproximadamente 16B por token (6 de 384 expertos enrutados activos) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados; MXFP4 (4 bits) en tablas Engram; tags del repo indican 8-bit y fp8 |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 429,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 552.000 millones de parámetros en el backbone, de los cuales solo unos 16.000 millones se activan por token al enrutar 6 de los 384 expertos. A esto se añade una capa de 196.000 millones de parámetros en tablas de búsqueda Engram (lookup tables), un mecanismo de memoria explícita que en este despliegue se sirve desde memoria de sistema (unos 97 GiB) en lugar de la VRAM de las GPU. El modelo acepta texto e imágenes como entrada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base DeepSeek-V4.1-Flash-1017 en la información proporcionada. Tawkeed declara que planea hacer post-entrenamiento en árabe dialectal saudí sobre esta base y publicar la versión resultante en el mismo repositorio; esa versión aún no está disponible. La cuantización NVFP4/MXFP4 es obra de NVIDIA, no de Tawkeed, y según la model card no altera los pesos más allá del formato numérico.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de texto e imagen (pipeline `image-text-to-text`).
- Razonamiento matemático y científico: los benchmarks reportados por NVIDIA incluyen GPQA Diamond, SciCode y AA-LCR, lo que indica capacidad de razonamiento experto y de contexto largo.
- Generación y ejecución de código: evaluado en Terminal-Bench 2.1 e IFBench, orientados a tareas agénticas de terminal y seguimiento de instrucciones.
- Seguimiento de instrucciones complejas: puntuación en IFBench reportada por NVIDIA.
- Contexto largo: ventana de hasta 1 millón de tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües limitadas declaradas a árabe e inglés.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible, aunque los benchmarks de terminal sugieren orientación agéntica.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar informes completos, expedientes o bases de código en una sola pasada sin fragmentación, lo que reduce la pérdida de contexto entre trozos.
- Asistencia en tareas de terminal y automatización: los resultados en Terminal-Bench 2.1 indican que puede operar en entornos de línea de comandos para tareas de administración de sistemas o pipelines de CI/CD, siempre que se integre con un framework agéntico.
- Razonamiento científico y técnico: sus puntuaciones en GPQA Diamond y SciCode lo hacen adecuado para asistencia en investigación, revisión de cálculos y generación de código científico en entornos controlados.
- Procesamiento de documentos con imágenes: al aceptar imagen y texto, puede extraer información de capturas, diagramas o formularios escaneados junto con el texto asociado.
- Atención al cliente en árabe e inglés: el modelo soporta ambos idiomas, y la versión post-entrenada en árabe saudí (anunciada pero no publicada) sería la indicada para mercados del Golfo.
- Despliegue on-premise en hardware de workstation: al caber en cuatro RTX PRO 6000 Blackwell (384 GB) con las tablas Engram en memoria de sistema, es viable en entornos con requisitos de soberanía de datos sin depender de la nube.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de NVFP4 frente a MXFP4 en modelos MoE de gran tamaño, dado que NVIDIA publica ambas puntuaciones.

## Benchmarks y rendimiento

NVIDIA reporta las siguientes puntuaciones para esta build NVFP4 frente a la release de DeepSeek (expertos enrutados en MXFP4), según la model card:

| Benchmark | Release de DeepSeek (MXFP4) | Estos pesos (NVFP4) |
|---|---|---|
| GPQA Diamond | 92,77 | 92,93 |
| AA-LCR | 80,41 | 80,19 |
| SciCode | 57,58 | 57,32 |
| IFBench | 76,33 | 76,47 |
| MMMU-Pro | 78,38 | 78,73 |
| Terminal-Bench 2.1 | 81,81 | 81,11 |

No se han publicado mediciones del modelo en el dispositivo T1 Max ni resultados de latencia o throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa unos 429 GB en total; de ellos, aproximadamente 97 GiB de tablas Engram se sirven desde memoria de sistema, por lo que el resto (unos 330 GB) debe residir en GPU.
- GPU recomendadas: cuatro NVIDIA RTX PRO 6000 Blackwell Server Edition (384 GB en total) para el dispositivo T1 Max; NVIDIA probó la build original en 4x NVIDIA GB300.
- Memoria de sistema: 512 GB en la configuración de referencia.
- ¿Cabe en GPU de consumo? No. El tamaño y el número de GPU requeridos quedan fuera del alcance de tarjetas consumer.
- Opciones de despliegue: vLLM con la build que incluya el PR vllm-project/vllm#61530, o SGLang en una build del 2026-11-04 o posterior (PR sgl-project/sglang#47935), con las tablas Engram colocadas en memoria de sistema.
- Latencia y throughput: no disponibles; la model card indica que el modelo aún no se ha medido en un T1 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware de referencia |
|---|---|---|---|---|
| GPT T1 Max (este) | 664,9B totales / ~16B activos | 1M | MIT | 4x RTX PRO 6000 Blackwell (384 GB) |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | No disponible en la información | No disponible | MIT | No disponible |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | No disponible en la información | No disponible | MIT | 4x NVIDIA GB300 |
| tawkeed-sa/gpt-t1 | No disponible en la información | No disponible | No disponible | 2 GPU, 192 GB (base GLM-5.3-Flash) |
| tawkeed-sa/gpt-t1-mini | No disponible en la información | No disponible | No disponible | 1 GPU, 32 o 48 GB (base Qwen3.8-27B) |

Los datos de parámetros y contexto de los modelos comparables no figuran en la información proporcionada; solo se dispone de los de GPT T1 Max.

## Limitaciones y advertencias

- Es una copia sin modificaciones de una build de NVIDIA: Tawkeed no ha entrenado ni ajustado estos pesos, por lo que los sesgos y limitaciones son los del modelo base DeepSeek-V4.1-Flash-1017.
- El post-entrenamiento en árabe saudí está anunciado pero no publicado; el soporte de árabe actual es el del modelo base y puede no cubrir dialectos.
- Idiomas declarados limitados a árabe e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- La model card advierte de que el modelo no se ha medido en el dispositivo T1 Max, por lo que el rendimiento real en ese hardware es desconocido.
- Requiere builds específicas de vLLM o SGLang con soporte para las tablas Engram; no funcionará con versiones estándar sin esos parches.
- La licencia MIT permite uso comercial, pero conviene revisar el fichero `LICENSE` incluido y las condiciones del modelo base de DeepSeek.
- El tamaño del repo (429 GB) y los requisitos de memoria de sistema (512 GB) limitan el despliegue a infraestructura especializada.
- No se dispone de información sobre tool calling, modo de razonamiento explícito ni otras capacidades avanzadas más allá de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tawkeed-sa/gpt-t1-max
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Repositorio gpt-t1: https://huggingface.co/tawkeed-sa/gpt-t1
- Repositorio gpt-t1-mini: https://huggingface.co/tawkeed-sa/gpt-t1-mini
- Sitio de Tawkeed: https://tawkeed.ai
- PR de vLLM: https://github.com/vllm-project/vllm/pull/61530
- PR de SGLang: https://github.com/sgl-project/sglang/pull/47935
