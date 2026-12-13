# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB es una cuantizacion extrema del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) publicada por el usuario shinmegamiboson. El checkpoint empaqueta los pesos del modelo base en un formato de streaming desde disco que mantiene en RAM solo 4,59 GB de pesos calientes (capas densas, cabeza de salida, routers y 1.956 expertos enrutados mas solicitados) y deja los 8.284 expertos restantes en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes que se leen bajo demanda con `os.pread`.

El objetivo es ejecutar un MoE de 35B en hardware de consumo muy limitado: smartphones con 12 GB de RAM y portatiles con 8-16 GB, manteniendo un pico de memoria de 5,30 GB y un uso de disco de 17,5 GB. La cuantizacion se construye sobre los pesos verificados de LookAtMyQuant v4 (14,0 GB) e incorpora tres modos de router conmutables (`stock`, `balanced`, `fast`) que intercambian precision por reduccion de lecturas de disco.

La relevancia actual radica en que demuestra una via practica para servir modelos de razonamiento de gran tamano en dispositivos sin GPU dedicada, con un 85,07% de media en el benchmark interno de razonamiento largo `xhigh` (1.419 completaciones, limite de 128.000 tokens) en modo `stock`, practicamente identico al modelo de 16 bits sin cuantizar (99,75% de retencion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 128.000 tokens (limite usado en el benchmark `xhigh`) |
| Tipos de cuantizacion | LookAtMyQuant v4 (formato propietario); split en caliente/frio con lecturas alineadas a 4.096 bytes; tabla n-gram v2 comprimida de 6,88 GB; opcion `--full-table` de 40,96 GB en 16 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`steering.safetensors`) mas ficheros binarios `layer_XX_cold.bin`; requiere la libreria `lookatmyquant >= 0.6.2` |
| Tamano del repositorio | 22,1 GB |
| Pico de RAM | 5,30 GB (4,59 GB pesos calientes + 256 MB cache LRU de expertos frios + ~0,45 GB KV cache y overhead) |
| Uso de disco | 17,5 GB (9,57 GB en expertos frios) |
| Librerias compatibles | MLX (Apple Silicon), CUDA (NVIDIA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B. Esta cuantizacion no modifica el entrenamiento del modelo original: parte de los pesos verificados de LookAtMyQuant v4 (14,0 GB) y aplica un esquema de particionado en caliente/frio. Los componentes que permanecen residentes son las capas densas, la cabeza de salida, los routers conmutables y los 1.956 expertos mas solicitados; los 8.284 expertos restantes residen en disco y se cargan mediante una cache LRU de 256 MB.

La innovacion tecnica principal es el streaming de pesos desde disco con `os.pread` para la tabla n-gram de capa 1 (6,88 GB) y el embedding de tokens de entrada (1,02 GB en BF16), ambos con 0 MB de RAM residente en `lookatmyquant >= 0.6.2`. Ademas, el checkpoint incluye tres modos de router en `steering.safetensors` que permiten ajustar la tasa de aciertos de cache y el volumen de lecturas de disco por token. El modo `fast` reduce las lecturas reales 1,81 veces (79,0 MB/token) frente a `stock` (144,7 MB/token). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con soporte de cadenas de razonamiento largas (hasta 128.000 tokens en el benchmark `xhigh`).
- Razonamiento matematico de competicion: 95,33% en AIME 2025 en modo `stock`.
- Razonamiento cientifico de nivel graduate: 87,88% en GPQA Diamond en modo `stock`.
- Generacion de codigo: 72,00% en LiveCodeBench v6 en modo `stock`.
- Vision multimodal opcional mediante el repositorio compartido `Qwen4-35B-A3B-LookAtMyQuant-vision`, con tiers de precision `2.5bpw` (139,6 MB), `4.0bpw`, `5.5bpw` y `bf16`; se activa con `--image <ruta-o-url>`.
- Decodificacion especulativa nativa (Multi-Token Prediction, MTP) opcional con `--mtp` en `lookatmyquant >= 0.7.0`, con 3,054 tokens por paso de verificacion y muestreo greedy y por temperatura sin perdida.
- Modos de router conmutables (`stock`, `balanced`, `fast`) que permiten ajustar el equilibrio entre precision y velocidad de decodificacion.
- Soporte de function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Razonamiento matematico en dispositivos moviles: el modelo resuelve problemas de nivel AIME (95,33%) con un pico de 5,30 GB de RAM, adecuado para telefonos de 12 GB que ejecutan inferencia local sin conexion.
- Asistente de codigo en portatiles de 8-16 GB: con 72,00% en LiveCodeBench v6 y streaming desde disco, permite autocompletado y explicacion de codigo en equipos sin GPU dedicada.
- Analisis de graficos e imagenes en local: mediante `--image` y el tier de vision `2.5bpw` (139,6 MB), se pueden consultar capturas, diagramas o charts sin enviar datos a la nube.
- Razonamiento cientifico asistido en entornos con recursos limitados: 87,88% en GPQA Diamond permite usar el modelo como apoyo en preguntas de nivel graduate en estaciones de trabajo modestas.
- Despliegue en Apple Silicon: en un M5 Max alcanza 10,3-12,8 tokens/s con 4,94-4,95 GB de memoria Metal, suficiente para interaccion conversacional en tiempo real.
- Servicio en GPU de gama alta con VRAM limitada: en una H100 el checkpoint ocupa 5,19-5,20 GB de VRAM, lo que permite multiplexar varias instancias o combinarlo con otros servicios en la misma GPU.
- Prototipado de agentes de razonamiento largo: el limite de 128.000 tokens y el modo `stock` bit-exacto con el checkpoint de 14,0 GB permiten validar pipelines de razonamiento extendido antes de escalar a pesos sin cuantizar.

## Benchmarks y rendimiento

Resultados del benchmark interno `GSQ-RCO-eval` en modo `xhigh` (1.419 completaciones, limite de 128.000 tokens):

| Router Mode | Aciertos RAM+LRU (%) | Lectura fria por token (MB) | KL de pensamiento (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` (por defecto) | 62,9 | 144,7 | 0,0128 | 95,33 | 87,88 | 72,00 | **85,07** |
| `balanced` | 68,7 | 121,8 | 0,0372 | — | — | — | — |
| `fast` | 80,1 | 79,0 | 0,0386 | 92,67 | 86,53 | 68,76 | **82,65** |

Comparativa de cuantizaciones citada en la model card:

| Cuantizacion | Tamano | Media 3 tareas (%) |
|---|---:|---:|
| Esta (LookAtMyQuant 5.3-17.5GB, `stock`) | 17,5 GB disco / 5,30 GB RAM | 85,07 |
| Esta (LookAtMyQuant 5.3-17.5GB, `fast`) | 17,5 GB disco / 5,30 GB RAM | 82,65 |
| ISTA-DASLab IQ2_S | 11,88 GB | 82,25 |
| Unsloth UD-IQ2_XXS | 11,88 GB | 79,12 |

Memoria y velocidad medidas:

| Hardware | Router Mode | Memoria activa (GB) | Pico de memoria (GB) | Carga en caliente (s) | Decodificacion (tok/s) |
|---|---|---:|---:|---:|---:|
| Apple M5 Max (MLX) | `stock` | 4,45 | 4,94 Metal (5,33 RSS) | 1,61 | 10,3 |
| Apple M5 Max (MLX) | `balanced` | 4,45 | 4,92 Metal | 1,04 | 10,9 |
| Apple M5 Max (MLX) | `fast` | 4,45 | 4,95 Metal | 0,99 | 12,8 |
| NVIDIA H100 (CUDA) | `stock` | — | 5,19 VRAM | — | 3,4 |
| NVIDIA H100 (CUDA) | `balanced` | — | 5,19 VRAM | — | 3,5 |
| NVIDIA H100 (CUDA) | `fast` | — | 5,20 VRAM | — | 3,7 |

## Requisitos de hardware

- Pico de RAM estimado: 5,30 GB (4,59 GB pesos calientes + 256 MB cache LRU + ~0,45 GB KV cache y overhead).
- Espacio en disco requerido: 17,5 GB para el checkpoint; el repositorio completo ocupa 22,1 GB.
- GPU recomendadas: NVIDIA H100 (5,19-5,20 GB VRAM, 3,4-3,7 tok/s); Apple Silicon M5 Max (4,94-4,95 GB Metal, 10,3-12,8 tok/s).
- Cabe en GPU de consumo: si, con 5,30 GB de pico es compatible con tarjetas de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) y con telefonos de 12 GB de RAM y portatiles de 8-16 GB.
- Opciones de despliegue: libreria `lookatmyquant >= 0.6.2` con backends MLX (Apple Silicon) y CUDA (NVIDIA); MTP opcional requiere `lookatmyquant >= 0.7.0`; vision opcional mediante el repositorio compartido de vision.
- Latencia y throughput: 10,3-12,8 tok/s en M5 Max; 3,4-3,7 tok/s en H100 (limitado por el streaming desde disco, no por computo).
- Lecturas de disco por token: 144,7 MB en `stock`, 121,8 MB en `balanced`, 79,0 MB en `fast`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| Este (Qwen4-35B-A3B LookAtMyQuant 5.3-17.5GB) | 35B totales / 3B activos | 128K | LookAtMyQuant v4 split | 17,5 GB disco / 5,30 GB RAM | no disponible | 85,07% (media 3 tareas, `stock`) |
| ISTA-DASLab IQ2_S (Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | IQ2_S | 11,88 GB | no disponible | 82,25% (media 3 tareas) |
| Unsloth UD-IQ2_XXS (Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | UD-IQ2_XXS | 11,88 GB | no disponible | 79,12% (media 3 tareas) |
| LookAtMyQuant v4 14.0GB (mismo autor) | 35B totales / 3B activos | 128K | LookAtMyQuant v4 | 14,0 GB | no disponible | 85,07% (bit-exacto con `stock`) |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- Requiere la libreria propietaria `lookatmyquant >= 0.6.2`; no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa.
- El rendimiento depende criticamente de la velocidad de disco: en H100 la decodificacion cae a 3,4-3,7 tok/s por el streaming, muy por debajo de lo esperable en computo puro.
- El modo `fast` reduce precision (82,65% frente a 85,07%) y aumenta la divergencia KL respecto al modelo de 16 bits (0,0386 frente a 0,0128 nats/tok).
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe verificarse con el modelo base Qwen4-35B-A3B antes de produccion.
- La decodificacion especulativa MTP esta desactivada por defecto para no romper el limite estricto de RAM; activarla requiere `lookatmyquant >= 0.7.0` y anade 373,6 MB.
- La vision es opcional y depende de un repositorio separado; el tier por defecto `2.5bpw` puede degradar la calidad frente a `bf16`.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- El checkpoint es una cuantizacion de terceros, no oficial de Qwen; la verificacion bit-exacta solo se declara frente al LookAtMyQuant v4 de 14,0 GB, no frente al modelo original de 16 bits (99,75% de retencion declarada).

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint LookAtMyQuant v4 14.0GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Variante con tabla completa 16-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable
- Companion MTP: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Repositorio de vision: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio de la libreria: https://github.com/ShinMegamiBoson/lookatmyquant
