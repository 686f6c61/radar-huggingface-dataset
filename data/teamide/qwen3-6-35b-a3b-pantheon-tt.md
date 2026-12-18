# TeamIDE/Qwen3.6-35B-A3B-Pantheon-TT

## Resumen

Qwen3.6-35B-A3B-Pantheon-TT es un paquete de pesos convertidos y empaquetados por TeamIDE para ejecutar el modelo Qwen3.6-35B-A3B en tarjetas Tenstorrent Blackhole p150 mediante el runtime Moltra (anteriormente Pantheon). No es un modelo nuevo ni un fine-tuning: los pesos derivan del GGUF Q8_0 de bartowski, que a su vez cuantiza el modelo original de Qwen (Alibaba Cloud), y se transforman al formato de tiles propietario `.fttw` que consume el hardware de Tenstorrent.

El modelo base es un MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), lo que permite decodificacion rapida en hardware de baja memoria por token. El repositorio incluye tres artefactos: un GGUF de metadatos (tokenizer, config y tensores pequenos), el blob principal de pesos en formato de tiles con expertos en Bfp6, y una capa MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta ficha es acotada: el paquete solo es util si se dispone de una tarjeta Tenstorrent Blackhole p150 y del runtime Moltra. Para el resto de usuarios, la referencia practica es el modelo Qwen3.6-35B-A3B original o su GGUF Q8_0 de bartowski.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con capa MTP para decodificacion especulativa |
| Parametros totales | 35B (aproximadamente; sufijo A3B del modelo base) |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | 36.864 tokens (limite de contexto medido en Pantheon, una p150) |
| Tipos de cuantizacion | Origen Q8_0 (bartowski); conversion a tiles Bfp8 para matmuls y embedding, Bfp6 para expertos enrutados, fp32 para routers de expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF parcial (metadatos y tensores pequenos) + `.fttw` (formato de tiles de Moltra/Foundry para Tenstorrent) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card de este repositorio no documenta los datos de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de Qwen y no se reproduce aqui.

La innovacion tecnica de este paquete concreto es la conversion de formato: los pesos Q8_0 de bartowski se reempaquetan en tiles Bfp8 (matmuls y embedding), Bfp6 (expertos enrutados) y fp32 (routers de expertos) para el acelerador Tenstorrent Blackhole p150. La conversion a Bfp6 de los expertos es un paso con perdida adicional respecto al Q8_0 original. Ademas se incluye una capa MTP convertida del mismo modo, que habilita decodificacion especulativa en Moltra: con MTP activado se miden 18,2 tok/s en prompts cortos, frente a 12,2 tok/s en decodificacion plana a 8k de contexto.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6-35B-A3B; no hay evaluacion especifica en este repositorio.
- Decodificacion especulativa mediante la capa MTP incluida (`*.mtp.fttw`).
- Ejecucion en hardware Tenstorrent Blackhole p150 a traves de Moltra Local.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y modo thinking: no documentados en este repositorio; dependen del modelo base.

## Casos de uso

- Inferencia local en estaciones con Tenstorrent Blackhole p150: el paquete esta pensado para que Moltra Local lo instale y ejecute en una unica tarjeta p150, sin GPU NVIDIA ni CUDA, con un limite de contexto de 36.864 tokens.
- Despliegue de chat conversacional con contexto largo: la ventana de 36k tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos, aunque el tiempo hasta el primer token medido es de 192 s para un prompt de 8.147 tokens.
- Generacion de codigo asistida en entornos con hardware Tenstorrent: el modelo base es un MoE de 35B con 3B activos, adecuado para autocompletado y generacion de codigo, siempre que la latencia de 9,8-12,2 tok/s en decodificacion plana sea aceptable para el flujo de trabajo.
- Decodificacion especulativa para reducir latencia percibida: activando la capa MTP incluida se pasa de 12,2 a 18,2 tok/s en prompts cortos, util en asistentes interactivos donde el prompt es breve.
- Evaluacion y prototipado de la pila Moltra/Foundry: el repositorio sirve como referencia de como se empaquetan pesos Q8_0 en tiles Bfp8/Bfp6 para Blackhole, incluida la capa MTP.
- Procesamiento por lotes de prompts medianos en una sola tarjeta: con 36k de contexto y decodificacion de ~10 tok/s a 32k, es viable para tareas offline (resumenes, extraccion de informacion) donde el throughput no es critico.
- Base para conversiones propias: al partir del GGUF Q8_0 de bartowski (sha256 documentado), un equipo puede reproducir o modificar la conversion a `.fttw` para otras configuraciones de tiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia en Pantheon con una p150, contexto maximo 36.864, un usuario, decodificacion greedy:

| Metrica | Valor |
|---|---|
| Decodificacion a 8k de contexto | 12,2 tok/s |
| Decodificacion a 14k de contexto | 11,4 tok/s |
| Decodificacion a 32k de contexto | 9,8 tok/s |
| Decodificacion con MTP (prompts cortos) | 18,2 tok/s |
| Time to first token (prompt de 8.147 tokens) | 192 s |

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent Blackhole p150 por instancia; el paquete esta construido para ese acelerador concreto.
- VRAM: no aplica en el sentido de GPU; el blob principal de pesos ocupa 28.843.656.936 bytes (aproximadamente 28,8 GB), mas 697.686.184 bytes de la capa MTP y 15.972.512 bytes de metadatos.
- GPU recomendadas: no aplica; el formato `.fttw` no es compatible con CUDA. Para GPU convencional debe usarse el GGUF Q8_0 de bartowski o el modelo original.
- Cabe en GPU de consumo: no en formato `.fttw`; el GGUF Q8_0 equivalente (~35 GB) tampoco cabe en GPUs de consumo de 24 GB sin cuantizaciones menores.
- Opciones de despliegue: Moltra Local (runtime de Tenstorrent); para el modelo base, vLLM, llama.cpp, Ollama o TGI con el GGUF o los pesos originales.
- Latencia y throughput medidos: 12,2 / 11,4 / 9,8 tok/s a 8k / 14k / 32k de contexto; 18,2 tok/s con MTP en prompts cortos; TTFT de 192 s para 8.147 tokens de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Pantheon-TT (este) | 35B totales, ~3B activos | 36.864 (limite medido en p150) | `.fttw` + GGUF parcial, Tenstorrent Blackhole p150 | Apache 2.0 | Conversion con perdida (Bfp6 en expertos); incluye capa MTP |
| Qwen/Qwen3.6-35B-A3B (original) | 35B totales, ~3B activos | no disponible | safetensors, GPU/CPU | Apache 2.0 | Modelo de referencia; sin conversion a tiles |
| bartowski/Qwen_Qwen3.6-35B-A3B-GGUF (Q8_0) | 35B totales, ~3B activos | no disponible | GGUF Q8_0 (~35 GB) | Apache 2.0 | Fuente exacta de esta conversion; ejecutable con llama.cpp/Ollama |

## Limitaciones y advertencias

- El formato `.fttw` solo lo consume Moltra/Foundry en Tenstorrent Blackhole p150; no es portable a GPU ni a llama.cpp.
- La conversion de expertos a Bfp6 es un paso con perdida adicional respecto al Q8_0 original, por lo que la calidad puede degradarse ligeramente frente al modelo base.
- La capa MTP tambien es una conversion modificada; su ganancia de velocidad (18,2 tok/s) solo se ha medido en prompts cortos.
- El tiempo hasta el primer token es alto (192 s para un prompt de 8.147 tokens), lo que limita su uso interactivo con prompts largos.
- El contexto maximo medido es de 36.864 tokens en una p150; no hay datos sobre comportamiento con contextos mayores.
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de seguridad en este repositorio.
- El repositorio tiene 67 descargas y 0 likes; es un artefacto de nicho sin validacion comunitaria amplia.
- Licencia Apache 2.0 permite uso comercial, pero al ser pesos modificados conviene conservar los avisos de atribucion a Qwen (Alibaba Cloud) y a bartowski.
- La model card advierte explicitamente de que los archivos son solo para Moltra; no deben tratarse como un GGUF estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamIDE/Qwen3.6-35B-A3B-Pantheon-TT
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- GGUF Q8_0 de bartowski: https://huggingface.co/bartowski/Qwen_Qwen3.6-35B-A3B-GGUF
- Moltra (antes Pantheon): https://github.com/dcherrera/Moltra
