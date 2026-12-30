# olnnn/Inkling-2-Mini-EMEANS

## Resumen

Inkling-2-Mini-EMEANS es una familia de cuantizaciones experimentales de precisión mixta con el esquema propietario e-means (`.emns`) sobre el modelo Inkling-2-Mini de Thinking Machines, un transformer de arquitectura MoE con 26,4B parámetros totales y 5,4B activos. El autor del repositorio, olnnn, publica cuatro builds que van de 2,27 bpw a 3,04 bpw, con tamaños de 5,89 GiB a 9,20 GiB, diseñados para caber íntegramente en una GPU de 12 GB sin spill de pesos.

El valor principal de estas builds es el binomio entre compresión y velocidad: todas mantienen una decodificación estimada de ~47–48 tok/s en una Radeon RX 6700 XT (medición única del autor), y todas incorporan un LoRA de recuperación tras GRPO etiquetado como `inkling2_grpo_v1` con 120/120 iteraciones completadas. La variante `EM-Q2_L` conserva los 128/128 expertos del modelo original, mientras que `EM-Q2_S` y `EM-Q2_XXS` podan a 104/128 y remapean en la GPU.

La relevancia práctica es que permite ejecutar un MoE de 26B con entrada multimodal (pipeline `image-text-to-text`) en hardware consumer, pero con una dependencia crítica: los archivos `.emns` no se cargan con llama.cpp estándar, LM Studio ni Ollama, sino únicamente con el fork Roland Engine del propio autor (`v0.6.4-emeans`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini) |
| Parametros totales | 26,4B |
| Parametros activos | 5,4B |
| Longitud de contexto | 32.768 tokens en configuración de ejemplo; hasta 53.248 tokens con EM-Q3 en GPU de 12 GB según el autor |
| Tipos de cuantizacion | E-MEANS (.emns): EM-Q2_XXS (2,27 bpw), EM-Q2_S (2,52 bpw), EM-Q2_L (2,50 bpw), EM-Q3 (3,04 bpw); mmproj vision en Q4 (4,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.emns` (e-means) + `metadata-stub.gguf` obligatorio (tokenizer y config, 0,011 GiB) |

Detalle por build (tamaño y sanity check local declarado por el autor):

| Build | bpw | Tamano (GiB / GB) | Sanity check | Decode |
|---|---:|---|---|---:|
| EM-Q2_XXS | 2,27 | 5,89 / 6,33 | 7/12 (suite 12 tareas) | 48,5 tok/s |
| EM-Q2_S | 2,52 | 6,51 / 7,00 | 10/12 (suite 12 tareas) | 48,1 tok/s |
| EM-Q2_L | 2,50 | 7,59 / 8,15 | 11/12 (suite 12 tareas) | 48,3 tok/s |
| EM-Q3 | 3,04 | 9,20 / 9,87 | 10/13 (suite `ab_bench`) | 47,6 tok/s |
| mmproj-Q4 (vision opcional) | 4,0 | 0,16 / 0,18 | cos = 0,995 vs F16 | — |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un Mixture of Experts con 26,4B parámetros totales y 5,4B efectivos activos por token, lo que permite un coste de cómputo por paso equivalente al de un modelo denso mucho menor. Esta ficha describe la cuantización, no el entrenamiento del modelo base: la información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la fase original.

La innovación técnica del repositorio es el esquema e-means, una cuantización de precisión mixta orientada a MoE y low-bit que comparte una única familia de kernels entre las cuatro builds. Los builds `EM-Q2_S` y `EM-Q2_XXS` aplican poda de expertos (104/128) con remapeo en GPU, mientras que `EM-Q2_L` mantiene los 128/128. Todas las builds incluyen el LoRA de recuperación tras GRPO (`inkling2_grpo_v1`, 120/120) integrado, orientado a compensar la degradación introducida por la cuantización agresiva. El autor declara el uso de kernels personalizados (`custom-kernel`) y soporte para CUDA y ROCm/HIP.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado `image-text-to-text`).
- Entrada multimodal de imagen y texto mediante el encoder de visión opcional `mmproj-Inkling-2-Mini-Q4.emns` (coseno de 0,995 frente a F16 según el autor).
- Razonamiento y recuperación de calidad tras cuantización gracias al LoRA GRPO integrado.
- Servido mediante API compatible con OpenAI (`http://127.0.0.1:<PORT>/v1`), integrable con clientes como Open WebUI, OpenCode, Cline, SillyTavern o scripts de Python.
- Ejecución en modo CLI con `llama-cli` del fork Roland Engine.
- Soporte de contextos largos (32.768 tokens por defecto en los ejemplos; hasta 53.248 con EM-Q3 en 12 GB).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con `mmproj-Q4` y EM-Q2_L (7,59 GiB) se puede hacer preguntas sobre capturas de pantalla o diagramas en una GPU de 12 GB, manteniendo 32.768 tokens de contexto sin salir del equipo.
- Chat conversacional de contexto largo en GPU consumer: las builds EM-Q2_* dejan margen en 12 GB para contexto de 32.768 tokens con navegador e IDE abiertos, lo que permite asistentes de documentación técnica con historial extenso.
- Despliegue en portátil o equipo con GPU de 8 GB: EM-Q2_XXS (5,89 GiB) con contexto reducido a 16.384 tokens según las recomendaciones del autor.
- Integración en IDE con backend compatible OpenAI: el servidor local expone `/v1`, por lo que puede conectarse a Cline u OpenCode como proveedor alternativo sin enviar datos a la nube.
- Automatización de atención al cliente en entornos con requisitos de privacidad: el modelo corre íntegramente en local y Apache 2.0 permite uso comercial sin restricciones de distribución de pesos.
- Prototipado de pipelines multimodal image-text en investigación: permite iterar sobre una arquitectura MoE de 26B con encoder de visión opcional sin depender de GPUs de 80 GB.
- Evaluación comparativa de esquemas de cuantización: el repositorio ofrece cuatro niveles con métricas declaradas del propio autor para estudiar la curva tamaño/calidad en MoE de bajo bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta dos pequeñas suites de sanity check auto-ejecutadas (n=12 para EM-Q2_* y n=13 para EM-Q3 en `ab_bench`), que declara explícitamente no comparables entre sí, y una medición de decodificación en una sola ejecución sobre RX 6700 XT:

| Build | Suite | Aciertos | Decode |
|---|---|---:|---:|
| EM-Q2_XXS | 12-tareas | 7/12 | 48,5 tok/s |
| EM-Q2_S | 12-tareas | 10/12 | 48,1 tok/s |
| EM-Q2_L | 12-tareas | 11/12 | 48,3 tok/s |
| EM-Q3 | `ab_bench` (13) | 10/13 | 47,6 tok/s |

También se reporta similitud coseno de 0,995 para `mmproj-Q4` frente a F16 en el encoder de visión.

## Requisitos de hardware

- VRAM para inferencia: entre 5,89 GiB (EM-Q2_XXS) y 9,20 GiB (EM-Q3) en pesos, más overhead de KV cache cuantizada en `q4_0` (claves y valores).
- GPU objetivo declaradas: 12 GB (las cuatro builds caben sin spill según el autor) y 8 GB con EM-Q2_XXS y contexto reducido a 16.384.
- Compatibilidad de backends: NVIDIA CUDA 12.8 (Windows y Linux, binarios precompilados) y AMD ROCm/HIP (Windows con ROCm/HIP; Linux con ROCm 10.2 del sistema). Existe fallback a CPU.
- Medición de referencia del autor: RX 6700 XT a ~47–48 tok/s en decodificación, en una única ejecución.
- Despliegue: exclusivamente con Roland Engine (`olsn-bit/roland-engine`, release `v0.6.4-emeans`), que incluye `llama-server` y `llama-cli` parcheados. No es compatible con llama.cpp estándar, LM Studio, Ollama ni TGI.
- Flags de ejemplo del autor: `-ngl 99 -np 1 -c 32768 -ub 128 -fa on -ctk q4_0 -ctv q4_0 --fit off`.

## Comparativa con modelos similares

No se dispone de datos de comparación frente a otras cuantizaciones del modelo base (por ejemplo GGUF de llama.cpp estándar) en la información proporcionada. A nivel de formato, la diferencia principal frente a cuantizaciones GGUF convencionales es la dependencia de un motor propio (Roland Engine) y la poda/remapping de expertos en las variantes Q2.

| Criterio | EM-Q2_L | EM-Q3 | Cuantizaciones GGUF del modelo base |
|---|---:|---:|---|
| Tamaño en disco | 7,59 GiB | 9,20 GiB | no disponible |
| Expertos preservados | 128/128 | no disponible | no disponible |
| Motor requerido | Roland Engine | Roland Engine | llama.cpp / LM Studio / Ollama |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 (base) |
| Notas | Sanity 11/12 (12 tareas) | Sanity 10/13 (13 tareas) | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos `.emns` no cargan en llama.cpp estándar, LM Studio ni Ollama; es obligatorio usar Roland Engine `v0.6.4-emeans`. El proyecto indica que el motor se actualiza continuamente, por lo que conviene revisar la última release.
- Las métricas de calidad publicadas son sanity checks muy pequeños (n=12 y n=13), de una sola ejecución y no comparables entre filas; no deben tomarse como evaluación robusta.
- La decodificación reportada (~47–48 tok/s) proviene de una única GPU (RX 6700 XT) y una sola ejecución; no hay datos de latencia de prefill, throughput con batching ni comportamiento en otras GPU.
- Riesgo de degradación por cuantización de bajo bit: EM-Q2_XXS puntúa 7/12 en la suite del autor; no se recomienda para tareas sensibles sin validación previa.
- La poda de expertos en `EM-Q2_S` y `EM-Q2_XXS` (104/128) introduce un remapeo en GPU que puede alterar el comportamiento del modelo respecto al original.
- El encoder de visión es opcional y se distribuye aparte (`mmproj-Q4`); sin él, el pipeline image-text-to-text no está operativo.
- No hay datos publicados sobre idiomas soportados, sesgos conocidos ni evaluación en castellano.
- Licencia Apache 2.0: sin restricciones de uso comercial sobre los pesos base, pero el esquema e-means y los kernels de Roland Engine tienen sus propias condiciones que deben revisarse antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/olnnn/Inkling-2-Mini-EMEANS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release Roland Engine `v0.6.4-emeans`: https://github.com/olsn-bit/roland-engine/releases/tag/v0.6.4-emeans
- Repositorio Roland Engine: https://github.com/olsn-bit/roland-engine
