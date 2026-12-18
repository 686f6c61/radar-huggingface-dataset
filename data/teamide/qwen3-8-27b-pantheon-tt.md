# TeamIDE/Qwen3.8-27B-Pantheon-TT

## Resumen

Qwen3.8-27B-Pantheon-TT es una distribucion cuantizada y convertida de formato del modelo Qwen3.8-27B de Qwen (Alibaba Cloud), publicada por TeamIDE para su uso en aceleradores Tenstorrent Blackhole p150 a traves del runtime Moltra (anteriormente Pantheon). No es un modelo entrenado desde cero ni un GGUF estandar: el repositorio contiene tres artefactos derivados del GGUF Q8_0 de unsloth, donde los pesos de las multiplicaciones matriciales y el embedding se han convertido al formato de tiles Bfp8 propio de la tarjeta (`.fttw`), y el resto de claves y tensores pequenos permanece en un GGUF modificado.

El modelo base tiene 27B parametros en precision completa (2.671.616 parametros activos segun los metadatos del Hub, dato que debe interpretarse con cautela porque el modelo no es MoE en la documentacion disponible) y es de tipo texto unicamente, sin vision. Su relevancia es de nicho: permite ejecutar un modelo de 27B en una unica tarjeta Tenstorrent Blackhole p150 con cuantizacion Bfp8, decodificacion especulativa mediante la capa MTP del modelo y checkpoint de prefijo para reanudar conversaciones largas.

El repo ocupa 29,1 GB y se distribuye bajo licencia Apache 2.0, la misma del modelo original. La ficha describe el artefacto tal como se publica, con las limitaciones derivadas de ser una conversion de formato para un runtime concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 27B (nominal del modelo base); metadatos del Hub: 2.671.616 |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 30.720 tokens como limite de contexto medido en Pantheon con checkpoint de prefijo; 8.192 con MTP activado en las mediciones |
| Tipos de cuantizacion | Q8_0 en origen (GGUF de unsloth); Bfp8 en los tiles `.fttw` de la tarjeta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fttw` (tiles Bfp8 para Tenstorrent Blackhole p150) + `.meta.gguf` (claves y tensores pequenos) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: parte del GGUF `Qwen3.8-27B-Q8_0.gguf` publicado por unsloth (sha256 `a680f44a…b67e348`), derivado de Qwen/Qwen3.8-27B, y lo descompone en tres ficheros. `Qwen3.8-27B-Q8_0.meta.gguf` (21.652.032 bytes) conserva las claves del GGUF (tokenizer y configuracion) y los tensores pequenos como normas y taps de convolucion, excluyendo los pesos de matmul y el embedding. `Qwen3.8-27B-Q8_0.meta.bfp8.fttw` (28.602.143.000 bytes) contiene todos los pesos de matmul y el embedding en formato de tile Bfp8. `Qwen3.8-27B-Q8_0.meta.bfp8.mtp.fttw` (451.323.072 bytes) contiene la capa MTP del modelo convertida del mismo modo.

La innovacion tecnica destacable es el uso de la capa MTP (multi-token prediction) del modelo base para decodificacion especulativa dentro de Moltra: con un draft y contexto de 8.192 tokens, el rendimiento medido pasa de 6,8 tok/s a 10,6 tok/s en prompts cortos con la misma salida. Ademas, el runtime emplea checkpoint de prefijo, lo que permite reanudar un segundo turno en aproximadamente 1,4 s. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en el modelo base Qwen3.8-27B; el artefacto es texto unicamente, sin vision.
- Decodificacion especulativa mediante la capa MTP incluida en `Qwen3.8-27B-Q8_0.meta.bfp8.mtp.fttw`.
- Checkpoint de prefijo para reanudar conversaciones largas sin reprocesar el contexto completo.
- Contexto operativo medido de hasta 30.720 tokens con el checkpoint de prefijo activo.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el runtime Moltra Local.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada; dependen del modelo base y no se documentan en esta ficha.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un modelo de 27B en una unica tarjeta Blackhole p150 mediante Moltra, con 6,8 tok/s en prompts cortos y 5,6 tok/s a 29k de contexto, adecuado para entornos donde no hay GPU NVIDIA disponible.
- Asistentes conversacionales de contexto largo: el checkpoint de prefijo permite reanudar un segundo turno en unos 1,4 s, lo que hace viable mantener sesiones de hasta 30.720 tokens sin recalcular el prefijo.
- Generacion de texto por lotes en modo greedy: la decodificacion determinista medida (6,8 tok/s en corto, 10,6 tok/s con MTP) encaja en tareas de resumen, extraccion o clasificacion donde no se requiere baja latencia interactiva.
- Evaluacion de cuantizacion Bfp8: el repo sirve para comparar la calidad de la conversion Bfp8 frente al Q8_0 original de unsloth en un mismo conjunto de prompts.
- Pruebas de decodificacion especulativa: la capa MTP convertida permite medir la ganancia de throughput (6,8 a 10,6 tok/s) en un entorno controlado de una sola tarjeta.
- Integracion en pipelines compatibles con endpoints: el tag `endpoints_compatible` sugiere su uso como backend de un servicio HTTP de generacion de texto dentro de la infraestructura Moltra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia en Pantheon con una p150, limite de contexto 30.720 con checkpoint de prefijo, un usuario y decodificacion greedy:

| Metrica | Valor medido |
|---|---|
| Decode, prompts cortos (MTP off) | 6,8 tok/s |
| Decode a 6k de contexto (MTP off) | 6,6 tok/s |
| Decode a 11k de contexto (MTP off) | 6,4 tok/s |
| Decode a 29k de contexto (MTP off) | 5,6 tok/s |
| Time to first token, prompt de 2.844 tokens | 15,4 s |
| Time to first token, prompt de 28.882 tokens | 177 s |
| Reanudacion de segundo turno desde checkpoint | ~1,4 s |
| Decode con MTP on (1 draft, contexto 8.192) | 10,6 tok/s en prompts cortos, misma salida |

## Requisitos de hardware

- VRAM: no disponible; el artefacto esta pensado para memoria de tarjeta Tenstorrent, no para VRAM de GPU. El peso principal Bfp8 ocupa 28.602.143.000 bytes (~28,6 GB) mas 451.323.072 bytes de la capa MTP y 21,6 MB del meta GGUF.
- GPU recomendadas: no aplica; el formato `.fttw` es especifico de Tenstorrent Blackhole p150. No se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no compatible en su formato actual; requeriria volver al GGUF Q8_0 de origen, que tampoco cabe en GPUs de consumo de 24 GB en Q8_0.
- Despliegue: Moltra / Moltra Local (anteriormente Pantheon), con runtime Foundry para cargar los tiles `.fttw`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para estos ficheros.
- Latencia y throughput: 6,8 tok/s en prompts cortos y 5,6 tok/s a 29k de contexto sin MTP; 10,6 tok/s con MTP y contexto de 8.192; TTFT de 15,4 s (2.844 tokens) y 177 s (28.882 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Pantheon-TT (este) | 27B | 30.720 medido con checkpoint | `.fttw` Bfp8 para Tenstorrent p150 | Apache 2.0 | Hugging Face, 113 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible en esta ficha | safetensors, GPU | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.8-27B-GGUF (Q8_0) | 27B | no disponible en esta ficha | GGUF Q8_0, CPU/GPU | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje directo del artefacto: el modelo base y su GGUF Q8_0 de origen. No se dispone de datos de rendimiento de esos dos formatos en la informacion proporcionada para comparar throughput ni calidad.

## Limitaciones y advertencias

- El formato `.fttw` es propietario de Moltra/Foundry y solo funciona en tarjetas Tenstorrent Blackhole p150; no es un GGUF estandar y no puede cargarse con llama.cpp, Ollama, vLLM ni TGI.
- Los ficheros estan modificados respecto al original (subconjunto de tensores en el meta GGUF y conversion de formato a Bfp8), por lo que la calidad numerica puede diferir del Q8_0 de unsloth.
- Modelo texto unicamente: no hay vision ni audio.
- Contexto maximo medido de 30.720 tokens con checkpoint de prefijo; con MTP activado las mediciones se hicieron a 8.192 tokens, por lo que el comportamiento con MTP a contextos mayores no esta documentado.
- El time to first token crece de forma marcada con la longitud del prompt (15,4 s a 2.844 tokens frente a 177 s a 28.882), lo que limita su uso interactivo con contextos muy largos.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los heredados del modelo base Qwen3.8-27B.
- Idiomas soportados: no disponibles en la ficha; no se puede confirmar el soporte multilingue del artefacto.
- Licencia Apache 2.0 permite uso comercial, pero al ser una obra derivada conviene conservar los avisos de copyright del modelo original (Qwen team, Alibaba Cloud) y la atribucion de la cuantizacion Q8_0 a unsloth.
- El numero de parametros activos de los metadatos del Hub (2.671.616) no concuerda con un modelo denso de 27B y no se explica en la documentacion; debe tratarse como dato no fiable.
- El repositorio tiene 113 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamIDE/Qwen3.8-27B-Pantheon-TT
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- GGUF Q8_0 de origen: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Runtime Moltra (anteriormente Pantheon): https://github.com/dcherrera/Moltra
