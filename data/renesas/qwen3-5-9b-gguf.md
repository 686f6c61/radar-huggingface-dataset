# Renesas/Qwen3.5-9B-GGUF

## Resumen

Renesas/Qwen3.5-9B-GGUF es una distribucion cuantizada del modelo base Qwen/Qwen3.5-9B publicada por Renesas para su ejecucion en la NPU NPX6 del SoC R-Car X5H. El repositorio incluye el GGUF en FP16 del modelo de lenguaje, el codificador de vision (mmproj) en F16 y un archivo W8A8 (Q8_0 con escala por fila) generado por Renesas para aprovechar el backend NPU incluido en su SDK NPX_Toolkit, un fork de llama.cpp que expone llama-cli, llama-server con API compatible con OpenAI y llama-bench.

El modelo tiene 9.197.093.888 parametros (aproximadamente 9,2 mil millones), se distribuye bajo licencia Apache 2.0 y pertenece al pipeline image-text-to-text, por lo que admite entrada de texto e imagenes. Es relevante porque permite desplegar un VLM de casi 10.000 millones de parametros sobre un SoC de automocion, no sobre GPU de datacenter: con una instancia NPX6 de 12 nucleos a 1066 MHz se miden 3,80 tok/s en decodificacion y 32,9 tok/s en prefill de 512 tokens con W8A8.

El contexto operativo recomendado en la documentacion es de 4096 tokens, y la precision FP16 no se ofrece en la NPU porque los pesos no caben en memoria NPX. La longitud de contexto maxima del modelo base no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card (es un VLM del pipeline image-text-to-text; la arquitectura interna del modelo base Qwen/Qwen3.5-9B no se detalla) |
| Parametros totales | 9.197.093.888 (unos 9,2 mil millones) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como maximo del modelo; los ejemplos de ejecucion usan `-c 4096` |
| Tipos de cuantizacion | FP16 (GGUF F16, no ejecutable en NPU por memoria), W8A8 con escala por fila (Q8_0 por fila, `ffn_down` en FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-9B-F16.gguf`, `mmproj-Qwen3.5-9B-F16.gguf`, `Qwen3.5-9B-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen/Qwen3.5-9B. Lo que si detalla es la cadena de conversion y cuantizacion realizada por Renesas: el GGUF FP16 del modelo de lenguaje se obtiene ejecutando `convert_hf_to_gguf.py` de llama.cpp sobre los pesos originales, sin modificaciones adicionales; el archivo W8A8 se construye a partir de ese FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, pesos cuantizados a enteros de 8 bits con una escala por fila y la proyeccion `ffn_down` mantenida en FP16.

El codificador de vision se distribuye como `mmproj-Qwen3.5-9B-F16.gguf` y se ejecuta junto al modelo de lenguaje mediante `llama-mtmd-cli`, lo que confirma el componente multimodal del pipeline image-text-to-text. El despliegue en la NPU NPX6 emplea la API `llama-server` expuesta por NPX_Toolkit como endpoint compatible con OpenAI. No hay informacion disponible sobre volumenes de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno (el repositorio esta etiquetado como `conversational`).
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el codificador de vision mmproj; el ejemplo de la card pide describir una imagen en una frase.
- Razonamiento de tipo VLM para preguntas sobre el contenido visual acompanado de texto.
- Ejecucion de inferencia local en NPU de automocion a traves de llama-cli, llama-server (API compatible con OpenAI), llama-mtmd-cli y llama-bench.
- Cuantizacion selectiva W8A8 con verificacion criptografica de integridad (hashes SHA-256 publicados).
- Tool calling, function calling, modo agente y capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente visual a bordo en un SoC R-Car X5H: el modelo puede recibir una imagen de camara y una pregunta en texto para describir escenas o identificar objetos, ejecutandose enteramente en la NPU NPX6 sin GPU externa, con 32,9 tok/s de prefill y 3,80 tok/s de decodificacion en una instancia de 12 nucleos.
- Inspeccion visual de bajo consumo en vehiculos o equipos embebidos: con mmproj en F16 y el modelo W8A8 en un presupuesto de `NPX_MEMORY_MB=18432`, se pueden procesar imagenes de camara o fotos de producto y generar informes breves en texto.
- Integracion en servicios internos con API compatible OpenAI: llama-server de NPX_Toolkit permite exponer el modelo como endpoint compatible con OpenAI, de modo que aplicaciones existentes basadas en la API de chat pueden apuntar al dispositivo sin cambiar el cliente.
- Evaluacion y seleccion de modelos en el Renesas AI Dashboard: el repositorio enlaza el panel de comparacion de Renesas, donde se pueden contrastar las cifras de este VLM frente a otros soportados antes de fijar un despliegue.
- Validacion de calidad de cuantizacion en pipelines de CI: los hashes SHA-256 publicados para los tres archivos permiten automatizar la verificacion de integridad, y la medicion de divergencia KL frente a CPU F32 (0,034 en W8A8) sirve como criterio de aceptacion de la cuantizacion.
- Reproduccion local de la cuantizacion W8A8: cualquier equipo con llama.cpp puede regenerar `Qwen3.5-9B-Q8_0-rowscale.gguf` con `--q8-0-row-scale --tensor-type ffn_down=f16` y comprobar que coincide con el hash publicado, util para auditoria de la distribucion.
- Analisis de imagenes interactivo con contexto de hasta 4096 tokens: el flag `-c 4096` usado en los ejemplos admite conversaciones texto-imagen con un historial moderado, adecuado para tareas de descripcion o preguntas y respuestas sobre una o varias imagenes.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden al rendimiento en la NPU NPX6 (una instancia de 12 nucleos a 1066 MHz, batch 1):

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top | Con 2048 tokens en cache |
|---|---|---:|---:|---:|---:|---|
| NPX_Toolkit 1.0-rc5 | W8A8 | 3,80 | 32,9 | 0,034 | 92,7% | Prefill 31,6 tok/s; decode 2,92 tok/s |

Detalles de medicion: `llama-bench` con `pp512` para prefill y `tg64` para decodificacion; divergencia KL con `llama-perplexity --kl-divergence` frente a CPU F32 sobre 6 tandas de 256 tokens.

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- NPU de destino: Renesas R-Car X5H con NPX6 (una instancia de 12 nucleos a 1066 MHz); los ejemplos reservan `NPX_MEMORY_MB=18432` de memoria NPX.
- Precision FP16: no cabe en memoria NPX, por lo que no se ofrece ejecucion FP16 del modelo en la NPU segun la model card.
- Precision W8A8: es la opcion ejecutable en NPU; se construye con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`.
- Encoder de vision: `mmproj-Qwen3.5-9B-F16.gguf` en FP16, ejecutado junto al modelo de lenguaje mediante llama-mtmd-cli.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`llama-cli`, `llama-server` con API compatible con OpenAI, `llama-mtmd-cli`, `llama-bench`) sobre R-Car X5H con xOS v4.32 y driver NPU cargado. Para el GGUF FP16 en CPU/GPU se aplican las opciones habituales de llama.cpp, aunque la card no las documenta ni proporciona cifras para esos entornos.
- Latencia y throughput medidos: 3,80 tok/s de decodificacion y 32,9 tok/s de prefill con 512 tokens; con 2048 tokens ya en cache, 2,92 tok/s de decodificacion y 31,6 tok/s de prefill.
- GPU recomendadas: no disponible en la informacion proporcionada; el objetivo documentado es la NPU, no una GPU.
- Compatibilidad con GPU de consumo: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos de terceros en la informacion proporcionada. El unico panel de comparacion referenciado es el Renesas AI Dashboard, que compara este modelo con otros soportados en su plataforma.

| Aspecto | Qwen3.5-9B-GGUF (Renesas) | Modelo alternativo |
|---|---|---|
| Parametros | 9.197.093.888 | No disponible |
| Contexto | 4096 en los ejemplos de ejecucion; maximo no disponible | No disponible |
| Rendimiento | 3,80 tok/s decode, 32,9 tok/s prefill 512 en NPX6 W8A8 | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Disponibilidad | Hugging Face (Renesas/Qwen3.5-9B-GGUF), 1188 descargas, 0 likes | No disponible |

## Limitaciones y advertencias

- La ejecucion en NPU solo esta soportada en W8A8: los pesos FP16 no caben en memoria NPX, lo que limita la precision maxima en ese entorno.
- El rendimiento es muy modesto en decodificacion (3,80 tok/s, y 2,92 tok/s con 2048 tokens en cache), por lo que no es adecuado para generacion larga en tiempo real sin optimizar la tarea.
- El SDK NPX_Toolkit se obtiene desde el portal seguro de Renesas con login myRenesas; no es de descarga publica directa.
- Los ejemplos recomiendan descargar revisiones concretas del repositorio y verificar los SHA-256; usar la rama principal sin fijar revision puede no reproducir las cifras publicadas.
- Se recomienda `-fa on -t 4 -nkvo -c 4096` en los ejemplos; el contexto maximo real del modelo base no se documenta, por lo que no debe asumirse una ventana mayor sin pruebas.
- El modelo base Qwen/Qwen3.5-9B no incluye en esta informacion detalles de sesgos, riesgos de alucinacion ni tecnicas de alineacion aplicadas; al ser un VLM de 9,2 mil millones de parametros cabe esperar alucinacion en descripciones visuales, pero no hay evaluacion publicada aqui.
- Idiomas soportados no disponibles: no debe asumirse cobertura multilingue concreta.
- Licencia Apache 2.0 en el repositorio, heredada del modelo base; no se detallan restricciones adicionales para uso comercial.
- Los archivos se publican sin garantia de mantenimiento: el repositorio se creo el 2026-12-24 y se actualizo el 2026-12-26, con 0 likes y 1188 descargas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- SDK NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
