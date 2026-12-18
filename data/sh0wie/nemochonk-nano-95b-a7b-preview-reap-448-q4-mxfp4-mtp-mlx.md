# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX es una version podada y cuantizada para Apple Silicon (formato MLX) del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario sh0wie. El autor aplica poda estructural de expertos mediante el metodo REAP, reteniendo los 448 expertos mas salientes de los 512 originales en cada una de las 28 capas MoE del tronco y en la capa MTP nativa, con un tronco denso cuantizado a 4 bits afines (`group_size=64`) y los expertos supervivientes en MXFP4 sin modificar.

El resultado reduce el tamano de descarga a 43,17 GiB, un 11,8 % menos que la version Q4-MXFP4 sin podar (49,0 GiB) y un 27,8 % menos que el modelo BF16 original (59,8 GiB), manteniendo un 92,24 % de acuerdo top-1 con el modelo de 512 expertos y una divergencia KL de 0,0424 sobre muestras de codigo reservadas. El objetivo es hacer viable la inferencia local de un MoE de gran tamano en Macs de 64 GB de memoria unificada, con unos 46,0 GB de pico de VRAM y margen para contexto largo.

Es relevante porque demuestra que la poda selectiva de expertos en modelos MoE densos en activacion (casi los 512 expertos se activan en cada capa) permite recortar peso con perdida de calidad acotada, algo que la poda aleatoria no consigue al mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE en el tronco + capa MTP nativa), poda REAP, cuantizacion MLX |
| Parametros totales | 95B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (segun nombre del modelo, A7B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine en tronco denso (`group_size=64`), MXFP4 nativo en expertos; formato MLX |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | MLX safetensors (libreria `mlx`), 43,17 GiB de descarga |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 28 capas MoE en el tronco mas una capa MTP (multi-token prediction) nativa, con 512 expertos por capa originalmente. Esta version aplica poda estructural REAP sobre `gate.weight`, `router_biases` y `switch_mlp.w1/w2.{weight,scales}` en las 28 capas del tronco y en la capa MTP, conservando los 448 expertos de mayor saliencia en orden ascendente de ID original y actualizando `moe.num_experts = 448` en `config.json`. La saliencia se calculo como `S[l, e] = mean(router_weight * ||expert_output||_2)` sobre 105.980 tokens (aproximadamente 1M de activaciones de experto enrutadas por capa) con prompts de codigo y generales.

El tronco denso se cuantiza a 4 bits afines con `group_size=64`, mientras que los expertos supervivientes conservan sus pesos MXFP4 originales byte a byte. El autor reporta que el modelo base activa practicamente los 512 expertos en cada capa (511-512/512 alcanzados), lo que explica que la poda degrade la calidad de forma mas rapida que en MoEs mas dispersos: la curva de calidad cae de 92,24 % de acuerdo top-1 con 448 expertos a 79,45 % con 288, y la poda aleatoria a 288 expertos solo alcanza el 74,75 %.

## Capacidades

- Generacion de texto en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y generacion de codigo, evaluado por el autor con sondas de codigo reservadas.
- Prediccion multi-token (MTP) nativa, conservada en la capa MTP podada.
- Inferencia optimizada para Apple Silicon mediante MLX.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: con 43,17 GiB de pesos y unos 46,0 GB de pico de VRAM, cabe en Macs de 64 GB con unos 18 GB de margen para contexto largo y conversaciones multi-turno de programacion.
- Generacion de codigo en pipelines de desarrollo: el modelo conserva el 92,24 % de acuerdo top-1 con el original en muestras de codigo reservadas, lo que lo hace adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Procesamiento multilingue en local: cubre diez idiomas, util para traduccion, resumen y atencion al cliente en organizaciones que no pueden enviar datos a la nube.
- Investigacion sobre poda de MoE: la escalera completa de poda REAP (de 512 a 192 expertos) publicada por el autor sirve como referencia para estudiar el compromiso entre tamano y calidad en MoEs densos en activacion.
- Despliegue en estaciones de trabajo Apple Silicon: al estar en formato MLX, se integra en flujos de inferencia nativos de macOS sin necesidad de GPU dedicada.
- Evaluacion comparativa de cuantizacion: el modelo permite medir el impacto de combinar tronco 4-bit affine con expertos MXFP4 frente al modelo BF16 de 59,8 GiB.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo sin podar (512 expertos) sobre muestras de codigo reservadas:

| Build | Expertos | Tamano | Acuerdo top-1 | Divergencia KL | Sondas de codigo (4) |
|---|---:|---:|---:|---:|---|
| stock-512 | 512/512 | 49,0 GiB | 100,00 % | 0,0000 | 4/4 |
| REAP-448 (este) | 448/512 | 43,2 GiB | 92,24 % | 0,0424 | - |
| REAP-384 | 384/512 | 37,4 GiB | 87,09 % | 0,1188 | 3/4 |
| REAP-320 | 320/512 | 31,6 GiB | 83,21 % | 0,2170 | 2/4 |
| REAP-288 | 288/512 | 28,7 GiB | 79,45 % | 0,3141 | 1/4 |
| REAP-256 | 256/512 | 25,9 GiB | 75,13 % | 0,4789 | - |
| REAP-192 | 192/512 | 20,1 GiB | 62,09 % | 1,0264 | - |
| random-288 | 288/512 | 28,7 GiB | 74,75 % | 0,4184 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM pico estimada: unos 46,0 GB para la version REAP-448, segun el autor.
- Macs de 64 GB de memoria unificada: encaje comodo con unos 18 GB de margen para contexto largo.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: libreria `mlx` y el ecosistema `omlx` mencionado en las etiquetas; vLLM, llama.cpp, Ollama o TGI no estan indicados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (REAP-448, MLX) | 95B totales / 7B activos (sin verificar) | no disponible | 92,24 % acuerdo top-1 vs stock-512 | mistral-5-ecosystem-open-weight-license | MLX, 43,17 GiB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock Q4-MXFP4) | 95B totales / 7B activos | no disponible | 100 % (referencia) | mistral-5-ecosystem-open-weight-license | MLX, 49,0 GiB |
| REAP-384 del mismo autor | 95B totales / 7B activos | no disponible | 87,09 % acuerdo top-1, 3/4 sondas de codigo | mistral-5-ecosystem-open-weight-license | MLX, 37,4 GiB |
| REAP-320 del mismo autor | 95B totales / 7B activos | no disponible | 83,21 % acuerdo top-1, 2/4 sondas de codigo | mistral-5-ecosystem-open-weight-license | MLX, 31,6 GiB |

Otros modelos comparables de la misma categoria: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La poda introduce perdida de calidad medible: 7,76 puntos porcentuales de acuerdo top-1 y divergencia KL de 0,0424 frente al modelo sin podar; el autor no publica sondas de codigo para este build.
- El modelo base activa casi todos los expertos en cada capa, por lo que la poda adicional degrada la calidad rapidamente (a 320 expertos las sondas de codigo bajan a 2/4).
- El recuento de parametros (95B totales, 7B activos) procede del nombre del modelo y no esta verificado.
- No hay datos publicados de longitud de contexto, tool calling, agentes ni capacidades multimodales.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar LICENSE.md antes de cualquier uso comercial.
- Formato MLX exclusivo para Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin conversion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio del modelo
