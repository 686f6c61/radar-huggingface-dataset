# Unluckkie/Groot-19B-A3B-261023-APEX-PolyTrellis-GGUF

## Resumen

Groot-19B-A3B-261023-APEX-PolyTrellis-GGUF es una suite de cuantizaciones GGUF personalizadas del modelo Groot-19B-A3B-261023, publicada por el usuario Unluckkie bajo el paraguas de "Potato Gang". No se trata de un modelo entrenado desde cero, sino de un trabajo de compresión dirigido a hacer viable en hardware de consumo un modelo multimodal de mezcla de expertos (MoE) de unos 18,99 mil millones de parametros totales con aproximadamente 3 mil millones activos por token.

El modelo base emplea una arquitectura hibrida que combina Gated DeltaNet con atencion completa, 41 capas, 128 expertos con 8 activos, una cabeza NextN/MTP para decodificacion especulativa y un proyector de vision. El vocabulario es de 248.320 tokens. La cuantizacion se distribuye en tres niveles (HQ-v2, Balanced-v2 y Lite-v2) con tamanos de 8,63, 7,35 y 6,81 GiB respectivamente, mas un proyector multimodal separado de 903 MiB en BF16.

La relevancia de esta publicacion radica en su enfoque de cuantizacion no uniforme: emplea una imatrix calibrada con activaciones reales, cuantizacion Trellis entera (IQ*_KT) en los bloques sensibles y reempaquetado de filas (_R4) en las proyecciones de atencion y DeltaNet. El resultado, segun el autor, permite ejecutar un MoE multimodal de 19B en portatiles con 16 GB de RAM, algo que la cuantizacion uniforme no logra sin degradar el enrutamiento de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + atencion completa, 41 capas, 128 expertos (8 activos), cabeza NextN/MTP, vision |
| Parametros totales | 18.985.723.008 (~18,99B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en la model card) |
| Tipos de cuantizacion | IQ4_KT, IQ3_KT, IQ2_KT, IQ5_K_R4, IQ4_KS_R4, Q5_K, Q6_K (tres tiers: HQ-v2 3,90 BPW, Balanced-v2 3,33 BPW, Lite-v2 3,08 BPW) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere ik_llama.cpp; incompatible con llama.cpp estandar, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo base Groot-19B-A3B-261023 combina capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atencion completa en una pila de 41 capas. Es un MoE de 128 expertos con 8 activos por token, lo que da los ~3B parametros activos sobre los ~19B totales. Incluye una cabeza NextN/MTP (multi-token prediction) que habilita decodificacion especulativa, y un proyector de vision para entrada imagen-texto. El vocabulario de 248.320 tokens es inusualmente grande y obliga a un cuidado especial en la cuantizacion de la matriz de salida.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF/DPO) en la informacion proporcionada; esa informacion corresponderia a la model card original de GrootTeam, no a esta publicacion de cuantizaciones. Lo que si documenta esta ficha es el proceso de cuantizacion: una imatrix de 98 MB calibrada con activaciones reales (frente a estimaciones analiticas en la version V1), proteccion reforzada de los bloques de borde (blk.0-3, blk.36-39) y del bloque MoE final (blk.40) con IQ4_KT/IQ3_KT, compresion de los expertos intermedios a IQ3_KT/IQ2_KT, y fijado de token_embd a Q5_K y output.weight a Q6_K. Las proyecciones compartidas de atencion y DeltaNet usan disposiciones _R4 (filas intercaladas en grupos de 4) para prefill rapido con AVX2, AVX-VNNI y CUDA-MMQ.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y generacion de codigo (la model card incluye un ejemplo de peticion para escribir un ring buffer SPSC lock-free en C++20).
- Entrada multimodal imagen-texto mediante el proyector mmproj en BF16.
- Decodificacion especulativa mediante la cabeza NextN/MTP (`--draft-max 3` en el ejemplo de arranque).
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) a traves de `llama-server` de ik_llama.cpp.
- Soporte de plantillas de chat via `--jinja`.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito: no documentado en la informacion disponible.

## Casos de uso

- Asistencia de codigo en portatil: con el tier Balanced-v2 (7,35 GiB) y KV cache cuantizada a q8_0, el modelo cabe en 16 GB de RAM y permite generar codigo en C++ u otros lenguajes sin GPU dedicada, aprovechando los ~3B parametros activos para mantener velocidad de decodificacion aceptable.
- Procesamiento de documentos con imagenes en local: el proyector mmproj BF16 permite pasar capturas, diagramas o formularios escaneados junto con texto para extraccion de informacion, sin enviar datos a la nube.
- Despliegue en entornos con CPU exclusivamente: al requerir solo ik_llama.cpp y no necesitar CUDA, es adecuado para servidores sin GPU o estaciones de trabajo con AVX2/AVX-VNNI.
- Prototipado de agentes con tool calling: el servidor expone una API compatible con OpenAI, lo que permite integrarlo en frameworks de agentes que esperan ese contrato, con contexto de 32K tokens para cadenas multi-paso.
- Evaluacion de cuantizaciones en investigacion: los tres tiers con metricas KLD publicadas (0,0342 / 0,0692 / 0,0878) y el fichero imatrix incluido permiten reproducir estudios de degradacion por cuantizacion en arquitecturas MoE hibridas.
- Chat con contexto largo en hardware modesto: con Lite-v2 (6,81 GiB) y KV cache q8_0, el autor indica que un contexto de 32K cabe comodamente en 16 GB de RAM, util para resumir o consultar documentos extensos.
- Inferencia con decodificacion especulativa: la cabeza MTP integrada permite acelerar la generacion en CPU sin un modelo draft separado, util en aplicaciones interactivas de baja latencia.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL (KLD) y perplejidad relativa frente al modelo BF16 (35,39 GiB, PPL = 13,0048 ± 0,8185 en wikitext-2-raw), medidas con `llama-perplexity --kl-divergence` de ik_llama.cpp.

| Quant | Tamano | BPW | PPL relativa a BF16 | KLD media | KLD mediana | Coincidencia top-p |
|---|---|---|---|---|---|---|
| HQ-v2 | 8,63 GiB | 3,90 | 1,0164x | 0,0342 | 0,0178 | 90,54% |
| Balanced-v2 | 7,35 GiB | 3,33 | 1,0336x | 0,0692 | 0,0374 | 85,39% |
| Lite-v2 | 6,81 GiB | 3,08 | 1,0558x | 0,0878 | 0,0489 | 84,76% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: HQ-v2 requiere unos 8,63 GiB de pesos; Balanced-v2 7,35 GiB; Lite-v2 6,81 GiB. Sumar el proyector de vision (903 MiB) si se usa multimodalidad.
- Con KV cache cuantizada a q8_0 y Flash Attention activado, el autor indica que un contexto de 32K cabe en 16 GB de RAM.
- GPU: no se especifican modelos concretos; el autor menciona soporte de CUDA-MMQ para prefill, por lo que se beneficia de GPUs NVIDIA, pero el enfoque principal es CPU.
- Cabe en portatiles consumer con 16 GB de RAM (perfil "potato mode" segun el autor). No se detallan requisitos para GPU de consumo como RTX 4090.
- Despliegue: exclusivamente mediante ik_llama.cpp (`llama-server`). Incompatible con llama.cpp estandar, Ollama y LM Studio por el uso de tensores IQ*_KT e IQ*_R4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Groot-19B-A3B APEX PolyTrellis (esta ficha) | 18,99B | ~3B | 32K | Apache 2.0 | GGUF (ik_llama.cpp) | MoE hibrida con vision y MTP; requiere runtime especifico |
| Modelo base Groot-19B-A3B-261023 | 18,99B | ~3B | no disponible | Apache 2.0 | safetensors (BF16) | Referencia de calidad; 35,39 GiB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores IQ*_KT e IQ*_R4 solo cargan en ik_llama.cpp; no funcionan en llama.cpp estandar, Ollama ni LM Studio. Esto limita el ecosistema de herramientas disponible.
- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el autor no publica evaluaciones de veracidad.
- Perdida de calidad por cuantizacion: incluso HQ-v2 presenta una PPL 1,0164x la de BF16 y un 9,46% de divergencia en la seleccion top-p; Lite-v2 baja al 84,76% de coincidencia top-p, lo que puede afectar a tareas sensibles.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base GrootTeam/Groot-19B-A3B-261023 de forma independiente.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo dia (17 de noviembre de 2026), lo que sugiere poca validacion comunitaria hasta la fecha.
- No se documentan limitaciones especificas de contexto mas alla de la ventana recomendada de 32K tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Unluckkie/Groot-19B-A3B-261023-APEX-PolyTrellis-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- Motor de cuantizacion ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
