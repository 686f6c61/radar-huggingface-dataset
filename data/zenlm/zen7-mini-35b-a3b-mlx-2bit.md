# zenlm/zen7-mini-35b-a3b-mlx-2bit

## Resumen

Zen 7 Mini 35B-A3B MLX 2-bit Mixed es una cuantización mixta ultraligera para Apple Silicon, publicada por zenlm el 12 de diciembre de 2026, derivada del modelo base `zenlm/zen7-35b-a3b`. Emplea un esquema de 3,363 bits por peso que combina expertos enrutados en 2 bits con capas densas de alineación `L24..39` en 8 bits y atención/experto compartido en 4 bits, lo que reduce el peso a 23,38 GB con un repositorio de 48,5 GB (incluye múltiples variantes y ficheros).

La arquitectura es un Mixture-of-Experts de 35 000 millones de parámetros totales y 3 000 millones activos por token, con 40 capas, 256 expertos enrutados con enrutamiento top-8 más un experto compartido, atención híbrida full/linear con Hyper-Connections, tabla PLE n-gram FP8 en la capa 1, codificador de visión, cabeza de predicción multi-token y pesos de bucle de recurrencia embebidos. La model card declara una arquitectura con soporte de contexto de 1 millón de tokens.

Su relevancia práctica es que permite ejecutar un MoE de 35B en Macs de 32 GB de memoria unificada mediante la librería MLX de Apple, con decodificación especulativa DFlash-2 activada por defecto y una caché KV cuantizada de polaridad que reduce el pie de memoria a 5,31 GiB en 4 bits o 3,59 GiB en 3 bits para 1 048 576 tokens. La cuantización es de tipo QAT (entrenamiento consciente de cuantización, concretamente KL-QAT según las etiquetas del repositorio).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida full/linear y Hyper-Connections (40 capas, 256 expertos enrutados top-8 + experto compartido) |
| Parámetros totales | 35 000 millones (según nombre del modelo y model card) |
| Parámetros activos | 3 000 millones (aprox., esquema A3B) |
| Longitud de contexto | 1 048 576 tokens (arquitectura; caché KV reducida con cuantización de polaridad) |
| Tipos de cuantización | MLX cuantización mixta 2 bits (3,363 bits por peso: expertos enrutados 2 bits, capas densas `L24..39` 8 bits, atención y experto compartido 4 bits); base entrenada con KL-QAT |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors sobre librería MLX (nomenclatura `model-00001-of-00011.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de 40 capas con 256 expertos enrutados y enrutamiento top-8 más un experto compartido, sobre una atención híbrida que alterna atención completa y atención lineal, con Hyper-Connections para mejorar el flujo residual entre capas. Incluye además una tabla PLE (n-gram table) en FP8 en la capa 1, un codificador de visión, una cabeza de predicción multi-token para decodificación especulativa y pesos embebidos para bucles de recurrencia de 1 a 9 pasos sobre una arquitectura declarada de 1 M de tokens de contexto.

La cuantización está integrada en el entrenamiento (KL-QAT, según las etiquetas del repositorio) y se aplica por bloques con precisión distinta según el tipo de peso: 2 bits en los expertos enrutados, 8 bits en las capas densas de alineación `L24..39` y 4 bits en atención y experto compartido. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base; sí menciona de forma indirecta una sobrecapa PLE OSS de 7 098 cubos de 3-gramas esparcidos sobre 863 repositorios de código abierto Hanzo/Lux/Zoo en variantes específicas (Coder y Cyber), que no forma parte de este modelo mini.

## Capacidades

- Generación de texto conversacional en inglés con contexto de hasta 1 M de tokens a nivel arquitectónico.
- Razonamiento matemático y de conocimiento general evaluado en bancos MMLU, ARC-Challenge, GSM8K y HumanEval.
- Generación de código y resolución de tareas de programación en benchmarks como HumanEval, LiveCodeBench v6 y SWE-bench Verified.
- Modo de razonamiento explícito (thinking) con parámetro `reasoning_effort` ajustable.
- Capacidad declarada de visión mediante codificador de visión embebido en la arquitectura.
- Predicción multi-token y decodificación especulativa DFlash-2 activada por defecto en `hanzo-engine v1.7.114`.
- Soporte para llamadas a herramientas (tool calling) según la model card y las pruebas combinadas reportadas.
- Integración con servidores MCP según las etiquetas del repositorio.
- Bucles de recurrencia de 1 a 9 pasos sobre los mismos pesos para razonamiento iterativo.

## Casos de uso

- Desarrollo local en Mac de 32 GB: el modelo cabe en memoria unificada con pesos de 23,38 GB y caché KV reducida, lo que permite ejecutar un MoE de 35B en un portátil Apple Silicon sin servidor dedicado.
- Asistentes conversacionales de largo alcance: con contexto declarado de 1 048 576 tokens y caché de polaridad de 3,59–5,31 GiB, se pueden mantener sesiones extensas con historial completo en local.
- Generación de código asistida en el editor: el rendimiento reportado de 91,5 % en HumanEval en la variante de referencia y 45 % en un subconjunto de SWE-bench Verified permite tareas de autocompletado, refactor y parches pequeños desde el propio equipo del desarrollador.
- Automatización de agentes con tool calling: la model card menciona soporte MCP y pruebas de 9/9 llamadas a herramientas correctas en variantes hermanas, útil en pipelines de agentes locales que invocan herramientas del sistema.
- Prototipado de razonamiento matemático y científico: los resultados de AIME 2025 (66,7 %) y GPQA Diamond (76,3 % en la variante 4-bit) lo hacen apto para resolutores de problemas con razonamiento activado en entornos de investigación sin GPU de datacenter.
- Evaluación y anotación de texto en inglés: su licencia Apache 2.0 permite integrarlo en flujos de etiquetado, resumen y generación de datos sintéticos sin restricciones comerciales.
- Análisis multimodal básico: el codificador de visión declarado permite experimentar con tareas de imagen y texto en local, aunque la model card no detalla benchmarks de visión.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base `v20261215-nullspace-v2f-r3` y a variantes de 4 y 8 bits, no específicamente a esta cuantización MLX 2-bit. La model card no incluye mediciones propias para la variante 2-bit; los datos siguientes son del modelo base y deben interpretarse como cota superior de referencia.

Suite de paridad de 1 214 preguntas (thinking OFF, temp=0,0, greedy):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1 214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, casi BF16) | 82,2 % (411) | 94,7 % (284) | 96,4 % (241) | 91,5 % (150) | 89,5 % (1 086) |
| Zen7-35B-A3B (MLX 4-bit) | 77,8 % (389) | 95,3 % (286) | 95,2 % (238) | 90,2 % (148) | 87,4 % (1 061) |
| Qwen4-35B-A3B-Unbound (BF16, referencia) | 71,4 % | 94,0 % | 96,4 % | 91,5 % | 84,8 % (1 030) |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69,0 % | 93,0 % | 96,4 % | 91,5 % | 83,6 % (1 015) |

Benchmarks externos de frontera (thinking ON, reasoning_effort=high, temp=0,0, 1 pase):

| Benchmark | Cobertura | Modelo probado | Resultado | Desglose |
|---|---|---:|---:|---|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3 % (151/198) | Estricto 75,8 % (150/198) |
| AIME 2025 | 30/30 | zen7 (v2f-r3) | 66,7 % (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | slice de 30 problemas, 2025-01..04 | Zen7-35B-A3B-mlx-4bit | 46,7 % (14/30) | Fácil 7/9, Medio 4/7, Difícil 3/14 |
| SWE-bench Verified | slice de 20 casos Python verificados | zen7 (v2f-r3) | 45,0 % (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

Pruebas combinadas de código y tool calling reportadas en la model card: `zen7-mini` con cuantización MIXED-v2 obtiene 15/16 (93,8 %) en la tarea `merge_intervals`; el conjunto `zen7`/`zen7-coder`/`zen7-cyber` suma 27/27 en código y 9/9 en tool calls, con 0/36 de contaminación neutra. No hay valores desglosados para la cuantización 2-bit de este repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23,38 GB de pesos para esta variante MLX 2-bit (3,363 bits por peso). El repositorio completo ocupa 48,5 GB pero contiene múltiples ficheros y variantes.
- Máquina objetivo declarada: Macs de 32 GB de memoria unificada con Apple Silicon, único entorno soportado por la librería MLX de este repositorio.
- GPU recomendadas: Apple Silicon M-series con 32 GB o más. La model card menciona además despliegue en NVIDIA Blackwell `sm_121a`/`sm_120a`, AMD ROCm `gfx1151` (Strix Halo) e Intel Xe2/Xe3 Vulkan mediante `hanzo-engine v1.7.114`, aunque esas plataformas usan otras cuantizaciones y no este fichero MLX 2-bit.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 32 GB; en GPUs NVIDIA de consumo no aplica esta variante por estar en formato MLX.
- Opciones de despliegue: MLX (librería nativa de Apple), `hanzo-engine v1.7.114` con `hanzo model run zen7`. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI para este fichero concreto.
- Latencia y throughput: la model card reporta para el stack `hanzo-engine` una restauración de página fría de 9,33 ms en Metal para 1 M de tokens y 232,7 GB/s de ancho de banda sostenido en NVIDIA DGX Spark GB10 (no aplicable a esta variante MLX). No se publican cifras de tokens por segundo específicas para esta cuantización 2-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7 Mini 35B-A3B MLX 2-bit (este) | 35B totales / 3B activos | 1 M | Sin cifras propias; base a 8 bits: 89,5 % en suite de 1 214 | Apache 2.0 | Hugging Face, 304 descargas |
| Zen7-35B-A3B MLX 4-bit | 35B / 3B | 1 M | 87,4 % en la misma suite | Apache 2.0 | Hugging Face |
| Zen7-35B-A3B MLX 8-bit | 35B / 3B | 1 M | 89,5 % en la misma suite | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B | no disponible en la información | 84,8 % en la misma suite | no disponible | referencia citada en la model card |

## Limitaciones y advertencias

- Sólo inglés: la model card declara `language: en`, por lo que no hay garantía de calidad en castellano ni en otros idiomas.
- La cuantización a 2 bits de los expertos enrutados degrada la precisión frente a las variantes 4 y 8 bits. La model card no publica benchmarks específicos de esta variante 2-bit, sólo de la versión 4-bit y de la 8-bit; en el gate de código, `zen7-mini` obtiene 15/16 frente a 16/16 de las otras variantes.
- Riesgo de alucinación habitual en modelos conversacionales; la model card reporta 0/803 de respuestas vacías y 0/803 de contaminación corporativa en `Propaganda_Eval` para la variante 8-bit con thinking activado, sin datos equivalentes para 2-bit.
- El contexto de 1 M de tokens es una capacidad arquitectónica declarada; el uso real depende de la caché KV cuantizada y del motor de inferencia (`hanzo-engine`), no de MLX estándar.
- Licencia Apache 2.0: uso comercial permitido sin restricciones adicionales conocidas, siempre que se mantenga el aviso de licencia y las atribuciones.
- El repositorio ocupa 48,5 GB y contiene varios ficheros; hay que seleccionar el `model-00001-of-00011.safetensors` correspondiente a esta variante para descargar sólo los 23,38 GB de pesos.
- Dependencia de Apple Silicon: no se puede usar en GPUs NVIDIA o AMD con esta variante MLX; para esas plataformas hay que recurrir a otras cuantizaciones del mismo modelo base.
- La model card no documenta sesgos sociales, de género ni culturales específicos del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Repositorio de modelos del autor: https://huggingface.co/zenlm
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del modelo en el sitio del autor: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalación del motor: https://hanzo.sh
