# tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una compilacion cuantizada y podada del modelo Qwen/Qwen4-35B-A3B, desarrollada por tenet-lab. Se trata de un modelo de arquitectura MoE (mixture of experts) que reduce el numero de expertos del modelo base de 256 a 112 mediante una tecnica denominada REAP combinada con Teacher Top-64 Forward-KL, lo que da lugar a un modelo con aproximadamente 37.800 millones de parametros totales y un nombre comercial que indica 16B-A3B (16.000 millones de parametros efectivos y 3.000 millones activos por token).

La innovacion principal de esta ficha es su empaquetado en dos shards GGUF con un reparto GPU/CPU: el primer shard (10,10 GiB, Q4_K_M) contiene los pesos MoE y se carga en VRAM, mientras que el segundo (10,73 GiB, IQ4_NL) contiene la tabla dispersa de embeddings por capa (PLE/Engram) y se mantiene en RAM del host. Esto permite ejecutar un modelo de casi 38.000 millones de parametros con solo unos 10 GiB de VRAM, algo relevante para equipos con GPU de consumo.

El modelo conserva capacidades multimodales (image-text-to-text) gracias al proyector mmproj incluido, y esta orientado a tareas de razonamiento, generacion de codigo y matematicas, con un enfoque declarado en seguridad de aplicaciones (appsec) y respuestas concisas (terse-unslop). Se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B, podada de 256 a 112 expertos (REAP + Teacher Top-64 Forward-KL) |
| Parametros totales | 37.792.221.056 |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantizacion | CKA-Q4_K_M (shards Q4_K_M e IQ4_NL), CKA-IQ3_M, IQ4_NL para la tabla Engram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards `00001-of-00002.gguf` y `00002-of-00002.gguf`, mas `mmproj` para vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). La compilacion de tenet-lab aplica una poda de expertos de 256 a 112 mediante REAP (Router-weighted Expert Activation Pruning) combinada con una destilacion Teacher Top-64 Forward-KL, que selecciona y ajusta los expertos conservados segun su contribucion a la salida del modelo original. El resultado es un MoE con unos 37.800 millones de parametros totales y aproximadamente 3.000 millones activos por token.

La innovacion de despliegue es el reparto GPU/CPU: los pesos MoE (40 bloques mas el bloque MTP `blk.40` en Q8_0) residen en VRAM, mientras que la tabla dispersa de embeddings por capa (PLE/Engram) se mantiene en RAM del host y se invoca mediante `-ot per_layer_token_embd=CPU`. El paquete incluye ademas un proyector multimodal (`mmproj`) para entrada image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto y razonamiento general en modo conversacional.
- Razonamiento matematico, con un resultado declarado de 95,00% en GSM8K (0-shot).
- Generacion de codigo, con un Pass@1 declarado de 88,33% en HumanEval.
- Entrada multimodal image-text-to-text gracias al proyector `mmproj` incluido.
- Enfoque declarado en seguridad de aplicaciones (appsec) y respuestas concisas (terse-unslop).
- Compatibilidad con llama.cpp, Ollama y endpoints compatibles (tag `endpoints_compatible`).
- Soporte de plantilla de chat via `--jinja` en llama.cpp.
- No se especifica soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente de codigo en local: con Pass@1 de 88,33% en HumanEval y un peso en VRAM de unos 10 GiB, puede desplegarse en una estacion de trabajo con GPU de consumo para autocompletado y generacion de funciones en editores o pipelines de CI/CD.
- Resolucion de problemas matematicos: el 95,00% en GSM8K lo hace adecuado para tutoria automatica o verificacion de calculos en aplicaciones educativas, ejecutandose en llama.cpp con contexto de 16K.
- Analisis de imagenes y documentos: al ser image-text-to-text, puede emplearse para extraer texto o describir capturas en flujos de soporte tecnico, cargando el `mmproj` junto al modelo.
- Revision de seguridad de aplicaciones: el enfoque declarado en appsec permite usarlo como asistente para revisar fragmentos de codigo y senalar patrones de riesgo en entornos donde los datos no pueden salir a la nube.
- Despliegue en hardware modesto: el reparto GPU + RAM del host (10,10 GiB en VRAM y 10,73 GiB en RAM) permite servir el modelo en equipos con una sola GPU de 12-16 GiB, algo inviable con el modelo base de 35B sin cuantizar.
- Prototipado con Ollama o llama.cpp: al estar en formato GGUF y ser compatible con endpoints, encaja en pruebas rapidas de asistentes conversacionales y en integraciones con clientes que hablan la API de OpenAI.
- Generacion de respuestas concisas: el ajuste terse-unslop esta pensado para reducir verbosidad en asistentes de atencion al cliente o resumenes operativos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K | Accuracy (0-shot, CKA-Q4_K_M) | 95,00 |
| HumanEval | Pass@1 (CKA-Q4_K_M) | 88,33 |
| WikiText-2 | Perplejidad (PPL) | 2,6922 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: unos 10,10 GiB para el shard MoE en Q4_K_M; el resto (10,73 GiB en IQ4_NL) se carga en RAM del host.
- RAM del host: al menos 11-12 GiB libres para la tabla Engram, mas margen para el contexto.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o cualquier GPU con 12-16 GiB de VRAM; en A100/H100 cabe con holgura pero el diseno esta pensado para hardware de consumo.
- Cabe en GPU de consumo: si, en modelos con 12 GiB o mas de VRAM, siempre que se respete el reparto `-ot per_layer_token_embd=CPU`.
- Opciones de despliegue: llama.cpp (version >= #33626 segun la model card), llama-server, Ollama; requiere `-ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4 | 37,8B | ~3B | no disponible | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | ~35B | ~3B | no disponible | Apache-2.0 | safetensors / GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion disponible no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Los resultados de benchmarks (GSM8K, HumanEval, WikiText-2) son declarados por el autor y no estan verificados de forma independiente.
- La poda de expertos de 256 a 112 puede degradar capacidades en dominios poco representados en la calibracion; no se aportan evaluaciones por dominio.
- El reparto GPU/CPU depende de la opcion `-ot per_layer_token_embd=CPU`; una configuracion incorrecta puede provocar OOM o un rendimiento muy degradado.
- Requiere una version reciente de llama.cpp (>= #33626); versiones anteriores pueden no soportar el formato.
- El modelo base y la compilacion se distribuyen bajo Apache-2.0, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; en produccion conviene anadir validacion y filtros propios.
- El ajuste terse-unslop prioriza respuestas concisas, lo que puede reducir la utilidad en tareas que requieren explicaciones extensas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper Tenet v4: https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas: https://doi.org/10.5281/zenodo.24845085
