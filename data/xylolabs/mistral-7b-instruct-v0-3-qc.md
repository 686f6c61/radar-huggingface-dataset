# Xylolabs/Mistral-7B-Instruct-v0.3-QC

## Resumen

Mistral-7B-Instruct-v0.3-QC es una version cuantizada y empaquetada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime y el backend QNN. El paquete contiene binarios de contexto QNN compilados para el Hexagon HTP v68, con pesos en W4A16 y cache KV en UINT8, y una longitud de contexto de 1024 tokens.

El modelo base es un decoder transformer de 32 capas con atencion GQA, disenado para generacion de texto e instrucciones en ingles, frances, aleman y coreano. Esta ficha es relevante para desarrolladores que necesitan desplegar un LLM de 7B en hardware Qualcomm de bajo consumo (por ejemplo, QCS6490 DragonWing) sin depender de GPU dedicada, aunque el autor advierte de un problema conocido de precision en esa plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 32 capas, atencion GQA (Grouped Query Attention) |
| Parametros totales | 7B (heredados de Mistral-7B-Instruct-v0.3) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en el paquete QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles, frances, aleman, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.3 es un transformer decoder denso de 32 capas con atencion GQA, entrenado por Mistral AI y ajustado para seguir instrucciones. La version QC no modifica la arquitectura: reempaqueta los pesos en binarios de contexto QNN para el Hexagon HTP v68, con cuantizacion W4A16 y cache KV en UINT8, y fija el contexto a 1024 tokens.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion disponible. La innovacion tecnica del paquete es el despliegue en NPU Hexagon mediante ONNX Runtime QNN, con binarios separados para `AR=1` (3,73 GB) y `AR=64` (3,61 GB).

## Capacidades

- Generacion de texto y seguimiento de instrucciones en ingles, frances, aleman y coreano.
- Razonamiento y respuesta a preguntas de conocimiento general (con precision limitada en la NPU QCS6490 segun el aviso del autor).
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base, no verificadas en el paquete QNN).
- Soporte de conversaciones multi-turno dentro de la ventana de 1024 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente local en dispositivos Qualcomm: el paquete se ejecuta en la NPU Hexagon de un QCS6490 DragonWing con 391 MB de RSS, lo que permite integrar un asistente de texto en dispositivos embebidos sin GPU dedicada.
- Clasificacion y extraccion de informacion en ingles: con 1024 tokens de contexto, el modelo puede procesar fragmentos cortos para extraer entidades o clasificar texto en entornos de bajo consumo.
- Generacion de respuestas en frances y aleman: el modelo base soporta ambos idiomas, util para asistentes multilingues en dispositivos europeos.
- Prototipado de pipelines ONNX Runtime QNN: sirve como referencia para validar la integracion de `onnxruntime-qnn` y el backend Hexagon antes de desplegar modelos propios.
- Pruebas de rendimiento en NPU: el paquete incluye binarios `AR=1` y `AR=64` y benchmarks reproducibles (`pp128` de 66,26 tokens/s y `tg32` de 2,73 tokens/s) para evaluar latencia en hardware Qualcomm.
- Educacion y experimentacion: permite estudiar cuantizacion W4A16 y cache KV UINT8 en un modelo de 7B sin requerir infraestructura de GPU.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3,73 GB / 3,61 GB | 66,26 | 2,73 | 391 MB / 53,2 °C |

El autor reporta un problema conocido (2026-12-23): en QCS6490 el paquete a menudo produce numeros incorrectos y puede perder el hilo; en una prueba de 8 preguntas cortas acerto 4, frente a 8 del modelo original.

## Requisitos de hardware

- VRAM/RAM: el paquete ocupa 7,6 GB en disco; los binarios QNN son de 3,73 GB (`AR=1`) y 3,61 GB (`AR=64`), con 391 MB de RSS en ejecucion.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni Apple.
- Cabe en hardware consumer Qualcomm (QCS6490), no en GPU consumer convencionales.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repo.
- Latencia y throughput: `pp128` de 66,26 tokens/s y `tg32` de 2,73 tokens/s en QCS6490 con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-QC | 7B | 1024 tokens (paquete QNN) | Apache-2.0 | Hugging Face, ONNX/QNN |
| Mistral-7B-Instruct-v0.3 (original) | 7B | 32K tokens (segun model card de Mistral) | Apache-2.0 | Hugging Face, safetensors |
| Mistral-7B-Instruct-v0.2 | 7B | 32K tokens | Apache-2.0 | Hugging Face, safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos cuantizados para NPU Qualcomm en la informacion proporcionada.

## Limitaciones y advertencias

- Problema conocido de precision en QCS6490: el autor reporta 4 aciertos de 8 preguntas cortas frente a 8 del modelo original, y perdida de hilo en conversaciones.
- Contexto reducido a 1024 tokens en el paquete QNN, muy inferior al contexto del modelo base.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion W4A16 y el problema de precision reportado.
- Solo se declaran cuatro idiomas (en, fr, de, ko); no se garantiza rendimiento en castellano.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario y no esta afiliado ni respaldado por Qualcomm.
- No se documenta soporte de tool calling, agentes ni vision; no apto para pipelines que requieran esas capacidades.
- El paquete esta compilado para Hexagon HTP v68; no es portable a otras NPU sin recompilacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-QC
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
