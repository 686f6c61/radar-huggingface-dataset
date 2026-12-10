# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB es una cuantizacion extrema del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos) publicada por el usuario shinmegamiboson dentro de su familia de experimentos LookAtMyQuant. El checkpoint empaqueta los pesos en un formato de streaming desde disco que permite ejecutar el modelo con un pico de RAM de aproximadamente 3,5 GB y un consumo en flash de 17,1 GB, pensado para caber en un smartphone de 8 GB o en un portatil de memoria limitada. La innovacion central no es una cuantizacion tradicional de pesos, sino una particion entre pesos residentes en memoria y expertos "frios" que se leen bajo demanda desde ficheros alineados a 4.096 bytes mediante `os.pread`.

El modelo se apoya en la libreria propia `lookatmyquant` (version minima 0.6.2) y ofrece dos backends: MLX para Apple Silicon y CUDA para NVIDIA. Incorpora tres modos de router conmutables (`stock`, `balanced` y `fast`) que equilibran precision frente a velocidad de decodificacion. Segun la model card, el modo `stock` alcanza un 83,50% de media en un benchmark interno de razonamiento largo de 1.419 completaciones, mientras que el modo `fast` reduce las lecturas de disco en frio 2,56 veces a costa de bajar al 71,99% de media.

Es relevante ahora porque demuestra una via practica para llevar un modelo de 35B con capacidades de razonamiento a hardware de consumo extremo, aunque sea a costa de velocidades de decodificacion muy bajas (9,8 tokens/s en un Apple M5 Max y 2,4 tokens/s en una H100) y de una dependencia fuerte de un runtime no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (el benchmark usa un limite de 128K) |
| Tipos de cuantizacion | Empaquetado propietario LookAtMyQuant v3 con pesos calientes residentes, 9.596 expertos frios en disco y tabla n-gram comprimida de 6,88 GB (variante de tabla completa de 40,96 GB disponible) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (`steering.safetensors`) mas ficheros binarios `layer_XX_cold.bin`; runtime `lookatmyquant` (MLX y CUDA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta ficha no ha recibido informacion sobre el dataset de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni las innovaciones de atencion del modelo original, por lo que esos datos deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

La aportacion de esta publicacion es el esquema de empaquetado LookAtMyQuant v3, que divide el modelo en tres capas: pesos calientes residentes en memoria (capas densas, cabeza de salida, routers y 644 expertos enrutados mas solicitados, 2,79 GB), una cache LRU de 256 MB para expertos frios y los 9.596 expertos restantes almacenados en disco (9,20 GB). Ademas, tanto el embedding de tokens de 1,02 GB en BF16 como la tabla n-gram de nivel 1 de 6,88 GB se transmiten desde disco con `os.pread` sin ocupar RAM. El checkpoint incluye tres routers conmutables en `steering.safetensors` que permiten cambiar el equilibrio entre precision y velocidad sin recargar el modelo.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, heredados del modelo base Qwen4-35B-A3B.
- Razonamiento matematico: el modo `stock` reporta un 95,33% en AIME 2025 y el modo `fast` un 85,00%.
- Razonamiento cientifico de nivel avanzado: 86,03% en GPQA Diamond (modo `stock`) y 70,20% (modo `fast`).
- Generacion de codigo: 69,14% en LiveCodeBench v6 (modo `stock`) y 60,76% (modo `fast`).
- Modo de razonamiento largo (`xhigh`) con hasta 128K de contexto en las evaluaciones.
- Conmutacion en caliente de router (`stock`, `balanced`, `fast`) para ajustar el compromiso precision/velocidad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (`en`).
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en smartphone de gama alta: el checkpoint cabe en un dispositivo con 8 GB de RAM y 17,1 GB de almacenamiento libre, permitiendo ejecutar un modelo de 35B en movilidad con el modo `fast` a cambio de menor precision en razonamiento.
- Asistente de razonamiento matematico offline en portatil: con el modo `stock` y 3,5 GB de pico de RAM, se puede resolver problemas tipo AIME (95,33%) sin conexion a red ni GPU dedicada.
- Prototipado de agentes de codigo en estaciones de trabajo con poca VRAM: el modo `stock` mantiene un 69,14% en LiveCodeBench v6 usando solo 3,28 GB de VRAM en una H100, lo que permite reservar el resto de la GPU para otros servicios.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia para investigadores que comparan esquemas de streaming de expertos frente a cuantizaciones clasicas como IQ2_S (11,88 GB) o UD-Q2_K_XL (16,16 GB).
- Servicio de razonamiento cientifico de bajo coste en CUDA: con 3,28 GB de VRAM en una H100 se puede desplegar un endpoint de GPQA Diamond (86,03%) a 2,4 tokens/s, adecuado para tareas asincronas por lotes.
- Demostracion educativa de arquitecturas MoE con expertos fuera de memoria: el esquema de cache LRU y lectura `os.pread` sirve para ilustrar tecnicas de gestion de memoria en modelos grandes.
- Despliegue en Mac con Apple Silicon como estacion de trabajo unica: el modo `balanced` ofrece 11,1 tokens/s con 3,13 GB de pico de Metal, suficiente para tareas interactivas de razonamiento moderado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `GSQ-RCO-eval` `xhigh` (1.419 completaciones, limite de 128K):

| Router | Acierto RAM+LRU (%) | Lectura fria por token (MB) | KL de pensamiento (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` | 38,9 | 195,4 | 0,0176 | 95,33 | 86,03 | 69,14 | 83,50 |
| `balanced` | 60,5 | 128,0 | 0,0400 | no disponible | no disponible | no disponible | no disponible |
| `fast` | 76,4 | 78,1 | 0,0470 | 85,00 | 70,20 | 60,76 | 71,99 |

Memoria y velocidad medidas por el autor:

| Hardware | Router | Memoria activa (GB) | Pico (GB) | Carga en caliente (s) | Decodificacion (tok/s) |
|---|---|---:|---:|---:|---:|
| Apple M5 Max (MLX) | `stock` | 2,39 | 3,08 Metal (3,25 RSS) | 1,48 | 9,8 |
| Apple M5 Max (MLX) | `balanced` | 2,39 | 3,13 Metal (3,34 RSS) | 1,09 | 11,1 |
| Apple M5 Max (MLX) | `fast` | 2,39 | 3,10 Metal (3,34 RSS) | 1,00 | 13,2 |
| NVIDIA H100 (CUDA) | `stock` | no disponible | 3,28 VRAM | 3,31 | 2,4 |
| NVIDIA H100 (CUDA) | `balanced` | no disponible | 3,28 VRAM | no disponible | 2,8 |
| NVIDIA H100 (CUDA) | `fast` | no disponible | 3,28 VRAM | no disponible | 3,4 |

## Requisitos de hardware

- RAM pico: aproximadamente 3,5 GB (2,79 GB de pesos calientes, 256 MB de cache LRU y unos 0,45 GB de cache KV y overhead de runtime).
- Almacenamiento: 17,1 GB de flash para el checkpoint; existe una variante con tabla completa de 40,96 GB en disco y 51,2 GB de repo.
- GPU recomendadas: Apple Silicon con MLX (medido en M5 Max) y NVIDIA con CUDA (medido en H100). No se han publicado mediciones en RTX 4090, A100 ni otras GPU de consumo.
- Cabe en GPU de consumo: si, segun el autor, en equipos con 8 GB de memoria (smartphone o portatil), aunque no se aportan mediciones en tarjetas graficas de consumo.
- Opciones de despliegue: exclusivamente mediante la libreria `lookatmyquant >= 0.6.2` (instalacion desde el repositorio de GitHub del autor, con extras `[cuda]` para NVIDIA). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 9,8-13,2 tokens/s en Apple M5 Max y 2,4-3,4 tokens/s en H100, dependiendo del modo de router.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAM/VRAM en ejecucion | AIME 2025 | GPQA Diamond | LiveCodeBench v6 | Licencia |
|---|---|---|---|---|---|---|---|
| Este checkpoint (`stock`) | 35B totales / 3B activos | no disponible | 3,08 GB pico (Metal) | 95,33% | 86,03% | 69,14% | no disponible |
| ISTA-DASLab IQ2_S | no disponible | no disponible | 11,88 GB | no disponible | no disponible | no disponible | no disponible |
| Unsloth UD-Q2_K_XL | no disponible | no disponible | 16,16 GB | no disponible | no disponible | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card afirma que el modo `stock` supera a IQ2_S y UD-Q2_K_XL en el benchmark interno `xhigh`, pero no se aportan cifras de esos competidores para verificar la comparacion mas alla del consumo de memoria.

## Limitaciones y advertencias

- Dependencia total de la libreria `lookatmyquant` (version >= 0.6.2): no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks estandar de produccion.
- Rendimiento muy bajo en H100 (2,4-3,4 tokens/s), inferior al de un Apple M5 Max, lo que sugiere que el cuello de botella esta en las lecturas de disco y no en el computo.
- Precision degradada en el modo `fast`: la media cae del 83,50% al 71,99% y GPQA Diamond baja 15,83 puntos porcentuales respecto a `stock`.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Riesgo de alucinacion inherente al modelo base; no se aportan evaluaciones especificas de factualidad.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- El benchmark `GSQ-RCO-eval` es interno del autor, no un estandar reconocido, lo que dificulta la comparacion directa con otras publicaciones.
- El modelo base Qwen4-35B-A3B no esta verificado en esta ficha; los datos de arquitectura y entrenamiento deben contrastarse con su model card oficial.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Variante de 11,8 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB
- Variante con tabla completa de 51,2 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la libreria lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
