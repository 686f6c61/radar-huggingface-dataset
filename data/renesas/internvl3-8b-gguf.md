# Renesas/InternVL3-8B-GGUF

## Resumen

InternVL3-8B-GGUF es una distribucion de pesos en formato GGUF de OpenGVLab/InternVL3-8B, publicada por Renesas para ejecutar el modelo de vision-lenguaje (VLM) InternVL3-8B sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante la NPX_Toolkit (llama.cpp con backend de NPU). El modelo base es un VLM de 8.000 millones de parametros (7.612.820.992 parametros en los metadatos del Hub) orientado a tareas image-text-to-text, y esta distribucion concreta anade un archivo cuantizado W8A8 (Q8_0 con escalado por fila) generado desde el FP16 de ggml-org. La relevancia radica en que demuestra la inferencia de un VLM de tamano 8B integramente en hardware embebido automotriz, con metricas publicadas de velocidad y divergencia KL frente a CPU en F32. La licencia es Apache 2.0 y el repositorio ocupa 9,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (modelo de vision-lenguaje) heredado de OpenGVLab/InternVL3-8B; detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 7.612.820.992 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de ejecucion de la NPX_Toolkit; maxima del modelo base no disponible |
| Tipos de cuantizacion | FP16 y W8A8 (Q8_0 con escalado por fila, `--q8-0-row-scale`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo y `mmproj` para el codificador visual) |

## Arquitectura y entrenamiento

La ficha corresponde a una distribucion cuantizada de OpenGVLab/InternVL3-8B, un VLM de 8B de parametros que procesa imagen y texto y genera respuestas de texto. El repositorio no documenta la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos detalles quedan como no disponibles. Si se describe el pipeline de ejecucion: el modelo principal se carga como GGUF y el codificador visual se separa en un archivo `mmproj` en FP16 que se ejecuta junto al modelo mediante `llama-mtmd-cli`.

La innovacion destacable de esta publicacion es el soporte de NPU: NPX_Toolkit (version 1.0-rc5) integra un backend NPX para llama.cpp sobre la NPU NPX6 del R-Car X5H (12 nucleos a 1066 MHz), con soporte de `llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench` y `llama-mtmd-cli` para entrada multimodal. El archivo W8A8 se construye desde el FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, de modo que las capas `ffn_down` permanecen en FP16 mientras el resto se cuantiza a Q8_0 con escalado por fila; se publican hashes SHA-256 para verificar los tres archivos.

## Capacidades

- Generacion de texto a partir de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas sobre imagenes y conversacion multimodal.
- Ejecucion en NPU mediante NPX_Toolkit con API compatible con OpenAI a traves de `llama-server`, y modo interactivo con `llama-cli`.
- Escalado de rendimiento con cuantizacion W8A8: mayor velocidad de decodificacion que FP16 con un impacto medido en precision (divergencia KL 0,01 y 94,1% de coincidencia en el token mas probable frente a CPU en F32).
- Concurrencia de batch 1 en las mediciones publicadas; no se reportan datos de batch mayor ni de throughput servicio multi-cliente.
- Soporte de tool calling, function calling, agentes, modo de razonamiento o capacidades de audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).

## Casos de uso

- Vision artificial en el propio vehiculo (R-Car X5H): ejecutar un VLM de 8B en la NPU local para describir o interpretar imagenes de camaras sin depender de la nube, usando `llama-mtmd-cli` con el archivo `mmproj`.
- Asistente multimodal embebido en consola central: servir un endpoint compatible con OpenAI mediante `llama-server` en la NPU para consultas por voz o pantalla con un contexto de 4096 tokens configurable.
- Clasificacion y anotacion de imagenes en placa: procesar lotes de fotografias para generar descripciones o etiquetas en entornos con conectividad limitada, aprovechando el modo FP16 o W8A8 segun la precision requerida.
- Evaluacion y prototipado de VLM en hardware automotriz: comparar FP16 frente a W8A8 con `llama-bench` (pp512 y tg64) y `llama-perplexity --kl-divergence` para elegir la configuracion que cumple los requisitos de latencia y precision.
- Pruebas de regresion de cuantizacion: reconstruir el archivo W8A8 desde el FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` y verificar los SHA-256 publicados como parte de un pipeline de validacion.
- Integracion en aplicaciones de acceso visual: lectura de documentos, pantallas o senalizacion con un modelo de 8B que cabe en la memoria de la NPU (`NPX_MEMORY_MB=18432`) y mantiene coherencia respecto a F32.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una instancia NPX6 (12 nucleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL frente a CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,70 | 266 | 5,7e-05 | 99,6% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7,00 | 275 | 0,01 | 94,1% |

Con 2048 tokens ya en cache: FP16 prefill 221 tok/s y decode 4,15 tok/s; W8A8 prefill 231 tok/s y decode 5,83 tok/s. Las pruebas de velocidad usan `llama-bench` (pp512 y tg64) y la precision se mide con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la ejecucion documentada reserva `NPX_MEMORY_MB=18432` (18 GB de memoria para la NPU) con contexto de 4096 tokens; el repositorio ocupa 9,9 GB, con el GGUF FP16 de 8B (~15 GB en FP16) y el archivo W8A8 de menor tamano.
- GPU/NPU recomendadas: NPU NPX6 del Renesas R-Car X5H (12 nucleos, 1066 MHz), probada con xOS v4.32 y el driver de NPU cargado. Requiere login de myRenesas para descargar la SDK `npx-llm-b001-1.0-rc5.tgz`.
- GPU de consumo: no se documenta ejecucion en GPU de consumo en esta ficha; el formato GGUF es compatible con llama.cpp, pero las metricas publicadas son solo para NPX6.
- Opciones de despliegue: NPX_Toolkit sobre llama.cpp (`start-llama-cli.sh`, `start-llama-server.sh`, `start-llama-mtmd-cli.sh`, `start-llama-bench.sh`); no se documentan vLLM, Ollama ni TGI para esta distribucion.
- Latencia y throughput: decode de 4,70 tok/s (FP16) y 7,00 tok/s (W8A8); prefill de 266 y 275 tok/s respectivamente para prompts de 512 tokens; con 2048 tokens en cache, decode baja a 4,15 y 5,83 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en NPX6 |
|---|---|---|---|---|---|
| Renesas/InternVL3-8B-GGUF (W8A8) | 7,61B | 4096 en ejemplos | Apache 2.0 | Hugging Face | 7,00 tok/s decode, 275 tok/s prefill |
| OpenGVLab/InternVL3-8B (base) | ~8B | no disponible | Apache 2.0 | Hugging Face | no disponible en esta info |
| ggml-org/InternVL3-8B-Instruct-GGUF (FP16 + mmproj) | ~8B | no disponible | Apache 2.0 | Hugging Face | 4,70 tok/s decode, 266 tok/s prefill (medido por Renesas) |

No se dispone de datos comparativos de otros VLM de 8B (por ejemplo de familias competidoras) en la informacion proporcionada.

## Limitaciones y advertencias

- Los detalles de arquitectura, datos de entrenamiento, sesgos y idiomas del modelo base no estan documentados en esta ficha; hay que consultar la model card de OpenGVLab/InternVL3-8B para evaluarlos.
- La cuantizacion W8A8 reduce la precision frente a FP16: divergencia KL de 0,01 y 94,1% de coincidencia en el token top, frente a 5,7e-05 y 99,6% en FP16. Para tareas sensibles a la precision conviene usar FP16.
- Riesgo de alucinacion inherente a los modelos generativos y a los VLM; no se publican evaluaciones de fidelidad multimodal en esta informacion.
- Las metricas estan limitadas a batch 1 y a la NPU NPX6 del R-Car X5H; no son extrapolables a GPU ni a despliegues multi-usuario.
- La SDK NPX_Toolkit es una release candidate (1.0-rc5) y se distribuye tras un portal seguro con login myRenesas; el acceso y la version estan restringidos respecto a un pipeline abierto.
- Es necesario cargar el driver de NPU y verificar los SHA-256 de los tres archivos; el codificador visual (`mmproj`) solo esta disponible en F16 en la referencia citada, lo que debe tenerse en cuenta en el presupuesto de memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los archivos de ggml-org enlazados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/InternVL3-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-8B
- Archivos FP16 y mmproj (ggml-org, commit `ae7cfcf`): https://huggingface.co/ggml-org/InternVL3-8B-Instruct-GGUF
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
