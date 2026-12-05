# TinoBruno/moecher-qwen4-35b-a3b-16g

## Resumen

Qwen4-35B-A3B-16G-Fast-Moecher es un paquete de cuantizacion y empaquetado del modelo oficial Qwen/Qwen4-35B-A3B de Alibaba, publicado por el usuario TinoBruno para su runtime propio MinnieTheMoEcher (C++/CUDA). No es un modelo nuevo: es una edicion "16g_fast" pensada para ejecutar el modelo completo, incluidos los 10.496 expertos enrutados, integramente en VRAM en GPUs de consumo con 16 GB, mediante cuantizacion mixta IQ3_XXS/IQ2_XS calibrada con imatrix y perfilado empirico del router.

El modelo base es un transformer hibrido MoE de 40 capas que combina 30 capas de atencion lineal Gated DeltaNet (GDN) con 10 capas de atencion completa dispersa QSA, mas una capa adicional NextN MTP para decodificacion especulativa. Incorpora vision nativa (torre ViT de 27 bloques), soporte de tool calling y etiquetas think para razonamiento, con tokenizer BPE de 248.320 entradas.

Su relevancia practica esta en la ingenieria de despliegue: segun los datos del autor, alcanza 80,12 tok/s de decodificacion y 1.085,49 tok/s de prefill en una RTX 5060 Ti de 16 GB, con el 100% de los expertos residentes en VRAM, frente a los 20-32 tok/s de llama.cpp con offload parcial. Eso lo convierte en una opcion interesante para quien quiera probar un MoE grande con vision en hardware de consumo, aceptando la dependencia de un runtime no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet (atencion lineal) + 10 capas QSA (atencion completa dispersa) + 1 capa NextN MTP; 4-stream gated residual hyper-connections (hc_count=4, lowrank=256) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 262K-1M tokens (indice disperso QSA con budget de 2.048 tokens) |
| Tipos de cuantizacion | Mixta: IQ3_XXS (3,0625 bpw) en capas 0-23 y blk.40; IQ2_XS (2,3125 bpw) en capas 24-39; Q8_0/BF16/F32 en trunk denso, proyecciones QSA/GDN, expertos compartidos y lm_head; IQ4_NL en tabla PLE |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Minnie v2: moecher_manifest.json, resident.bin, experts.bin, ple_ngram.bin, vision.bin, expert_freq.bin, tokenizer.json |
| Tamano del repo | 4,3 GB |
| Vision | Torre ViT nativa de 27 bloques, 851,8 MiB BF16, carga lazy |
| Vocabulario | 248.320 tokens (BPE oficial Qwen4) |

## Arquitectura y entrenamiento

El backbone tiene 40 capas hibridas mas una capa de borrador NextN MTP (blk.40). Las 30 capas Gated DeltaNet usan recurrencia de espacio de estados con repeat_interleave sobre cabezas V (16 cabezas K, 32 cabezas V, head_dim=128). Las 10 capas QSA son de atencion completa con 16 cabezas Q y 2 cabezas KV (head_dim=256), M-RoPE 3D intercalado con reparto [11, 11, 10] y un indexador de bloques dispersos Top-K comprimido 4x con budget de 2.048 tokens, lo que permite contextos de 262K a 1M. Las hyper-connections de 4 flujos con rango bajo 256 preservan capacidad representacional a lo largo de las 41 capas.

La innovacion de este paquete no esta en el entrenamiento (es un finetune/empaquetado del base, sin datos publicados sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO) sino en la cuantizacion: calibracion imatrix de dos pasadas con proyeccion L2 de escala exacta, perfilado empirico de frecuencia del router (expert_freq.bin) y una tabla PLE de n-gramas 2/3 (160M filas, IQ4_NL, 10,73 GiB) mapeada desde SSD mediante PrefetchVirtualMemory de Windows, que ocupa 0 MiB de VRAM. La torre de vision se carga y descarga bajo demanda durante el prefill multimodal.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think (token especial `<|thought|>`).
- Tool calling / function calling nativo (token `<|tool_call|>`).
- Flujos agenticos y razonamiento multi-paso.
- Vision: entrada image-text-to-text mediante torre ViT de 27 bloques con merger espacial.
- Decodificacion especulativa via NextN MTP con aceptacion del 90,3% a mtp_k=1.
- Capacidades multilingues (ingles, chino y otros idiomas).
- Contexto largo de hasta 1M tokens gracias al indexador disperso QSA.
- Razonamiento sobre codigo y matematicas (heredado del modelo base; sin benchmarks publicados en esta ficha).

## Casos de uso

- Asistente agentico con tool calling: el soporte nativo de `<|tool_call|>` y las etiquetas think permiten construir agentes que planifican, invocan APIs y verifican resultados en varios pasos, con contexto largo para mantener el estado de la tarea.
- Analisis de documentos extensos: con ventana de 262K-1M tokens y atencion dispersa QSA, se pueden procesar informes, expedientes o bases de codigo completas sin trocear.
- Procesamiento multimodal de imagenes: la torre ViT permite describir capturas, extraer datos de formularios o responder preguntas sobre diagramas, cargando la torre solo durante el prefill de imagen.
- Prototipado en GPU de consumo: con 16 GB de VRAM y el runtime MinnieTheMoEcher se puede ejecutar el modelo completo a 80 tok/s en una RTX 5060 Ti, util para laboratorios y desarrolladores individuales.
- Generacion de codigo asistida: el modelo base Qwen4 esta orientado a codigo; este paquete puede integrarse en editores o pipelines de CI/CD mediante el servidor HTTP del runtime (`--port 8001`).
- Atencion al cliente multilingue: conversaciones multi-turno en ingles y chino con contexto largo para historial de cliente y base de conocimiento.
- Investigacion sobre cuantizacion MoE: el paquete sirve como referencia reproducible de cuantizacion mixta IQ3_XXS/IQ2_XS con imatrix y perfilado de router para estudiar el impacto en calidad.

## Benchmarks y rendimiento

Datos publicados por el autor en RTX 5060 Ti 16 GB (Windows 11, 32 GB DDR5):

| Motor / Paquete | Decode (tok/s) | Prefill (tok/s, prompt ~1,6K) | Aceptacion NextN MTP | Residencia de expertos |
|---|---:|---:|---:|---|
| MinnieTheMoEcher 16g_fast (este repo) | 80,12 | 1.085,49 | 90,3% (mtp_k=1) | 100,0% (10.496/10.496) en VRAM |
| MinnieTheMoEcher 16g_q4k | 58,84 | 745,95 | 92,0% (mtp_k=1) | 54,4% VRAM + RAM pinned + AVX2 |
| PolyStrata (strata-poly v0.1.33) | ~50,0 | ~976,7 | Si | Pack `.strata` por niveles |
| llama.cpp (b8672+, `-ot` offload) | ~20-32 | ~220-450 | No | Offload parcial de MoE |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB para la configuracion 16g_fast (resident.bin 3,20 GiB + experts.bin 10,04 GiB en VRAM; PLE en SSD/RAM, 0 MiB VRAM; vision bajo demanda).
- RAM/almacenamiento: 10,73 GiB de PLE mapeados desde NVMe SSD o cache standby del sistema operativo; se recomienda SSD NVMe rapido.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor); cualquier GPU con 16 GB o mas (RTX 4080/5080, RTX 4090, A100, H100). En GPUs con mas VRAM se puede usar la variante q4k o cuantizaciones mayores.
- Cabe en GPU de consumo: si, en modelos de 16 GB o mas.
- Despliegue: exclusivamente mediante el runtime MinnieTheMoEcher (servidor HTTP con Web UI en `--port 8001`); no compatible con llama.cpp, vLLM, Ollama ni TGI segun los datos del autor.
- Latencia y throughput: 80,12 tok/s decode y 1.085,49 tok/s prefill en RTX 5060 Ti 16 GB con Windows 11.
- Plataforma: el autor documenta Windows 11 y perfilado en Blackwell sm_120a; no se detalla soporte Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-16G-Fast-Moecher (este) | 35B totales / 3B activos | 262K-1M | 80,12 tok/s decode en RTX 5060 Ti 16 GB | Apache 2.0 | HF + runtime MinnieTheMoEcher |
| Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | 262K-1M | No disponible en esta ficha | Apache 2.0 | HF |
| MinnieTheMoEcher 16g_q4k (misma familia) | 35B totales / 3B activos | 262K-1M | 58,84 tok/s decode, 54,4% expertos en VRAM | Apache 2.0 | HF |
| llama.cpp con offload parcial | 35B totales / 3B activos | 262K-1M | ~20-32 tok/s decode | Apache 2.0 | Codigo abierto |

## Limitaciones y advertencias

- Dependencia total del runtime propietario MinnieTheMoEcher: los pesos en formato Minnie v2 no son utilizables con llama.cpp, vLLM, Ollama ni TGI.
- Cuantizacion agresiva: IQ2_XS (2,3125 bpw) en 16 de las 41 capas puede degradar la calidad frente al BF16 original; no hay evaluaciones de calidad publicadas que lo cuantifiquen.
- El rendimiento medido corresponde a una unica configuracion (RTX 5060 Ti 16 GB, Windows 11, 32 GB DDR5); en otros sistemas puede variar notablemente.
- El PLE de 10,73 GiB depende de lectura desde SSD o cache standby; un almacenamiento lento puede penalizar la latencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Idiomas: la model card solo declara ingles, chino y multilingue; el rendimiento en castellano no esta verificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente (diciembre de 2026) y sin validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del runtime MinnieTheMoEcher, que es software separado.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/TinoBruno/moecher-qwen4-35b-a3b-16g
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante q4k: https://huggingface.co/TinoBruno/moecher-qwen4-35b-a3b-q4k
- Runtime MinnieTheMoEcher: https://github.com/tinobruno/MinnieTheMoEcher
