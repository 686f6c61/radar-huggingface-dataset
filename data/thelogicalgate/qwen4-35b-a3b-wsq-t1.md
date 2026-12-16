# thelogicalgate/Qwen4-35B-A3B-WSQ-T1

## Resumen

Qwen4-35B-A3B-WSQ-T1 es una cuantización de tipo WSQ (tier T1) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario thelogicalgate. No es un modelo entrenado desde cero, sino un empaquetado de pesos cuantizados en formato MLX (safetensors) destinado a ejecutar el modelo base en Macs con Apple Silicon mediante MLX-Serve. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con capacidades de visión (image-text-to-text) y un cabezal de decodificación especulativa MTP nativo.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en equipos con 24 GB de memoria unificada, algo inviable con los pesos en BF16. La cuantización combina precisión reducida (2,65 bits) en los bancos de expertos enrutados con 8 bits en capas sensibles (atención, GDN, expertos compartidos, `lm_head`, MTP) y BF16 exacto en el codificador de visión, routers y normas. El resultado son 29,5 GB en disco y unos 17,4 GiB de RAM activa a 64K de contexto, con una calidad reportada del 102,2 % respecto a una referencia MLX 8-bit.

Es importante señalar que el modelo depende de un plugin nativo cerrado (`wsq.dylib`) para decodificar los bancos de expertos WSQ, lo que introduce un riesgo de cadena de suministro que debe evaluarse antes de su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con encoder de visión Qwen3-VL ViT y cabezal MTP |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 64K (referencia de RAM activa); no se especifica el máximo oficial |
| Tipos de cuantizacion | WSQ-T1: 2,65-bit MoE en expertos enrutados, 8-bit g64 en densas, BF16 en visión/routers/normas, 4-bit g32 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B de parámetros totales y aproximadamente 3B activos por token. Incluye un encoder de visión BF16 (Qwen3-VL ViT, 0,89 GB) para tareas image-text-to-text y un cabezal MTP (multi-token prediction) nativo que permite decodificación especulativa exacta en MLX-Serve. La cuantización WSQ-T1 conserva en alta precisión las capas críticas (atención densa, GDN, expertos compartidos, `lm_head` y el cabezal MTP en 8-bit g64; embeddings, routers y normas en BF16) y comprime los 120 bancos de expertos enrutados a 2,65 bits, con una tabla n-gram de 12,8 GB en 4-bit mapeada en CPU bajo demanda.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si el modelo base utilizó RLHF o DPO. La innovación técnica destacable de este repositorio es el esquema de cuantización por tiers (T0/T1/T2) que permite ajustar el compromiso entre tamaño y calidad, junto con la decodificación especulativa mediante el cabezal MTP incluido.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Capacidades multimodales image-text-to-text mediante el encoder de visión BF16 incluido.
- Decodificación especulativa nativa con el cabezal MTP en 8-bit g64.
- Ejecución en Apple Silicon vía MLX-Serve con plugin `wsq.dylib`.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Inferencia local multimodal en Macs de 24 GB: el modelo cabe con 17,4 GiB de RAM activa a 64K de contexto (más 0,83 GiB con visión), lo que permite procesar imágenes y texto en equipos de sobremesa Apple Silicon sin GPU dedicada.
- Prototipado de aplicaciones image-text-to-text en entornos de desarrollo: al ejecutarse sobre MLX-Serve, se integra en flujos locales para describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados.
- Evaluación de cuantizaciones en investigación: el repositorio documenta tres tiers (T0/T1/T2) con métricas de calidad y throughput, útil para estudiar el compromiso bits-calidad en modelos MoE.
- Despliegue en estaciones de trabajo con memoria unificada limitada: el tier T1 ofrece el mejor equilibrio calidad/RAM según el autor (102,2 % de calidad retenida frente a referencia MLX 8-bit), adecuado para entornos donde no cabe el modelo en BF16.
- Generación de código asistida en local: el autor reporta 182 tok/s con GPU PLE en tareas de código sobre M5 Max, lo que permite usar el modelo como asistente de programación en el editor vía MLX-Serve.
- Servicio de chat con contexto largo: los 64K de contexto permiten conversaciones multi-turno extensas o análisis de documentos largos, con prefill de 2.719 t/s a 16K.

## Benchmarks y rendimiento

El autor reporta métricas propias de calidad y throughput, pero no benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor | Notas |
|---|---|---|
| Calidad retenida (376 items) | 102,2 % | Frente a referencia MLX 8-bit; +2,1 pp |
| Decode 1-slot (CPU-PLE) | 146 tok/s | M5 Max 40-GPU |
| Decode 1-slot (GPU PLE, código) | 182 tok/s | M5 Max 40-GPU |
| Prefill 16K | 2.719 t/s | M5 Max 40-GPU |
| RAM activa @ 64K | 17,4 GiB | +0,83 GiB con visión |

## Requisitos de hardware

- RAM activa estimada: 17,4 GiB a 64K de contexto sin visión; 18,2 GiB con el encoder de visión activado.
- Tamaño en disco: 29,5 GB (15,8 GB tronco LM + 0,89 GB visión BF16 + 12,8 GB tabla n-gram 4-bit).
- Hardware objetivo: Macs con Apple Silicon y 24 GB de memoria unificada; el tier T0 (27,4 GB / 15,4 GiB) está pensado para Macs de 16 GB.
- No cabe en GPUs consumer NVIDIA por el formato MLX y la dependencia de Apple Silicon.
- Despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin nativo `wsq.dylib v1.0.3` (binario precompilado cerrado).
- Throughput medido en M5 Max 40-GPU: 146 tok/s (CPU-PLE), 182 tok/s (GPU PLE en código), 2.719 t/s de prefill a 16K.
- Opción `--no-vision` para liberar 0,83 GiB en equipos ajustados; `--ple-gpu` para acelerar la tabla n-gram en GPU.

## Comparativa con modelos similares

| Variante | Tier / bits | Disco | RAM @ 64K | Calidad vs MLX 8-bit | Decode | Prefill 16K |
|---|---|---|---|---|---|---|
| WSQ-T2 | 3,15b MoE / 4,05b eff | 31,5 GB | 19,1 GiB | 101,5 % (+1,4 pp) | 167 tok/s | 2.893 t/s |
| WSQ-T1 (este) | 2,65b MoE / 3,59b eff | 29,5 GB | 17,4 GiB | 102,2 % (+2,1 pp) | 146 tok/s (182 GPU PLE) | 2.719 t/s |
| WSQ-T0 | 2,15b MoE / 3,13b eff | 27,4 GB | 15,4 GiB | 100,2 % (+0,2 pp) | 163 tok/s | 2.857 t/s |
| WSQ-Cal-T1 | Calibrado, mismo plugin | no disponible | no disponible | hasta 102,8 % en T2 | no disponible | no disponible |

No se dispone de comparativas con modelos de otros proveedores (por ejemplo, Llama o Mistral cuantizados) en la información proporcionada.

## Limitaciones y advertencias

- El plugin `wsq.dylib` es un binario nativo precompilado y cerrado, no construido desde código fuente; el propio autor advierte de que se instale bajo responsabilidad del usuario. Conviene verificar el SHA-256 publicado y revisar las bibliotecas enlazadas antes de habilitarlo.
- Dependencia fuerte de MLX-Serve en versiones concretas (v26.12.4 o v26.12.2) y de macOS arm64; no hay soporte documentado para Linux, Windows ni GPUs NVIDIA.
- La calidad reportada (102,2 %) procede de una evaluación propia de 376 items del autor, no de benchmarks externos reproducibles; debe tomarse con cautela.
- Los recuentos de parámetros (35B/3B) provienen de la nomenclatura del modelo base y no están verificados; no deben usarse para inferir VRAM.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial del empaquetado está permitido, pero el plugin cerrado puede tener sus propias condiciones no detalladas.
- El tamaño en disco (29,5 GB) y la tabla n-gram de 12,8 GB pueden ser problemáticos en discos pequeños o Macs de 16 GB si no se usa el tier T0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante T2: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T2
- Variante T0: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T0
- Variante calibrada: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T1
- Plugin MLX-Serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Análisis VirusTotal del plugin v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
