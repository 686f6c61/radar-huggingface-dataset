# scottlowry/Qwen4-35B-A3B-oQ4e-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-ngram-mtp es una cuantizacion mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario scottlowry. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ (oMLX v0.8.6rc2), que aplica cuantizacion de precision mixta por tensor en lugar de un esquema uniforme. El modelo conserva la arquitectura MoE del original (35B parametros en el language model, con aproximadamente 3B activos segun la nomenclatura A3B) e incorpora una cabeza MTP (multi-token prediction) y una tabla de embeddings N-gram de gran tamano.

La relevancia de esta publicacion es fundamentalmente practica: demuestra un esquema de cuantizacion heterogeneo que mantiene en BF16 las capas mas sensibles (36,9% de los pesos logicos) mientras comprime el resto a 4, 6 y 8 bits, logrando un promedio efectivo de 4,934 bits/peso excluyendo la tabla N-gram. El checkpoint completo ocupa 63,4 GB en disco, de los cuales 38,1 GiB corresponden unicamente a la tabla de embeddings N-gram.

No se dispone de informacion sobre el pipeline, la licencia ni los idiomas soportados en los metadatos disponibles. El modelo base Qwen4-35B-A3B pertenece a la familia Qwen, pero los detalles oficiales de dicha familia no se incluyen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con cabeza MTP y embeddings N-gram; pesos en MLX |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B language model + 20,480B N-gram + 0,447B vision + 0,859B MTP head) |
| Parametros activos | no disponible (la nomenclatura A3B del nombre sugiere ~3B, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit group 64, 6-bit group 64, 8-bit group 64, 8-bit group 128, BF16, I64; promedio efectivo 4,934 bits/peso (sin N-gram) y 8,922 bits/peso (checkpoint completo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |
| Tamano del repo | 63,4 GB |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen4-35B-A3B, cuya arquitectura es un transformer de mezcla de expertos (MoE) segun el tag qwen4_moe. Sobre esa base, el autor anade o conserva dos componentes destacables: una cabeza MTP (multi-token prediction), de 0,859B parametros logicos almacenados en 0,475 GiB, y una tabla de embeddings N-gram de 20,480B parametros que ocupa 38,148 GiB en disco. Tambien incluye un modulo de vision de 0,447B parametros (0,832 GiB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion mixta de oQ. La distribucion de bits es la siguiente: 33,018B pesos en affine 4-bit group 64 (4,50 bits/peso efectivos, 58,1% de los pesos logicos), 2,218B en 8-bit group 64 (8,50 bits/peso), 0,509B en 6-bit group 64 (6,50 bits/peso), 0,129B en 8-bit group 128 (8,25 bits/peso) y 20,950B mantenidos en BF16 (16,00 bits/peso, 36,9% de los pesos). Esta estrategia deja en alta precision las capas mas sensibles al ruido de cuantizacion y comprime agresivamente el resto. La tabla N-gram, por su naturaleza discreta, no se beneficia de la cuantizacion de pesos y domina el consumo de almacenamiento. No se detalla el proceso de entrenamiento del modelo base ni el criterio exacto de asignacion de bits por capa.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin datos especificos de rendimiento en la informacion disponible.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B parametros, lo que sugiere capacidad multimodal (entrada de imagenes), aunque no se detalla su alcance.
- Prediccion multi-token (MTP): la cabeza MTP de 0,859B parametros puede emplearse para decodificacion especulativa o generacion acelerada, si el runtime MLX lo soporta.
- Modelado N-gram: la tabla de embeddings N-gram de 20,480B parametros sugiere un mecanismo de memoria o lookup estadistico para mejorar la coherencia y la velocidad de generacion, aunque su funcionamiento exacto no se documenta.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta estan disenados para ejecutarse en Macs con memoria unificada. El checkpoint completo ocupa 59,0 GiB, por lo que requiere equipos con 64 GB o mas de memoria unificada; el language model solo (19,6 GiB) cabe en configuraciones de 24-32 GB si se omite la tabla N-gram.
- Experimentacion con cuantizacion de precision mixta: util para investigadores que quieran evaluar el impacto de mantener ciertas capas en BF16 mientras se comprime el resto a 4 bits, comparando contra cuantizaciones uniformes del mismo modelo base.
- Evaluacion de decodificacion especulativa con MTP: la cabeza multi-token prediction permite probar tecnicas de aceleracion de generacion en el ecosistema MLX, midiendo aceptacion de tokens y throughput.
- Investigacion sobre embeddings N-gram en LLMs: la tabla de 20,480B parametros es un objeto de estudio en si mismo para analizar como un mecanismo de lookup discreto afecta a la perplejidad y a la generacion.
- Prototipado multimodal en local: el modulo de vision permite experimentar con tareas de imagen-texto en un equipo de sobremesa Apple, sin depender de GPUs dedicadas.
- Reproduccion y auditoria de checkpoints cuantizados: dado que el autor documenta la distribucion exacta de bits por tensor, el checkpoint sirve como referencia reproducible para validar herramientas de cuantizacion (oQ/oMLX) y sus metricas de error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 59,0 GiB para el checkpoint completo; 19,6 GiB para el language model sin la tabla N-gram; 0,8 GiB para vision y 0,5 GiB para la cabeza MTP.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada). No se documenta soporte para CUDA ni ROCm en la informacion disponible.
- Cabe en consumer GPU: no en GPUs de consumo convencionales por el formato MLX; en Apple Silicon requiere un equipo con al menos 64 GB de memoria unificada para el checkpoint completo, o 24-32 GB si se carga solo el language model.
- Opciones de despliegue: MLX (libreria declarada) y el ecosistema oMLX/oQ del autor de la cuantizacion. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-ngram-mtp (este) | 56,823B logicos (35,038B LM) | no disponible | Mixta 4/6/8-bit + BF16, 4,934 bits/peso efectivos | no disponible | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | BF16 original | no disponible | Hugging Face |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- La cuantizacion mixta introduce error respecto al modelo base; las capas en 4 bits (58,1% de los pesos logicos) son las mas expuestas a degradacion, especialmente en tareas de razonamiento fino y matematicas.
- El checkpoint completo pesa 59,0 GiB, de los cuales 38,1 GiB son la tabla N-gram; esto limita su uso a equipos con memoria unificada abundante o exige cargar componentes por separado.
- El formato MLX restringe el despliegue al ecosistema Apple; no es portable directamente a CUDA, ROCm ni a servidores x86 convencionales.
- No se dispone de licencia declarada en los metadatos, lo que impide confirmar si el uso comercial esta permitido; debe verificarse en el modelo base Qwen/Qwen4-35B-A3B antes de cualquier uso en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en un intervalo de dos minutos; no hay evidencia de validacion por parte de la comunidad.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir VRAM de forma independiente a los tamanos de almacenamiento documentados.
- No se documenta el soporte de tool calling, agentes ni modo thinking; asumir su ausencia salvo verificacion empirica.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Qwen4-35B-A3B-oQ4e-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ/oMLX: https://github.com/jundot/omlx
