# Renesas/GLM-4.6V-Flash-GGUF

## Resumen

GLM-4.6V-Flash-GGUF es la conversión a formato GGUF del modelo de visión-lenguaje zai-org/GLM-4.6V-Flash, publicada por Renesas para ejecutarlo sobre la NPU NPX6 del SoC R-Car X5H mediante su SDK NPX_Toolkit (un fork de llama.cpp con backend de NPU). El modelo combinado de lenguaje y visión tiene 9.400.279.040 parámetros según los metadatos del Hub, y se distribuye en dos variantes: un GGUF en FP16 y un archivo W8A8 (Q8_0 con escala por fila, con `ffn_down` en FP16) optimizado para la memoria de la NPU.

La relevancia de esta ficha reside en que demuestra la ejecución de un VLM de casi 9.400 millones de parámetros en hardware automovilístico/embebido de Renesas con 18.432 MB de memoria asignada a la NPU, alcanzando 5,74 tokens/s en decodificación y 101 tokens/s en prefill para un prompt de 512 tokens con una divergencia KL de 0,0075 frente a CPU en F32. El codificador de visión (mmproj) se distribuye aparte y proviene del repositorio de bartowski.

La licencia es MIT, heredada del modelo base, lo que facilita el uso comercial. El contexto efectivo en las pruebas publicadas es de 4.096 tokens, y el repo ocupa 30,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base zai-org/GLM-4.6V-Flash; VLM con codificador de visión mmproj) |
| Parametros totales | 9.400.279.040 |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en las pruebas publicadas (opción `-c` del SDK) |
| Tipos de cuantizacion | FP16 GGUF; W8A8 (Q8_0 con escala por fila, `ffn_down` en FP16); BPW aproximado no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); mmproj en F16 GGUF |

## Arquitectura y entrenamiento

No se proporciona detalle de la arquitectura interna (tipo de transformer, atención, capas, etc.) ni del proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. Lo que sí se documenta es la cadena de conversión: el GGUF FP16 se obtuvo de los pesos upstream con `convert_hf_to_gguf.py` de llama.cpp sin modificaciones adicionales, y el archivo W8A8 se generó desde ese FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`.

El componente de visión se ejecuta mediante un archivo mmproj separado en F16, publicado por bartowski y verificado contra el archivo con el que se midieron los resultados. La inferencia en la NPU utiliza cuantización de activaciones y pesos (W8A8) con exclusiones configurables (`NPX_W8A8_EXCLUDE=ffn_down,v.blk,mm.`) y asignación de memoria `NPX_MEMORY_MB=18432`.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Descripción de imágenes mediante `llama-mtmd-cli` con el mmproj (ejemplo publicado: "Describe the image in one sentence.").
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con API compatible con OpenAI a través de `llama-server` del SDK NPX_Toolkit.
- Ejecución de benchmarks con `llama-bench` y medición de perplejidad/divergencia KL con `llama-perplexity`.
- Otras capacidades específicas (tool calling, agentes, razonamiento multi-paso, matemáticas, código) no están documentadas en la información disponible.

## Casos de uso

- Asistente visual en cabina o salpicadero del vehículo: el modelo se ejecuta sobre la NPU NPX6 del R-Car X5H con 18.432 MB de memoria, por lo que puede procesar imágenes de cámara y responder con 5,74 tokens/s de decodificación en un SoC automovilístico sin GPU externa.
- Descripción y etiquetado de imágenes en el borde: con 101 tokens/s de prefill para prompts de 512 tokens, es viable enviar imágenes acompañadas de instrucciones cortas y obtener descripciones en tiempo interactivo (con latencia de decodificación de ~174 ms por token).
- Sistemas de inspección o documentación industrial: el SDK ofrece `llama-cli`, `llama-server` (API compatible OpenAI) y `llama-bench`, lo que permite integrar el modelo en un servicio local sobre la placa con contexto de 4.096 tokens.
- Prototipado embebido con cuantización controlada: al poder regenerar el W8A8 desde el FP16 con `--q8-0-row-scale --tensor-type ffn_down=f16` y verificar el SHA-256, es adecuado para pipelines internos de validación de precisión (KL 0,0075 frente a F32 en CPU).
- Comparación y benchmarking en plataforma Renesas: los scripts `start-llama-bench.sh` con `-p 512 -n 64` y `-d 2048` permiten medir rendimiento propio y contrastarlo con el AI Dashboard del fabricante.
- Aplicaciones de análisis documental o lectura de texto en imagen en entornos sin conectividad: el modelo cabe completo en el entorno de la NPU (W8A8) y no requiere servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1:

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,74 | 101 | 0,0075 | 96,6% |

- Con 2.048 tokens ya en caché: prefill 87,4 tok/s y decode 5,07 tok/s.
- `llama-bench` pp512 (prefill) y tg64 (decode); KL medida con `llama-perplexity --kl-divergence` (6 × 256 tokens).
- La variante FP16 no se ofrece en la NPU porque sus pesos no caben en la memoria NPX.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU: una instancia NPX6 (12 núcleos a 1066 MHz) del SoC Renesas R-Car X5H, con `NPX_MEMORY_MB=18432` (18.432 MB) de memoria asignada.
- La variante FP16 no cabe en la memoria NPX; en NPU solo es viable la W8A8 (Q8_0 por filas con `ffn_down` en FP16).
- Codificador de visión: mmproj F16 ejecutado junto al modelo.
- Software: SDK NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`), distribuido por el portal seguro de Renesas (requiere login myRenesas); probado con xOS v4.32 y el driver de la NPU cargado.
- Opciones de despliegue en la placa: `start-llama-cli.sh`, `start-llama-server.sh` (API compatible OpenAI), `start-llama-mtmd-cli.sh` (imágenes), `start-llama-bench.sh`.
- Opciones de despliegue en GPU/CPU con llama.cpp estándar: no documentadas en esta ficha (los GGUF son compatibles a nivel de formato, pero no se aportan datos de rendimiento fuera del R-Car X5H).
- Latencia y throughput: 5,74 tok/s decode (≈174 ms/token) y 101 tok/s prefill a 512 tokens; 5,07/87,4 tok/s con 2.048 tokens en caché.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada; el autor remite al Renesas AI Dashboard para comparar este modelo con otros.

| Modelo | Parámetros | Contexto | Precisión en NPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/GLM-4.6V-Flash-GGUF | 9.400.279.040 | 4.096 (pruebas) | W8A8 | MIT | Hub (GGUF + SDK Renesas) |
| zai-org/GLM-4.6V-Flash (upstream) | no disponible | no disponible | no disponible | MIT | Hub |
| bartowski/zai-org_GLM-4.6V-Flash-GGUF (mmproj) | no disponible (codificador de visión) | no disponible | mmproj F16 | MIT | Hub |

## Limitaciones y advertencias

- Solo se han validado cifras en R-Car X5H con NPX_Toolkit 1.0-rc5 y xOS v4.32; el rendimiento en otras plataformas no está documentado.
- La variante FP16 no funciona en la NPU por falta de memoria (18.432 MB asignados); obliga a usar W8A8 para inferencia en placa.
- La cuantización W8A8 introduce pérdida: 0,0075 de divergencia KL y 96,6% de coincidencia en el top-1 frente a F32 en CPU; conviene validar tareas sensibles a la precisión.
- El SDK se descarga desde un portal seguro con autenticación myRenesas; no es un paquete abierto de acceso directo.
- El mmproj no está en este repositorio: hay que bajarlo de bartowski en una revisión concreta (commit `6a3b3ca`) y verificar el SHA-256, lo que añade dependencia de terceros.
- No consta idioma soportado, sesgos, tasas de alucinación ni restricciones de contexto más allá de las pruebas a 4.096 tokens.
- La licencia MIT heredada permite uso comercial, pero el uso del modelo está condicionado a los términos del SDK propietario de Renesas.
- Riesgo de alucinación en descripciones de imágenes y texto generado: no se aportan evaluaciones de fidelidad ni de sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/GLM-4.6V-Flash-GGUF
- Modelo base upstream: https://huggingface.co/zai-org/GLM-4.6V-Flash
- mmproj (bartowski): https://huggingface.co/bartowski/zai-org_GLM-4.6V-Flash-GGUF/blob/6a3b3ca7bbda9a5495091faa7421ebb30365f6aa/mmproj-zai-org_GLM-4.6V-Flash-f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Documentación de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal de descarga del SDK (requiere login): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia MIT: https://opensource.org/license/mit
