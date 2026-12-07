# SolsticeAI/Qwen4-35B-A3B-EXL3-2.5bpw

## Resumen

SolsticeAI/Qwen4-35B-A3B-EXL3-2.5bpw es una cuantizacion EXL3 de 2,5 bits por peso del modelo Qwen4-35B-A3B, publicado por el equipo Qwen. No es un modelo entrenado desde cero, sino una compresion del modelo base realizada con exllamav3 v1.7.0 que reduce el peso en disco a 35,04 GB manteniendo la estructura MoE (mixture of experts) del original. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de gran tamano en hardware de consumo con una perdida de calidad acotada. El autor reporta una perplejidad de 7,6051 ± 0,0535 en wikitext-2 para esta cuantizacion, con un bitrate final de 2,56 bits por peso (excluyendo la cabeza de salida) y 2,62 bpw incluyendo la cabeza de 6 bits. La licencia es Apache-2.0, heredada del modelo base.

Es importante senalar que el nombre comercial "35B-A3B" no coincide con el recuento real de parametros del safetensors (7.067.950.720 parametros, unos 7,07 mil millones). Esto sugiere que el repositorio cuantizado contiene solo un subconjunto de los tensores del modelo base o que la nomenclatura del autor no refleja el total real. El dato de parametros de la model card no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), etiqueta qwen4_moe; transformer multimodal image-text-to-text |
| Parametros totales | 7.067.950.720 (segun safetensors del repo cuantizado); el nombre del modelo indica 35B, dato no disponible en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,5 bpw (bitrate final 2,56 excl. cabeza; 2,62 incl. cabeza de 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con etiqueta qwen4_moe, orientada a tareas multimodales de imagen y texto (pipeline image-text-to-text). Esta ficha corresponde exclusivamente a la cuantizacion: el autor no documenta el entrenamiento del modelo base, por lo que no se dispone de datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla la innovacion arquitectonica interna del modelo original.

La cuantizacion se realizo con exllamav3 v1.7.0 mediante el comando `convert.py -b 2.5 -hq -ngb 8`, es decir, 2,5 bits por peso con la opcion de alta calidad (`-hq`) y 8 grupos de n-gramas. El repositorio incluye la tabla de embeddings n-grama (`ngram_embedding.safetensors`), las capas cuantizadas (`model-0000x-of-0000y.safetensors`) y los ficheros de tokenizer y processor de Qwen4, que requieren `trust_remote_code`. El autor verifica la integridad del build y publica los scripts de reproduccion y el log de perplejidad en la carpeta `reproduce/`.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta conversational.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Razonamiento y codigo: capacidades del modelo base, no documentadas de forma especifica en esta ficha.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Modo thinking, vision o audio: la vision se deduce del pipeline image-text-to-text; el resto no disponible.

## Casos de uso

- Despliegue local de un MoE multimodal en una sola GPU de consumo: con 35,04 GB en disco y cuantizacion de 2,5 bpw, el modelo puede cargarse en GPUs con 24-48 GB de VRAM, lo que permite experimentar con un MoE grande sin infraestructura de centro de datos.
- Servidor compatible con OpenAI mediante TabbyAPI: el autor indica que TabbyAPI funciona colocando la carpeta en su directorio de modelos, lo que facilita integrar el modelo en aplicaciones existentes que consumen la API de OpenAI.
- Prototipado de asistentes que combinan imagen y texto: al ser image-text-to-text, sirve para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en local.
- Investigacion sobre cuantizacion extrema: la perplejidad publicada (7,6051 en wikitext-2) y los scripts de reproduccion permiten estudiar la degradacion de calidad a 2,5 bpw frente a otros anchos EXL3.
- Evaluacion comparativa de formatos: el mismo autor publica GGUF y el repo multi-quant EXL3, lo que permite comparar rendimiento entre llama.cpp y exllamav3 sobre el mismo modelo base.
- Chat conversacional de contexto largo en estacion de trabajo: la etiqueta conversational y la naturaleza MoE permiten mantener dialogos multi-turno, aunque la longitud de contexto no esta documentada.
- Fine-tuning o destilacion sobre el modelo cuantizado: no recomendado en formato EXL3; para entrenamiento conviene partir del modelo base en precision completa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 (EXL3 2,5 bpw) | 7,6051 ± 0,0535 |
| Bitrate final (excl. cabeza) | 2,56 bpw |
| Bitrate final (incl. cabeza 6 bits) | 2,62 bpw |
| Comprobacion de integridad | OK (completeness check) |
| Tamano del repo | 35,04 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo se ofrece la perplejidad de wikitext-2 y no hay datos comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 35,04 GB en disco; la carga en VRAM depende del backend y del contexto, pero para el conjunto de pesos se necesita un orden de magnitud similar (35-40 GB) mas el espacio de cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB, RTX A6000 48 GB. En GPUs de 24 GB (RTX 4090, RTX 3090) no cabe el modelo completo sin offloading parcial.
- GPU de consumo: posible en RTX 4090 o 3090 solo con offloading a CPU/RAM, lo que reduce el throughput; no cabe integramente en 24 GB.
- Despliegue: exllamav3 v1.7.0 o superior (obligatorio por el soporte de Qwen4) mediante `examples/chat.py -mode qwen4`; TabbyAPI como servidor compatible con OpenAI. No es compatible con llama.cpp, Ollama ni vLLM, que requieren otros formatos (GGUF o safetensors en precision completa).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI/Qwen4-35B-A3B-EXL3-2.5bpw | 7,07 B en safetensors (nombre indica 35B) | no disponible | EXL3 2,5 bpw | Apache-2.0 | Hugging Face, exllamav3 |
| SolsticeAI/Qwen4-35B-A3B-EXL3 (multi-quant) | mismo base | no disponible | varios anchos EXL3 | Apache-2.0 | Hugging Face, exllamav3 |
| SolsticeAI/Qwen4-35B-A3B-GGUF | mismo base | no disponible | GGUF (varios) | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 35B segun nombre | no disponible | precision completa | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce degradacion de calidad respecto al modelo base; la unica metrica publicada es la perplejidad en wikitext-2 (7,6051), sin evaluacion en tareas.
- Requiere exllamav3 v1.7.0 o superior con soporte Qwen4; no funciona en llama.cpp, Ollama, vLLM ni TGI.
- El tokenizer y el processor requieren `trust_remote_code`, lo que implica ejecutar codigo del repositorio.
- El recuento real de parametros del safetensors (7,07 B) no coincide con el nombre del modelo (35B-A3B); conviene verificar el contenido antes de asumir capacidades.
- Idiomas soportados no declarados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la model card, pero inherentes a los modelos de lenguaje; se recomienda evaluacion propia.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo cuantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-2.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3: https://github.com/turboderp-org/exllamav3
- X del autor: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
