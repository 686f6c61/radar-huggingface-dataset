# samcharles93/MiniCPM5-15B-A2.5B-MCF

## Resumen

MiniCPM5-15B-A2.5B-MCF es una cuantizacion en formato MCF (Model Container Format) del modelo MiniCPM5-15B-A2.5B de OpenBMB, un transformer MoE (Mixture of Experts) de 15.000 millones de parametros totales con 2.500 millones de parametros activos por token. La cuantizacion ha sido realizada por el usuario samcharles93 para su uso con Mantle, un runtime de inferencia open source desarrollado por el mismo autor.

El modelo base emplea una arquitectura MoE con 27 capas de expertos enrutados (160 expertos por capa) y un tronco denso de atencion y proyecciones. La version MCF reduce el peso de los pesos originales en BF16 (27,96 GiB) hasta 8,77 GiB mediante una combinacion de cuantizacion no uniforme de 4 bits (`nq4-32`) para los expertos MoE, cuantizacion simetrica de 8 bits (`q8`) para el tronco denso, y mantencion en BF16/F32 de routers, normas y embeddings.

Es relevante porque demuestra que un modelo MoE de 15B puede ejecutarse en GPUs de consumo como una RTX 3060 de 12 GiB con 27/27 capas de expertos residentes en VRAM, alcanzando 111,3 tok/s en decodificacion, o incluso en una GPU de portatil de 4 GiB mediante streaming de expertos desde RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con 27 capas de expertos enrutados, 160 expertos por capa, y tronco denso |
| Parametros totales | 15B (aproximado, segun el nombre del modelo) |
| Parametros activos | 2,5B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | No disponible en la informacion proporcionada; el benchmark de rendimiento usa `chat-2k` y se menciona auto-ajuste hasta 155,6k con KV en q8 en RTX 3060 |
| Tipos de cuantizacion | `nq4-32` (4 bits no uniforme, 16 niveles, escalas BF16 por grupo) para expertos MoE; `q8` (8 bits simetrico por bloques) para tronco denso; `bf16`/`f32` mantenidos para routers, normas, embeddings y tensores de control |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF v1.4 (`aligned64`), archivo unico `MiniCPM5-15B-A2.5B.nq4-32-q8.mcf` de 8,77 GiB |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer MoE con 27 capas de expertos enrutados, cada una con 160 expertos, y un tronco denso que incluye atencion (`self_attn`), la MLP de la capa 0, 27 expertos compartidos (`shared_experts`) y la cabeza de salida (`lm_head`). Los routers (`gate.weight` y `gate.e_score_correction_bias`) se mantienen en precision original para preservar la fidelidad del enrutamiento.

La cuantizacion MCF se realizo a partir de los pesos BF16 originales (27,96 GiB) usando una importancia de activacion recogida con `mantle probe` sobre 1.024 tokens (chunk 256, 64 filas muestreadas en texto de codigo y agente). El mapa de precision resultante tiene 13.269 tensores: 12.960 expertos MoE en `nq4-32` (7,12 GiB), 197 tensores del tronco denso en `q8` (1,12 GiB), 85 tensores mantenidos en BF16 (527,10 MiB) y 27 tensores de sesgo de correccion en F32 (16,88 KiB). El total de datos tensoriales es 8,76 GiB.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (el benchmark de calidad usa prosa tecnica; el ejemplo de ejecucion pide una busqueda binaria iterativa en Rust).
- Soporte de modo conversacional con plantilla de chat heredada del modelo base.
- Capacidad de ejecucion en entornos con VRAM limitada mediante streaming de expertos MoE desde RAM del host y cache de expertos calientes en VRAM.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente multi-paso, vision, audio u otras capacidades especiales en la documentacion proporcionada.

## Casos de uso

- Generacion de codigo en estaciones de trabajo con GPU de consumo: con 27/27 capas MoE residentes en una RTX 3060 de 12 GiB, el modelo puede generar codigo a 111,3 tok/s en decodificacion, adecuado para asistentes de programacion locales sin depender de la nube.
- Despliegue en portatiles con GPU de 4 GiB: mediante el streaming de expertos MoE desde RAM del host, el modelo puede ejecutarse en una RTX 3050 Laptop con 36,7 tok/s en decodificacion, permitiendo asistentes conversacionales locales en equipos de gama media.
- Atencion al cliente automatizada en ingles y chino: el soporte bilingue y el modo conversacional permiten gestionar conversaciones multi-turno en ambos idiomas, con la ventaja de que el modelo cabe en hardware de consumo.
- Procesamiento de contexto largo en GPU de 12 GiB: el auto-ajuste de Mantle permite hasta 155,6k de contexto con KV en q8 en una RTX 3060, adecuado para analisis de documentos extensos o resumen de codebases.
- Inferencia local con requisitos de privacidad: al ejecutarse en hardware propio con Mantle, los datos no salen del equipo, lo que lo hace adecuado para entornos con requisitos de confidencialidad.
- Evaluacion de tecnicas de cuantizacion MoE: el modelo sirve como caso de estudio para investigadores que quieran medir el impacto de `nq4-32` y `q8` en la calidad (KL media de 0,03383 frente a BF16) y el rendimiento en distintos backends.
- Prototipado de aplicaciones de generacion de texto con modelos MoE de 15B en entornos de desarrollo con GPU limitada, usando el formato MCF y el runtime Mantle para verificar integridad (BLAKE3) y ejecutar benchmarks.

## Benchmarks y rendimiento

Calidad de cuantizacion medida con `mantle compare` frente al contenedor BF16 `MiniCPM5-15B-A2.5B.mcf` sobre 511 posiciones de siguiente token de prosa tecnica reservada (PPL de referencia 13,6245):

| Variante | KL media | KL mediana | KL p99 | KL max | Top-1 agree | PPL del modelo |
|---|---:|---:|---:|---:|---:|---:|
| `nq4-32-q8` | 0,03383 | 0,01719 | 0,26014 | 0,76212 | 89,43% | 13,4429 |

Rendimiento medido con Mantle v1.3.0 (`--backend cuda --cache-type q8`, `chat-2k --cold`, colocacion automatica por capa en GPU, streaming de expertos MoE separados y cache de expertos calientes en VRAM, atencion de prefill en una sola pasada y replay de CUDA graphs):

| Hardware | Prefill (`chat-2k --cold`) | Decode | VRAM | Colocacion MoE |
|---|---:|---:|---:|---|
| NVIDIA RTX 3060 12 GiB + Intel Core i7-6700K (AVX2) | 660,4 tok/s | 111,3 tok/s | 9,02 / 11,65 GiB | 27/27 GPU (totalmente residente) |
| NVIDIA RTX 3050 Laptop 4 GiB + Intel Core i5-12500H (AVX-VNNI) | 182,0 tok/s | 36,7 tok/s | 3,31 / 3,70 GiB | 7/27 GPU + 20/27 pooled |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,02 GiB en RTX 3060 12 GiB con todas las capas MoE en GPU; 3,31 GiB en RTX 3050 Laptop 4 GiB con 20/27 capas MoE en RAM del host.
- GPU recomendadas: NVIDIA RTX 3060 12 GiB (totalmente residente, 111,3 tok/s decode); NVIDIA RTX 3050 Laptop 4 GiB (streaming de expertos, 36,7 tok/s decode). No se dispone de datos para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: si, en RTX 3060 12 GiB y en RTX 3050 Laptop 4 GiB con streaming de expertos.
- Opciones de despliegue: Mantle v1.3.0 o superior (runtime requerido, con backend CUDA y cache KV en q8). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentacion proporcionada.
- Latencia y throughput: prefill de 660,4 tok/s y decode de 111,3 tok/s en RTX 3060 12 GiB; prefill de 182,0 tok/s y decode de 36,7 tok/s en RTX 3050 Laptop 4 GiB. En la RTX 3050, la version v1.3.0 mejora el prefill de 73,7 a 182,0 tok/s (2,47x) y el decode de 28,9 a 36,7 tok/s (+27%) respecto a v1.2.1.
- Contexto maximo auto-ajustado: hasta 155,6k con KV en q8 en RTX 3060 12 GiB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion disponible es frente al propio modelo base en BF16:

| Modelo | Parametros | Contexto | Licencia | Formato | Tamano en disco |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | No disponible | Apache 2.0 | MCF (BF16) | 27,96 GiB |
| MiniCPM5-15B-A2.5B-MCF (`nq4-32-q8`) | 15B totales / 2,5B activos | No disponible | Apache 2.0 | MCF v1.4 | 8,77 GiB |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: KL media de 0,03383 y acuerdo top-1 del 89,43% frente al BF16, con un maximo de KL de 0,76212 en algunas posiciones.
- El modelo solo soporta ingles y chino; no se declaran otros idiomas.
- El formato MCF requiere el runtime Mantle v1.3.0 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la documentacion disponible.
- En GPUs de 4 GiB, 20 de las 27 capas MoE se descargan a RAM del host, lo que reduce el throughput (36,7 tok/s decode) y depende del ancho de banda de memoria del sistema.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base `openbmb/MiniCPM5-15B-A2.5B` por si existen condiciones adicionales no reflejadas en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samcharles93/MiniCPM5-15B-A2.5B-MCF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Runtime Mantle (releases): https://github.com/samcharles93/mantle/releases
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Repositorio Mantle: https://github.com/samcharles93/mantle
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
