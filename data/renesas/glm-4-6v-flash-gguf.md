# Renesas/GLM-4.6V-Flash-GGUF

## Resumen

Renesas/GLM-4.6V-Flash-GGUF es una conversion a formato GGUF del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Renesas para ejecutarse en la NPU NPX6 del SoC R-Car X5H mediante su SDK NPX_Toolkit (una variante de llama.cpp con backend NPU). El repositorio contiene el GGUF en FP16 del modelo de lenguaje (9.400.279.040 parametros segun los metadatos del Hub) y documenta el flujo para generar una cuantizacion W8A8 con escala por fila (Q8_0) que es la que se midio en hardware.

El modelo resuelve la inferencia de un VLM de ~9.4B parametros en un entorno embebido de automocion, donde no hay GPU de datacenter: la NPU NPX6 (12 nucleos a 1066 MHz) ejecuta el modelo en W8A8 con 5,74 tok/s de decodificacion y 101 tok/s de prefill para un prompt de 512 tokens, con una divergencia KL de 0,0075 frente a CPU en F32 y un 96,6% de coincidencia en el token top-1. El encoder de vision (mmproj) se distribuye por separado desde el repositorio de bartowski.

Es relevante porque demuestra la viabilidad de VLM de ~9B en silicio automotriz con licencia MIT, aunque las cifras de rendimiento son especificas del R-Car X5H y del SDK NPX_Toolkit 1.0-rc5, no de GPU de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base zai-org/GLM-4.6V-Flash; VLM con encoder de vision separado en mmproj) |
| Parametros totales | 9.400.279.040 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecucion usan `-c 4096` |
| Tipos de cuantizacion | FP16 (GGUF F16) y W8A8 con escala por fila (Q8_0 row-scale, generada con `llama-quantize --q8-0-row-scale`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (la del modelo upstream zai-org/GLM-4.6V-Flash) |
| Formato de pesos | GGUF (llama.cpp); mmproj en GGUF F16 |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base en la model card de este repositorio. Se sabe que es un modelo image-text-to-text (VLM) con un encoder de vision separado que se carga como archivo `mmproj` en formato GGUF, y que el modelo de lenguaje se convirtio desde los pesos originales con `convert_hf_to_gguf.py` de llama.cpp sin modificaciones adicionales.

El unico detalle tecnico propio de esta publicacion es el esquema de cuantizacion W8A8 con escala por fila para la NPU: se genera con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, dejando `ffn_down`, los tensores `v.blk` y los del mmproj en F16 (controlado por `NPX_W8A8_EXCLUDE=ffn_down,v.blk,mm.`). El FP16 completo no cabe en la memoria de la NPU NPX6, por lo que W8A8 es la unica precision ofrecida en ese hardware. No hay datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Descripcion de imagenes mediante `llama-mtmd-cli` con el archivo mmproj.
- Conversacional (tag `conversational` en el Hub).
- Compatible con endpoints (tag `endpoints_compatible`).
- Ejecucion en NPU mediante NPX_Toolkit, que expone `llama-cli`, `llama-server` con API compatible con OpenAI y `llama-bench`.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en el propio vehiculo: el modelo se ejecuta en la NPU NPX6 del R-Car X5H con el mmproj cargado y permite pasar una imagen con `--image photo.jpg` y un prompt de texto, util para asistencia visual embebida sin salir del SoC.
- Asistente conversacional en cabina con API compatible con OpenAI: `llama-server` de NPX_Toolkit expone un endpoint OpenAI-compatible, lo que permite integrar el modelo en aplicaciones existentes sin adaptar el cliente.
- Clasificacion y etiquetado visual en el borde: con 101 tok/s de prefill y 5,74 tok/s de decode, es adecuado para tareas de descripcion corta o clasificacion de imagenes en las que la latencia de generacion no es critica.
- Evaluacion de rendimiento en hardware objetivo: el repositorio incluye comandos `llama-bench` (pp512 y tg64, y con 2048 tokens en cache) para medir throughput antes de desplegar, con SHA-256 de cada artefacto para verificar reproducibilidad.
- Prototipado de VLM en plataformas Renesas: al estar el SDK y los pesos verificados por hash, sirve como referencia para validar el backend NPU de llama.cpp en un R-Car X5H con xOS v4.32.
- Integracion en pipelines de vision para automocion: el modelo corre en la NPU dedicada, liberando la CPU para otras tareas del sistema, con un consumo de memoria configurable via `NPX_MEMORY_MB=18432`.

## Benchmarks y rendimiento

Rendimiento medido en una instancia de NPU NPX6 (12 nucleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,74 | 101 | 0,0075 | 96,6% |

Con 2048 tokens ya en cache: prefill 87,4 tok/s y decode 5,07 tok/s. La precision se midio con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el FP16 no cabe en la memoria de la NPU NPX6; la ejecucion en NPU requiere la cuantizacion W8A8 y `NPX_MEMORY_MB=18432` (18 GB de memoria de NPU asignada en los ejemplos).
- GPU recomendadas: no aplica; el objetivo documentado es la NPU NPX6 del Renesas R-Car X5H. No hay datos de ejecucion en A100, H100 o RTX 4090.
- Cabe en GPU consumer: no disponible.
- Despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, disponible en el portal seguro de Renesas con login myRenesas), con `llama-cli`, `llama-server` (API OpenAI-compatible), `llama-mtmd-cli` para imagenes y `llama-bench`. El formato GGUF tambien es compatible con llama.cpp generico, aunque no se documentan cifras fuera de la NPU.
- Latencia y throughput: 5,74 tok/s de decode y 101 tok/s de prefill (512 tokens) en W8A8 sobre una instancia NPX6; con 2048 tokens en cache, 5,07 y 87,4 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Renesas/GLM-4.6V-Flash-GGUF | 9.400.279.040 | no disponible | MIT | GGUF (F16, W8A8) | Optimizado para NPU NPX6 del R-Car X5H |
| zai-org/GLM-4.6V-Flash | no disponible | no disponible | MIT | no disponible | Modelo base upstream |
| bartowski/zai-org_GLM-4.6V-Flash-GGUF | no disponible | no disponible | MIT (heredada) | GGUF | Incluye el mmproj F16 usado aqui |

No se dispone de datos de benchmarks comparativos con otros VLM de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El FP16 no es ejecutable en la NPU NPX6 por falta de memoria; en ese hardware solo hay W8A8, con una perdida medible de fidelidad (KL 0,0075, 96,6% de coincidencia en token top-1).
- El rendimiento documentado (5,74 tok/s decode) es bajo para aplicaciones interactivas de texto largo; es adecuado para descripciones cortas o clasificacion.
- Las cifras estan medidas con NPX_Toolkit 1.0-rc5 y xOS v4.32 en un R-Car X5H concreto; no son extrapolables a otras plataformas.
- El SDK se distribuye por el portal seguro de Renesas con login myRenesas, lo que anade una dependencia de acceso para reproducir el entorno.
- El encoder de vision (mmproj) no esta en este repositorio: se descarga de bartowski/zai-org_GLM-4.6V-Flash-GGUF en un commit concreto (`6a3b3ca`); usar otra revision invalida la verificacion por SHA-256.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento fuera del hardware objetivo.
- La licencia MIT del modelo upstream permite uso comercial, pero el SDK NPX_Toolkit tiene sus propios terminos no detallados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/GLM-4.6V-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- mmproj (encoder de vision): https://huggingface.co/bartowski/zai-org_GLM-4.6V-Flash-GGUF/blob/6a3b3ca7bbda9a5495091faa7421ebb30365f6aa/mmproj-zai-org_GLM-4.6V-Flash-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia MIT: https://opensource.org/license/mit
