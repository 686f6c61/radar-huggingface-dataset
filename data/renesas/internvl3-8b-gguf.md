# Renesas/InternVL3-8B-GGUF

## Resumen

InternVL3-8B-GGUF es un repositorio de integracion publicado por Renesas que documenta la ejecucion del modelo multimodal OpenGVLab/InternVL3-8B en la NPU NPX6 del SoC Renesas R-Car X5H mediante NPX_Toolkit, un fork de llama.cpp con backend de NPU. El repositorio no contiene pesos: actua como ficha de referencia con los archivos GGUF exactos medidos, sus sumas SHA-256, los comandos de compilacion y ejecucion, y los resultados de rendimiento obtenidos en hardware.

El modelo subyacente es un VLM de 8.000 millones de parametros de arquitectura transformer, con capacidad de entrada imagen-texto y salida de texto, orientado a tareas de descripcion de imagenes, respuesta visual a preguntas y comprension documento-imagen. Su relevancia ahora radica en que demuestra inferencia multimodal en una NPU embebida de automocion y borde, con cuantizacion W8A8 por escala de fila que casi duplica la velocidad de decodificacion respecto a FP16 (7,00 frente a 4,70 tok/s) con una divergencia KL de 0,01 frente a CPU en F32.

El soporte de NPX_Toolkit incluye llama-cli, llama-server con API compatible con OpenAI y llama-bench, todo bajo licencia Apache 2.0 del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), pesos en formato GGUF con encoder de vision separado (mmproj) |
| Parametros totales | 8B (segun la designacion InternVL3-8B); desglose por componentes no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens configurados en los comandos de referencia (`-c 4096`); maximo nativo no disponible |
| Tipos de cuantizacion | FP16 GGUF; W8A8 mediante Q8_0 con escala por fila (`--q8-0-row-scale`, `ffn_down=f16`); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de OpenGVLab/InternVL3-8B) |
| Formato de pesos | GGUF (safetensors del modelo original no incluidos en este repositorio) |

## Arquitectura y entrenamiento

Los datos disponibles no describen la arquitectura interna de InternVL3-8B (dimensiones de capas, numero de atenciones, resolucion de parches del encoder de vision, tipo de atencion). Lo unico documentado es que se trata de un modelo image-text-to-text con un encoder de vision independiente que se carga como archivo `mmproj` en formato GGUF y se ejecuta junto al modelo de lenguaje mediante `llama-mtmd-cli`. El pipeline de inferencia soporta atencion Flash (`-fa on`) y gestion explicita de memoria de NPU (`NPX_MEMORY_MB=18432`).

No se dispone de informacion sobre el conjunto de datos de entrenamiento, numero de tokens, composicion del corpus ni sobre si se aplicaron RLHF o DPO. La unica innovacion tecnica documentada en este repositorio es la cuantizacion W8A8 con escala por fila para tensores `ffn_down`, que reduce la ocupacion de memoria y acelera la ejecucion en la NPU manteniendo una fidelidad alta (divergencia KL de 0,01 y 94,1% de coincidencia en el token top comparado con CPU en F32).

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (descripcion de imagenes, respuesta a preguntas sobre la imagen).
- Descripcion de imagenes y comprension visual: documentada explicitamente en la model card mediante `llama-mtmd-cli` con `--image`.
- Ejecucion local en NPU con SDK unificado: llama-cli, llama-server (API compatible con OpenAI) y llama-bench.
- Cuantizacion en el dispositivo: generacion del archivo Q8_0 con escala por fila a partir del GGUF FP16 con `llama-quantize`.
- Verificacion de integridad de artefactos mediante SHA-256 de pesos, mmproj, W8A8 y SDK.
- Capacidades adicionales de razonamiento, codigo, matematicas, tool calling, agentes, multilingue o modo de razonamiento no están documentadas en la informacion disponible.

## Casos de uso

- Descripcion de imagenes en el borde: la NPU procesa una fotografia con `llama-mtmd-cli --image` y produce una descripcion en una sola frase; adecuado para sistemas embebidos sin GPU donde se requiere privacidad de datos.
- Inspeccion visual en automocion: el R-Car X5H y su NPU NPX6 permiten incorporar un VLM en la cadena de vision del vehiculo sin depender de la nube, usando el backend NPU de llama.cpp.
- asistencia documental en dispositivo: un VLM de 8B puede responder preguntas sobre capturas o documentos escaneados con un prompt prefill de 512 tokens a 266-275 tok/s, lo que hace viable el procesamiento interactivo de paginas.
- Prototipado con API OpenAI-compatible: llama-server expone el modelo como endpoint compatible con OpenAI, lo que permite sustituir un backend remoto en aplicaciones existentes sin cambiar el cliente.
- Evaluacion y benchmarking de cuantizaciones: llama-bench mide prefill y decode del modelo y permite comparar FP16 frente a W8A8 directamente en el dispositivo.
- Verificacion reproducible de despliegues: los SHA-256 de pesos y SDK permiten auditoria de integridad en pipelines de despliegue industrial.

## Benchmarks y rendimiento

Rendimiento en R-Car X5H, una instancia de NPU NPX6 (12 nucleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,70 | 266 | 5,7e-05 | 99,6% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7,00 | 275 | 0,01 | 94,1% |

Con 2048 tokens ya en cache:

| SDK | Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 221 | 4,15 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 231 | 5,83 |

La medicion de precision se realizo con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens), y la de velocidad con `llama-bench` (pp512 y tg64). No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: SoC Renesas R-Car X5H con NPU NPX6 (12 nucleos, 1066 MHz), una instancia de NPU.
- Memoria: los comandos de referencia configuran `NPX_MEMORY_MB=18432` (18,4 GB de reserva de memoria de NPU).
- Encoder de vision: requiere el archivo `mmproj-InternVL3-8B-Instruct-f16.gguf` en F16 junto al modelo.
- SDK: `npx-llm-b001-1.0-rc5.tgz` obtenido del portal seguro de Renesas (login myRenesas), construido y probado sobre R-Car X5H con xOS v4.32; requiere el driver de NPU cargado.
- Opciones de despliegue: llama-cli, llama-server (API compatible con OpenAI), llama-bench y llama-mtmd-cli, todos empaquetados en NPX_Toolkit.
- VRAM en GPU convencional y modelos de GPU recomendados: no disponible en la informacion proporcionada. El repositorio esta orientado al backend NPU de llama.cpp; no documenta requisitos de GPU de escritorio.
- Latencia y throughput: prefill de 221-275 tok/s y decode de 4,15-7,00 tok/s en la NPU NPX6; no hay datos para otros entornos.

## Comparativa con modelos similares

| Aspecto | InternVL3-8B (Renesas GGUF) | OpenGVLab/InternVL3-8B | Otros VLM 8B (no disponible) |
|---|---|---|---|
| Parametros | 8B | 8B | no disponible |
| Contexto | 4096 configurado, maximo nativo no disponible | no disponible | no disponible |
| Formato | GGUF FP16 y W8A8, mmproj separado | safetensors | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Ejecucion | NPU NPX6 en R-Car X5H, llama.cpp con backend NPU | GPU/CPU con frameworks habituales | no disponible |
| Rendimiento VLM estandar | no disponible | no disponible | no disponible |

El repositorio funciona como puente de despliegue de OpenGVLab/InternVL3-8B en hardware de Renesas; las metricas publicadas son de velocidad y fidelidad de cuantizacion en la NPU, no de calidad de tarea, por lo que no se puede realizar una comparativa de benchmarks de conocimiento o vision con otros modelos con los datos disponibles.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es necesario descargar los GGUF de `ggml-org/InternVL3-8B-Instruct-GGUF` en el commit `ae7cfcf` y verificar los SHA-256 indicados.
- El SDK `npx-llm-b001-1.0-rc5.tgz` se distribuye mediante el portal seguro de Renesas con login myRenesas; no es de descarga abierta.
- El rendimiento medido corresponde exclusivamente a una instancia de NPU NPX6 en R-Car X5H con xOS v4.32; no hay datos de latencia o throughput en otras plataformas.
- La configuracion de referencia usa una ventana de contexto de 4096 tokens; el comportamiento por encima de ese valor y el maximo soportado no estan documentados.
- La cuantizacion W8A8 reduce la coincidencia del token top al 94,1% respecto a F32 y625 introduce una divergencia KL de 0,01; en tareas sensibles a la precision de decodificacion puede ser preferible FP16.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion en la documentacion disponible.
- El modelo upstream es Apache 2.0, lo que permite uso comercial; sin embargo, el cumplimiento de la licencia del SDK y del driver de Renesas debe verificarse con el proveedor.
- Los pasos de despliegue requieren permisos de root en la placa y la carga previa del driver de NPU.

## Enlaces

- Repositorio de la ficha: https://huggingface.co/Renesas/InternVL3-8B-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-8B
- GGUF FP16 y mmproj (ggml-org): https://huggingface.co/ggml-org/InternVL3-8B-Instruct-GGUF
- Commit medido: https://huggingface.co/ggml-org/InternVL3-8B-Instruct-GGUF/blob/ae7cfcf61cffd2772448a1b5742c6318084e7d90/InternVL3-8B-Instruct-f16.gguf
- mmproj F16: https://huggingface.co/ggml-org/InternVL3-8B-Instruct-GGUF/blob/ae7cfcf61cffd2772448a1b5742c6318084e7d90/mmproj-InternVL3-8B-Instruct-f16.gguf
- R-Car X5H AI Dashboard (comparativa): https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (SDK): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
