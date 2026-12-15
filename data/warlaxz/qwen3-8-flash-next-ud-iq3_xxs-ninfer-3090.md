# WarlaxZ/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-3090

## Resumen

Qwen3.8-Flash-Next UD-IQ3_XXS para NInfer en RTX 3090 es una build cuantizada a 3 bits del modelo Qwen3.8-Flash-Next (48 capas, 512 expertos enrutados), empaquetada por el usuario WarlaxZ en el contenedor `.ninfer` propietario del motor NInfer, en su fork para RTX 3090 (ashalliants/ninfer-3090). No es un checkpoint de Transformers, ni una distribucion Safetensors, ni un archivo GGUF: requiere los ejecutables especificos de ese fork.

La build parte del GGUF Dynamic v3.1 `UD-IQ3_XXS` de Unsloth, reescrito al formato de NInfer, y anade el drafter MTP (multi-token prediction) y la torre de vision (aunque esta ultima no puede cargarse en esta build). El objetivo es ejecutar un modelo MoE de gran tamano en una unica RTX 3090 con 64 GB de RAM de sistema, priorizando calidad de texto sobre velocidad: la perplexidad en 5.114 posiciones fijas es de 5,859, un 7,2 % inferior a la build IQ2_XS del mismo modelo.

Es relevante porque demuestra la viabilidad de inferencia local de modelos MoE de 48 capas y 512 expertos en hardware de consumo, mediante cuantizacion agresiva por bloques y un motor especializado que mueve bancos de expertos entre RAM del host y GPU como rangos de bytes contiguos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos enrutados por capa) con MTP drafter y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reportan pruebas con prompts de 1K, 8K y 30K tokens) |
| Tipos de cuantizacion | 3 bits promedio (3,01 bits por peso en expertos enrutados); bloques GGML: IQ2_S, IQ3_XXS, IQ4_XS, Q2_0, IQ4_NL, Q6_K, Q8_0, BF16, F32 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer, derivado de GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer MoE de 48 capas con 512 expertos enrutados por capa. La build conserva los bloques GGML del GGUF `UD-IQ3_XXS` de Unsloth byte a byte: los expertos enrutados usan IQ2_S, IQ3_XXS o IQ4_XS para gate y up, y Q2_0 o IQ4_NL para down, elegidos por capa; las proyecciones densas, el token embedding y la output head son Q6_K; una capa concreta tiene GDN qkv, z y shared-expert gate/up en Q8_0, y todos los shared-expert down en Q8_0. Cada capa agrupa sus 512 expertos en un banco `ggml_expert_record_v1`, de modo que un experto se mueve entre RAM del host y GPU como un unico rango de bytes.

La unica ronda de redondeo afecta a tensores que el modelo lee como BF16: las matrices `down` y `up` de los hyper-connection mixers y las proyecciones `key` y `value` del per-layer-embedding (almacenadas como Q8_0), decodificadas a FP32 y redondeadas una vez a par mas cercano (196 tensores, 642.735.924 valores, error relativo maximo 2^-8). Los tensores F32 (router, shared-expert score, GDN a/b, filas `inject` de hyper-connection) ya contienen palabras BF16 y el convertidor rechaza los que no. La tabla n-gram del per-layer-embedding (320.001.536 filas IQ4_NL) no esta en el repositorio: el artefacto esta vinculado al volumen de la build IQ2_XS (`qwen4exp-iq2xs-mtp-vision.ninfer.ngram`, id `1604acb23af5cb05f001e2ce3a8c0f12`).

No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante drafter MTP incluido en el paquete (componente `mtp`, derivado de `mtp-q2_0.gguf` de Strata).
- Vision: la torre de vision (componente `vision`, de `mmproj-BF16.gguf` de Unsloth) esta incluida en el archivo, pero esta build no puede cargarla.
- Concurrencia limitada: una peticion a la vez, con dos carriles opcionales.

## Casos de uso

- Inferencia local de un MoE grande en una RTX 3090: el modelo esta disenado para ejecutarse en una unica GPU de consumo con 64 GB de RAM de sistema, moviendo bancos de expertos entre host y VRAM por rangos contiguos. Es adecuado cuando se quiere calidad de texto de un modelo de 48 capas y 512 expertos sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: al existir una build IQ2_XS (mas rapida, con vision) y esta UD-IQ3_XXS (mejor perplexidad), permite medir el compromiso calidad/velocidad en un mismo hardware con la misma tabla n-gram.
- Generacion de texto offline con contexto largo: soporta prompts de hasta 30K tokens (con throughput de prefill de 894-905 tok/s y decodificacion de 61-64 tok/s con MTP), util para resumenes de documentos largos o analisis de codigo extenso en local.
- Prototipado de pipelines conversacionales: el tag `conversational` y el formato de una peticion a la vez lo hacen adecuado para demos y pruebas de concepto en estaciones de trabajo con RTX 3090.
- Investigacion sobre formatos de cuantizacion: el repositorio incluye un convertidor y un verificador independiente (`tests/convert/qwen4_exp_verify.py`) que comparan cada objeto almacenado contra los GGUF de origen, lo que sirve como referencia para validar conversiones de GGUF a formatos propietarios.
- Benchmarking de decodificacion especulativa: el drafter MTP incluido permite medir el impacto de MTP en throughput (115/111/106 tok/s con MTP frente a 84/86/83 tok/s sin MTP en la build IQ2_XS), aplicable a estudios de optimizacion de inferencia.

## Benchmarks y rendimiento

Datos publicados en la model card (perplexidad en 5.114 posiciones fijas, menor es mejor; throughput medido en RTX 3090):

| Metrica | IQ2_XS (build anterior) | UD-IQ3_XXS (esta build) |
|---|---|---|
| Bits por peso (expertos enrutados, promedio) | 2,35 | 3,01 |
| Perplexidad (5.114 posiciones fijas) | 6,315 | 5,859 (7,2 % inferior) |
| Decodificacion con MTP, prompt 1K / 8K / 30K | 115 / 111 / 106 tok/s | 61 / 62 / 64 tok/s |
| Decodificacion sin MTP, prompt 1K / 8K / 30K | 84 / 86 / 83 tok/s | 46 / 55 / 56 tok/s |
| Prefill, prompt 8K / 30K | 2.225 / 2.293 tok/s | 894 / 905 tok/s |
| Imagenes | si | no |
| RAM para arrancar | ~40 GiB disponibles | ~42 GiB disponibles |
| Disco | 41 GB modelo + 29 GB volumen | 57 GB modelo + 29 GB volumen |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo se ejecuta en una RTX 3090 (24 GB) con 64 GB de RAM de sistema y unos 42 GiB de RAM disponibles para arrancar.
- GPU recomendadas: RTX 3090 (unica GPU objetivo declarada por el fork `ashalliants/ninfer-3090`).
- Cabe en GPU de consumo: si, en RTX 3090; otras GPU no estan soportadas por este fork.
- Opciones de despliegue: exclusivamente el motor NInfer en su fork para RTX 3090 (lanzador para Windows). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni como checkpoint de Transformers o GGUF.
- Latencia y throughput estimados: decodificacion de 61-64 tok/s con MTP y 46-56 tok/s sin MTP; prefill de 894-905 tok/s con prompts de 8K-30K.
- Almacenamiento: 57 GB para el modelo (dos ficheros `.ninfer` de 32.000.000.000 y 25.087.457.792 bytes) mas un volumen n-gram de 29 GB descargado del repositorio IQ2_XS.

## Comparativa con modelos similares

| Modelo | Bits por peso (expertos) | Perplexidad | Decodificacion con MTP (1K) | Vision | Tamano en disco | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next UD-IQ3_XXS NInfer-3090 (esta build) | 3,01 | 5,859 | 61 tok/s | no | 57 GB + 29 GB volumen | qwen-community-1.0 |
| Qwen3.8-Flash-Next IQ2_XS NInfer-3090 | 2,35 | 6,315 | 115 tok/s | si | 41 GB + 29 GB volumen | qwen-community-1.0 |
| Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible | qwen-community-1.0 |

La unica alternativa directamente comparable en la informacion disponible es la build IQ2_XS del mismo autor, que comparte motor, volumen n-gram y hardware objetivo. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Build en estado de preview: lanzador solo para Windows, una peticion a la vez (dos carriles opcionales) y requiere 64 GB de RAM.
- No es un checkpoint de Transformers, ni Safetensors, ni GGUF: necesita los ejecutables del fork `ashalliants/ninfer-3090`.
- La torre de vision esta incluida en el archivo pero esta build no puede cargarla; la build IQ2_XS si soporta imagenes.
- El artefacto esta vinculado a un volumen n-gram concreto (id `1604acb23af5cb05f001e2ce3a8c0f12`); el servidor rechaza cualquier otro volumen.
- Velocidad aproximadamente la mitad que la build IQ2_XS (decodificacion 1,5-1,9 veces mas lenta y prefill 1,8-2,6 veces mas lento).
- Licencia qwen-community-1.0: restricciones de uso comercial no detalladas en la informacion disponible; revisar el archivo LICENSE antes de uso en produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La cuantizacion a 3 bits introduce perdida de calidad frente al modelo base; la perplexidad de 5,859 es la referencia publicada.
- La model card no reporta benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia publicada de rendimiento en tareas especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WarlaxZ/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Build IQ2_XS del mismo autor: https://huggingface.co/WarlaxZ/Qwen3.8-Flash-Next-NInfer-3090
- Motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
