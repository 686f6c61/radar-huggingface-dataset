# poralis/Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-bolt

## Resumen

`poralis/Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-bolt` es un backup de pesos convertidos de Nemotron-3.5-Bolt-74B-A9B-24GB, un modelo de lenguaje de tipo Mixture-of-Experts latente (latent MoE) de NVIDIA con 74.000 millones de parametros totales y 9.000 millones activos, acompanado del drafter LiLiCorr de decodificacion especulativa. La publicacion la realiza el usuario `poralis` y no es un lanzamiento oficial de NVIDIA: se trata de una conversion de los checkpoints originales al formato propietario `.bolt` de un motor de inferencia C++/HIP personalizado para GPUs AMD gfx1151 (RDNA3.5).

El problema que resuelve esta publicacion es el despliegue de un modelo de 74B con cuantizacion mixta (IQ2_XXS, Q8_0, NVFP4 y BF16) en un entorno de 24 GB de VRAM sobre hardware AMD, empaquetando modelo objetivo y drafter especulativo en un unico fichero. Los pesos no se recuantizan: los bloques se copian bit a bit al layout del motor, con los expertos enrutados apilados en una matriz por proyeccion y el parametro `A_log` de Mamba-2 almacenado como `A = -exp(A_log)` en fp32.

Es relevante porque documenta un caso real de portabilidad de pesos cuantizados a un runtime no estandar, pero conviene subrayar que estos ficheros no son safetensors ni GGUF y no cargan en transformers, vLLM ni llama.cpp. Para uso general debe recurrirse a los repositorios de origen de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent MoE con capas Mamba-2 (hibrida); torre de vision separada |
| Parametros totales | 74B (segun el identificador del modelo) |
| Parametros activos | 9B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, Q8_0, NVFP4, BF16 (bloques copiados sin recuantizar); torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (license: other, license_name: openmdw-1.1) |
| Formato de pesos | `.bolt` (motor C++/HIP propietario); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un Mixture-of-Experts latente combinado con capas Mamba-2, segun las etiquetas `latent-moe` y `mamba2` del repositorio. El checkpoint original distribuye los expertos enrutados en cuantizaciones mixtas (IQ2_XXS, Q8_0, NVFP4 y BF16) y la conversion a `.bolt` apila los expertos enrutados en una unica matriz por proyeccion para adaptarse al layout de ejecucion del motor. El parametro `A_log` de las capas Mamba-2 se transforma a `A = -exp(A_log)` en fp32. El modelo incluye una torre de vision y un proyector, empaquetados en un fichero independiente (`bolt-vision.bolt`) en bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO. La innovacion tecnica destacable en esta publicacion es la integracion del drafter LiLiCorr de decodificacion especulativa en el mismo fichero que el modelo objetivo, lo que permite ejecutar decodificacion especulativa contra el modelo de 74B sin cargar un checkpoint adicional. El drafter procede del repositorio `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr` (commit `abd478065678ee83a93821c4b3f512da24e4cecb`) y el modelo objetivo del commit `c6cc2e8ffa353403213d6b9b18aaf8eb684d705a`.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del checkpoint base Nemotron-3.5-Bolt, aunque no se detallan en la model card de esta conversion.
- Procesamiento de vision: el repositorio incluye una torre de vision y un proyector en `bolt-vision.bolt`, lo que indica soporte multimodal en el modelo de origen.
- Decodificacion especulativa: el drafter LiLiCorr va empaquetado en el mismo fichero `.bolt`, lo que habilita aceleracion de la generacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en el repositorio.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPUs AMD gfx1151: el fichero `.bolt` esta disenado para un motor C++/HIP que ejecuta el modelo de 74B (9B activos) en un entorno de 24 GB de VRAM, aprovechando la cuantizacion mixta IQ2_XXS/NVFP4 y la decodificacion especulativa con LiLiCorr.
- Experimentacion con decodificacion especulativa: al incluir el drafter en el mismo fichero, permite medir la ganancia de throughput de LiLiCorr frente a la decodificacion autoregresiva estandar en el motor propietario.
- Evaluacion de portabilidad de pesos cuantizados: sirve como referencia para desarrolladores que quieran convertir checkpoints con bloques IQ2_XXS, Q8_0, NVFP4 y BF16 a un layout de runtime propio sin recuantizar.
- Despliegue multimodal en un unico nodo: la separacion entre `bolt-24gb-lilicorr.bolt` (modelo + drafter) y `bolt-vision.bolt` (torre de vision + proyector) permite cargar la parte de vision solo cuando se necesita, ahorrando memoria en cargas solo-texto.
- Reproducibilidad de conversiones: el repositorio incluye `SHA256SUMS`, `upstream/` con las model cards originales y `bolt-hf/` con tokenizer, chat template y configs sin modificar, lo que facilita verificar que la conversion no altero los pesos.
- Integracion en pipelines de investigacion sobre arquitecturas hibridas Mamba-2 + MoE: el checkpoint permite estudiar el comportamiento de un modelo de 74B con 9B activos y capas de estado en un runtime de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el identificador del modelo indica un objetivo de 24 GB (`74B-A9B-24GB`), coherente con el tamano del repositorio (25,1 GB) y con la cuantizacion mixta IQ2_XXS/NVFP4/Q8_0/BF16. La torre de vision en bf16 se carga aparte desde `bolt-vision.bolt`.
- GPU recomendadas: el motor esta compilado para gfx1151 (AMD RDNA3.5, por ejemplo Strix Halo / Ryzen AI Max+ 395). No hay informacion sobre soporte en NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el sentido de que el objetivo declarado son 24 GB de VRAM en hardware AMD gfx1151; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente el motor C++/HIP propietario del autor. No carga en transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `poralis/Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-bolt` | 74B totales / 9B activos | no disponible | `.bolt` (motor C++/HIP) | OpenMDW-1.1 | Hugging Face, 0 descargas |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB` | 74B totales / 9B activos | no disponible | safetensors (repositorio de origen) | OpenMDW-1.1 | Hugging Face, repositorio oficial |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr` | 74B totales / 9B activos + drafter | no disponible | safetensors (repositorio de origen) | OpenMDW-1.1 | Hugging Face, repositorio oficial |

La diferencia practica entre esta publicacion y los dos repositorios de NVIDIA es el formato y el runtime: los originales son checkpoints estandar cargables en stacks convencionales, mientras que esta conversion solo funciona en el motor `.bolt` del autor. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Incompatibilidad de formato: los ficheros `.bolt` no son safetensors ni GGUF y no se pueden cargar en transformers, vLLM ni llama.cpp. Para uso general hay que acudir a los repositorios de NVIDIA.
- No es un lanzamiento oficial de NVIDIA: la conversion la publica el usuario `poralis` y la model card lo indica explicitamente.
- Dependencia de hardware concreto: el motor esta compilado para gfx1151 (AMD), por lo que no es portable a GPUs NVIDIA sin recompilar o reescribir el runtime.
- Ruta del tokenizer: el motor localiza el tokenizer mediante rutas de origen grabadas en la cabecera `.bolt`; tras restaurar el repositorio en otra ubicacion hay que apuntarlo a `bolt-hf/` con `--hf-dir`.
- Idiomas y contexto no declarados: no hay informacion sobre cobertura linguistica ni longitud de contexto, lo que impide evaluar su idoneidad para tareas multilingues o de contexto largo.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado evaluaciones de seguridad ni de sesgo para esta conversion.
- Restricciones de licencia: OpenMDW-1.1; deben revisarse los terminos del acuerdo antes de cualquier uso comercial, y las model cards originales en `upstream/` conservan los avisos de NVIDIA.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de uso en produccion.
- Fecha de creacion futura en los metadatos (2026-12-21), lo que conviene verificar antes de confiar en la trazabilidad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poralis/Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-bolt
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB
- Drafter LiLiCorr (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr
- Licencia OpenMDW-1.1: https://huggingface.co/poralis/Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-bolt/blob/main/LICENSE
