# RDWLabz/Nitro-35B-A3B-R11

## Resumen

RDW Nitro 35B-A3B R11 es un ajuste fino (finetune) de tipo sparse MoE desarrollado por RDW Labz sobre el modelo base `Egzakta/Kvark-Sparkle-2.0-35B-A3B` (Apache-2.0), un modelo Qwen4 de 35 000 millones de parámetros totales con 3 000 millones activos y un codificador de visión de 27 capas. El repositorio distribuye el checkpoint BF16 R11 (105 GB repartidos en tres ficheros safetensors), el adaptador LoRA (`adapter_r11/`), la cabeza de borrador DFlash2 (`dflash2/`) y builds cuantizados GGUF y NVFP4.

El modelo resuelve tareas de razonamiento, matemáticas, generación de código y comprensión de imagen y texto dentro de una ventana de contexto de 262 144 tokens, con un pipeline declarado por el autor de 420,9 tok/s en decodificación sobre el motor nativo RDW-Hybrid. Su relevancia inmediata radica en que el autor publica, junto con el modelo, un ecosistema de tres repositorios (modelo, bancos de especialistas y motor servidor compatible con OpenAI) y un montaje en un solo comando para GPU RTX 5090 o RTX 4090.

El modelo está orientado únicamente al inglés y se publica bajo una licencia propia, RDW Commercial 1.0, distinta de la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (sparse MoE) de familia Qwen4, con codificador de visión de 27 capas y cabeza de borrador DFlash2 para decodificación especulativa |
| Parametros totales | 35B (según el autor) |
| Parametros activos | 3B (según el autor) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | BF16 (checkpoint principal), GGUF (incluido imatrix), NVFP4 |
| Idiomas soportados | Inglés (en) |
| Licencia | RDW Commercial 1.0 (licencia propia del autor); modelo base en Apache-2.0 |
| Formato de pesos | safetensors (BF16, `model-00001..3-of-00003.safetensors`), LoRA adapter, GGUF, NVFP4 |

## Arquitectura y entrenamiento

El modelo es un MoE disperso de arquitectura Qwen4 con 35B de parámetros totales y 3B activos por token, lo que reduce el coste de cálculo por token respecto a un modelo denso equivalente. Incluye un codificador de visión de 27 capas (pipeline `image-text-to-text`) y una cabeza de borrador DFlash2 (`dflash2/`) destinada a decodificación especulativa, además de una tabla PLE de n-gramas que reside en la memoria del sistema host. El autor menciona también la etiqueta `mtp` (multi-token prediction) y una capa denominada `rdw-strata`.

El entrenamiento parte de `Egzakta/Kvark-Sparkle-2.0-35B-A3B` (Apache-2.0) y se realiza como finetune con un adaptador LoRA (`adapter_r11/`) más la cabeza de borrador. El repositorio publica GGUF con matriz de importancia (imatrix) y NVFP4. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con una ventana de 262 144 tokens.
- Razonamiento matemático de alta dificultad (el autor reporta 97,6 % en MATH-500 y resultados en GPQA-D y AIME).
- Generación y reparación de código, con soporte de tareas SWE-bench (el autor reporta 86,20 % en SWE-bench Verified).
- Señales de tool calling y de flujo agéntico: el router público enruta herramientas y matemáticas de alto esfuerzo al banco `all`, y código/SWE al banco `python09`.
- Comprensión de imagen y texto mediante el codificador de visión de 27 capas.
- Modo de razonamiento controlable: el ejemplo de la model card usa `chat_template_kwargs.enable_thinking=false`, lo que indica la existencia de etiquetas think.
- Decodificación especulativa mediante la cabeza DFlash2 y predición multi-token (`mtp`).
- Enrutado entre bancos de especialistas (`r11`, `python09`, `cuwarm1`, `all`) y caché de prefijo (prefix-cache-v2) en el motor RDW-Hybrid.
- Soporte multilingüe: únicamente inglés.

## Casos de uso

- Asistente de repositorio y tareas SWE: con 262 144 tokens de contexto, el modelo puede cargar grandes bases de código y resolver incidencias de tipo SWE-bench; el autor reporta 86,20 % en SWE-bench Verified sobre las 500 tareas completas.
- Generación de código en producción: puede exponerse tras un servidor compatible con OpenAI (API en `/v1/chat/completions`), enrutando peticiones de código al banco `python09` y fijando el banco por trayectoria para mantener caliente la caché de prefijo.
- Atención matemática de alto esfuerzo: para problemas de análisis verificado, la cabeza de borrador y el enrutado a `all` permiten reducir la latencia en respuestas que requieren cadenas de razonamiento largas, con MATH-500 reportado al 97,6 %.
- Análisis de contratos y documentos técnicos: el router público envía contratos al banco `cuwarm1`, lo que permite uso especializado sin entrenar un modelo propio.
- Revisión de imagen y texto: con el codificador de visión de 27 capas, el modelo sirve para describir capturas de pantalla, diagramas técnicos o documentación escaneada y convertirlos en código o resúmenes.
- Inferencia en local con GPU de consumo: con builds GGUF e imatrix y el motor RDW-Hybrid, puede desplegarse en una RTX 4090 (sm_89) o RTX 5090 (sm_120), con al menos 48 GB de RAM de sistema para la tabla PLE.
- Despliegue agéntico con herramientas: las etiquetas del repositorio y el enrutado a `all` indican soporte para flujos multi-paso con llamada a funciones, útil para automatizar pipelines de consulta y ejecución.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Benchmark | Resultado | Observaciones |
|---|---|---|
| MATH-500 | 97,6 % | Conjunto completo, según el autor |
| HumanEval | 93,9 % | Conjunto completo, según el autor |
| GPQA-D | 71,2 % greedy · 81,3 % maj@8 | Según el autor |
| MMLU-Pro | 81,2 % | Según el autor |
| SWE-bench Verified | 86,20 % | Run 2, Docker, 500 tareas completas, según el autor |
| Decodificación | 420,9 tok/s | Medición del autor en el motor RDW-Hybrid |

No se dispone de resultados de benchmarks para los modelos comparables que se citan en la sección siguiente, por lo que no se puede establecer una comparación cuantitativa con ellos con los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 105 GB; con cuantización GGUF o NVFP4 la huella es menor, pero el autor no publica la VRAM exacta de cada build.
- GPU recomendadas por el autor: RTX 5090 (sm_120) y RTX 4090 (sm_89) para el motor RDW-Hybrid; se requiere CUDA 13 cuBLAS (`libcublas.so.13` y `libcublasLt.so.13`).
- Memoria del sistema: al menos 48 GB de RAM de sistema, porque la tabla PLE de n-gramas reside en el host.
- Opciones de despliegue: motor nativo RDW-Hybrid con servidor compatible con OpenAI y router público; también se ofrecen builds GGUF y NVFP4. No se indica soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Throughput: 420,9 tok/s en decodificación (según el autor, en el motor RDW-Hybrid). La latencia por petición no se detalla.
- Requisitos de software adicionales: Linux x86_64, `huggingface_hub>=0.30`, `jinja2`, `tokenizers` y `numpy`.
- Descarga adicional: `setup_stack.py` obtiene del repositorio `chenwainuo/Qwen4-35B-A3B-qwen4_fast` un pack IQ base (~27,4 GB, con verificación SHA-256) que contiene el tronco `.q4iq`, la tabla PLE y el pack DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RDW Nitro 35B-A3B R11 | 35B totales / 3B activos | 262 144 | RDW Commercial 1.0 | Hugging Face (repo de 227,4 GB) |
| `Egzakta/Kvark-Sparkle-2.0-35B-A3B` (modelo base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |
| `chenwainuo/Qwen4-35B-A3B-qwen4_fast` (pack IQ upstream) | 35B totales / 3B activos (no detallado) | no disponible | no disponible | Hugging Face |

No hay otros modelos comparables identificados en la información proporcionada; no se dispone de resultados de benchmark de las alternativas para comparar el rendimiento.

## Limitaciones y advertencias

- El modelo solo está entrenado y documentado en inglés; no se declara soporte de otros idiomas.
- Los resultados de benchmarks son los publicados por el autor y no están verificados de forma independiente; algunos vienen de conjuntos completos y otros usan configuraciones específicas (greedy o maj@8), por lo que no son comparables entre sí.
- Riesgo de alucinación no cuantificado: no se han publicado tasas de error de calibración ni evaluaciones de seguridad.
- Licencia RDW Commercial 1.0 para el finetune, con un `LICENSE-APACHE-2.0` del upstream; hay que revisar las condiciones de redistribución y de uso comercial antes de desplegar.
- Requisitos de sistema no triviales: Linux x86_64, CUDA 13, al menos 48 GB de RAM de host y descarga total cercana a los 100 GB con el pack IQ adicional, además de un repositorio de 227,4 GB.
- El despliegue recomendado depende de otros dos repositorios (modelo, especialistas y motor) y de un pack de terceros; no es un modelo autocontenido.
- El recuento de parámetros no está verificado en la información de Hugging Face y no debe inferirse a partir del tamaño del repositorio.
- No se detallan sesgos, datos de entrenamiento ni composición del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11
- Licencia: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11/blob/main/LICENSE
- Licencia upstream Apache-2.0: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11/blob/main/LICENSE-APACHE-2.0
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Repositorio de especialistas: https://huggingface.co/RDWLabz/Nitro-Specialists-R11
- Motor y servidor: https://huggingface.co/RDWLabz/RDW-Hybrid
- Pack IQ upstream: https://huggingface.co/chenwainuo/Qwen4-35B-A3B-qwen4_fast
- Builds GGUF: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11/tree/main/gguf
- Build NVFP4: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11/tree/main/nvfp4
