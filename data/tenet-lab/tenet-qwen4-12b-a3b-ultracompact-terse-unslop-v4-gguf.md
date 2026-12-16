# tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF es una compilacion cuantizada en formato GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por tenet-lab bajo licencia Apache-2.0. Se trata de una reduccion del modelo base mediante la tecnica REAP (Router-weighted Expert Activation Pruning) combinada con destilacion por forward-KL con un profesor Top-64, que reduce los expertos enrutados de 256 a 80 (-68,75 %). El resultado conserva 33.662.338.944 parametros totales en pesos y se distribuye en dos shards GGUF con un esquema de particion GPU/RAM: el backbone MoE y el modulo MTP residen en VRAM y la tabla dispersa PLE/Engram se descarga a memoria del host.

El modelo esta orientado a inferencia con llama.cpp y Ollama, con soporte multimodal (pipeline image-text-to-text, con proyector mmproj incluido) y una ventana de contexto configurable, con 16384 tokens en el ejemplo de arranque del autor. La relevancia practica esta en que permite ejecutar un MoE de ~33,7 B parametros totales con solo 7,77 GiB de VRAM en cuantizacion Q4_K_M (o 5,95 GiB en IQ3_M) gracias a la separacion GPU/CPU de los embeddings por capa, lo que lo hace viable en GPUs de consumo de 6-8 GB.

El autor declara resultados de 86,67 % en GSM8K (0-shot) y 88,33 % Pass@1 en HumanEval en cuantizacion CKA-Q4_K_M, ademas de una perplejidad de 2,9045 en WikiText-2. No se dispone de informacion publicada sobre composicion del dataset de entrenamiento, idiomas soportados ni proceso de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de Qwen4-35B-A3B (REAP + destilacion forward-KL Top-64; 80 expertos enrutados de 256) |
| Parametros totales | 33.662.338.944 |
| Parametros activos | No disponible (el nombre del modelo indica A3B, ~3 B activos, dato no confirmado en la model card) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de llama-server usa -c 16384 |
| Tipos de cuantizacion | Q4_K_M (CKA-Q4_K_M, 18,50 GiB total), IQ3_M (CKA-IQ3_M, 5,95 GiB shard GPU), IQ4_NL para la tabla Engram/PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards: 00001-of-00002 y 00002-of-00002, mas mmproj para vision) |

## Arquitectura y entrenamiento

El modelo es una version podada y destilada de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos. La reduccion se realiza mediante REAP (Router-weighted Expert Activation Pruning) con calibracion de activaciones y destilacion por forward-KL con un profesor Top-64, pasando de 256 a 80 expertos enrutados, lo que supone una reduccion del 68,75 % de expertos enrutados. El shard 1 contiene los 40 bloques MoE con 80 expertos y un bloque MTP (blk.40) en Q8_0 shexp; el shard 2 contiene la tabla dispersa PLE/Engram en IQ4_NL, pensada para residir en RAM del host mediante la opcion `-ot per_layer_token_embd=CPU`.

El empaquetado sigue un esquema de "GPU Backbone + CPU PLE/Engram Split": los pesos MoE densos y el modulo de prediccion multi-token (MTP) se cargan en VRAM, mientras que la tabla de embeddings por capa se mantiene en memoria del sistema. El autor etiqueta la variante como "Terse-Unslop" y menciona "appsec" entre los tags, pero no se detalla en la informacion disponible en que consiste ese ajuste ni que datos de entrenamiento o alineacion (RLHF/DPO) se emplearon. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento matematico: 86,67 % en GSM8K 0-shot segun el autor.
- Generacion de codigo: 88,33 % Pass@1 en HumanEval segun el autor.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, tag `vision`, proyector mmproj incluido en el paquete).
- Soporte de plantilla de chat via `--jinja` en llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de audio.

## Casos de uso

- Asistente conversacional local en portatiles con GPU de 6-8 GB: la variante IQ3_M ocupa 5,95 GiB en VRAM y el resto de la tabla PLE se descarga a RAM, permitiendo ejecutar un MoE de ~33,7 B parametros totales en hardware de consumo.
- Generacion de codigo asistida en entornos sin conexion: con 88,33 % Pass@1 en HumanEval y soporte de llama.cpp, puede integrarse en editores o pipelines locales de revision de codigo sin depender de APIs externas.
- Analisis de imagenes y documentos con texto: el pipeline image-text-to-text y el proyector mmproj permiten describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un flujo local.
- Razonamiento matematico y resolucion de problemas paso a paso: los 86,67 % en GSM8K lo hacen adecuado para tutoria o validacion de calculos en aplicaciones educativas.
- Despliegue en servidores con separacion GPU/CPU: el esquema de dos shards permite servir el modelo con `llama-server` en maquinas donde la VRAM es limitada pero hay RAM de host abundante, usando `-ot per_layer_token_embd=CPU`.
- Evaluacion y experimentacion en investigacion sobre poda de MoE: al ser una build REAP + destilacion forward-KL documentada con DOI, sirve como referencia reproducible para estudiar el impacto de reducir expertos enrutados.
- Procesamiento por lotes en CPU/GPU mixto: la opcion `-ngl 99` con offload selectivo de la tabla PLE permite ejecutar tareas de generacion de texto en entornos con GPU modesta y gran cantidad de RAM.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), en cuantizacion CKA-Q4_K_M con llama-server sobre CUDA:

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | Accuracy (0-shot, CKA-Q4_K_M) | 86,67 % |
| HumanEval | Pass@1 (CKA-Q4_K_M) | 88,33 % |
| WikiText-2 | Perplejidad | 2,9045 |

El autor menciona ademas un throughput de 177,8 tok/s en H200 para la variante IQ3_M. No se han publicado en la informacion disponible resultados comparativos frente al modelo base Qwen/Qwen4-35B-A3B ni frente a otros modelos de tamano similar.

## Requisitos de hardware

- VRAM estimada: 7,77 GiB para el shard 1 en Q4_K_M; 5,95 GiB para el shard 1 en IQ3_M; el total CKA-Q4_K_M es de 18,50 GiB repartidos entre GPU y RAM del host.
- RAM del host: 10,73 GiB para el shard 2 en Q4_K_M (tabla PLE/Engram en IQ4_NL), cargada con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: H200 segun el autor (177,8 tok/s en IQ3_M); cualquier GPU con al menos 6 GB de VRAM puede alojar el shard 1 en IQ3_M; con 8 GB o mas se puede usar Q4_K_M en GPU.
- Cabe en GPU de consumo: si, en GPUs de 6 GB o superiores para el shard 1 en IQ3_M, y de 8 GB o superiores para Q4_K_M, siempre que se disponga de RAM de host suficiente para el shard 2.
- Opciones de despliegue: llama.cpp (>= build #33626 segun el autor), llama-server, Ollama (tag `ollama`), con soporte de `--jinja`, `-fa on` y `-ngl 99`.
- Latencia y throughput: 177,8 tok/s en H200 con IQ3_M segun el autor; no se proporcionan datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF | 33.662.338.944 | No disponible (ejemplo con 16384) | GSM8K 86,67 %; HumanEval 88,33 % | Apache-2.0 | GGUF (2 shards) |
| Qwen/Qwen4-35B-A3B (modelo base) | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones completas de modelos comparables de la misma categoria, por lo que la comparativa cuantitativa queda limitada al modelo base declarado.

## Limitaciones y advertencias

- Los benchmarks declarados (GSM8K, HumanEval, WikiText-2) estan marcados como no verificados por el autor; deben tomarse como indicativos y no como resultados auditados.
- La poda de expertos (256 a 80) y la destilacion pueden degradar capacidades no medidas en los benchmarks publicados, especialmente en tareas multilingues o de razonamiento complejo.
- No se documenta la lista de idiomas soportados; el comportamiento fuera del ingles o del chino (idiomas habituales de la familia Qwen) no esta garantizado.
- No se documenta el proceso de alineacion (RLHF/DPO) ni filtros de seguridad, por lo que el riesgo de alucinacion y de respuestas no deseadas no esta caracterizado.
- El esquema de dos shards exige cargar correctamente el shard 2 en RAM del host con `-ot per_layer_token_embd=CPU`; una configuracion incorrecta puede provocar errores de carga o caidas de rendimiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben mantenerse con las atribuciones correspondientes.
- El tag "appsec" y el sufijo "Terse-Unslop" no estan explicados en la model card; se desconoce si implican ajustes que afecten al comportamiento en produccion.
- El modelo esta etiquetado como `image-text-to-text`, pero no se detallan limitaciones especificas del componente de vision ni la resolucion de imagen soportada.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Paper Tenet v4: https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
