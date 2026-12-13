# Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4

## Resumen

InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo de lenguaje de InternVL3.5-8B, desarrollado originalmente por OpenGVLab (Shanghai AI Laboratory), adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix. El modelo base InternVL3.5-8B es un modelo multimodal que combina una torre de vision con un backbone de lenguaje derivado de Qwen3; esta version concreta elimina la torre de vision, el proyector y las entradas de imagen o video, y conserva unicamente el componente de texto.

La relevancia de esta publicacion no reside en el modelo en si, sino en el formato de cuantizacion: emplea block floating point de 4 bits (bfloat4_b) sobre las capas de atencion y MLP, manteniendo el resto en bf16, y almacena los pesos como tiles nativos de Tensix (TT-NN) en lugar de safetensors convencionales. Esto permite cargar y ejecutar el modelo directamente en hardware Tenstorrent mediante la herramienta tensix-runner.

El modelo tiene 8.190.735.360 parametros, un repositorio de 6,4 GB en su carpeta empaquetada y una divergencia media de KL de 0,04864 respecto al checkpoint bf16 sobre 15.976 posiciones de texto en ingles y coreano. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone de lenguaje de InternVL3.5, derivado de Qwen3); sin torre de vision en esta version |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (block floating point de 4 bits) en atencion y MLP; resto en bf16; empaquetado como tiles Tensix |
| Idiomas soportados | multilingue (sin lista explicita); evaluacion KL sobre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles (tensix_pack.json, quant4.json); no safetensors estandar pese a la etiqueta del repo; convertible a bf16 |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento desde cero. El modelo base InternVL3.5-8B emplea una arquitectura transformer decoder-only para el componente de lenguaje, con un backbone derivado de Qwen3 preentrenado. La version publicada aqui conserva unicamente ese backbone de texto: la torre de vision, el proyector y las rutas de entrada de imagen y video han sido eliminados explicitamente.

La innovacion tecnica es el esquema de cuantizacion block floating point de 4 bits (bfloat4_b) aplicado a las matrices de atencion y MLP, mientras que el resto de pesos permanece en bf16. Los pesos se almacenan como bytes de tiles Tensix (TT-NN) en la carpeta `text-bfp4-packed/`, con metadatos en `tensix_pack.json` y `quant4.json`. Segun el autor, los valores empaquetados son identicos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). El proceso de cuantizacion se realizo con la herramienta tensix-bfp-gptq, y la ejecucion requiere tensix-runner en la revision e4361257 o posterior. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo prompt simple y en formato de chat (la evaluacion KL cubre ambos).
- Razonamiento y conocimiento general heredados del modelo base InternVL3.5-8B.
- Capacidades multilingues, con evaluacion explicita sobre ingles y coreano.
- Conversacion multi-turno en formato chat (sujeto a la longitud de contexto del modelo base, no confirmada aqui).
- Capacidades de vision, tool calling o agentes del modelo base no estan disponibles en esta version, al haberse eliminado la torre de vision y las rutas multimodales.
- No se documentan modos especiales (thinking, audio, decodificacion especulativa) en la informacion proporcionada.

## Casos de uso

- Inferencia de texto sobre aceleradores Tenstorrent: el caso de uso principal es desplegar un modelo de 8B en hardware Tensix (por ejemplo, TT-QuietBox 2 con Blackhole) usando tensix-runner, aprovechando el formato de tiles nativo para evitar conversion en tiempo de carga.
- Evaluacion de hardware Tenstorrent en laboratorio: util para equipos que comparan el rendimiento de block floating point de 4 bits frente a bf16 o GGUF Q4_K_M en la misma maquina, usando la metrica de KL publicada como referencia de calidad.
- Prototipado de asistentes conversacionales en ingles y coreano: el modelo conserva el formato chat del base y su divergencia KL esta medida precisamente sobre esos dos idiomas en modo chat.
- Generacion de texto por lotes en entornos con restricciones de memoria: los 6,4 GB empaquetados permiten cargar el modelo en dispositivos con menos memoria que un checkpoint bf16 completo, manteniendo una calidad cercana (KL 0,04864).
- Investigacion en cuantizacion: sirve como referencia reproducible para estudiar el impacto de bfloat4_b en capas de atencion y MLP, con la herramienta tensix-bfp-gptq disponible para replicar el proceso.
- Despliegue en pipelines de texto donde no se necesita vision: al eliminar la torre de vision, el modelo es mas ligero que el InternVL3.5-8B completo para tareas puramente textuales como clasificacion, resumen o extraccion de informacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 (text-BFP4) | 0,04864 |
| Divergencia media KL a BF16 (Q4_K_M llama.cpp) | 0,05391 |
| Posiciones evaluadas para KL | 15.976 (ingles y coreano, texto plano y chat) |
| Tamano empaquetado (text-BFP4) | 6,409 GB |
| Tamano Q4_K_M (GGUF) | 5,03 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que no hay resultados destacados en Blackhole (TT-QuietBox 2) todavia; la comparativa completa esta en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (arquitectura Blackhole, por ejemplo TT-QuietBox 2). No es un modelo pensado para GPU convencional en su formato empaquetado.
- VRAM estimada: no aplica en el sentido habitual; el modelo ocupa 6,409 GB empaquetado en el dispositivo Tensix. Para ejecucion en GPU habria que desempaquetar a bf16 (aproximadamente 16 GB en bf16 para 8,19B parametros).
- GPU recomendadas: no disponible para el formato Tensix; para la version desempaquetada en bf16 se requeriria una GPU con al menos 16-18 GB (RTX 4090, A100, H100) o cuantizacion adicional.
- Cabe en consumer GPU: no en su formato nativo; la version bf16 desempaquetada podria caber en una RTX 4090 de 24 GB, aunque no es el objetivo del autor.
- Opciones de despliegue: tensix-runner (revision e4361257 o posterior) para el formato empaquetado; desempaquetado a bf16 con `tensix_bfp.packed` de tensix-bfp-gptq para usar con Transformers. Existe una version GGUF Q4_K_M para llama.cpp en un repositorio separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4 | 8,19B | no disponible | Tensix tiles (BFP4) | Apache 2.0 | Hugging Face, 39 descargas |
| InternVL3.5-8B-GGUF (Xylolabs Q4_K_M) | 8,19B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face |
| OpenGVLab/InternVL3_5-8B (base) | 8,19B | no disponible | safetensors (bf16) | Apache 2.0 | Hugging Face |

La comparativa relevante es de formato y calidad de cuantizacion: el BFP4 de Tensix logra una KL de 0,04864 frente a 0,05391 del Q4_K_M de llama.cpp, con un tamano mayor (6,409 GB frente a 5,03 GB). No se dispone de comparativas de rendimiento en tareas con otros modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de vision, el proyector y las entradas de imagen o video no estan incluidos, por lo que no puede usarse para tareas multimodales.
- Dependencia de hardware especifico: el formato empaquetado solo se carga con tensix-runner en hardware Tenstorrent Tensix; no es portable a GPU sin desempaquetar a bf16.
- Sin resultados en Blackhole: el autor reconoce que ningun folder del repositorio tiene resultado destacado en Blackhole (TT-QuietBox 2) todavia.
- Divergencia respecto a bf16: la cuantizacion introduce una KL media de 0,04864, lo que implica degradacion medible aunque moderada; no se han publicado evaluaciones de tareas que cuantifiquen el impacto real.
- Idiomas evaluados limitados: la metrica KL solo cubre ingles y coreano; el comportamiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en esta version.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados; el modelo base usa Qwen3 preentrenado, tambien Apache 2.0.
- Longitud de contexto no confirmada: no se especifica en la model card, por lo que no debe asumirse un valor concreto en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Version GGUF Q4_K_M: https://huggingface.co/Xylolabs/InternVL3.5-8B-GGUF
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper InternVL3.5: https://arxiv.org/abs/2508.18265
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
