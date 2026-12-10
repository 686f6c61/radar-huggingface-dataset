# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB es una cuantizacion extrema del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parametros totales con 3.000 millones activos por token) publicada por el usuario shinmegamiboson bajo el ecosistema de herramientas LookAtMyQuant. El checkpoint empaqueta los pesos en un formato de streaming desde disco que permite ejecutar el modelo con un pico de 5,3 GB de RAM y 17,5 GB de almacenamiento flash, orientado a telefonos de 12 GB y portatiles de 8-16 GB.

La innovacion principal es la division del checkpoint en pesos calientes residentes en memoria (capas densas, cabeza de salida, routers y los 1.956 expertos enrutados mas solicitados, 4,59 GB) y expertos frios almacenados en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes que se leen bajo demanda mediante `os.pread`. Incluye tres modos de router conmutables (`stock`, `balanced`, `fast`) que intercambian tasa de acierto de cache por velocidad de decodificacion.

El modelo es relevante porque demuestra que un MoE de 35B puede ejecutarse en hardware de consumo con calidad cercana al original: el modo `stock` alcanza un 85,07% de media en el benchmark propio GSQ-RCO-eval, descrito como bit-exacto respecto a la cuantizacion de 14,0 GB y un 99,75% del modelo BF16 sin tocar. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible (el benchmark usa `max_tokens=128.000`) |
| Tipos de cuantizacion | LookAtMyQuant v4 (checkpoint empaquetado de 17,5 GB en flash; pesos calientes 4,59 GB; expertos frios 9,57 GB; tabla n-gram de 6,88 GB; embedding BF16 de 1,02 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`steering.safetensors`) mas ficheros binarios `layer_XX_cold.bin`; libreria `trellis` / `lookatmyquant` |
| Tamano del repo | 22,1 GB |
| Hardware objetivo | telefonos de 12 GB, portatiles de 8-16 GB |
| Runtime | Apple Silicon MLX y NVIDIA CUDA |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de 3B. La cuantizacion LookAtMyQuant v4 reorganiza el checkpoint en tres niveles: pesos calientes siempre residentes (capas densas, cabeza de salida, routers conmutables y 1.956 expertos enrutados de mayor uso, 4,59 GB), una cache LRU de 256 MB para expertos frios, y los 8.284 expertos restantes en ficheros `layer_XX_cold.bin` de 9,57 GB leidos desde disco con `os.pread` alineado a 4.096 bytes.

El checkpoint incluye tres routers conmutables empaquetados en `steering.safetensors`. El modo `stock` reproduce fielmente el comportamiento del modelo base; `balanced` y `fast` modifican la politica de enrutamiento para priorizar aciertos de cache y reducir lecturas de disco. Ademas, tanto el embedding de tokens BF16 (1,02 GB) como la tabla n-gram v2 de capa 1 (6,88 GB) se transmiten desde disco con `os.pread` sin ocupar RAM en `lookatmyquant >= 0.6.2`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Razonamiento matematico avanzado: el modo `stock` obtiene 95,33% en AIME 2025 segun el benchmark del autor.
- Razonamiento cientifico de nivel graduado: 87,88% en GPQA Diamond (modo `stock`).
- Generacion de codigo: 72,00% en LiveCodeBench v6 (modo `stock`).
- Modo de razonamiento largo ("thinking"): el benchmark se ejecuta con `max_tokens=128.000`, lo que sugiere soporte de cadenas de razonamiento extensas.
- Tres modos de router conmutables en tiempo de ejecucion (`stock`, `balanced`, `fast`) que permiten ajustar el equilibrio velocidad/calidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun los metadatos.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia en telefonos de gama alta: con 5,3 GB de pico de RAM y 17,5 GB en flash, el modelo cabe en dispositivos de 12 GB, permitiendo asistentes conversacionales locales sin conexion y con privacidad total de los datos.
- Portatiles de consumo sin GPU dedicada: en equipos de 8-16 GB el modo `fast` reduce las lecturas de disco a 79 MB/token y alcanza 12,8 tokens/s en Apple M5 Max, suficiente para asistentes de escritura y resumen en local.
- Razonamiento matematico asistido en entornos educativos: con 95,33% en AIME 2025, puede resolver problemas de competicion paso a paso mostrando la cadena de razonamiento, util para tutoria interactiva.
- Analisis de codigo en entornos con recursos limitados: el 72% en LiveCodeBench v6 permite revision de codigo, generacion de tests y explicacion de fragmentos en portatiles de desarrollo sin GPU.
- Investigacion sobre cuantizacion y MoE: el checkpoint sirve como banco de pruebas para estudiar el impacto de la politica de enrutamiento (comparando `stock`, `balanced` y `fast`) en la calidad y el throughput.
- Despliegue en servidores con GPU de gama media: en NVIDIA H100 el modelo ocupa 5,19 GB de VRAM con 3,4-3,7 tokens/s, permitiendo servir multiples instancias por GPU o ejecutarlo junto a otros servicios.
- Evaluacion de tecnicas de streaming de pesos desde disco: util para investigar arquitecturas de inferencia que separan pesos calientes y frios en escenarios de memoria restringida.

## Benchmarks y rendimiento

Benchmark GSQ-RCO-eval (`xhigh`, 1.419 completaciones, limite de 128K tokens), segun datos del autor:

| Modo de router | Acierto RAM+LRU (%) | Lectura fria por token (MB) | KL de thinking (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` (por defecto) | 62,9 | 144,7 | 0,0128 | 95,33 | 87,88 | 72,00 | 85,07 |
| `balanced` | 68,7 | 121,8 | 0,0372 | — | — | — | — |
| `fast` | 80,1 | 79,0 | 0,0386 | 92,67 | 86,53 | 68,76 | 82,65 |

Comparativa de memoria y velocidad medidas por el autor:

| Hardware | Modo | Memoria activa (GB) | Pico (GB) | Carga en caliente (s) | Decodificacion (tok/s) |
|---|---|---:|---:|---:|---:|
| Apple M5 Max (MLX) | `stock` | 4,45 | 4,94 Metal (5,33 RSS) | 1,61 | 10,3 |
| Apple M5 Max (MLX) | `balanced` | 4,45 | 4,92 Metal | 1,04 | 10,9 |
| Apple M5 Max (MLX) | `fast` | 4,45 | 4,95 Metal | 0,99 | 12,8 |
| NVIDIA H100 (CUDA) | `stock` | — | 5,19 VRAM | — | 3,4 |
| NVIDIA H100 (CUDA) | `balanced` | — | 5,19 VRAM | — | 3,5 |
| NVIDIA H100 (CUDA) | `fast` | — | 5,20 VRAM | — | 3,7 |

El autor compara ademas con otras cuantizaciones: ISTA-DASLab `IQ2_S` (11,88 GB) obtiene 82,25% y Unsloth `UD-IQ2_XXS` (11,88 GB) obtiene 79,12% en la misma media de tres tareas, frente al 82,65% del modo `fast` con menos de la mitad de memoria.

## Requisitos de hardware

- VRAM/RAM de inferencia: pico de 5,30 GB de RAM (4,59 GB de pesos calientes + 256 MB de cache LRU + ~0,45 GB de KV cache y overhead) en Apple Silicon; 5,19-5,20 GB de VRAM en NVIDIA CUDA.
- Almacenamiento: 17,5 GB en flash para el checkpoint empaquetado (22,1 GB el repo completo).
- GPU recomendadas: Apple M5 Max (10,3-12,8 tok/s), NVIDIA H100 (3,4-3,7 tok/s). No se han publicado mediciones en otras GPU.
- GPU de consumo: no hay datos medidos en RTX 4090, RTX 3090 u otras tarjetas de consumo; el diseno apunta a telefonos de 12 GB y portatiles de 8-16 GB, pero no se confirma compatibilidad con GPU consumer.
- Opciones de despliegue: exclusivamente mediante la herramienta `lookatmyquant >= 0.6.2` (soporta MLX en Apple Silicon y CUDA en NVIDIA). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,3-12,8 tokens/s en Apple M5 Max; 3,4-3,7 tokens/s en NVIDIA H100. El modo `fast` reduce las lecturas de disco 1,81 veces respecto a `stock`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de inferencia | Calidad (media 3 tareas) | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB (`fast`) | 35B totales / 3B activos | no disponible | 5,3 GB RAM / 5,2 GB VRAM | 82,65% | no disponible | lookatmyquant / safetensors + bin |
| ISTA-DASLab `IQ2_S` (Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | 11,88 GB | 82,25% | no disponible | GGUF |
| Unsloth `UD-IQ2_XXS` (Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | 11,88 GB | 79,12% | no disponible | GGUF |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | ~70 GB | 100% (referencia) | no disponible | safetensors |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Solo soporta ingles segun los metadatos del repositorio; no se declaran capacidades multilingues.
- Dependencia total de la herramienta `lookatmyquant >= 0.6.2`: no es compatible con runtimes estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita su integracion en pipelines existentes.
- El rendimiento depende criticamente de la velocidad del almacenamiento: las lecturas de disco por token son de 79-145 MB, por lo que discos lentos degradaran severamente el throughput.
- El modo `fast` sacrifica calidad (82,65% frente a 85,07%) a cambio de velocidad; el modo `balanced` no publica resultados en AIME, GPQA ni LiveCodeBench.
- Los benchmarks son un benchmark propio del autor (GSQ-RCO-eval) y no se han validado de forma independiente.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No hay informacion sobre tool calling ni soporte de agentes, lo que limita su uso en flujos automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- Variante de 14,0 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Variante con tabla completa (51,6 GB): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
