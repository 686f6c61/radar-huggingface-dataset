# Renesas/Qwen2-VL-2B-Instruct-GGUF

## Resumen

Renesas/Qwen2-VL-2B-Instruct-GGUF es una cuantizacion en formato GGUF del modelo vision-lenguaje Qwen2-VL-2B-Instruct de Alibaba Qwen, publicada por Renesas para su ejecucion en la NPU NPX6 del SoC automovilistico R-Car X5H mediante el SDK NPX_Toolkit (una variante de llama.cpp con backend de NPU). El repositorio distribuye un archivo W8A8 (Q8_0 con escalado por fila) construido a partir del GGUF FP16 oficial de ggml-org, junto con las instrucciones y las comprobaciones SHA-256 para reproducir la conversion.

El modelo resuelve la inferencia multimodal (image-text-to-text) en hardware embebido de automocion, un escenario donde no hay GPU dedicada y la NPU integrada es el unico acelerador disponible. Con 1.543.714.304 parametros (aproximadamente 1,54 mil millones) y una ventana de contexto configurable de hasta 4096 tokens en los ejemplos del SDK, es relevante ahora porque demuestra que un VLM de 2B puede ejecutarse en un SoC R-Car con velocidades de decodificacion de 16,6 a 22,3 tokens por segundo y una divergencia KL minima frente a la referencia en CPU F32.

La licencia Apache 2.0 del modelo base y del repositorio facilita su uso comercial en productos finales. El acceso al SDK NPX_Toolkit, sin embargo, requiere cuenta myRenesas y descarga desde el portal seguro de Renesas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) de Qwen2-VL: torre de vision ViT con procesador de imagenes y LLM Qwen2 de 2B; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.543.714.304 (aprox. 1,54B), segun metadatos del Hub |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | hasta 4096 tokens en los comandos de ejemplo del SDK; no se especifica el maximo oficial del modelo base en la informacion disponible |
| Tipos de cuantizacion | GGUF: FP16 y W8A8 (Q8_0 con escalado por fila, `--q8-0-row-scale --tensor-type ffn_down=f16`); mmproj de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con archivo mmproj separado para el codificador de vision |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen2-VL-2B-Instruct, un modelo vision-lenguaje de la familia Qwen2-VL de Alibaba Qwen. Renesas no ha contribuido al entrenamiento, sino que ha realizado la conversion y cuantizacion a GGUF para el backend de NPU NPX6. El repositorio incluye el archivo FP16 de referencia (enlazado a ggml-org/Qwen2-VL-2B-Instruct-GGUF en el commit `bb307c0`), el mmproj F16 del codificador de vision y un archivo W8A8 generado con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; corresponderian a la model card del modelo base Qwen/Qwen2-VL-2B-Instruct. La innovacion tecnica del repositorio es el soporte de ejecucion en NPU mediante NPX_Toolkit, que expone `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench` y `llama-mtmd-cli` sobre el acelerador NPX6.

## Capacidades

- Comprension de imagen y texto: generacion de descripciones, respuesta a preguntas sobre imagenes y conversaciones image-text-to-text usando `llama-mtmd-cli` con el archivo mmproj.
- Generacion de texto conversacional (pipeline `conversational`, tags del Hub).
- Razonamiento y respuesta multi-turno en el contexto de hasta 4096 tokens mostrado en los ejemplos.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, vision avanzada (video), audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente a bordo en vehiculo: el modelo puede analizar imagenes de camaras o capturas del entorno y generar respuestas en lenguaje natural a bordo del R-Car X5H, ejecutando el VLM en la NPU sin GPU dedicada.
- Inspeccion visual en el borde: clasificacion y descripcion de imagenes en sistemas embebidos de automocion (por ejemplo, deteccion de estado de ocupantes o lectura de etiquetas) con latencias de decodificacion de 13 a 22 tokens/s sobre NPU.
- Servidor de inferencia local con API OpenAI-compatible: NPX_Toolkit permite lanzar `llama-server` en el SoC y exponer un endpoint compatible con OpenAI para integrarlo en aplicaciones internas.
- Validacion de un pipeline VLM en hardware objetivo antes de portar a produccion: los comandos `llama-bench` (pp512, tg64, contexto de 2048) permiten medir rendimiento real en la placa y comparar FP16 frente a W8A8.
- Prototipado de experiencias de cabina digital: descripcion de imagenes del entorno y dialogo multimodal en cuadros de instrumentos o pantallas de infoentretenimiento.
- Inferencia multimodal en dispositivos sin GPU: el archivo W8A8 reduce el uso de memoria y aumenta el throughput en un 34 % (22,3 frente a 16,6 tokens/s) con una perdida de precision KL de 0,0066 frente al CPU F32.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 16,6 | 1326 | 4,8e-05 | 99,2 % |
| NPX_Toolkit 1.0-rc5 | W8A8 | 22,3 | 1201 | 0,0066 | 96,5 % |

Con 2048 tokens ya en cache:

| SDK | Precision | Prefill 512 tokens (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 878 | 13,2 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 833 | 16,6 |

Notas de medicion: `llama-bench pp512` y `tg64`; la precision se midio con `llama-perplexity --kl-divergence` frente a CPU en F32 con 6 secuencias de 256 tokens. El archivo W8A8 verificado en placa tiene una perplejidad dentro del 2 % o inferior respecto a la ejecucion con cuantizacion al cargar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo principal: NPU NPX6 del SoC Renesas R-Car X5H, una instancia con 12 nucleos a 1066 MHz; el SDK reserva 18432 MB de memoria en los ejemplos (`NPX_MEMORY_MB=18432`).
- VRAM/RAM estimada para inferencia: el repo ocupa 2,0 GB; el archivo FP16 y el W8A8 tienen tamanos inferiores a 2 GB cada uno, por lo que 18 GB de memoria asignada en NPX cubren modelo, mmproj y cache de contexto de 4096 tokens.
- GPU recomendadas: no aplica para el objetivo declarado; no se proporcionan requisitos para GPU CUDA o consumer en la informacion disponible.
- Cabe en consumer GPU: no se documenta; los GGUF de Qwen2-VL-2B son ejecutables en llama.cpp sobre GPU consumer, pero no hay datos de rendimiento publicados en esta informacion.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (npx-llm-b001-1.0-rc5.tgz) con `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-mtmd-cli`, `llama-bench` y `llama-quantize`. El SDK se obtiene del portal seguro Gen5 R-Car X5x SW AI (requiere login myRenesas).
- Latencia y throughput: prefill de 1201 a 1326 tokens/s con prompt de 512 tokens y decodificacion de 16,6 a 22,3 tokens/s (batch 1, sin cache previa); con 2048 tokens en cache, prefill de 833 a 878 tokens/s y decodificacion de 13,2 a 16,6 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Qwen2-VL-2B-Instruct-GGUF | 1,54B | hasta 4096 (ejemplos SDK) | NPU NPX6: 16,6-22,3 tok/s decode | Apache 2.0 | Hub + SDK en portal Renesas (login) |
| Qwen/Qwen2-VL-2B-Instruct (base) | 1,54B | no disponible en esta informacion | no disponible | Apache 2.0 | Hub publico |
| ggml-org/Qwen2-VL-2B-Instruct-GGUF (FP16 y mmproj) | 1,54B | no disponible | no disponible | Apache 2.0 | Hub publico |

La comparativa con otros VLM de 2B (por ejemplo, PaliGemma o SmolVLM) no esta disponible en la informacion proporcionada; el repositorio remite al Renesas AI Dashboard para comparar con otros modelos del catalogo.

## Limitaciones y advertencias

- El repositorio es una redistribucion/cuantizacion de un modelo de terceros; no se documentan evaluaciones propias de sesgos o alucinacion, por lo que las limitaciones del Qwen2-VL-2B-Instruct base aplican sin cuantificar.
- No se especifican los idiomas soportados; la model card del repositorio no lista idiomas, por lo que el rendimiento multilingue no puede garantizarse a partir de esta informacion.
- La cuantizacion W8A8 introduce una divergencia KL de 0,0066 frente a CPU F32 y reduce el porcentaje de mismo token top-1 al 96,5 % (frente al 99,2 % en FP16); puede afectar a tareas sensibles a la precision.
- El contexto maximo documentado en los ejemplos es de 4096 tokens; superarlo no esta validado en el repositorio.
- El SDK NPX_Toolkit exige cuenta myRenesas y se distribuye desde un portal seguro; el archivo fue construido y probado en R-Car X5H con xOS v4.32 y requiere el driver de NPU cargado.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de Renesas para la redistribucion del SDK.
- El modelo es de 1,54B parametros: su capacidad de razonamiento y generacion de codigo es limitada frente a modelos de mayor tamano, y no se ha validado en tareas de agente o tool calling en esta informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen2-VL-2B-Instruct-GGUF
- Modelo base Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- GGUF FP16 y mmproj de ggml-org: https://huggingface.co/ggml-org/Qwen2-VL-2B-Instruct-GGUF (commit `bb307c036e8a1ed7b663bbd0c35b41c4c9294cfd`)
- SDK NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal de descarga del SDK Gen5 R-Car X5x SW AI (requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
