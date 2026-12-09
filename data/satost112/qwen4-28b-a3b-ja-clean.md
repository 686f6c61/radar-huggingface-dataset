# satost112/Qwen4-28B-A3B-ja-clean

## Resumen

Qwen4-28B-A3B-ja-clean es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el desarrollador satost112 (skill-bridge) bajo licencia Apache-2.0. Se trata de una variante "compactada" del modelo base de Alibaba Qwen, en la que se han reducido los expertos MoE de cada capa de 256 a 192, dejando el cuerpo residente en GPU en aproximadamente 27.600 millones de parametros, manteniendo el mismo numero de parametros activos por token que el original (unos 3.000 millones). El objetivo declarado es doble: reducir el consumo de memoria en GPU y mitigar la mezcla de idiomas (caracteres chinos simplificados, hangul y fragmentos en ingles) que el modelo base producia al responder en japones.

El modelo conserva la tabla de asociacion de palabras (PLE) de la primera capa sin modificar, ya que el autor comprobo que eliminarla degradaba las respuestas a preguntas de conocimiento. Sobre esa base podada se aplico una destilacion orientada a la cuantizacion de 4 bits, usando como profesor la salida del modelo de 35B del mismo autor, entrenando selectivamente routers, proyecciones de salida, `lm_head` y la capa MTP.

Es relevante ahora porque demuestra una estrategia practica de "poda de expertos + destilacion" para adaptar un MoE grande a entornos con menos VRAM sin modificar el motor de inferencia (el `config.json` declara `num_experts: 192`). El coste es una perdida de calidad en el benchmark japones `pfgen-bench` (0,7008 frente a 0,7613 del 35B y 0,7285 del original), compensada por una reduccion drastica de la mezcla linguistica (0,7% frente al 46,0% del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capa MTP y tabla PLE en la primera capa |
| Parametros totales | 48.563.497.619 (segun safetensors); cuerpo residente en GPU ~27.600 millones |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | 32.768 tokens (valor usado en la configuracion de vLLM del autor) |
| Tipos de cuantizacion | BF16 (pesos originales, ~97 GB); versiones GGUF de 4 y 3 bits en repo separado |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo `Qwen4-28B-A3B-ja-clean-GGUF`) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo MoE con 40 capas y una capa MTP (multi-token prediction) para decodificacion especulativa. Cada capa contiene 192 expertos (frente a 256 del original), de los cuales se activan aproximadamente 3.000 millones de parametros por token. La primera capa incluye una tabla de asociacion de palabras tipo N-gram (PLE) que se mantiene intacta, ya que en llama.cpp solo se leen las filas necesarias y su impacto en VRAM es minimo.

El proceso de construccion tuvo tres fases. Primero, se midio para cada experto de las 40 capas y de la capa MTP la magnitud "peso del router x tamano de la salida del experto" sobre un corpus compuesto al 75% por japones y al 25% por traduccion, lenguas extranjeras, codigo y matematicas; se conservaron los 192 mejores por capa, reteniendo el 96,8% de la salida ponderada. Segundo, se preservo la PLE sin cambios. Tercero, se destilo desde el modelo de 35B del mismo autor (`satost112/Qwen4-35B-A3B-ja-clean`) simulando el error de cuantizacion a 4 bits, entrenando durante una pasada (2.596 secuencias, 325 pasos) los routers de las capas 24-39, las proyecciones de salida de las capas 32-39, el `lm_head` y la capa MTP. El manifiesto de expertos conservados esta en `compact_pruning_manifest.json` y los tensores modificados se documentan en `NOTICE`.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento con modo de pensamiento (etiquetas think), controlable mediante `enable_thinking` y `reasoning_effort`.
- Generacion de codigo y resolucion de tareas matematicas (el corpus de poda incluyo codigo y matematicas al 25%).
- Traduccion y respuesta en lenguas extranjeras: el autor reporta 27/27 en tareas de traduccion y respuesta en otros idiomas.
- Decodificacion especulativa mediante capa MTP (3 tokens de anticipacion en vLLM).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidad de imagen-a-texto segun los tags del repo (`image-text-to-text`), aunque la model card no detalla el uso de vision.
- Guard de inferencia opcional incluido en `guard/` (versiones para vLLM y Transformers) para reforzar la supresion de mezcla linguistica.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno con hasta 32.768 tokens de contexto y reduce la fuga de caracteres chinos al 0,7%, lo que evita respuestas con fragmentos en otros idiomas en produccion.
- Asistencia documental interna: con 32k de contexto puede resumir y extraer informacion de documentos corporativos largos; el autor lo ejemplifica con la consulta sobre implantacion de LLM locales.
- Generacion de codigo en pipelines: al conservar capacidades de codigo del modelo base y soportar plantilla de chat, puede integrarse en flujos de CI/CD para generacion y revision de fragmentos.
- Traduccion japones-ingles: el autor verifica 27/27 en tareas de traduccion y respuesta en lenguas extranjeras, adecuado para sistemas de traduccion asistida.
- Razonamiento multi-paso con modo thinking: util para tareas analiticas donde se requiere cadena de razonamiento, controlable con `reasoning_effort`.
- Despliegue en hardware limitado: al reducir el cuerpo residente a ~27.600 millones de parametros y ofrecer GGUF de 4 y 3 bits, permite ejecucion en GPU de consumo mediante llama.cpp, LM Studio u Ollama.
- Sustitucion de bajo coste del modelo base en entornos japoneses: mantiene el 96,8% de la salida ponderada de los expertos originales con menos memoria.

## Benchmarks y rendimiento

Evaluacion del autor en una NVIDIA H200 con vLLM (MTP con 3 tokens de anticipacion), mismo prompt y mismo script de puntuacion que el modelo de 35B. `pfgen-bench`: 50 preguntas x 30 intentos sin thinking.

| Modelo | pfgen-bench | Mezcla chino simplificado (sin thinking, con penalizacion) | Mezcla (sin thinking, sin penalizacion) | Mezcla (con thinking) | Mezcla total otros idiomas | Retencion tareas extranjeras |
|---|---:|---:|---:|---:|---:|---:|
| Este modelo (28B, solo pesos) | 0,7008 | 2/300 (0,7%) | 1/300 (0,3%) | 0/300 (0,0%) | 3/300 (1,0%) | 27/27 |
| Este modelo + guard de inferencia | 0,7035 | 3/300 (1,0%) | 0/300 (0,0%) | 1/300 (0,3%) | 5/300 (1,7%) | 27/27 |
| Qwen4-35B-A3B-ja-clean (35B) | 0,7613 | 5/300 (1,7%) | 1/300 (0,3%) | 7/300 (2,3%) | 6/300 (2,0%) | 27/27 |
| Qwen/Qwen4-35B-A3B (original) | 0,7285 | 138/300 (46,0%) | 113/300 (37,7%) | 175/300 (58,3%) | 141/300 (47,0%) | no disponible |

Datos adicionales: respuestas truncadas y vacias 0 en modo sin thinking con penalizacion; 4 truncadas sin penalizacion; 4 truncadas y 3 vacias con thinking (solo pesos). Velocidad: ~3.437 tokens/s (solo pesos) y ~2.932 tokens/s (con guard) sobre las 360 preguntas en lote.

## Requisitos de hardware

- VRAM estimada en BF16: ~97 GB de pesos (incluida la tabla PLE), por lo que requiere multiples GPU o una GPU de gran memoria.
- VRAM estimada en GGUF 4 bits: aproximadamente 16-20 GB (estimacion a partir del tamano del modelo; el autor no publica cifra exacta).
- VRAM estimada en GGUF 3 bits: aproximadamente 12-15 GB (estimacion).
- GPU recomendadas para BF16: NVIDIA H200 (usada por el autor), H100, A100 80 GB en configuracion multi-GPU.
- GPU de consumo: las versiones GGUF de 4 y 3 bits caben en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB en 3 bits.
- Motores de despliegue: vLLM (con `--trust-remote-code`, `--language-model-only`, `--reasoning-parser qwen4` y `--speculative-config` para MTP), Transformers, llama.cpp, LM Studio y Ollama mediante GGUF.
- Rendimiento medido: ~3.437 tokens/s en H200 en lote de 360 preguntas (solo pesos); ~2.932 tokens/s con guard. No se publica latencia por peticion individual.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos/token | Contexto | pfgen-bench | Mezcla linguistica | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Este modelo (28B) | 48.563 M (cuerpo ~27.600 M) | ~3.000 M | 32.768 | 0,7008 | 0,7% | Apache-2.0 |
| Qwen4-35B-A3B-ja-clean | ~35.100 M | ~3.000 M | no disponible | 0,7613 | 1,7% | Apache-2.0 |
| Qwen/Qwen4-35B-A3B | ~35.000 M | ~3.000 M | no disponible | 0,7285 | 46,0% | Apache-2.0 |

No se dispone de datos de benchmarks frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad respecto al 35B: `pfgen-bench` cae de 0,7613 a 0,7008, por debajo incluso del modelo base original (0,7285). No es adecuado si se prioriza la puntuacion en conocimiento amplio.
- Mezcla linguistica residual: aunque muy reducida, persiste en un 0,7-1,7% de los casos segun configuracion; el guard de inferencia no la elimina por completo.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad; como todo LLM, puede generar contenido incorrecto con apariencia de certeza.
- Idiomas limitados: solo japones e ingles declarados; el rendimiento en castellano u otras lenguas no esta evaluado.
- Contexto de 32.768 tokens: adecuado para documentos medios, pero inferior a ventanas de 128k de otros modelos.
- Truncamientos y respuestas vacias: se reportan 4 truncadas sin penalizacion y 4 truncadas mas 3 vacias con thinking en la evaluacion del autor.
- Dependencia de `trust_remote_code` y de la capa MTP para el rendimiento declarado; sin MTP la velocidad puede diferir.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa practicamente inexistentes.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` con la lista de tensores modificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean
- Version GGUF: https://huggingface.co/satost112/Qwen4-28B-A3B-ja-clean-GGUF
- Modelo de 35B del mismo autor: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo de entrenamiento y evaluacion: https://github.com/skill-bridge/qwen4-ja-clean
- Guard de inferencia: https://github.com/skill-bridge/qwen4-ja-clean/tree/main/guard
- Benchmark pfgen-bench: https://github.com/pfnet-research/pfgen-bench
- Desarrollador: https://skillbridge.co.jp/
- Equipo Aile AI: https://skillbridge.co.jp/ai-kaihatsu-teigaku/
