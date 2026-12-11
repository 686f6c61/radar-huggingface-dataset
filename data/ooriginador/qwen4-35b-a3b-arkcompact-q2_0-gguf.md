# Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF

## Resumen

Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF es una cuantizacion GGUF de tipo post-training (PTQ) del modelo base Qwen/Qwen4-35B-A3B, un transformer hibrido con mezcla de expertos (MoE) desarrollado por el equipo Qwen. La cuantizacion la ha realizado ArkheionNet (usuario Ooriginador) con el objetivo de permitir la ejecucion de un modelo MoE de aproximadamente 35B parametros totales en hardware de consumo con 8 GB de VRAM mas memoria del sistema. El formato empleado es Q2_0, con un peso medio de 2,41 bits por peso (BPW) y un tamano de 15,57 GiB.

El modelo base combina 40 capas hibridas: 30 capas de atencion lineal basadas en GatedDeltaNet y 10 capas de atencion completa con GQA, ademas de una MoE de grano fino con 256 expertos enrutados (top-8 por token) y un experto compartido en todas las capas. Incorpora extensiones como Hyper-Connections, una tabla PLE (n-gram) y una cabeza MTP. La cuantizacion se distribuye en dos disposiciones bit-exactas: un GGUF monolitico y una version fragmentada en 14 shards con alineacion semantica de 4 KiB orientada a paginas del sistema operativo y de la VRAM.

La relevancia de esta ficha radica en que documenta un caso practico de cuantizacion agresiva de un MoE grande para hardware modesto, con mediciones empiricas reales sobre una AMD Radeon RX 6600M. Es importante senalar que se trata de una linea base PTQ previa al entrenamiento consciente de cuantizacion (QAT), por lo que la calidad de generacion puede degradarse respecto a BF16 o Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (qwen4exp, Qwen4MoeForConditionalGeneration); 30 capas de atencion lineal GatedDeltaNet + 10 capas de atencion completa GQA |
| Parametros totales | 55.518.065.792 (incluye tabla PLE); ~35B sin PLE |
| Parametros activos | ~3B por token (top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 (2,41 BPW) |
| Idiomas soportados | en, pt, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (monolitico y sharded en 14 splits nativos de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de 40 capas que alterna atencion lineal y atencion completa. Las 30 capas de atencion lineal usan GatedDeltaNet con 16 cabezas de clave, 32 cabezas de valor, dimension de cabeza 128 y convolucion de kernel 4. Las 10 capas de atencion completa usan GQA con 16 cabezas, 2 cabezas KV, dimension de cabeza 256, puerta de salida sigmoide, factor de rotacion parcial de 0,25 y un indexador disperso con presupuesto de 2048. La MoE de grano fino se aplica en las 40 capas con 256 expertos enrutados (top-8 por token, tamano intermedio 512) y un experto compartido de tamano intermedio 512. Se anaden Hyper-Connections (hc_count 4, hc_lowrank 256), una tabla PLE en la capa 2 y una cabeza MTP.

En cuanto al entrenamiento del modelo base, la informacion proporcionada no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion realizada por ArkheionNet es una PTQ sin recuperacion QAT, aplicada sobre los pesos del modelo base. La innovacion tecnica destacable de esta publicacion es la disposicion fragmentada con alineacion de 4 KiB y orden estricto de forward-pass (HC, atencion/GDN, indexador QSA, router, experto compartido, expertos enrutados), que aísla semanticamente los shards densos, la tabla PLE y los expertos MoE, manteniendo paridad bit-exacta con el payload monolitico (0 discrepancias en 1.022 tensores).

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y modo conversacional, segun la etiqueta `conversational` del repositorio.
- Soporte multilingue en ingles, portugues, chino y otros idiomas (etiqueta `multilingual`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidad de ejecucion en llama.cpp con soporte ROCm.
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, vision o audio para esta cuantizacion.

## Casos de uso

- Despliegue de un MoE de ~35B en estaciones de trabajo con GPU de 8 GB: gracias a la cuantizacion Q2_0 y al streaming de expertos MoE y tabla PLE desde CPU, el modelo puede ejecutarse en equipos con VRAM limitada, como demuestra la linea base sobre una RX 6600M.
- Prototipado e investigacion de tecnicas de cuantizacion: la disposicion fragmentada con alineacion de 4 KiB y paridad bit-exacta sirve como referencia para estudiar el impacto de la alineacion de paginas en el rendimiento de carga e inferencia.
- Evaluacion comparativa PTQ frente a QAT: al ser una linea base previa al entrenamiento consciente de cuantizacion, permite medir la degradacion de calidad frente a la futura version alineada con QAT.
- Generacion de texto multilingue en entornos con recursos limitados: el modelo cubre ingles, portugues y chino, adecuado para tareas de redaccion y respuesta en estos idiomas en hardware modesto.
- Experimentacion con llama.cpp y ROCm: la publicacion incluye mediciones de carga, VRAM delta y throughput con llama-server sobre ROCm/HIP gfx1030, util para calibrar configuraciones de offload (`-ngl`, `-t`, `-c`).
- Servicio de inferencia de baja concurrencia: con un throughput de decodificacion de ~3,70 tok/s medido, resulta apto para uso interactivo individual o por lotes pequenos, no para alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta mediciones empiricas de rendimiento de inferencia sobre una AMD Radeon RX 6600M (8 GB VRAM, ROCm/HIP gfx1030, Ryzen 5 5600GT, `-ngl 40`, capas densas en GPU y MoE/PLE en CPU):

| Metrica | Monolitico (`-t 6`, `-c 8192`) | Sharded 4 KiB (`-t 8`, `-c 2048`) |
|---|---|---|
| Tiempo de carga hasta `/health` HTTP 200 | ~2,6 s | 4,57 s |
| Delta VRAM (`GPU[0]`) | +1.508 MiB (+1,47 GiB) | +1.484 MiB (+1,45 GiB) |
| Prompt / decodificacion en caliente | 2,14 / 1,75 tok/s | 19,11 tok/s prompt (TTFT 1,07 s) / 3,70 tok/s decodificacion |

## Requisitos de hardware

- VRAM estimada: el delta medido en GPU con `-ngl 40` es de ~1,45-1,47 GiB, ya que las capas densas de atencion/GDN residen en GPU y los expertos MoE y la tabla PLE se transmiten desde CPU.
- Memoria del sistema: el repositorio ocupa 33,5 GB en total; el GGUF monolitico pesa 15,57 GiB y la version fragmentada 15,58 GiB, por lo que se requiere RAM suficiente para el modelo completo mas los buffers de inferencia.
- GPU recomendadas: segun la medicion, funciona en una AMD Radeon RX 6600M de 8 GB; por la estrategia de offload, cualquier GPU con 8 GB o mas y soporte ROCm o CUDA puede servir como punto de partida.
- Cabe en GPU de consumo: si, con la configuracion de offload parcial descrita (capas densas en GPU, MoE/PLE en CPU).
- Opciones de despliegue: llama.cpp (llama-server) con ROCm; el formato GGUF es compatible con el ecosistema llama.cpp/Ollama, aunque solo se documenta llama-server en la informacion disponible.
- Latencia y throughput: prompt 19,11 tok/s con TTFT de 1,07 s y decodificacion de 3,70 tok/s en la version fragmentada; la version monolitica mostro 2,14 tok/s de prompt y 1,75 tok/s de decodificacion en caliente con `-t 6`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion de esta ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ArkCompact-Q2_0 (esta ficha) | 55,5B (incl. PLE) / ~3B | no disponible | Q2_0 (2,41 BPW) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B / ~3B | no disponible | BF16 (referencia) | Apache 2.0 | Hugging Face |
| Alternativas de ~35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos competidores de la misma categoria para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion Q2_0 es una linea base PTQ sin recuperacion QAT; la propia model card advierte de posible degradacion de calidad frente a BF16 o Q4_K_M.
- La compresion agresiva de los pesos de los 256 expertos MoE y de las tablas PLE puede afectar especialmente a la coherencia y al razonamiento.
- No se han publicado resultados de benchmarks de calidad en la informacion disponible, por lo que el impacto real de la cuantizacion no esta cuantificado.
- La longitud de contexto no esta documentada en la informacion disponible.
- El rendimiento de decodificacion medido (~3,70 tok/s) es bajo para cargas de produccion concurrentes.
- La tabla PLE ocupa 5,36 GiB en un shard dedicado y se transmite desde CPU en la configuracion medida, lo que condiciona la latencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio registra un numero reducido de descargas (292) y cero likes en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ooriginador/Qwen4-35B-A3B-ArkCompact-Q2_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
