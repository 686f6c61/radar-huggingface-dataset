# Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-3B-Tenstorrent-Tensix es una exportación cuantizada del modelo base Nanbeige/Nanbeige4.3-3B, realizada por Xylolabs, orientada específicamente al hardware Tensix de Tenstorrent (aceleradores Blackhole y Wormhole). El repositorio distribuye pesos en formato de bloques BFP8 y BFP4 empaquetados en "tiles", pensados para ejecutarse mediante el runtime `tensix-runner` sobre dispositivos Tenstorrent, no sobre GPUs convencionales.

El modelo resuelve el problema de desplegar un LLM de 3.000 millones de parámetros en hardware de inferencia de bajo consumo energético y sin dependencia de CUDA. La relevancia actual radica en que Tenstorrent está posicionando sus chips como alternativa abierta (RISC-V + Tensix) a NVIDIA en inferencia, y este repositorio proporciona una vía concreta de ejecución de un modelo conversacional de 3B con cuantización de 8 y 4 bits específica para esa arquitectura.

La ficha se centra en la variante cuantizada; los datos de arquitectura, entrenamiento y licencia del modelo base provienen de la información disponible del repositorio y de la model card del upstream, sin que se hayan publicado detalles adicionales en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con decoder "looped" (`num_loops=2`), según la model card; detalles del modelo base no disponibles |
| Parametros totales | Aproximadamente 3.000 millones (derivado del nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8-packed (5,406 GB) y BFP4-packed (4,316 GB); formatos de bloque Tensix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); no compatible con llama.cpp/vLLM estándar |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer decoder de aproximadamente 3B parámetros. La model card de esta exportación menciona explícitamente un "decoder looped" con `num_loops=2`, lo que sugiere que el modelo reutiliza bloques del decoder en dos pasadas, una técnica de compartición de pesos que reduce el número de parámetros efectivos manteniendo capacidad de representación. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica de esta variante no está en el entrenamiento sino en el formato de despliegue: Xylolabs ha cuantizado los pesos a BFP8 y BFP4 (bloques de punto flotante con exponente compartido, nativos de la arquitectura Tensix) y los ha empaquetado en tiles que el runtime `tensix-runner` puede cargar directamente en los núcleos Tensix. La cuantización se ha validado con métricas de divergencia KL frente al modelo en precisión original: BFP8 alcanza un KL medio de 0,006692 con un 97,1% de acuerdo top-1, mientras que BFP4 sube a un KL medio de 0,110068 con un 85,3% de acuerdo top-1.

## Capacidades

- Generación de texto conversacional en inglés (idiomas adicionales no confirmados).
- Razonamiento y respuesta a preguntas de formato abierto (se reportan resultados de "Answers" 24/33 + 6/7 en BFP8 y 27/33 + 6/7 en BFP4 en el benchmark interno del autor).
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c, Wormhole) mediante `tensix-runner`.
- Soporte de decodificación con trazado (`--trace`) y kernels personalizados (`--kernels`).
- Soporte de tensor parallelism (TP2 y TP4) para escalar en varios chips.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un modelo conversacional de 3B en placas Blackhole p300c o Wormhole sin GPU NVIDIA, aprovechando el consumo energético medido (78,1 W en 1 chip para BFP4, 1,11 J/token).
- Prototipado de aplicaciones de chat en entornos de borde con presupuesto energético ajustado: el modelo BFP4 cabe en 4,3 GB y ofrece 67 tokens/s en un solo chip con 78 W, adecuado para asistentes locales en dispositivos con alimentación limitada.
- Evaluación de la madurez del ecosistema Tenstorrent: investigadores que necesiten medir el rendimiento real de `tensix-runner` con un modelo conocido y comparar BFP4 frente a BFP8 en términos de KL y throughput.
- Servicio de generación de texto en clústeres multi-chip: con TP4 en BFP4 se alcanzan 6.373 tokens/s en prefill (pp512) y 104,9 tokens/s en decode, útil para servir peticiones concurrentes en un rack Tenstorrent.
- Generación de código y respuestas técnicas en pipelines internos donde no se requiere el estado del arte: el modelo base de 3B es suficiente para autocompletado y resúmenes, y la variante BFP8 conserva un 97,1% de acuerdo top-1 con el original.
- Investigación en cuantización de bloques: el repositorio publica métricas de KL por capa y por tamaño de archivo (`accuracy-by-size.csv`), lo que permite estudiar el compromiso entre precisión y huella de memoria en formatos BFP.
- Benchmarking de hardware: las tablas de `pp512`, `tg128` y potencia en vatios permiten comparar configuraciones de 1, 2 y 4 chips y justificar decisiones de compra o dimensionamiento.

## Benchmarks y rendimiento

Métricas de fidelidad frente al modelo original (model card del autor):

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| BFP8-packed | 5,406 GB | 0,008688 | 97,10% | 0,003542 | 97,91% | 0,007847 | 97,07% | 0,006692 | 24/33 + 6/7 |
| BFP4-packed | 4,316 GB | 0,130402 | 85,30% | 0,072286 | 89,56% | 0,127517 | 85,68% | 0,110068 | 27/33 + 6/7 |

Rendimiento en Blackhole p300c (batch 1, `ttnn 0.83.0`, media de 3 ejecuciones):

| Folder | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | W | J/tok | Greedy-32 | Min layer PCC |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| bfp4-packed | 1 | 3.297 | 67,1 | 56,7 | 78,1 | 1,11 | 32/32 | 0,99999 |
| bfp4-packed | 2 (TP2) | 3.934 | 86,8 | 70,5 | 140,5 | 1,35 | 31+1/32 | 0,99999 |
| bfp4-packed | 4 (TP4) | 6.373 | 104,9 | 89,3 | 229,0 | 1,99 | 30+2/32 | 0,99999 |
| bfp8-packed | 1 | 2.813 | 54,2 | 47,5 | 76,9 | 1,38 | 31+1/32 | 0,99998 |
| bfp8-packed | 2 (TP2) | 4.717 | 85,2 | 73,1 | 140,4 | 1,59 | 32/32 | 0,99999 |
| bfp8-packed | 4 (TP4) | 4.477 | 87,8 | 77,1 | 233,0 | 2,34 | 32/32 | 0,99999 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para memoria de aceleradores Tenstorrent, no para GPUs con VRAM convencional. El tamaño en disco es 5,406 GB (BFP8) y 4,316 GB (BFP4).
- GPU recomendadas: ninguna GPU NVIDIA/AMD; el runtime es específico de Tensix. No es ejecutable con llama.cpp, vLLM, TGI ni Ollama en su formato actual.
- Hardware objetivo: Tenstorrent Blackhole p300c (medido) y, presumiblemente, Wormhole (mencionado en la nota de marcas); no se aportan mediciones para Wormhole.
- Configuraciones medidas: 1 chip, 2 chips (TP2) y 4 chips (TP4), con consumos de 78,1 W a 233,0 W según configuración.
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`), con soporte de `--trace` y `--kernels`.
- Latencia y throughput: 67,1 tok/s (BFP4, 1 chip) hasta 104,9 tok/s (BFP4, 4 chips) en decode; 3.297–6.373 tok/s en prefill pp512. Eficiencia de 1,11 a 2,34 J/token.
- Formatos alternativos del mismo autor para otras plataformas: GGUF, NVFP4 y MLX 8/6/4-bit, disponibles en repositorios separados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Tenstorrent-Tensix (BFP8/BFP4) | ~3B | No disponible | Tenstorrent Tensix | Apache-2.0 | Hugging Face (Xylolabs) |
| Nanbeige4.3-3B (original) | ~3B | No disponible | GPU/CPU estándar | Apache-2.0 | Hugging Face (Nanbeige) |
| Xylolabs Nanbeige4.3-3B-GGUF | ~3B | No disponible | CPU/GPU vía llama.cpp | Apache-2.0 | Hugging Face (Xylolabs) |
| Xylolabs Nanbeige4.3-3B-NVFP4 | ~3B | No disponible | GPU NVIDIA (FP4) | Apache-2.0 | Hugging Face (Xylolabs) |
| Xylolabs Nanbeige4.3-3B-MLX 4/6/8-bit | ~3B | No disponible | Apple Silicon | Apache-2.0 | Hugging Face (Xylolabs) |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks estándar que permitan contrastar con otros modelos de 3B de la competencia.

## Limitaciones y advertencias

- El formato de pesos es propietario de la arquitectura Tensix; no es portable a GPUs convencionales ni a runtimes estándar como llama.cpp, vLLM u Ollama.
- La cuantización BFP4 introduce una degradación notable: KL medio de 0,110 frente a 0,0067 en BFP8, y acuerdo top-1 del 85,3% frente al 97,1%. Para tareas sensibles a la precisión conviene BFP8.
- En TP4 con BFP4 el benchmark "Greedy-32" baja a 30+2/32, lo que indica divergencia en algunas generaciones respecto al modelo original.
- No se documentan sesgos, idiomas soportados ni longitud de contexto en la información disponible; deben consultarse en la model card del modelo base.
- Riesgo de alucinación inherente a un modelo de 3B; no hay datos publicados de evaluación en tareas de razonamiento o código.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada.
- No se han publicado mediciones en Wormhole ni en configuraciones distintas de Blackhole p300c.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Detalles de benchmark (referenciados en la model card): BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio.
