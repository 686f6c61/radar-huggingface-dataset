# staccs/qwen4-tfq-lane

## Resumen

`staccs/qwen4-tfq-lane` es un paquete de pesos cuantizados en formato TFQ (TensorFold Quantization) derivado del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario staccs (cuenta de terceros, no oficial de Qwen) el 10 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, pensado para generacion de texto y razonamiento con decodificacion en etiquetas think activada por defecto.

La particularidad de esta variante es la cuantizacion TFQ6 (rangos de bit 2,00 a 4,60) que lleva el pack a entre 34 y 44 GB, permitiendo servirlo integramente en un equipo de escritorio con GPU integrada AMD Strix Halo (Radeon 8060S, arquitectura gfx1151) mediante el motor TensorFold con backend HIP/ROCm sobre Windows. Segun el autor, alcanza 33,8 tok/s de decodificacion, 750 tok/s de prefill, 131.072 tokens de contexto y 25 GiB residentes en dispositivo.

Es relevante para desarrolladores porque demuestra la viabilidad de servir un MoE de 35B con contexto largo en hardware consumer sin cluster ni nube, aunque con importantes avisos: el repositorio tiene cero descargas y cero likes, la documentacion es tecnica y poco estructurada, y el modelo base Qwen4-35B-A3B no esta verificado de forma independiente en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); arquitectura concreta no detallada en la informacion disponible |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B), segun el identificador A3B y la model card |
| Longitud de contexto | 131.072 tokens (4 streams x 3,44 GiB de KV) |
| Tipos de cuantizacion | TFQ6, con variantes TFQ-2.00 (34 GB) y TFQ-4.60 (44 GB) |
| Idiomas soportados | Ingles (`en`); soporte multilingue no declarado |
| Licencia | Apache 2.0 |
| Formato de pesos | TFQ (TensorFold Quantization), requerido por la libreria `tensorfold`; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de 35B parametros totales con unos 3B activos por paso de inferencia, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si el modelo base fue entrenado con RLHF, DPO u otras tecnicas de alineamiento; toda informacion sobre el entrenamiento de Qwen4-35B-A3B debe consultarse en la ficha del modelo original de Qwen.

La innovacion tecnica de esta publicacion reside en la capa de cuantizacion y despliegue: el motor TensorFold (implementacion en Zig con backend nativo HIP para gfx1151) sirve los pesos TFQ6 en memoria unificada, con una variable `TF_RESIDENT_GIB` que determina cuantos GB del pack se retienen en dispositivo. Sin ella solo permanecen unos 15 GiB y el rendimiento cae a 14,9 tok/s; configurada al tamano del pack, alcanza 33,8 tok/s. Con TFQ6 la decodificacion especulativa por MTP esta desactivada en esta build. El modo de razonamiento esta activado por defecto, volcando la cadena de pensamiento en `reasoning_content` y consumiendo `max_tokens`, y puede desactivarse mediante `chat_template_kwargs: {"enable_thinking": false}`.

## Capacidades

- Generacion de texto y razonamiento en cadena (modo think activado por defecto, con etiquetas think en la salida).
- Computo aritmetico y conocimiento factual basico, segun los chequeos publicados por el autor (por ejemplo, sumas y multiplicaciones simples, capitales de paises).
- Soporte de contexto largo (131.072 tokens) con cache de prompt; el autor reporta una aceleracion de 4,8 veces sobre prefijos repetidos (de 5,63 s a 1,17 s).
- Compatibilidad con API estilo OpenAI (`/v1/chat/completions`), lo que facilita integracion con clientes y frameworks de agentes.
- Atencion en paralelo a cuatro secuencias simultaneas (`--parallel 4`), cada una con su propia KV cache.
- Compatibilidad declarada con Hermes, que requiere ventanas de contexto de al menos 64k tokens.
- No consta soporte declarado de tool calling, vision, audio ni funciones multimodales en la informacion disponible.
- Soporte de idiomas limitado al ingles segun la etiqueta `language: en`.

## Casos de uso

- Asistente local en estacion de trabajo con GPU integrada: el modelo puede servir peticiones de texto y razonamiento desde un equipo unico con Radeon 8060S, sin GPU dedicada ni nube, gracias a que los 44 GB del pack TFQ-4.60 caben en los 115,8 GB del pool de memoria unificada.
- Aplicaciones de razonamiento con contexto muy largo: los 131.072 tokens permiten analizar documentacion extensa, registros o codigo en una sola pasada; el cache de prompt de 4,8x sobre prefijos repetidos resulta util para conversaciones iterativas sobre el mismo documento.
- Backend compatible con OpenAI para frameworks de agentes: el servidor expone `/v1/chat/completions`, de modo que herramientas que hablan el protocolo de OpenAI pueden conectarse sin adaptadores personalizados, siempre que toleren ventanas de contexto de 131k.
- Experimentacion con cuantizacion TFQ y el motor TensorFold: investigadores interesados en decodificacion de MoE en hardware AMD ROCm/HIP pueden reproducir el pipeline de compilacion (`zig build native-hip`) y medir el efecto de `TF_RESIDENT_GIB` en el throughput.
- Entornos aislados o con requisitos de privacidad: al ejecutarse completamente en local, el modelo encaja en escenarios donde los datos no pueden salir de la maquina, como analisis interno de documentos o asistencia en red cerrada.
- Evaluacion de alternativas a despliegues en cluster: como demostracion de un MoE de 35B servido en un solo escritorio, sirve para justificar prototipos que mas tarde escalen a GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas cifras publicadas por el autor son de rendimiento de inferencia:

| Metrica | Valor reportado |
|---|---|
| Decodificacion en caliente | 33,8 tok/s (400 tokens en 11,8 s) |
| Prefill | Aproximadamente 750 tok/s (4.529 tokens en 6,0 s) |
| Aceleracion por cache de prefijo | 4,8x (de 5,63 s a 1,17 s; 4.480/4.532 tokens cacheados) |
| Contexto | 131.072 tokens (4 streams x 3,44 GiB de KV) |
| Huella en dispositivo | 25 GiB residentes de un pool de 115,8 GB |
| Arranque en frio | 12-15 s hasta disponer de la API de servicio |
| Todo el pack residente, sin limite | 14,9 tok/s (solo 15 GiB en dispositivo) |

Chequeos funcionales declarados: `12+31 → 43`, `7*6 → 42`, `capital of France → Paris`.

## Requisitos de hardware

- VRAM o memoria unificada: 34 GB para el pack TFQ-2.00 y 44 GB para el TFQ-4.60. El autor indica 25 GiB residentes en dispositivo con el pack completo configurado mediante `TF_RESIDENT_GIB`.
- Entorno de referencia: GPU integrada AMD Radeon 8060S de Strix Halo (gfx1151) en Windows con ROCm/HIP.
- No cabe en GPUs consumer de 24 GB o menos en cuantizacion TFQ; el pack minimo es de 34 GB, por encima de RTX 4090 (24 GB), aunque seria plausible en GPUs de 48 GB como RTX A6000 si el motor soportase CUDA, algo no documentado.
- Opciones de despliegue: motor TensorFold (repositorio GitHub del autor) compilado con `zig build native-hip`; expone API compatible con OpenAI. No consta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 33,8 tok/s de decodificacion y aproximadamente 750 tok/s de prefill en caliente segun el autor.
- Avisos de descarga: el autor recomienda HTTP con rangos en paralelo en lugar de `tensorfold pull` o `hf download`, que se bloquean en los ficheros pequenos no LFS, y verificar el SHA-256 de cada fichero frente a los hashes LFS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/qwen4-tfq-lane | 35B MoE (~3B activos) | 131.072 | Apache 2.0 | Pack TFQ de terceros; 0 descargas | Requiere motor TensorFold y backend HIP |
| Qwen/Qwen4-35B-A3B | 35B MoE (~3B activos) | No disponible | No disponible en la informacion | Repositorio oficial de Qwen | Modelo base; formato y motor estandar |
| staccs/ds41-tensorfold-amd (DeepSeek-V4.1-Flash-1017 abliterado) | No disponible | No disponible | No disponible | Pack TFQ de terceros | 99 GB residentes; misma familia de despliegue |
| Otros modelos de la misma categoria (MoE ~30-40B con 3B activos) | No disponible | No disponible | No disponible | No disponible | No hay datos verificados en la informacion |

No hay datos suficientes para comparar rendimiento entre estos modelos; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Repositorio de terceros: el publicador (staccs) no es Qwen; no hay verificacion independiente del origen exacto de los pesos TFQ ni del proceso de cuantizacion.
- Repositorio con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo de alucinacion propio de un modelo de 35B con 3B activos y datos de entrenamiento no documentados en esta ficha; no se han publicado evaluaciones de calidad.
- Solo ingles declarado como idioma soportado; el comportamiento en castellano no esta verificado.
- La licencia Apache 2.0 se aplica al paquete; la licencia del modelo base Qwen4-35B-A3B debe verificarse en su ficha oficial antes de uso comercial.
- El modelo se sirve exclusivamente con el motor TensorFold y el formato TFQ; no puede cargarse en vLLM, llama.cpp, Ollama ni TGI sin conversion, que no esta documentada.
- Desactivar `TF_RESIDENT_GIB` reduce el rendimiento a 14,9 tok/s; el ajuste correcto depende del tamano exacto del pack.
- El modo think esta activado por defecto y consume `max_tokens`; en aplicaciones con presupuesto de salida limitado debe desactivarse explicitamente.
- Hermes rechaza ventanas menores de 64k; hay que alinear `--context` del servidor y `context_length` del cliente a 131.072.
- La descarga con `tensorfold pull` o `hf download` puede corromperse (`InvalidTfq6Shard`); es obligatorio usar descarga paralela por rangos y verificar hashes SHA-256.
- La decodificacion especulativa por MTP esta desactivada en esta build de TFQ6, por lo que el throughput no aprovecha esa optimizacion.
- No hay soporte documentado de tool calling, vision ni audio; las capacidades multimodales de Qwen4-35B-A3B, si existen, no estan verificadas en esta variante.
- La documentacion del repositorio mezcla contenido promocional (radio en directo) con datos tecnicos; conviene tratar las cifras publicadas con cautela hasta reproducirlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/qwen4-tfq-lane
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Repositorio hermano (DeepSeek-V4.1-Flash abliterado): https://huggingface.co/staccs/ds41-tensorfold-amd
- Sitio del autor (contenido promocional): https://fullstacc.fun
- Packs de pesos referenciados: TensorFold/Qwen4-35B-A3B-TFQ-2.00 y TensorFold/Qwen4-35B-A3B-TFQ-4.60 (no se pudo verificar la URL exacta en la informacion disponible)
