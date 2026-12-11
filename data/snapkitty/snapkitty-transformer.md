# Snapkitty/snapkitty-transformer

## Resumen

SnapKitty Transformer 8B es un modelo de lenguaje presentado por el autor Snapkitty como un transformer de 8.000 millones de parametros con arquitectura Mixture-of-Experts (8 expertos, enrutamiento top-4), atencion con ventana deslizante y RoPE con escalado YaRN. El modelo se distribuye acompanado de kernels CUDA y Triton propios para FlashAttention (Ampere sm_80+ y Hopper) y para cuantizacion MXFP4, ademas de una implementacion de referencia de la arquitectura bajo el directorio `gpt_oss/`. La model card lo describe como un producto corporativo "soberano" cuyo uso comercial requiere una clave de nodo propietaria.

La relevancia de esta ficha es limitada y conviene ser explicito: el repositorio de Hugging Face no contiene pesos publicados, no declara pipeline ni idiomas soportados, acumula cero descargas y cero likes, y la model card esta truncada en la seccion de entrenamiento (el bloque YAML de configuracion se corta en `learning_rate: 3e`). No se han publicado resultados de benchmarks ni evaluaciones independientes. Los datos de arquitectura y datos de preentrenamiento provienen exclusivamente de la model card del autor y no han sido verificados de forma externa.

El modelo se posiciona para cargas de trabajo de codigo y razonamiento con contexto muy largo (hasta 204.800 tokens), pero su licencia Business Source License 1.1 con requisito de clave comercial lo aleja de los modelos abiertos convencionales. Cualquier evaluacion practica deberia tratar la informacion disponible como declarativa y no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE (8 expertos, top-4), atencion con sliding window, attention sinks y YaRN RoPE |
| Parametros totales | 8B (segun el autor) |
| Parametros activos | no disponible (top-4 de 8 expertos, pero no se declara el reparto exacto de parametros) |
| Longitud de contexto | 204.800 tokens (ventana deslizante de 65.536; 2.048 attention sinks) |
| Tipos de cuantizacion | MXFP4 (E2M1 con escalas por bloque), FP16, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Business Source License 1.1 (BSL-1.1), con componente AGPL-3.0 en el repositorio; uso comercial sujeto a "Sovereign Node Key" |
| Formato de pesos | no disponible (la model card menciona `snapkitty-8b-weights.pt`, un checkpoint PyTorch, pero no se publica en el repositorio) |

Otros parametros declarados: `dim` 8.192, 128 cabezas de atencion, 16 cabezas KV (GQA), dimension de cabeza 64, 128 capas, vocabulario de 256.000 tokens, `expert_intermediate_dim` 2.048, factor YaRN 32x.

## Arquitectura y entrenamiento

La arquitectura descrita es un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU y capa MoE de 8 expertos con enrutamiento top-4. La atencion combina ventana deslizante de 65.536 tokens con attention sinks (2.048) y RoPE extendido mediante YaRN con factor 32x para alcanzar los 204.800 tokens de contexto. El repositorio incluye kernels CUDA de FlashAttention con `cp.async`, `mma.sync.aligned.m16n8k16` (Tensor Cores), softmax online y doble buffering, ademas de una variante para Hopper con TMA, FP8 y cluster MMA, y una implementacion Triton de referencia con ventana deslizante y sinks. Tambien se incluye un kernel Triton de MoE fusionado con MXFP4, top-4 y SwiGLU.

Segun la model card, el preentrenamiento habria utilizado 2 billones (2T) de tokens: 500B de codigo (Python, Rust, CUDA, Solidity), 300B academicos (arXiv, libros de texto) y 1,2T de web filtrada y deduplicada. La configuracion de entrenamiento declara `batch_size` de 2.048 y una tasa de aprendizaje que queda truncada en el texto disponible (`3e`), por lo que no puede confirmarse. No se documentan fases de RLHF, DPO o ajuste por instrucciones, ni innovaciones de decodificacion especulativa. La existencia real de los pesos y del entrenamiento no puede verificarse con la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con contexto declarado de hasta 204.800 tokens.
- Enfasis declarado en codigo: el corpus de preentrenamiento incluye Python, Rust, CUDA y Solidity, y el autor etiqueta el modelo con `code`.
- Razonamiento y matematicas: no se documentan evaluaciones ni modos especificos; no disponible.
- Tool calling / function calling: no se menciona en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no se menciona; no disponible.
- Capacidades multilingues: no se declaran idiomas soportados; no disponible.
- Capacidades especiales: no se declara modo de razonamiento explicito ni etiquetas think; si se declara soporte de cuantizacion MXFP4 y kernels de atencion optimizados para Ampere y Hopper.
- Vision y audio: no disponibles.

## Casos de uso

- Analisis de repositorios completos: con una ventana declarada de 204.800 tokens, el modelo podria ingerir arboles de codigo extensos y responder preguntas sobre dependencias cruzadas entre ficheros, siempre que los pesos esten disponibles y el contexto efectivo se comporte como se declara.
- Generacion de codigo en lenguajes de sistemas: el corpus declarado incluye Rust, CUDA y Solidity, lo que lo haria candidato para generar kernels, contratos o codigo de bajo nivel en pipelines internos.
- Asistencia sobre documentacion tecnica extensa: la combinacion de ventana deslizante y attention sinks esta pensada para mantener coherencia en conversaciones o documentos muy largos, util en soporte tecnico especializado.
- Prototipado de kernels CUDA personalizados: el repositorio incluye kernels de FlashAttention y MoE en CUDA y Triton que pueden reutilizarse de forma independiente al modelo para experimentar con atencion eficiente en Ampere u Hopper.
- Evaluacion de cuantizacion MXFP4: el kernel `mxfp4_quant.cu` y los tests de ida y vuelta permiten estudiar el impacto de MXFP4 en calidad y rendimiento dentro de un entorno controlado.
- Despliegue en infraestructura propia con requisito de soberania: el modelo se presenta como producto "soberano" con clave de nodo, orientado a organizaciones que necesiten ejecutar inferencia en hardware propio sin dependencia de APIs externas.
- Investigacion sobre atencion con sinks y ventana deslizante: la implementacion de referencia en `gpt_oss/model.py` sirve para reproducir experimentos de atencion eficiente, aunque sin pesos entrenados publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y no se han encontrado comparaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia teorica, 8B parametros en FP16 requeririan aproximadamente 16 GB solo para pesos, mas cache KV; en MXFP4 el peso de los parametros se reduciria aproximadamente a la mitad, pero el autor no publica mediciones.
- GPU recomendadas: el autor declara soporte para NVIDIA Ampere (sm_80+) y Hopper, con kernels especificos para ambas generaciones (A100, H100).
- Cabe en GPU de consumo: no confirmado. Un modelo de 8B en cuantizacion de 4 bits podria caber en GPUs de 16-24 GB, pero no hay datos publicados ni pesos disponibles para verificarlo.
- Opciones de despliegue: el repositorio usa una extension C++ de PyTorch y scripts propios (`setup.py`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SnapKitty Transformer 8B | 8B (MoE, 8 expertos) | 204.800 | BSL-1.1 con clave comercial | Sin pesos publicados en el repositorio |
| Llama 3.1 8B | 8B denso | 128.000 | Llama Community License | Pesos abiertos en Hugging Face |
| Mistral 7B | 7,3B denso | 32.000 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen2.5 7B | 7,6B denso | 131.072 | Apache 2.0 (mayoria de variantes) | Pesos abiertos en Hugging Face |

No se dispone de datos de rendimiento del modelo de Snapkitty que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No hay pesos publicados en el repositorio de Hugging Face; la model card referencia `snapkitty-8b-weights.pt` pero no se indica su ubicacion ni disponibilidad.
- Cero descargas y cero likes en Hugging Face, sin evaluaciones independientes ni verificacion externa de las capacidades declaradas.
- La model card esta truncada en la seccion de entrenamiento, lo que impide conocer la tasa de aprendizaje y otros hiperparametros.
- Licencia BSL-1.1 con requisito de "Sovereign Node Key" para uso comercial: no es open source y las condiciones exactas deben revisarse en el fichero LICENSE del repositorio.
- No se declaran idiomas soportados, sesgos conocidos ni tasas de alucinacion; no hay evaluaciones de seguridad.
- El contexto declarado de 204.800 tokens no ha sido validado de forma independiente; el comportamiento efectivo en contextos largos es desconocido.
- No se documentan fases de alineacion (RLHF, DPO) ni ajuste por instrucciones, por lo que el comportamiento conversacional es incierto.
- La fecha de creacion del repositorio (2026-09-01) y la falta de actividad sugieren que el proyecto podria ser experimental o no mantenido.
- Los kernels CUDA requieren compilacion propia con CUDA 12.x y PyTorch 2.x; no hay soporte declarado para otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/snapkitty-transformer
- Repositorio GitHub referenciado: https://github.com/SNAPKITTYWEST/snapkitty-transformer
- Licencia BSL-1.1: https://huggingface.co/Snapkitty/snapkitty-transformer/blob/main/LICENSE
- Licencia AGPL-3.0 del repositorio: https://github.com/SNAPKITTYWEST/snapkitty-transformer/blob/main/LICENSE-AGPL
- Perfil del autor en GitHub: https://github.com/SNAPKITTYWEST
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit
- PyTorch: https://pytorch.org/
