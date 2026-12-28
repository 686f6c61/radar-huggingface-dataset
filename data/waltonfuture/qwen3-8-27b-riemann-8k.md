# WaltonFuture/Qwen3.8-27B-Riemann-8K

## Resumen

Qwen3.8-27B-Riemann-8K es un ajuste fino supervisado de Qwen/Qwen3.8-27B publicado por WaltonFuture, especializado en demostracion automatica de teoremas en Lean 4. El modelo recibe un teorema con su contexto local y un marcador `?PROOF` y devuelve un termino de prueba verificable por el comprobador de Lean. Cuenta con 27.356.728.560 parametros y un tamano de repositorio de 54,7 GB (pesos en BF16 de unos 55 GB).

El entrenamiento se realizo sobre 8.058 ejemplos extraidos de una unica formalizacion de la hipotesis de Riemann (conjunto de datos WaltonFuture/Riemann-8K-SFT), y la innovacion principal es el metodo de minado de datos verificados descrito en el articulo arXiv:2612.32252. Aunque el dominio de entrenamiento es muy estrecho, la transferencia a benchmarks externos es notable: el modelo resuelve 420 de 890 teoremas frente a los 216 del modelo base, con cuatro intentos por teorema.

Resulta relevante ahora karena demuestra que una cantidad relativamente pequena de datos formales de alta calidad, procedentes de un unico proyecto de formalizacion, puede mejorar de forma sustancial las capacidades de prueba de un modelo generalista de 27B, sin necesidad de un entrenamiento masivo en el dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (configuracion del checkpoint para los pesos Qwen3.8); multimodal image-text-to-text segun tags, aunque su uso documentado es de generacion de texto |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados son BF16, ~55 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B |
| Tipo de ajuste | supervised fine-tuning (SFT) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B y se carga mediante la clase `Qwen3_5ForConditionalGeneration` declarada en config.json, lo que encaja con las etiquetas `qwen3_5` del repositorio y con el tag `image-text-to-text`. El pipeline declarado es `text-generation`, y todo el flujo de trabajo documentado utiliza la plantilla de chat con etiquetas think activadas (`enable_thinking=True`, `reasoning_effort="xhigh"`), de modo que el modelo razona antes de emitir el termino de prueba final.

El entrenamiento consistio en un ajuste fino supervisado sobre 8.058 ejemplos del dataset WaltonFuture/Riemann-8K-SFT, construidos a partir de una formalizacion completa de la hipotesis de Riemann. El articulo describe el proceso de minado de datos verificados como contribucion principal. No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion adicionales, ni el numero de tokens de entrenamiento o la composicion detallada del dataset.

## Capacidades

- Generacion de terminos de prueba en Lean 4: recibe un teorema con `?PROOF` y produce una prueba tipicamente iniciada con `by`.
- Razonamiento previo a la respuesta mediante etiquetas think, con niveles de esfuerzo configurables (`reasoning_effort="xhigh"` en el ejemplo de la model card).
- Uso restringido a contexto local: el prompt de sistema de ejemplo indica al modelo que emplee solo el contexto fuente disponible, sin anadir imports ni axiomas.
- Generacion de texto y conversacion con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal potencial (image-text-to-text) por la clase de modelo y los tags, aunque la model card no documenta su uso.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning fuera del propio bucle de intento y verificacion con Lean.

## Casos de uso

- Demostracion asistida de teoremas: el modelo completa el marcador `?PROOF` en un archivo Lean con Mathlib y el usuario verifica el resultado con `lake env lean archivo.lean`, rechazando placeholders, axiomas nuevos y declaraciones extra.
- Formalizacion de resultados matematicos en proyectos de investigacion: integrado en un bucle donde cada intento se comprueba con Lean y los intentos fallidos se descartan, con hasta cuatro intentos por teorema segun los resultados publicados.
- Generacion de datos de entrenamiento verificados: usar el modelo como generador de pruebas candidatas que Lean acepta, ampliando un corpus formal ya existente.
- Benchmarking de modelos de razonamiento matematico: evaluar mejoras en miniF2F, ProofNet, DeepSeek-ProverBench y FATE-M con protocolos pass@1 y pass@4.
- Automatizacion de tareas algebraicas en Lean (normalizacion con `ring`, reescrituras con `rw`): el ejemplo documentado resuelve una identidad de potencias negativas en un cuerpo.
- Asistencia en docencia de matematicas formales: proporcionar pruebas candidatas para comprobar en Lean y acompanarlas de una explicacion, con la advertencia de que la explicacion puede contener errores aunque la prueba sea aceptada.
- Integracion en pipelines de verificacion continua: generar la prueba, ejecutar `lake env lean` y rechazar el resultado si no contiene un termino valido tras la etiqueta de cierre de think.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Lean 4, cuatro intentos por teorema:

| Benchmark | Teoremas | Pass@1 base → ajustado | Pass@4 base → ajustado |
|---|---:|---:|---:|
| miniF2F | 244 | 29,20% → 53,89% | 39,34% → 70,49% |
| ProofNet | 186 | 5,38% → 15,05% | 8,60% → 22,04% |
| DeepSeek-ProverBench | 312 | 17,79% → 34,78% | 25,64% → 42,31% |
| FATE-M | 148 | 9,29% → 34,29% | 16,22% → 50,68% |
| Media | — | 15,41% → 34,50% | 22,45% → 46,38% |

La media otorga el mismo peso a cada benchmark. En total, el modelo ajustado resuelve 420 de 890 teoremas frente a 216 del modelo base (mismo protocolo de cuatro intentos).

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan unos 55 GB, mas la memoria necesaria para la generacion (clave-valor y activaciones). Con cuantizacion a 8 bits se situaria alrededor de 28-30 GB, y en 4 bits en torno a 15-17 GB (estimacion propia, no publicada por el autor).
- GPU recomendadas: para BF16 sin compromisos, una A100 de 80 GB o una H100 de 80 GB; configuraciones con multiples GPU mediante `device_map="auto"` de accelerate.
- GPU de consumo: en BF16 no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090). En 4 bits podria caber en 24 GB, pero el autor no valida ni documenta esas cuantizaciones.
- Opciones de despliegue: la unica ruta documentada es transformers (>= 5.10.2) con accelerate y `Qwen3_5ForConditionalGeneration`. No hay documentacion de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La generacion de ejemplo fija `max_new_tokens=32768`, `temperature=0.8` y `top_p=0.95`; la model card advierte de que si se agota el limite de tokens hay que reintentar la prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Lean 4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Riemann-8K | 27,36B | no disponible | pass@1 medio 34,50%; 420/890 teoremas | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,36B | no disponible | pass@1 medio 15,41%; 216/890 teoremas | no disponible | Hugging Face |
| DeepSeek-ProverBench (referencia evaluada) | no disponible | no disponible | usado como benchmark externo | no disponible | Hugging Face Datasets |

No se dispone de datos de otros modelos prover comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste es de dominio estrecho (una formalizacion de la hipotesis de Riemann); el rendimiento fuera de matematicas formales no esta evaluado.
- Riesgo de alucinacion en la explicacion adjunta: la model card advierte de que, incluso cuando Lean acepta la prueba, el texto explicativo puede contener errores.
- El resultado solo es fiable tras verificacion con `lake env lean`; hay que rechazar `sorry`, `admit`, axiomas nuevos, `native_decide`, imports anadidos o declaraciones extra.
- El prompt de sistema documentado prohibe cambiar el enunciado, anadir imports o usar axiomas, pero es responsabilidad del usuario comprobar el archivo final.
- Si la generacion no termina en un token de parada o no devuelve un termino tras la etiqueta de cierre de think, el ejemplo lanza un error y pide reintentar.
- Licencia no disponible: no puede asumirse uso comercial sin consultar la licencia del modelo base Qwen/Qwen3.8-27B y la del repositorio.
- Idiomas no disponibles; la documentacion solo cubre Lean 4 y prompts en ingles.
- Longitud de contexto no disponible, lo que limita el tamano de archivos Lean que se pueden depurar en un solo paso sin dividir el contexto local.
- Tamano de pesos de 54,7 GB en el repositorio, lo que exige hardware de alta gama para el uso documentado en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaltonFuture/Qwen3.8-27B-Riemann-8K
- Articulo: https://arxiv.org/abs/2612.32252
- Repositorio GitHub: https://github.com/waltonfuture/Riemann-8K
- Dataset de entrenamiento: https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion del checkpoint: https://huggingface.co/WaltonFuture/Qwen3.8-27B-Riemann-8K/blob/main/config.json
- miniF2F (Lean 4): https://github.com/yangky11/miniF2F-lean4/tree/5746b7d6c47855ce1294bed87329618ff7f1bc31
- ProofNet: https://github.com/Kripner/ProofNet/tree/5da820b6510cd2a1d4237036d8227357cb9944d9
- DeepSeek-ProverBench: https://huggingface.co/datasets/deepseek-ai/DeepSeek-ProverBench/tree/3b9f0670
- FATE-M: https://github.com/frenzymath/FATE-M/tree/4eb33c8c
