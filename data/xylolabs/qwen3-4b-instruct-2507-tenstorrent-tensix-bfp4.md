# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitectura Tensix, en concreto chip Blackhole). El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas y atencion GQA (32 cabezas de consulta, 8 de clave-valor), disenado para generacion de texto en modo no-thinking.

La contribucion de Xylolabs no es el modelo en si, sino el formato de pesos: cuantizacion en coma flotante por bloques (block floating point, BFP) con precision bfloat4_b para las capas de atencion y MLP, manteniendo el resto en bf16 y almacenando los pesos como tiles nativos de Tensix (`tensix_pack.json`, `quant4.json`). El repositorio incluye tambien una variante BFP8 (bfloat8_b) con mayor fidelidad numerica.

Es relevante porque demuestra la viabilidad de servir un LLM de 4B en hardware NPU no-GPU con perdida de calidad medible y acotada: la divergencia KL media frente a bf16 es de 0,04267 para BFP4 y 0,00092 para BFP8, sobre 16.272 posiciones de texto en ingles y coreano. El modelo base destaca por su ventana de contexto nativa de 262.144 tokens, inusual en la categoria de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (la model card del autor no los detalla; el modelo base de Qwen declara cobertura multilingue amplia) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estandar pese a la etiqueta del repo; convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer decoder-only denso con 36 capas, atencion con grouped-query attention (32 cabezas de consulta y 8 de clave-valor) y 262.144 tokens de contexto nativo. Pertenece a la generacion 2507 de Qwen3, que elimina el modo thinking y se centra en instrucciones, razonamiento logico, matematicas, ciencia, codigo y uso de herramientas. El entrenamiento del modelo base combina preentrenamiento y postentrenamiento (la model card de Qwen no detalla el numero exacto de tokens ni la composicion del dataset en la informacion disponible).

La innovacion de esta ficha es el pipeline de cuantizacion de Xylolabs, implementado en el repositorio `tensix-bfp-gptq`. Se aplica GPTQ con formato block floating point: los pesos de atencion y MLP se agrupan en bloques con exponente compartido y mantisa de 4 u 8 bits (bfloat4_b / bfloat8_b), mientras que el resto de tensores permanece en bf16. Los pesos resultantes se empaquetan directamente en el layout de tiles que consume TT-NN en hardware Tensix, evitando conversion en tiempo de carga. El proceso de unpack a bf16 preserva los valores salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto e instrucciones en modo no-thinking (el modelo base no soporta modo thinking).
- Razonamiento logico, comprension de texto, matematicas y ciencia, con mejoras declaradas por Qwen respecto a la version anterior.
- Generacion de codigo y uso de herramientas (tool calling / function calling) segun las capacidades del modelo base.
- Comprension de contexto largo: hasta 262.144 tokens nativos, con mejoras declaradas en el modelo base para 256K.
- Cobertura multilingue amplia y mejora en conocimiento de cola larga en varios idiomas (segun Qwen; la lista concreta no esta disponible en esta ficha).
- Alineacion con preferencias del usuario en tareas subjetivas y abiertas.
- Inferencia sobre NPU Tenstorrent Blackhole mediante `tensix-runner`, con decodificacion trazada y batch 1.
- Compatibilidad con el ecosistema Transformers tras desempaquetar a bf16.

## Casos de uso

- Servicio de inferencia en hardware Tenstorrent: desplegar el modelo en una TT-QuietBox 2 (Blackhole) para generacion de texto en produccion con bajo consumo (60,6 W en decodificacion) y sin depender de GPU. Adecuado por la integracion nativa con TT-NN y `tensix-runner`.
- Asistente conversacional de contexto largo: analisis de documentos extensos, contratos o bases de codigo de hasta 262.144 tokens en una sola pasada, usando la ventana nativa del modelo base.
- Generacion de codigo asistida en entornos con restricciones energeticas: el modelo base cubre codigo y tool calling; el formato BFP8 conserva una KL de 0,00092 frente a bf16, suficiente para pipelines donde la fidelidad importa.
- Prototipado e investigacion en cuantizacion: comparar BFP4 frente a BFP8 con la metrica KL publicada y validar el impacto de la precision reducida en tareas propias antes de fijar un formato.
- Evaluacion de hardware NPU frente a GPU: usar el rendimiento publicado (prefill 7.209 tok/s en pp512, decodificacion 39,2 tok/s en tg128) como referencia para decisiones de infraestructura.
- Educacion y demos: ejecutar un LLM de 4B en una placa Blackhole con un unico comando de `tensix-runner`, util para talleres y demostraciones de inferencia en aceleradores no convencionales.
- Procesamiento por lotes de texto en ingles y coreano: el benchmark KL se valido sobre WikiText-2 y Wikipedia en coreano, lo que respalda su uso en esos idiomas con la perdida de calidad documentada.

## Benchmarks y rendimiento

Calidad de cuantizacion (KL media frente a bf16, 16.272 posiciones):

| Formato | Tamano empaquetado (GB) | KL media vs bf16 |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 3,612 | 0,04267 |
| BFP8 (`bfp8-packed/`) | 5,428 | 0,00092 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion trazada, relojes de stock, media de 3 ejecuciones):

| Metrica | BFP8 |
|---|---:|
| Prefill pp512 (tok/s) | 7.209 |
| Primer token con prompt de 512 tokens (ms) | 71,0 |
| Decodificacion tg128 (tok/s) | 39,2 |
| Decodificacion a profundidad 4096 (tok/s) | 35,3 |
| Potencia en decodificacion (W) | 60,6 |

Validacion en dispositivo: 32 tokens greedy identicos a Transformers con los mismos pesos, y las capas 0, 18 y 35 con PCC de al menos 0,99997. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, chip Blackhole (probado en TT-QuietBox 2, placa p300c). No esta pensado para GPU convencional.
- VRAM: no aplica; el modelo se ejecuta en memoria del NPU. Los pesos empaquetados ocupan 3,612 GB (BFP4) y 5,428 GB (BFP8).
- GPU recomendadas: no aplica para este formato. Para usar el modelo en GPU habria que desempaquetar a bf16 con `tensix_bfp.packed unpack` y cargarlo en Transformers, lo que requiere aproximadamente 8 GB en bf16 para 4B parametros (estimacion estandar, no publicada por el autor).
- Cabe en consumer GPU: solo tras desempaquetar a bf16; en ese caso, si, en GPUs con 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070). El formato empaquetado original no es compatible con CUDA.
- Despliegue: `tensix-runner` (version e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; o Transformers tras unpack a bf16.
- Latencia y throughput: 71,0 ms al primer token con prompt de 512 tokens; 39,2 tok/s en decodificacion a batch 1; 35,3 tok/s a profundidad 4096; 60,6 W de consumo en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 (esta ficha) | 4,0B | 262.144 | Tiles Tensix BFP4/BFP8 para NPU Blackhole | Apache 2.0 | Hugging Face, 129 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Safetensors bf16, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen3-4B-Instruct-2507 en cuantizacion GGUF (por ejemplo Q4_K_M) | 4,0B | 262.144 | GGUF para llama.cpp/Ollama, CPU/GPU | Apache 2.0 | Comunidad, multiples repos |

La comparativa directa con otras cuantizaciones BFP para Tensix no esta disponible en la informacion proporcionada. Frente a GGUF, la diferencia clave es el hardware: BFP4/BFP8 solo corre en NPU Tenstorrent, mientras que GGUF cubre CPU y GPU de consumo.

## Limitaciones y advertencias

- Solo ejecutable en hardware Tenstorrent Tensix con `tensix-runner` e4361257 o posterior; no es un checkpoint Transformers estandar pese a la etiqueta safetensors del repositorio.
- La cuantizacion BFP4 introduce una divergencia KL de 0,04267 frente a bf16; puede degradar tareas sensibles a la precision numerica. Para produccion con requisitos de fidelidad, preferir BFP8 (KL 0,00092).
- El modelo base no soporta modo thinking; no es adecuado para flujos que requieran cadenas de razonamiento explicitas con etiquetas think.
- El autor no declara la lista de idiomas soportados; la validacion de calidad se limita a ingles y coreano.
- Riesgo de alucinacion inherente a un modelo de 4B: menor conocimiento factual que modelos mayores, especialmente en conocimiento de cola larga.
- Sesgos: no documentados en la informacion disponible; heredados del modelo base de Qwen.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue requiere el stack de Tenstorrent y el runner de Xylolabs; verificar compatibilidad de versiones (TT-NN, KMD, firmware) antes de actualizar.
- Rendimiento medido a batch 1 y con decodificacion trazada; el throughput agregado con batching no esta publicado.
- El repositorio cambio de estructura varias veces (fusión de BFP4 y BFP8, eliminacion de carpetas desempaquetadas); fijar una revision concreta para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai
