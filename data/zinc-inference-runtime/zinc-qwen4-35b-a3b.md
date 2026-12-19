# Zinc-Inference-Runtime/Zinc-Qwen4-35B-A3B

## Resumen

Zinc-Qwen4-35B-A3B es un paquete de inferencia publicado por Zinc-Inference-Runtime que empaqueta el modelo MoE Qwen4-35B-A3B (35.000 millones de parametros totales, unos 3.000 millones activos por token) en el formato propietario ZIR de Zinc. El modelo base es OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una derivada abliterated de Qwen/Qwen4-35B-A3B en la que se ha eliminado la direccion de activaciones responsable de los rechazos, de modo que rechaza muchas menos peticiones que el original.

La propuesta tecnica es un reparto hibrido entre GPU y RAM del sistema: el tronco de atencion reside en la VRAM de una GPU NVIDIA consumer de 8 GB o mas, mientras que los expertos MoE permanecen en la memoria del sistema y las filas PLE se leen de disco bajo demanda. De este modo se puede ejecutar un modelo de 35B en hardware de consumo con velocidades de decodificacion de en torno a 66-69 tokens por segundo.

Es relevante porque demuestra una via practica para servir modelos MoE grandes en un unico equipo de escritorio, pero con una contrapartida importante: los pesos estan en formato ZIR y solo Zinc puede cargarlos; llama.cpp, vLLM y transformers no son compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con tronco de atencion y filas PLE |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | No disponible de forma explicita; los benchmarks se miden con prompts de 2.048 y 8.192 tokens |
| Tipos de cuantizacion | Expertos cuantizados; filas PLE en q8g32 (variante default) o q4g32 (variante lite); tronco y embeddings en 3,2 GiB |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ZIR (formato propietario de Zinc); no compatible con GGUF ni safetensors estandar |
| Variantes | `default` (39,09 GiB, 45 shards) y `lite` (28,72 GiB, 34 shards) |
| Repositorio | 53,7 GB, 57 shards unicos compartidos entre variantes |
| Firma | `manifest.json` firmado con Ed25519; verificacion SHA-256 por shard |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de 35B parametros totales con aproximadamente 3B activos por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original Qwen4-35B-A3B y no se reproducen en esta ficha. Lo que si se documenta es la cadena de derivacion: Qwen/Qwen4-35B-A3B -> OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (abliterated, revision `f0e908ccd78b6138c1282bf95c45c3750c72a148`) -> Zinc-Qwen4-35B-A3B (cuantizado y empaquetado en ZIR).

La innovacion principal no esta en el modelo sino en el runtime Zinc: separa el tronco de atencion (en VRAM) de los expertos (en RAM del sistema) y de las filas PLE (leidas de disco a demanda). El paquete incluye ademas una cabeza de borrador MTP (1,60 GiB) para decodificacion especulativa y un modulo de vision opcional (0,83 GiB) que solo esta presente en la variante `default`. La cuantizacion de los expertos se evalua contra logits BF16 con divergencia KL media: 0,0346 (codigo), 0,0185 (matematicas) y 0,1263 (prosa) en `default`, frente a 0,0373 / 0,0192 / 0,1271 del checkpoint fuente cargado directamente.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y soporte de decodificacion especulativa mediante la cabeza MTP incluida.
- Razonamiento y generacion de codigo, con acuerdo top-1 frente a BF16 del 95-97% en codigo y matematicas.
- Capacidad de vision en la variante `default` (modulo de vision de 0,83 GiB); ausente en `lite`.
- Comportamiento abliterated: el modelo rechaza muchas menos peticiones que el Qwen4-35B-A3B original, lo que afecta tanto a casos legitimos como a peticiones sensibles.
- Servido local mediante `zn chat`, `zn gen` y `zn serve`, con prompt lookup activado por defecto (acelera texto repetitivo como ediciones de codigo).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso ni capacidades multilingues en la informacion disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo: con 66-69 tok/s de decodificacion en una RTX 3070 Ti y prompt lookup activado por defecto en `zn gen`, el modelo es adecuado para edicion iterativa de codigo donde las respuestas son repetitivas y se benefician del lookup.
- Procesamiento de documentos largos en local: los benchmarks muestran 66,9 tok/s de decodificacion tras un prompt de 8.192 tokens y 2.719 tok/s de prefill, lo que permite analizar documentos extensos sin salir del equipo.
- Laboratorio de investigacion sobre alineacion y rechazos: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin direccion de rechazo, comparando respuestas frente al Qwen4-35B-A3B original.
- Prototipado de pipelines de vision-lenguaje: la variante `default` incluye modulo de vision, util para tareas de descripcion de imagenes o extraccion de informacion de capturas en un entorno local.
- Despliegue en equipos con RAM limitada: la variante `lite` (28,72 GiB, PLE en q4g32, sin vision) ha ejecutado bajo un limite duro de 14 GB de memoria, lo que la hace viable en portatiles o estaciones modestas.
- Inferencia offline con requisitos de privacidad: al ejecutarse integramente en local con verificacion criptografica de shards (Ed25519 + SHA-256), encaja en escenarios donde los datos no pueden salir del equipo.
- Evaluacion comparativa de cuantizacion: las metricas de divergencia KL contra BF16 permiten usar el paquete como caso de estudio de cuantizacion de expertos MoE.

## Benchmarks y rendimiento

Rendimiento medido con Zinc 1.0 en una RTX 3070 Ti (8 GB), Ryzen 7 9700X, 32 GB DDR5 y NVMe, con `zn bench model --long 8192 --decode 128 --repeats 3`:

| Metrica | `default` | `lite` |
|---|---|---|
| Decodificacion tras prompt corto | 69,4 tok/s | 68,1 tok/s |
| Decodificacion tras prompt de 8.192 tokens | 66,9 tok/s | 66,6 tok/s |
| Prefill, prompt de 8.192 tokens | 2.719 tok/s | 2.669 tok/s |
| Time to first token, prompt de 8.192 tokens | 3,0 s | 3,1 s |
| Prefill, prompt de 2.048 tokens | 2.171 tok/s | no disponible |
| Decodificacion tras prompt de 2.048 tokens | 66,3 tok/s | no disponible |

Calidad (divergencia KL media frente a logits BF16, 511 posiciones por texto; menor es mejor):

| Fuente | Codigo | Matematicas | Prosa |
|---|---|---|---|
| Checkpoint fuente cargado directamente | 0,0373 | 0,0192 | 0,1271 |
| Paquete `default` | 0,0346 | 0,0185 | 0,1263 |
| Paquete `lite` | 0,0370 | 0,0193 | 0,1293 |

Acuerdo top-1 con BF16: 95-97% en codigo y matematicas, 83-84% en prosa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con compute capability 6.1 o superior (GTX 10-series en adelante) y 8 GB de VRAM o mas.
- CPU x86-64 con AVX2; AVX-512 con VNNI y GFNI (Zen 4/5, Ice Lake o posterior) acelera la ejecucion de expertos.
- RAM del sistema: la regla conservadora de `zn pull` es expertos + mitad de filas PLE + 4 GiB, lo que da 27,2 GiB o mas para `default`; por debajo se elige `lite`. En ejecucion real el consumo es menor: `lite` ha funcionado bajo un limite duro de 14 GB.
- Disco: 29-39 GiB para el paquete; el repositorio completo ocupa 53,7 GB por los shards compartidos.
- Sistema operativo: Linux (validado); Windows tiene binarios pero CUDA no esta validado; macOS en Apple Silicon es preview con expertos en CPU y backend Metal desactivado por defecto.
- Despliegue: exclusivamente mediante el runtime Zinc (`zn pull`, `zn chat`, `zn gen`, `zn serve`). No es compatible con vLLM, llama.cpp, Ollama ni transformers.
- Latencia y throughput: ver tabla de benchmarks (3,0 s de TTFT y 66,9 tok/s de decodificacion tras 8.192 tokens en RTX 3070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Zinc-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible (medido hasta 8.192) | ZIR | Apache-2.0 | Solo Zinc |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Estandar (transformers, etc.) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | Estandar |

La comparativa se limita a la cadena de derivacion porque no se dispone de datos de otros modelos MoE de tamano equivalente en la informacion proporcionada. La diferencia clave frente a los dos modelos de la cadena es el formato y el runtime: Zinc-Qwen4-35B-A3B solo se ejecuta con Zinc, mientras que los originales usan formatos estandar.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos en formato ZIR solo los carga Zinc; llama.cpp, vLLM y transformers no pueden leerlos. Esto impide integrar el modelo en stacks habituales de produccion.
- Modelo abliterated: se ha eliminado la direccion de activaciones que produce rechazos, por lo que el modelo rechaza mucho menos que el original y puede responder a peticiones sensibles. La model card pide uso responsable.
- Riesgo de alucinacion: no hay datos de evaluacion de factualidad; el acuerdo top-1 con BF16 cae al 83-84% en prosa, lo que indica mayor deriva en texto generativo libre.
- Idiomas: no se documenta la lista de idiomas soportados.
- Contexto: no se especifica la longitud maxima de contexto; los benchmarks solo cubren hasta 8.192 tokens.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base abliterated y el runtime Zinc anaden condiciones propias que conviene revisar antes de produccion.
- Plataforma: CUDA en Windows no esta validado y macOS es preview con Metal desactivado; el soporte real es Linux.
- Version: la model card anuncia una v1.1 proxima; la ficha corresponde a v1.0.
- El indice `variants.json` no esta firmado; solo los manifiestos lo estan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zinc-Inference-Runtime/Zinc-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Zinc: https://github.com/bybrooklyn/Zinc
- Script de instalacion (Linux/macOS): https://raw.githubusercontent.com/bybrooklyn/Zinc/main/install.sh
- Script de instalacion (Windows): https://raw.githubusercontent.com/bybrooklyn/Zinc/main/install.ps1
- Grafica de velocidad: https://huggingface.co/Zinc-Inference-Runtime/Zinc-Qwen4-35B-A3B/resolve/main/assets/decode.png
- Grafica de calidad: https://huggingface.co/Zinc-Inference-Runtime/Zinc-Qwen4-35B-A3B/resolve/main/assets/quality.png
- Clave publica de firma (Ed25519): `fbf6db6a11e49e5a76cf499b516c13a909f5d6ca7299b43f58744a85e5536ebf`
