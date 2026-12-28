# Renesas/LLaVA-1.6-Mistral-7B-GGUF

## Resumen

LLaVA-1.6-Mistral-7B-GGUF es una distribucion cuantizada del modelo multimodal LLaVA-1.6 basado en Mistral-7B, publicada por Renesas para su ejecucion sobre la NPU NPX6 del SoC R-Car X5H. El modelo recibe imagenes y texto y genera respuestas textuales conversacionales, combinando un encoder visual con un LLM Mistral de 7.242.256.384 parametros. Renesas no entrena el modelo desde cero: toma el checkpoint `llava-hf/llava-v1.6-mistral-7b-hf` y lo empaqueta en formato GGUF (FP16 y W8A8 con escala por fila), listo para el SDK NPX_Toolkit, que es una variante de llama.cpp con backend para NPU.

La relevancia de esta publicacion es de despliegue, no de investigacion: demuestra un VLM de 7B ejecutandose en una NPU embebida de 12 nucleos a 1066 MHz, con prefill de 246 tok/s en FP16 y 278 tok/s en W8A8 para prompts de 512 tokens, y decodificacion de 4,57 y 6,66 tok/s respectivamente. La licencia Apache 2.0 y el formato GGUF permiten reutilizar los pesos fuera del hardware de Renesas, siempre que se disponga del mmproj (encoder visual) publicado en un repositorio de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal: encoder visual (mmproj) + LLM Mistral-7B (transformer) |
| Parametros totales | 7.242.256.384 (metadatos del Hub; excluye el encoder visual del mmproj) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada en la model card; los ejemplos de despliegue usan `-c 4096` y se reportan mediciones con 2048 tokens en cache |
| Tipos de cuantizacion | FP16 y W8A8 (Q8_0 con escala por fila, `--q8-0-row-scale --tensor-type ffn_down=f16`); mmproj en F16 |
| Idiomas soportados | no disponible en la model card ni en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`LLaVA-1.6-Mistral-7B-F16.gguf`, `LLaVA-1.6-Mistral-7B-Q8_0-rowscale.gguf`) + `mmproj-model-f16.gguf` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA-1.6: un proyector multimodal conecta una torre de vision con el decoder Mistral-7B, de modo que las caracteristicas de la imagen se inyectan como tokens en el contexto del LLM. Los pesos publicados aqui son unicamente los del LLM en GGUF; el encoder visual viaja en un fichero `mmproj` independiente (F16) que el cargador de llama.cpp (`llama-mtmd-cli`) necesita para procesar imagenes. Renesas no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base `llava-hf/llava-v1.6-mistral-7b-hf` y no aparece en la model card.

La aportacion tecnica propia es la cuantizacion W8A8 orientada a la NPU: activaciones y pesos en 8 bits con escala por fila, aplicada solo a las capas del transformer (las proyecciones `ffn_down` se mantienen en F16). Segun las mediciones del autor contra una referencia CPU en F32 sobre 6 x 256 tokens, la variante W8A8 presenta una divergencia KL de 0,0055 frente a 0,00013 de FP16, y conserva el mismo token top-1 en el 95,9% de los casos (99,5% en FP16). Ademas, el autor verifica que el fichero pre-cuantizado queda dentro del 2% de perplejidad respecto a la cuantizacion en carga mediante `NPX_W8A8=1`.

## Capacidades

- Generacion de texto conversacional multimodal: responde preguntas en lenguaje natural sobre imagenes (image-text-to-text).
- Descripcion de imagenes mediante `llama-mtmd-cli` con el fichero `mmproj` F16.
- Razonamiento visual de un turno a varios segun el historial de conversacion que se mantenga en el contexto.
- Servidor con API compatible OpenAI (`llama-server` dentro de NPX_Toolkit) y CLI interactiva (`llama-cli`).
- Benchmarks reproducibles con `llama-bench` (prefill `pp512` y decodificacion `tg64`) y evaluacion de perplejidad con `llama-perplexity --kl-divergence`.
- Contexto configurable por parametro de carga; los ejemplos recomiendan `-c 4096` y `-fa on` (flash attention) y `-at f16` para las activaciones.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Asistente visual en vehiculo o panel embebido: con 4,57-6,66 tok/s de decodificacion en la NPU del R-Car X5H, el modelo cabe en un SoC sin GPU dedicada y puede responder consultas sobre la camara o sobre una imagen capturada por el sistema, en un contexto de 4096 tokens.
- Verificacion de calidad en linea de produccion embebida: el prefill de 246-278 tok/s permite procesar prompts de 512 tokens con una imagen asociada y devolver una respuesta corta en unos segundos, suficiente para comprobaciones de presencia, color, legibilidad o estado de un componente.
- Prototipado de aplicaciones VLM sin GPU de datacenter: el GGUF FP16 y el Q8_0 se cargan en llama.cpp estandar (o en NPX_Toolkit con backend CPU), lo que permite validar prompts y flujos antes de portar a hardware.
- Servicio interno de descripcion de imagenes con API compatible OpenAI: `llama-server` expone un endpoint conversacional al que se pueden conectar aplicaciones existentes que ya hablan el protocolo de OpenAI, reduciendo el trabajo de integracion.
- Indexado y etiquetado de activos visuales en el borde: el modelo puede generar descripciones en una frase por imagen, utiles para catalogos o registros de eventos, con el coste de una pasada de prefill de 246-278 tok/s por imagen.
- Integracion en pipelines de automatizacion sobre R-Car: al compartir SDK con el resto de modelos soportados por NPX_Toolkit, el mismo binario y los mismos scripts (`start-llama-cli.sh`, `start-llama-bench.sh`) sirven para alternar entre modelos y validar regresiones de precision con `llama-perplexity --kl-divergence`.

## Benchmarks y rendimiento

Mediciones del autor sobre una instancia de NPU NPX6 (12 nucleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,57 | 246 | 0,00013 | 99,5% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,66 | 278 | 0,0055 | 95,9% |

Con 2048 tokens ya en cache:

| Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|
| FP16 | 191 | 3,56 |
| W8A8 | 212 | 4,70 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VQAv2, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; los ejemplos de lanzamiento reservan `NPX_MEMORY_MB=18432` (18 GB) en la NPU del R-Car X5H para FP16 y W8A8.
- Hardware de referencia: R-Car X5H con una instancia NPU NPX6 (12 nucleos, 1066 MHz), sistema xOS v4.32 y driver NPU cargado.
- GPU consumer: no se documenta compatibilidad ni requisitos en GPU; el fichero es GGUF y puede cargarse en llama.cpp, pero no hay datos de rendimiento en GPU en la model card.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, obtenido bajo registro en el portal seguro de Renesas), con `llama-cli`, `llama-server` (API compatible OpenAI), `llama-mtmd-cli` (imagenes), `llama-bench` y `llama-quantize`.
- Latencia y throughput: 4,57 tok/s (FP16) y 6,66 tok/s (W8A8) en decodificacion; prefill de 246 y 278 tok/s para 512 tokens; con 2048 tokens en cache baja a 3,56 y 4,70 tok/s de decodificacion.
- Requiere el fichero `mmproj-model-f16.gguf` de `cjpais/llava-1.6-mistral-7b-gguf` (commit `6019df4`) para el modo imagen; sin el, solo funciona como LLM de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Renesas/LLaVA-1.6-Mistral-7B-GGUF | 7.242.256.384 (LLM; encoder visual aparte) | no especificada (ejemplos con 4096) | Apache 2.0 | GGUF FP16 y W8A8; SDK bajo registro | Optimizado para NPU NPX6 del R-Car X5H |
| llava-hf/llava-v1.6-mistral-7b-hf | 7B (mismo backbone) | no disponible en la informacion | Apache 2.0 | safetensors en el Hub | Modelo base oficial; sin cuantizacion GGUF ni SDK NPU |
| cjpais/llava-1.6-mistral-7b-gguf | 7B | no disponible en la informacion | no disponible en la informacion | GGUF y `mmproj-model-f16.gguf` | Fuente del encoder visual usado por Renesas |

## Limitaciones y advertencias

- No hay evaluacion de sesgos ni de alucinacion en la model card; al ser un VLM de 7B, la descripcion de imagenes ambiguas o de baja resolucion es un riesgo conocido de este tipo de modelos y debe validarse en el caso de uso.
- El encoder visual no esta incluido en este repositorio: reside en `cjpais/llava-1.6-mistral-7b-gguf` en un commit concreto (`6019df4`). Sin ese fichero no hay capacidad de vision.
- Los idiomas soportados no estan documentados; no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- La cuantizacion W8A8 reduce la fidelidad (KL 0,0055 frente a 0,00013 en FP16, y 95,9% de coincidencia en token top-1 frente a 99,5%); para tareas sensibles conviene FP16.
- El SDK NPX_Toolkit no es de descarga publica abierta: exige cuenta myRenesas y acceso al portal seguro Gen5 R-Car X5x SW AI.
- Los pesos son GGUF y la licencia Apache 2.0 permite uso comercial, pero la cadena de custodia del checkpoint base y del mmproj debe verificarse por parte de quien lo integre.
- El rendimiento medido corresponde a una configuracion muy concreta (batch 1, 12 nucleos a 1066 MHz, `-at f16 -fa on -t 4`); extrapolar a otros ajustes o a otros SoC no es valido sin medir.
- En produccion conviene fijar revisiones concretas de descarga (`--revision`) y comprobar los SHA-256 publicados, ya que el repositorio incluye ficheros binarios de gran tamano y el SDK se actualiza por versiones candidatas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/LLaVA-1.6-Mistral-7B-GGUF
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Repositorio del mmproj: https://huggingface.co/cjpais/llava-1.6-mistral-7b-gguf/blob/6019df415777605a8364e2668aa08b7e354bf0ba/mmproj-model-f16.gguf
- Portal seguro Gen5 R-Car X5x SW AI (requiere myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard (comparativa de modelos): https://huggingface.co/spaces/Renesas/AI-Dashboard
