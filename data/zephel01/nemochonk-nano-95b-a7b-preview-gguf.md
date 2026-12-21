# zephel01/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantización en formato GGUF del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral (denominado "Mistral 5 Nano"), publicada por el usuario zephel01. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 98.492.739.727 parámetros totales y aproximadamente 7.000 millones de parámetros activos por token (según la nomenclatura A7B), orientado a generación de texto conversacional en inglés y japonés.

La particularidad de esta ficha es su estrategia de cuantización mixta: los expertos enrutados se mantienen en el formato MXFP4 original de Mistral sin recuantizar, mientras que el resto de matrices (atención, gated delta product y partes compartidas) se cuantizan a Q6_K, con embeddings en Q8_0 y la capa de salida en Q6_K. El objetivo es acelerar la decodificación cuando parte de los expertos residen en RAM, ya que los pesos densos se leen completos en cada token.

Es relevante para desarrolladores que quieran ejecutar un modelo MoE de gran tamaño en hardware de consumo o estaciones de trabajo con 32 GB de VRAM y 64 GB de RAM, usando llama.cpp con soporte para la arquitectura `nemochonk` (PR #35028, 17 de diciembre de 2026) o el motor Abyss del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atención y gated delta product; soporte en llama.cpp mediante el identificador `nemochonk` |
| Parametros totales | 98.492.739.727 |
| Parametros activos | Aproximadamente 7B (según la nomenclatura A7B del nombre del modelo) |
| Longitud de contexto | No disponible en la información proporcionada (la prueba de velocidad usa 128K de contexto) |
| Tipos de cuantizacion | GGUF Q6_K (pesos densos) + MXFP4 (expertos enrutados); embeddings Q8_0; salida Q6_K |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | GGUF (dos archivos shard, 54.2 GB en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts que incorpora componentes de atención y "gated delta product" (una variante de atención lineal o de estado recurrente). Los expertos enrutados se distribuyen en formato MXFP4, mientras que las matrices densas (atención, gated delta product y partes compartidas) se procesan en cada token. Esta ficha GGUF se generó a partir de los safetensors de Mistral mediante el conversor de llama.cpp (BF16 + MXFP4) y después se aplicó `llama-quantize` únicamente a los pesos densos, sin matriz de importancia (imatrix).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor de la cuantización documenta una evaluación de calidad mediante divergencia KL frente a la conversión sin cuantizar ejecutada en llama.cpp: 4.599 posiciones evaluadas (9 fragmentos de 512 tokens, en inglés y japonés), con una KL media de 0.0034, un 96.2% de coincidencia en el token top-1 y una perplejidad de 11.739 frente a 11.716 de la referencia. Como innovación destacable, la cuantización selectiva de los pesos densos (que se leen en su totalidad en cada token) produce una mejora de velocidad de aproximadamente el 10% respecto a UD-Q4_K_XL de unsloth, a costa de una KL unas 2.5 veces mayor.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y matemáticas (capacidades esperables en un modelo MoE de este tamaño, aunque no se documentan benchmarks específicos).
- Generación de código (no se documenta soporte explícito de tool calling ni function calling).
- Soporte de conversaciones multi-turno mediante plantilla Jinja (`--jinja` en llama.cpp).
- Ejecución con expertos parcialmente en RAM (`--n-cpu-moe`), lo que permite inferencia híbrida GPU/CPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Inferencia local en estación de trabajo: con 32 GB de VRAM y 64 GB de RAM se puede ejecutar el modelo completo usando `--n-cpu-moe 99` en llama.cpp, manteniendo los expertos en RAM y los pesos densos en GPU. Es adecuado para desarrolladores que quieren probar un MoE de ~98B sin infraestructura de centro de datos.
- Atención al cliente en japonés e inglés: el modelo soporta ambos idiomas de forma nativa y conversaciones multi-turno mediante plantilla Jinja, lo que permite desplegar asistentes bilingües en entornos con recursos limitados.
- Generación de texto de alta velocidad en GPU de consumo: en una RTX 5090 con 121 GB de RAM y contexto de 128K, el autor reporta 171-173 tok/s en decodificación plana (sin modelo borrador), lo que lo hace viable para aplicaciones interactivas.
- Prototipado de pipelines de agentes: aunque no se documenta tool calling explícito, la ventana de contexto larga (se prueba con 128K) y la velocidad de decodificación permiten experimentar con razonamiento multi-paso en local.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL y PPL frente a UD-Q4_K_XL y Q4_K denso, útil para investigadores que estudian el impacto de la cuantización selectiva en modelos MoE.
- Despliegue en entornos con restricciones de VRAM: al mantener los expertos en MXFP4 y solo comprimir los pesos densos, se reduce el tamaño total a 54.2 GB frente a los 59.9 GB de la conversión de referencia, facilitando su carga en máquinas con 64 GB de RAM.
- Servicio compatible con API de endpoints: la etiqueta `endpoints_compatible` permite integrarlo en infraestructuras que consumen modelos GGUF a través de llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de calidad de cuantización y velocidad:

| Metrica | Referencia (BF16 + MXFP4) | UD-Q4_K_XL (unsloth) | Este archivo (Q6_K + MXFP4) | Q4_K denso (no publicado) |
|---|---:|---:|---:|---:|
| Tamano | 59.9 GB | 53.4 GB | 54.2 GB | 53.4 GB |
| Pesos densos | BF16 | Q8_0 | Q6_K | Q4_K |
| KL media | 0.00059 | 0.0014 | 0.0034 | 0.0196 |
| Coincidencia top-1 | 98.9% | 97.8% | 96.2% | 91.9% |
| PPL | 11.716 | 11.723 | 11.739 | 11.859 |
| Velocidad (RTX 5090, 128K) | no disponible | 156 tok/s | 171-173 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: 32 GB de GPU como mínimo recomendado por el autor, complementados con 64 GB o más de RAM para alojar los expertos.
- GPU recomendadas: RTX 5090 (probada por el autor con PCIe Gen4 x4 y 121 GB de RAM); GPUs de 32 GB o más como A100 40GB, H100 o RTX 6000 Ada también son compatibles en principio, aunque no se documentan pruebas.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con expertos en RAM; no cabe completo en GPUs de 24 GB sin descargar más capas a CPU.
- Opciones de despliegue: llama.cpp (build con soporte `nemochonk`, PR #35028), llama-server con `--jinja -ngl 99 --n-cpu-moe 99`, y el motor Abyss del mismo autor (`./setup-deepseek.sh --model nemochonk-nano-q6 --download-model`).
- Latencia y throughput: 171-173 tok/s en decodificación plana con RTX 5090, contexto de 128K y 256 tokens generados, sin modelo borrador. No se reportan métricas de prompt processing ni de latencia de primer token.
- Muestreo recomendado por el autor: temperature 1.0, top_p 1.0, min_p 0.005.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF (este) | 98.5B totales, ~7B activos | No disponible (probado a 128K) | Mistral 5 Ecosystem Open-Weight | GGUF Q6_K + MXFP4 | 54.2 GB, 171-173 tok/s en RTX 5090 |
| unsloth UD-Q4_K_XL (misma base) | 98.5B totales, ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF Q8_0 denso + MXFP4 | 53.4 GB, 156 tok/s, KL 0.0014 (más fiel) |
| Conversión de referencia BF16 + MXFP4 (no publicada) | 98.5B totales, ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | safetensors/GGUF BF16 | 59.9 GB, KL 0.00059 |
| Q4_K denso (no publicado) | 98.5B totales, ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF Q4_K + MXFP4 | 53.4 GB, KL 0.0196, descartado por el autor |

No se dispone de comparativas con modelos de otros autores de tamaño o categoría similares en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo base de Mistral, hereda los sesgos de sus datos de entrenamiento, no detallados.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual; la KL de 0.0034 frente a la referencia indica una degradación pequeña pero no nula respecto al modelo sin cuantizar.
- Limitaciones de contexto o idioma: solo se declaran inglés y japonés; no hay información sobre el contexto máximo oficial, aunque las pruebas usan 128K.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License exige leer la sección 2 antes de uso comercial; el uso como Model-as-a-Service o con ingresos anuales superiores a 1.000 millones de dólares requiere una licencia separada de Mistral. La atribución debe indicar "2026 - Mistral".
- Caveats para producción: requiere una build de llama.cpp con soporte `nemochonk` (PR #35028, 17 de diciembre de 2026); no usa pesos borrador MTP desde este archivo en Abyss; el autor recomienda UD-Q4_K_XL si se prioriza la fidelidad sobre la velocidad; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.
- El modelo se publicó como "Preview", lo que sugiere que puede ser reemplazado por una versión estable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zephel01/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Abyss: https://github.com/zephel01/Abyss
- PR de llama.cpp con soporte `nemochonk`: PR #35028 (17 de diciembre de 2026), referenciado en la model card sin URL directa disponible.
- Licencia: archivo `LICENSE.md` incluido en el repositorio (copiado del modelo base).
