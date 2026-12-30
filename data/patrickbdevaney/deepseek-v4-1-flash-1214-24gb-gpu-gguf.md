# patrickbdevaney/DeepSeek-V4.1-Flash-1214-24GB-GPU-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-24GB-GPU-GGUF es un paquete de cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1214 (modelo base de deepseek-ai), publicado por el usuario patrickbdevaney. No es un modelo entrenado desde cero, sino un empaquetado optimizado para ejecutar el modelo base en una unica GPU NVIDIA de 24 GB (compilado para sm_86, es decir, RTX 3090) mediante paginacion de expertos desde NVMe a VRAM y RAM.

El paquete combina los expertos enrutados de unsloth en cuantizacion UD-IQ1_S (5 archivos GGUF de 232,99 GB) con tensores densos propios en FP8 (E4M3 con escalas E8M0 por bloque de 32x32, 6,53 GB), sumando 239,51 GB (223,06 GiB) en ocho archivos de datos. El modelo base tiene 748.494.643.824 parametros segun los metadatos del Hub y arquitectura mixture-of-experts.

Su relevancia es practica: demuestra que un MoE de casi 750.000 millones de parametros puede servirse en un equipo de escritorio con 24 GB de VRAM y 64 GB de RAM si se acepta una cuantizacion de clase 1 bit (kl32 de 0,124 frente al maestro MXFP4) y paginacion desde disco. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (transformers densos + expertos enrutados); detalles de capas no disponibles |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 por defecto; 32768 con la opcion `--ctx 32768` |
| Tipos de cuantizacion | UD-IQ1_S y IQ2_XXS (expertos enrutados), Q5_K/Q6_K/Q8_0 (tensores densos de unsloth), IQ4_NL (embeddings por capa), FP8 E4M3 con escalas E8M0 (tensores densos propios); imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (5 particiones) + FP8 binario propio (`fp8.bin`, `fp8.idx`, `verify.json`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura mixture-of-experts con tensores densos y expertos enrutados. El paquete desglosa 120 tensores de expertos enrutados (115,2 GB) mas `per_layer_token_embd.weight` (110,6 GB, en IQ4_NL) y los tensores densos. No hay tabla Engram independiente en el paquete: `per_layer_token_embd` esta en la particion 5 de UD y el servidor no lee rama Engram. El autor construyo una tabla Engram de 4 bits con kl32 de 0,0021 frente a FP8 exacto, pero no la incluye porque ningun componente la lee. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion es el sistema de ejecucion, no el entrenamiento. El servidor CUDA (repositorio `deepseek-v4.1-flash-3090-cuda-server`) pagina los expertos desde NVMe hacia VRAM y RAM; los prompts de hasta 8192 tokens se precalculan en una pasada por lotes y los mas largos en bloques de 8192 tokens que atienden al cache de bloques anteriores (cada bloque relee todos los expertos desde disco). Los logits de la precomputacion por lotes quedan a kl32 0,01 de alimentar token a token, no son identicos bit a bit. El autor evaluo alternativas de cuantizacion de expertos en un panel propio T0 (1621 posiciones, 15 filas de tool calling): su requerimiento UD-style A0 (107,3 GiB) dio kl32 0,1329 (delta +0,0091), su A1 (110,0 GiB) dio 0,1277 (delta +0,0039) y ISTA-DASLab GSQ-RCO IQ1_S (96,7 GiB) dio 0,1547 (delta +0,0309, rechazado por significativamente peor). Por eso se envia UD-IQ1_S sin cambios (kl32 0,12381).

## Capacidades

- Generacion de texto conversacional: el autor verifico una respuesta `Paris` en una peticion de chat via API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling: el autor verifico una peticion que devolvio una llamada `get_weather` con ciudad `Paris`; el panel de evaluacion incluye 15 filas de tool calling.
- Razonamiento configurable: la peticion acepta el parametro `reasoning_effort` (por ejemplo `"none"`); no se detallan los modos disponibles.
- API compatible con endpoints (`endpoints_compatible`): el servidor expone `/v1/chat/completions` con formato JSON.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Vision, audio, agentes multi-paso y razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de gran escala en escritorio: con una RTX 3090 de 24 GB, 64 GB de RAM y unos 245 GB de NVMe rapido, el servidor carga el paquete en 29 s (8k) o 26 s (32k) y sirve peticiones a 7,65 tok/s de mediana en contexto 8k o 5,83 tok/s en 32k. Adecuado para laboratorios que quieran evaluar un modelo de casi 750.000 millones de parametros sin infraestructura de centro de datos.
- Asistentes de chat con contexto medio: la ventana de 8192 tokens por defecto cubre conversaciones de varias tandas con prompts de hasta 7820 tokens (precomputacion de 549,4 tok/s, 14 s hasta el primer token). Un chatbot interno puede usar este paquete como backend compatible con OpenAI.
- Integracion de tool calling en flujos de automatizacion: la API responde con llamadas a funciones en formato JSON (`get_weather` con parametros correctos en la prueba del autor), lo que permite conectar el servidor a orquestadores de agentes mediante `/v1/chat/completions`.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta metodos de medicion (kl32 en panel T0 de 1621 posiciones) y resultados de cuatro variantes de cuantizacion de expertos, util como referencia metodologica para equipos que compriman MoE.
- Pruebas de viabilidad de paginacion de expertos desde NVMe: el servidor demuestra el flujo VRAM-RAM-NVMe con caches de expertos en RAM de 26,15 y 22,18 GiB configuradas con `--profile auto`. Relevante para investigacion sobre inferencia out-of-core.
- Contexto largo experimental: con `--ctx 32768` y prompts de 31020 tokens, la precomputacion tarda 40 s (774 tok/s) y la generacion baja a 5,83 tok/s de mediana (4,66 tok/s en el percentil 10). Sirve para tareas de resumen o analisis de documentos largos donde la latencia no es critica.
- Verificacion de integridad de artefactos de cuantizacion: el paquete incluye `SHA256SUMS` para cada archivo y un `verify.json` de los pesos densos FP8, util en pipelines de distribucion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de calidad de cuantizacion en su propio panel T0 (kl32, menor es mejor, frente al maestro MXFP4):

| Variante de expertos | Tamano | kl32 | Delta frente a UD-IQ1_S (IC 95 %) |
|---|---|---|---|
| UD-IQ1_S (incluida en el paquete) | 107,3 GiB | 0,12381 | referencia |
| Re-cuantizacion A0 del autor | 107,3 GiB | 0,1329 | +0,0091 [-0,0001, +0,0460] |
| Re-cuantizacion A1 del autor | 110,0 GiB | 0,1277 | +0,0039 [-0,0089, +0,0349] |
| IQ1_M 384E publicado | no disponible | 0,14547 | +0,0217 |
| ISTA-DASLab GSQ-RCO IQ1_S | 96,7 GiB | 0,1547 | +0,0309 [+0,0113, +0,0900] |

Rendimiento medido en RTX 3090 24 GB, 64 GB DDR4, Ryzen 5900X y NVMe Gen4, con el servidor limitado a 40 GB de memoria en 6 nucleos:

| Contexto | Prompt | Prefill | Decode p50 | Decode p10 |
|---|---|---|---|---|
| 8192 (por defecto) | 7820 tokens, 1 prompt | 549,4 tok/s (14 s al primer token) | 7,65 tok/s | 5,77 tok/s |
| 32768 (`--ctx 32768`) | 31020 tokens, 1 prompt | 774,0 tok/s (40 s al primer token) | 5,83 tok/s | 4,66 tok/s |

El decode se mide tras los cuatro primeros tokens generados (196 tokens generados en 8k y 92 en 32k). Las dos ejecuciones se hicieron en una maquina compartida con otros trabajos usando RAM (MemAvailable minimo de 23,0 y 21,3 GiB respectivamente), por lo que no son una comparacion emparejada.

## Requisitos de hardware

- VRAM: 24 GB es el minimo declarado por el autor (compilado para sm_86, RTX 3090). El servidor deja 1,5 GiB de VRAM libres en su configuracion medida.
- RAM del sistema: 64 GB; el servidor reservo caches de expertos en RAM de 26,15 GiB (contexto 8k) y 22,18 GiB (contexto 32k) y dejo 20 GiB libres.
- Almacenamiento: unos 245 GB de NVMe rapido (Gen4) para el paquete de 239,51 GB y espacio de trabajo.
- GPU recomendada: NVIDIA RTX 3090 de 24 GB (la unica plataforma probada). Otras GPUs de 24 GB con sm_86 o superior son compatibles en teoria, pero no hay medidas publicadas.
- Cabida en GPU de consumo: si, en una RTX 3090 de 24 GB, siempre que se cumplan los requisitos de RAM y NVMe.
- Despliegue: servidor CUDA propio (`server/dsv41_server.py` del repositorio `deepseek-v4.1-flash-3090-cuda-server`) con API compatible con OpenAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete, cuyo formato incluye un `fp8.bin` propietario que estos motores no leen.
- Latencia y throughput: 14 s hasta el primer token en 8k y 40 s en 32k; 7,65 y 5,83 tok/s de decode mediano respectivamente. Una peticion cada vez.
- Software: Linux, CUDA 12 (`nvcc`), cmake, g++, python3 con `tokenizers` y `huggingface_hub`.

## Comparativa con modelos similares

No existe informacion publicada sobre otros paquetes GGUF de DeepSeek-V4.1-Flash-1214 que permita una comparativa directa de rendimiento. Las alternativas documentadas en el propio repositorio son variantes de cuantizacion del mismo modelo:

| Paquete o variante | Tamano | kl32 en panel T0 | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (UD-IQ1_S + densos FP8) | 239,51 GB (223,06 GiB) | 0,12381 | 8192 / 32768 | MIT | Repo `patrickbdevaney/DeepSeek-V4.1-Flash-1214-24GB-GPU-GGUF` |
| Requantizacion A1 del autor | 110,0 GiB solo expertos | 0,1277 | no disponible | MIT | No incluida (local) |
| ISTA-DASLab GSQ-RCO IQ1_S | 96,7 GiB solo expertos | 0,1547 | no disponible | no disponible | No incluida |
| IQ1_M 384E publicado | no disponible | 0,14547 | no disponible | no disponible | No incluida |
| GGUF de unsloth UD-IQ1_S | 232,99 GB (parte del repo) | 0,12381 | no disponible | no disponible | Copia byte a byte incluida |

Otros modelos MoE de tamano comparable: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion de clase 1 bit: el autor describe UD-IQ1_S como "un modelo capaz pero visiblemente degradado", con kl32 de 0,124 frente al maestro MXFP4. No es equivalente al modelo base en precision completa.
- Concurrencia: una sola peticion a la vez; no sirve para cargas de produccion con varios usuarios simultaneos.
- Dependencia del disco: cada bloque de precomputacion de mas de 8192 tokens relee todos los pesos de expertos desde NVMe; con contexto 32768 la latencia hasta el primer token sube a 40 s.
- Precomputacion por lotes no bit-identica: los logits quedan a kl32 0,01 de la precomputacion token a token, lo que puede introducir variaciones pequenas en salidas deterministas.
- Requisito de hardware estricto: Linux, GPU NVIDIA de 24 GB built for sm_86, 64 GB de RAM, unos 245 GB de NVMe y CUDA 12. No hay soporte documentado en Windows ni en GPUs AMD.
- Idiomas: no disponibles en los metadatos; no se puede garantizar el rendimiento multilingue.
- Alucinacion: riesgo no cuantificado en la informacion disponible; cualquier uso en produccion deberia validar salidas, especialmente en tool calling.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- Licencia MIT: permisiva para uso comercial segun el texto incluido (`LICENSE` upstream), pero conviene revisar la licencia del modelo base y de los componentes de unsloth incluidos.
- Madurez del repositorio: 0 descargas y 0 likes; creado y actualizado el mismo dia (30 de diciembre de 2026), sin comunidad de usuarios que haya validado el paquete.
- No incluye la variante A1 de expertos del autor, ni tabla Engram, ni rama Engram en el servidor; funciones del modelo base que dependan de esas ramas no estaran disponibles.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-24GB-GPU-GGUF)
- [Repositorio del servidor CUDA](https://github.com/patrickbdevaney/deepseek-v4.1-flash-3090-cuda-server)
- [Documento de resultados de cuantizacion](https://github.com/patrickbdevaney/deepseek-v4.1-flash-3090-cuda-server/blob/main/docs/QUANT_FINDINGS.md)
- [Modelo base](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Fuente de los expertos UD-IQ1_S (unsloth)](https://huggingface.co/unsloth)
