# szymon-walczak/Qwen4-35B-A3B-NVFP4-ThinkingCap-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-ThinkingCap-Infernix es una build cuantizada en NVFP4 (W4A16) del fine-tune bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por el usuario szymon-walczak. El artefacto se ha convertido con el conversor Infernix (`fastq_rht16`, pesos densos NVFP4 con rotacion Hadamard y bancos de expertos enrutados fusionados) y esta pensado para servirse con Infernix, un motor de inferencia C++/CUDA escrito desde cero y orientado a NVIDIA DGX Spark (GB10, 128 GB de memoria unificada).

El objetivo declarado de esta build es reducir el razonamiento profundo a cambio de una respuesta mas rapida y reactiva, enfocada a uso agentico y tool calling, no a maxima profundidad de pensamiento. Sobre el modelo base Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura del identificador) se aplica cuantizacion NVFP4 y un drafter MTP con volumen n-gram para decodificacion especulativa.

La relevancia practica esta en las cifras reportadas por el autor: ~6.600 t/s de prefill y ~200 t/s de decode a 16K de contexto en un unico DGX Spark, ventana de hasta 1M de tokens con 100% de recuperacion en needle-in-a-haystack, y 94/100 en la suite rapida de tool-eval-bench v3.3.0. Es, por tanto, un ejemplo de despliegue de un MoE grande en hardware de escritorio con cuantizacion de 4 bits y decodificacion especulativa agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con drafter MTP y volumen n-gram |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun identificador del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), configurado con `--max-context 1048576` |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); variante opcional W4A4 (`a4x`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix) + `.infernix.ngram` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, sobre el que se ha aplicado un fine-tune (ThinkingCap) y posteriormente una cuantizacion NVFP4 W4A16 con rotacion Hadamard (`fastq_rht16`) sobre los pesos densos y fusion de bancos de expertos enrutados. El artefacto incluye texto, vision y un drafter MTP (multi-token prediction) para decodificacion especulativa, acompanado de un volumen n-gram de ~20 GB que se usa como borrador adicional en el motor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune base. Tampoco se detalla la innovacion concreta del fine-tune ThinkingCap mas alla de su nombre. La innovacion tecnica destacable de esta build es el pipeline de cuantizacion y el motor de inferencia: decodificacion especulativa combinada con MTP y n-gram drafting, cache KV en int8, cache de prefijos persistente y fast paths especificos (`screened-lm-head`, `fp16-gdn-state`).

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" reducido, orientado a respuestas rapidas.
- Soporte de tool calling / function calling, con flag `--tolerant-tool-calls` para parsing tolerante de llamadas.
- Uso agentico y razonamiento multi-paso, con 94/100 en la suite rapida de tool-eval-bench v3.3.0 y 89/100 en la suite hardmode completa.
- Capacidades de vision (el artefacto incluye vision segun la tabla de ficheros).
- Recuperacion en contexto largo: 100% (20/20) en needle-in-a-haystack hasta ~1M tokens.
- Decodificacion especulativa con aceptacion del 72-94% segun tipo de prompt.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente agentico con tool calling: el modelo esta optimizado para razonamiento reducido y respuestas rapidas (mediana de turno 0.8-0.9 s), lo que lo hace adecuado para bucles de agente donde la latencia por turno es critica.
- Recuperacion sobre documentos muy largos: con 1M de contexto y 100% de exito en needle-in-a-haystack, puede usarse para QA sobre codebases, contratos o corpus extensos sin trocear.
- Generacion de codigo en produccion: soporta tool calling y decodificacion especulativa con alta aceptacion en prompts de codigo (94,1% a profundidad 0), util en pipelines de CI/CD y asistentes de IDE.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y baja latencia, con cache de prefijos para reutilizar system prompts.
- Despliegue en hardware de escritorio: al caber en un DGX Spark (128 GB unificados, ~61 GiB en configuracion 1M/conc 2), permite servir un MoE de 35B en local sin cluster.
- Procesamiento de prompts estructurados: la decodificacion especulativa alcanza 255 t/s efectivos en prompts estructurados a profundidad 0, adecuado para generacion de JSON, SQL o formularios.
- Analisis multimodal: al incluir vision, puede usarse para descripcion de imagenes o extraccion de informacion de capturas y documentos.

## Benchmarks y rendimiento

Calidad (tool-eval-bench v3.3.0, seed 42):

| Suite | Puntuacion | Detalle |
|---|---|---|
| Quick suite | 94/100 | 62 passed / 6 partial / 1 failed (130/138 pts), responsiveness 88/100, deployability 92/100 |
| Full hardmode | 89/100 | 93 passed / 8 partial / 8 failed (194/218 pts), responsiveness 85/100, deployability 88/100 |
| Needle-in-a-haystack | 100% (20/20) | 4 tamanos x 5 profundidades, hasta ~1M tokens |

Throughput (llama-benchy, pp2048 + tg128):

| Depth | c | pp t/s | tg t/s | TTFT (ms) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 7.969 | 129,8 | 278 |
| 0 | 2 | 6.952 | 201,3 | 543 |
| 0 | 4 | 3.203 | 167,1 | 1.379 |
| 4096 | 1 | 7.074 | 127,7 | 814 |
| 4096 | 2 | 6.752 | 195,0 | 1.650 |
| 4096 | 4 | 4.836 | 120,0 | 2.941 |
| 8192 | 1 | 6.723 | 129,1 | 1.422 |
| 8192 | 2 | 6.505 | 187,5 | 2.862 |
| 8192 | 4 | 5.294 | 92,5 | 4.563 |

Contexto largo (llama-benchy):

| Depth | c | ctx_pp t/s | ctx_tg t/s | pp2048 t/s | tg128 t/s |
|---:|---:|---:|---:|---:|---:|
| 16384 | 1 | 6.602 | 130,6 | 5.724 | 135,0 |
| 16384 | 2 | 6.603 | 202,6 | 5.731 | 193,7 |
| 32768 | 1 | 6.478 | 127,2 | 5.483 | 129,9 |
| 32768 | 2 | 6.455 | 190,2 | 5.531 | 190,9 |
| 262144 | 1 | 5.789 | 120,2 | 3.596 | 120,9 |
| 262144 | 2 | 5.784 | 153,2 | 3.826 | 173,2 |

Decodificacion especulativa (tg=128, 3 runs, temp 0):

| Prompt | Depth | eff t/s | acceptance α | τ | win |
|---|---:|---:|---:|---:|---:|
| filler | 0 | 141,6 | 81,1% | 2,5 | 2 |
| code | 0 | 239,1 | 94,1% | 4,6 | 4 |
| structured | 0 | 255,4 | 77,4% | 5,3 | 6 |
| filler | 4K | 171,1 | 82,8% | 3,2 | 3 |
| code | 4K | 169,7 | 74,6% | 3,1 | 3 |
| structured | 4K | 201,7 | 82,2% | 3,9 | 4 |
| filler | 8K | 131,9 | 72,3% | 2,3 | 2 |
| code | 8K | 176,8 | 78,5% | 3,3 | 3 |
| structured | 8K | 254,1 | 82,3% | 5,4 | 5 |

Variante W4A4 (`a4x`): +8,5% prefill, +5,5% pp2048, decode plano; drift KL medido de 0,06-0,09 frente a W4A16 (wikitext/pg19/zhwiki); tool-eval 90/100, dentro del ruido.

## Requisitos de hardware

- VRAM/memoria: ~61 GiB de memoria unificada en configuracion por defecto (1M de contexto, concurrencia 2) sobre DGX Spark; el artefacto principal pesa ~22 GB y el volumen n-gram ~20 GB.
- GPU recomendada: NVIDIA DGX Spark (GB10, sm_121a). No se reportan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el motor Infernix esta compilado para sm_121a y CUDA 13, por lo que no hay evidencia de que funcione en GPUs consumer estandar (RTX 4090, etc.).
- Despliegue: motor propietario Infernix (`infernix-serve`), compilado con CMake + Ninja en Linux aarch64, CUDA 13, FFmpeg dev y libcurl dev. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en DGX Spark, ver tablas de benchmarks; TTFT de 278 ms a profundidad 0 y concurrencia 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-ThinkingCap-Infernix | 35B totales / 3B activos | 1M | Apache 2.0 | HF + motor Infernix | 94/100 tool-eval quick; 100% NIAH |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | HF | no disponible |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | HF | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El motor Infernix es propietario y especifico de DGX Spark (sm_121a, CUDA 13, Linux aarch64); no hay portabilidad documentada a otras GPUs ni a motores estandar como vLLM o llama.cpp.
- El formato `.infernix` no es compatible con safetensors ni GGUF; el volumen n-gram (~20 GB) es necesario para el comando de servicio y debe regenerarse desde el checkpoint base si se pierde.
- La cuantizacion NVFP4 W4A16 introduce perdida de calidad; la variante W4A4 tiene drift KL medido de 0,06-0,09 y tool-eval de 90/100, ligeramente inferior.
- El modelo esta afinado para razonamiento reducido, por lo que puede rendir peor en tareas que requieran cadenas de pensamiento largas.
- No se especifican idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion no cuantificado; el autor no reporta evaluaciones de factualidad fuera de tool-eval y needle-in-a-haystack.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base ThinkingCap y de Qwen4 no se detallan en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/szymon-walczak/Qwen4-35B-A3B-NVFP4-ThinkingCap-Infernix
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Motor Infernix (DGX Spark GB10): https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10
- Repositorio Infernix (logo/docs): https://github.com/Wallawalla47/Infernix
