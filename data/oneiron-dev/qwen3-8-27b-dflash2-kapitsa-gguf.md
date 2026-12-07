# oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF

## Resumen

Qwen3.8-27B-DFlash2-Kapitsa-GGUF es una conversión a formato GGUF de un modelo borrador (draft model) para decodificación especulativa, publicada por el usuario oneiron-dev. No se trata de un modelo de lenguaje completo, sino de un modelo auxiliar de aproximadamente 1.924 millones de parámetros diseñado para acelerar la inferencia del modelo objetivo Qwen/Qwen3.8-27B mediante la técnica de speculative decoding en llama.cpp. El borrador se deriva de nace-ai/Qwen3.8-27B-DFlash2-Kapitsa, que a su vez parte de incoai/Qwen3.8-27B-DFlash2, con un tamaño de bloque de 16 tokens.

El modelo resuelve un problema muy concreto: acelerar la generación de tokens del modelo grande sin modificar el cliente ni aplicar parches al motor de inferencia. Según las mediciones del autor, el uso conjunto del borrador con el objetivo Qwen3.8-27B en cuantización Q4_K_M alcanza una aceleración de hasta 2,698x frente a la decodificación plana en una RTX 4090, con una longitud media de aceptación de 4,36 tokens. Está pensado para inferencia local monousuario en una sola GPU.

La relevancia actual radica en que permite desplegar un modelo de 27B en hardware de consumo (24 GB de VRAM) obteniendo un throughput cercano a los 130 tokens por segundo en cargas de codificación, matemáticas, razonamiento y chat. La licencia es Apache 2.0 y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft) para decodificación especulativa DFlash2 sobre transformer Qwen3.8; block_size=16 |
| Parametros totales | 1.924.404.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como propiedad del borrador; en los benchmarks se ejecutó con `-c 4096` |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (los dos ficheros publicados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en la arquitectura DFlash2, con un tamaño de bloque de 16 tokens. Comparte los embeddings y la `lm_head` del modelo objetivo Qwen3.8-27B, lo que reduce su huella de parámetros a unos 1.924 millones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no detalla el proceso de entrenamiento del borrador original.

La innovación técnica principal es el tipo de especulación `draft-dflash2` implementado en llama.cpp a partir de la build b12377, que permite cargar el borrador junto al objetivo con el flag `-md` y `--spec-type draft-dflash2` sin parches ni cambios en el cliente. El sistema verifica múltiples filas de tokens candidatos por paso; el autor reporta que en la ejecución de referencia no se produjeron divergencias de gran margen (0 divergencias con margen de logit superior a 0,50) en los prompts que difirieron del objetivo plano.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa: genera tokens candidatos que el modelo objetivo verifica en paralelo.
- Compatible con llama.cpp upstream (build b12377 o superior) sin modificaciones del cliente.
- Soporte de decodificación greedy y, añadiendo `--spec-draft-sampling probabilistic`, muestreo no greedy.
- Orientado a cargas monousuario de codificación, matemáticas, razonamiento y chat.
- No es un modelo generativo autónomo: no debe usarse solo, sino siempre emparejado con Qwen3.8-27B.
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de tool calling, visión, audio ni modo thinking propias del borrador (dependen del modelo objetivo).

## Casos de uso

- Aceleración de asistentes de código en local: cargando el borrador Q8_0 junto a Qwen3.8-27B-UD-Q4_K_M en una RTX 4090 se obtiene un factor de 2,564x en la categoría de codificación, lo que reduce la latencia percibida en autocompletado y generación de fragmentos de código.
- Razonamiento matemático interactivo: la categoría math alcanza 3,638x de aceleración con longitud de aceptación de 5,95 tokens, adecuado para sesiones de resolución de problemas paso a paso donde el usuario espera respuestas largas.
- Extracción de información estructurada: con 3,631x de aceleración y aceptación de 5,91 tokens, es útil en pipelines que procesan documentos y extraen campos de forma repetitiva en una sola GPU.
- Chat conversacional monousuario: la categoría roleplay rinde 2,455x y writing 2,672x, por lo que sirve para prototipos de chat local con contexto de 4096 tokens y KV cache en q8_0.
- Investigación en decodificación especulativa: permite reproducir y comparar variantes (plain, ngram-mod, Unsloth MTP, IncoAI DFlash2, Kapitsa) sobre el mismo servidor y build, con un harness de 80 prompts balanceados.
- Despliegue en estaciones de trabajo con GPU de 24 GB: el pico de VRAM medido con objetivo Q4_K_M, borrador ganador y KV cache q8_0 a 4096 de contexto es de 20.682 MiB, lo que deja margen para el sistema operativo.
- Evaluación de latencia en producción: sirve para medir el impacto real de la especulación antes de adoptar un modelo mayor en un servidor con una sola GPU.

## Benchmarks y rendimiento

Datos del autor en RTX 4090 con llama.cpp upstream, run NE-080-qwen38-27b-kapitsa-mtbench80-v3, 80 prompts, decodificación greedy, `-c 4096`, KV cache q8_0:

| Arm | tok/s ponderados | vs Plain (IC bootstrap) | vs ngram-mod | Long. aceptación | Divergencias gran margen |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 47,96 | baseline | — | — | — |
| ngram-mod | 53,57 | 1,117x | baseline | — | — |
| Unsloth MTP | 103,97 | 2,168x | — | 3,11 | — |
| IncoAI DFlash2 | 125,46 | 2,616x | — | 3,99 | — |
| Kapitsa DFlash2 Q4_K_M (draft corto) | 126,08 | 2,621x [2,495; 2,759] | 2,346x | 3,91 | 0 |
| Kapitsa DFlash2 Q4_K_M | 128,80 | 2,680x [2,521; 2,861] | 2,400x | 4,35 | 0 |
| Kapitsa DFlash2 Q8_0 | 129,67 | 2,698x [2,544; 2,875] | 2,416x | 4,36 | 0 |

Desglose por categoría para Kapitsa DFlash2 Q8_0:

| Categoría | vs Plain | Long. aceptación |
|---|---:|---:|
| coding | 2,564x | 4,11 |
| extraction | 3,631x | 5,91 |
| humanities | 2,128x | 3,40 |
| math | 3,638x | 5,95 |
| reasoning | 3,183x | 5,32 |
| roleplay | 2,455x | 3,96 |
| stem | 2,208x | 3,55 |
| writing | 2,672x | 4,27 |

## Requisitos de hardware

- VRAM estimada: el pico medido con objetivo Qwen3.8-27B-UD-Q4_K_M, borrador Q8_0 y KV cache q8_0 a `-c 4096` es de 20.682 MiB; el borrador Q4_K_M ocupa 1.143.004.992 bytes y el Q8_0 2.056.412.992 bytes.
- GPU recomendadas: RTX 4090 (24 GB) para el objetivo de 27B; el autor indica que tarjetas más pequeñas sirven para objetivos de 2B.
- Cabe en GPU de consumo: sí, en RTX 4090 con objetivo Q4_K_M y contexto de 4096; no se garantiza en GPUs de 16 GB o menos con el objetivo de 27B.
- Opciones de despliegue: llama.cpp upstream build b12377 o superior, con `llama-server`, `-md`, `-ngl 99`, `-ngld 99`, `-fa on`, `--spec-type draft-dflash2`. No se mencionan vLLM, TGI ni Ollama para este flujo.
- Latencia y throughput: 129,67 tok/s ponderados con el borrador Q8_0 frente a 47,96 tok/s del objetivo plano en la misma máquina (2,698x).
- Concurrencia: para dos a cuatro slots simultáneos el autor recomienda `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso, la decodificación plana por lotes es más rápida.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Aceleración vs Plain | Contexto de prueba | Licencia |
|---|---:|---|---:|---:|---|
| Kapitsa DFlash2 Q8_0 (este) | 1.924 M | draft DFlash2 | 2,698x | 4096 | Apache 2.0 |
| IncoAI DFlash2 | No disponible | draft DFlash2 | 2,616x | 4096 | No disponible |
| Unsloth MTP | No disponible | draft MTP | 2,168x | 4096 | No disponible |
| ngram-mod | No disponible | draft n-gram | 1,117x | 4096 | No disponible |

La comparación se limita a las variantes medidas por el propio autor sobre el mismo objetivo Qwen3.8-27B; no se dispone de datos frente a borradores de otros ecosistemas ni frente a motores alternativos como vLLM.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere siempre el objetivo Qwen3.8-27B y la build de llama.cpp b12377 o superior; no funciona en versiones anteriores sin `--spec-type draft-dflash2`.
- Alto consumo de VRAM: 20.682 MiB de pico con objetivo Q4_K_M y contexto 4096, lo que deja poco margen en GPUs de 24 GB.
- Concurrencia limitada: bajo batching intenso la decodificación plana es más rápida; el autor solo documenta ajustes para dos a cuatro slots.
- Riesgo de divergencia en empates cercanos: la verificación multirfila puede invertir argmax casi empatados en matmuls cuantizados; el autor reporta 0 divergencias con margen de logit superior a 0,50 en su ejecución, pero el fenómeno existe.
- Solo inglés declarado: no hay soporte multilingüe documentado.
- Sin datos de sesgos, alucinación o robustez propios del borrador; esas propiedades dependen del modelo objetivo Qwen3.8-27B.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base encadenados (Qwen, incoai, nace-ai) antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.
- El modelo fue creado y actualizado en diciembre de 2026 según los metadatos; verificar compatibilidad con la versión actual de llama.cpp antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador intermedio: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Borrador Kapitsa: https://huggingface.co/nace-ai/Qwen3.8-27B-DFlash2-Kapitsa
- Objetivo GGUF recomendado: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Sitio del autor: https://oneiron.dev
