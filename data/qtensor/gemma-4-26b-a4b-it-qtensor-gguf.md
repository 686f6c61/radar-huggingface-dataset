# Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF

## Resumen

QTensor Gemma 4 26B-A4B IT GGUF es una cuantización de precisión mixta del modelo multimodal google/gemma-4-26B-A4B-it, publicada por QTensor (Trent Ian Parsons, Launceston, Tasmania, Australia). Se distribuye como archivo GGUF de 12,54 GiB (mas 0,75 GiB del proyector de vision mmproj-Q8_0.gguf) y esta disenada para caber integramente en GPU de consumo de 16 GB, una tarea que con el modelo original en bf16 resulta inviable.

La cuantizacion combina de forma sensible a la magnitud tres formatos (MXFP4, IQ3_S y Q8_0) sin reentrenamiento, y esta orientada a llama.cpp, LM Studio y Ollama. El modelo base es un transformer con mezcla de expertos (MoE) de 25.233.142.046 parametros totales que procesa texto e imagenes (pipeline image-text-to-text) con capacidad conversacional y de razonamiento.

El interes practico del build es haber demostrado que un MoE multimodal de 25B cabe en una RTX 5080 de 16 GB con vision habilitada, manteniendo el rendimiento del modelo base en matematicas y codigo, lo que abre la puerta a despliegues locales de modelos de talla media-alta sin servidor dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal con proyector de vision separado (mmproj) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens (configuracion validada); el modelo base podria soportar mas, no indicado |
| Tipos de cuantizacion | GGUF de sensibilidad mixta: MXFP4 + IQ3_S + Q8_0 (pesos) y mmproj Q8_0 (vision) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (enlace a licencia de Gemma 4 de Google en la model card) |
| Formato de pesos | GGUF (llama.cpp); peso principal de 12,54 GiB y mmproj de 0,75 GiB |
| Tamano del repositorio | 14,3 GB |
| Descargas / likes | 4.628 descargas, 3 likes |
| Fechas | Creado el 2026-12-15, actualizado el 2026-12-31 |
| Modelo base | google/gemma-4-26B-A4B-it (SHA fijado 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE multimodal: el identificador "A4B" indica aproximadamente 4.000 millones de parametros activos sobre un total de unos 25.000 millones, combinando expertos dispersos con un codificador de vision acoplado mediante un proyector (mmproj) que traduce las imagenes a representaciones compatibles con el espacio latente del modelo de lenguaje.

Este build no entrena ni ajusta nada: es una cuantizacion post-entrenamiento de precision mixta. QTensor asigna distintos esquemas de cuantizacion segun la sensibilidad de cada tensor, con predominio de MXFP4 en los pesos de expertos y formatos de mayor precision (Q8_0, IQ3_S) en las capas mas criticas. La model card indica que la cuantizacion conserva la fidelidad de tokenizacion al modelo PyTorch original, con paridad de IDs de entrada 1:1 verificada en el cohorte de evaluacion (216/216 problemas, sin doble token BOS), lo que evita derivas de calidad producidas por tokenizaciones mal alineadas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles (pipeline conversational; idiomas adicionales no documentados).
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj-Q8_0.gguf, con vision habilitada conjuntamente con los pesos en la GPU.
- Razonamiento matematico y resolucion de problemas de nivel competicion (evaluado en MATH-500 niveles 3-5).
- Generacion de codigo en Python, evaluada con HumanEval en entorno en sandbox.
- Cadenas de razonamiento largo (4K tokens de pensamiento) con estabilidad de repeticion documentada (0 bucles, 0 NaN).
- Razonamiento con etiquetas think (modo thinking) desactivado en las evaluaciones publicadas, mediante la opcion correspondiente del runner.
- Compatibilidad con endpoints OpenAI de llama.cpp y Ollama.
- Muestreo greedy determinista documentado, util para evaluacion reproducible.

## Casos de uso

- Inferencia local en estaciones de trabajo con 16 GB de VRAM: el modelo cabe al 100% en una RTX 5080 con vision activa, permitiendo asistentes privados sin depender de la nube.
- Analisis de documentos con imagenes: la combinacion texto + image-text-to-text permite procesar capturas de pantalla, diagramas o PDF escaneados junto a preguntas en un unico turno, sin levantar un pipeline OCR externo.
- Razonamiento matematico offline: con un 88% SymPy en MATH-500 en niveles 3-5, es adecuado para resolver ejercicios tecnicos o verificacion de calculos en entornos sin conexion.
- Asistencia de programacion en IDE: 96% en HumanEval (48/50) lo hace viable como autocompletado y generacion de funciones Python dentro de plugins de IDE que hablen con OpenAI o llama.cpp.
- Servidor de chat privado con Ollama: la imagen expone `ollama run hf.co/Qtensor/...` con `num_ctx` configurable a 8192 y 99 capas en GPU, lo que permite un servicio interno reproducible.
- Evaluacion reproducible de cadena de pensamiento: su configuracion determinista (greedy, seed fija) y la ausencia de bucles en cadenas de 4K lo hacen util como referencia en tests de regresion de agentes.
- Prototipado de agentes multimodales en local: con tool calling heredado del modelo base y soporte de `llama-server --jinja`, sirve como backend para experimentos de agentes antes de escalar a la nube.

## Benchmarks y rendimiento

Todos los datos siguientes proceden de la model card del autor, evaluados sobre el modelo PyTorch base v0.04, la cuantizacion de Unsloth UD-IQ4_NL y este build QTensor-16G-MXFP4. La evaluacion usa 100 problemas MATH-500 niveles 3-5 (max 2048 tokens), 50 ejercicios HumanEval (max 512), 5 prompts de CoT de 4K (max 4096), greedy y KV cache bf16. Las metricas de la propia cuantizacion solo coinciden con el resultado PyTorch (88/100 SymPy, 82% estricto) y la comparacion con Unsloth es referencia del autor.

| Metrica | Este build (16G-MXFP4) | PyTorch v0.04 | Unsloth UD-IQ4_NL |
|---|---|---|---|
| MATH-500 estricto | 82% | 82% | 77% (-5) |
| MATH-500 SymPy | 88/100 (88%) | 88/100 (88%) | no disponible |
| HumanEval (50) | 96% (48/50) | no disponible | no disponible |
| CoT 4K | 4/5, 0 bucles, 0 NaN | no disponible | no disponible |
| Throughput 512 tok/s | 163,57 | no disponible | no disponible |
| Throughput 8K tok/s | 150,28 | no disponible | no disponible |

Nota: la model card indica que estos numeros son de llama.cpp CUDA 13.5 sobre RTX 5080 Windows 16 GB con `-ngl 99 --fit off`, 100% GPU y sin offload de MoE.

## Requisitos de hardware

- Pesos en disco: 12,54 GiB (GGUF principal) + 0,75 GiB (mmproj-Q8_0.gguf), 14,3 GB de repositorio en total.
- VRAM estatica con vision: 14,308 GiB; pico a 8K: 14,418 GiB. A 8K con `--fit on` el pico baja a 13,912 GiB con 3 capas parciales de MoE en CPU (RAM anfitriona 1,165 GiB).
- GPU objetivo: RTX 5080 16 GB Windows (WDDM) como referencia publicada; cualquier GPU con >= 15 GB reales libres es candidata directa (4090 24 GB, 5080 16 GB, 4080 16 GB, A6000, H100).
- Por debajo de 16 GB: haria falta offload parcial de MoE a RAM. No hay datos publicados para 12 GB o menos.
- Cabe en GPU de consumo (16 GB) integramente, con vision activada.
- Runtimes soportados: llama.cpp (CUDA 13.5 probado), LM Studio (buscar `Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF`, offload maximo con `flash_attn`) y Ollama (sin vision por el flujo directo, segun la model card).
- Throughput publicado: 163,57 tok/s a 512 tokens y 150,28 tok/s a 8K con `-ngl 99 --fit off`; 121,87 / 117,93 tok/s con `--fit on`. No hay datos para prompt processing.

## Comparativa con modelos similares

El propio autor publica una comparativa con la cuantizacion equivalente de Unsloth; no hay otros modelos comparables en la informacion disponible. La siguiente tabla resume esos datos y las diferencias de configuracion.

| Modelo | Parametros | Contexto | Rendimiento MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor-16G-MXFP4 (este build) | 25,23 B (MoE) | 8K validado | 82% estricto / 88% SymPy, HumanEval 96% | apache-2.0 | GGUF en HF, llama.cpp / LM Studio / Ollama |
| Unsloth UD-IQ4_NL del mismo base | 25,23 B (MoE) | no disponible | 77% estricto (-5) | apache-2.0 (heredada) | GGUF en HF |
| PyTorch v0.04 QTensor (no cuantizado, mismas previas) | 25,23 B (MoE) | no disponible | 82% estricto / 88% SymPy | apache-2.0 | Repo QTensor en HF |
| google/gemma-4-26B-A4B-it (original) | 25,23 B (MoE) | no disponible | no disponible | apache-2.0 / licencia Gemma 4 | HF |

## Limitaciones y advertencias

- La model card no documenta sesgos; habria que consultarlos en la ficha del modelo base.
- Como toda cuantizacion agresiva (MXFP4 en buena parte de los pesos), existe riesgo de degradacion en tareas muy distintas a las evaluadas (MATH-500 y HumanEval); el cohorte publicado no cubre idiomas no ingleses, codigo de otros lenguajes ni razonamiento largo fuera de los 5 prompts de 4K.
- El contexto validado es de 8.192 tokens; no se documenta el comportamiento por encima de 8K en este build ni cual es el maximo del modelo base.
- La licencia `apache-2.0` figura en el repo, pero el enlace apunta a la licencia de Gemma 4 de Google: conviene revisar los terminos de Gemma antes de uso comercial, ya que las condiciones del modelo base pueden prevalecer.
- En Ollama el flujo directo no integra la vision (la model card recomienda llama.cpp o LM Studio para ello).
- El modelo se ha probado con KV cache bf16/f16 y sin cuantizar; para contextos de 16K+ hay que anadir `--fit-target` o cuantizar KV (`-ctk q8_0 -ctv q8_0`), pero no hay datos de calidad publicados con KV cuantizado.
- La cuantizacion esta optimizada para Windows WDDM en concreto; los rendimientos en Linux u otros drivers no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Version nativa PyTorch/Triton del autor: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Coleccion "QTensor — Gemma 4 Edge Series": https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Trazas y resultados de benchmarks: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
