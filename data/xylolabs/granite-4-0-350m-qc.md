# Xylolabs/granite-4.0-350m-QC

## Resumen

`Xylolabs/granite-4.0-350m-QC` es una cuantizacion del modelo `ibm-granite/granite-4.0-350m` de IBM, empaquetada como context binaries de QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, no afiliada a Qualcomm, y su proposito es llevar un modelo de lenguaje de 350 millones de parametros a hardware movil y de borde con aceleracion dedicada.

El modelo base es un transformer decoder-only de IBM perteneciente a la familia Granite 4.0, orientado a generacion de texto y tareas ligeras de razonamiento en ingles y multilingue. Esta variante concreta no cambia la arquitectura: aplica cuantizacion W8A16 (pesos de 8 bits, activaciones de 16 bits) con cache KV en UINT8 y una longitud de contexto de 1024 tokens, generando artefactos ONNX Runtime con el execution provider `onnxruntime-qnn`.

Es relevante porque demuestra un flujo de despliegue completo para LLMs en NPU Hexagon, con benchmarks medidos sobre un QCS6490 DragonWing: 424,73 tokens/s en prefill (`pp128`) y 29,97 tokens/s en generacion (`tg32`), con un consumo de memoria RSS de 149 MB. Para desarrolladores que trabajan en dispositivos con Snapdragon y quieren inferencia local sin GPU, es una referencia practica y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `ibm-granite/granite-4.0-350m`); empaquetado como context binaries QNN para NPU Hexagon |
| Parametros totales | 350 millones (segun el identificador del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 con cache KV en UINT8 |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / context binaries QNN (libreria `onnxruntime`); binarios de 356,9 MB (`AR=1` + head) y 256,2 MB (`AR=64`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base de IBM Granite 4.0 en su variante de 350 millones de parametros, un transformer decoder-only de proposito general para generacion de texto. Esta publicacion no reentrena ni modifica los pesos en cuanto a conocimiento: parte del checkpoint `bd8a1497065c` de `ibm-granite/granite-4.0-350m` y lo transforma en artefactos ejecutables sobre la NPU Hexagon.

El proceso de conversion produce context binaries de QNN con cuantizacion W8A16 y cache KV en UINT8, con dos variantes de atencion: `AR=1` (autoregresivo token a token, 356,9 MB incluyendo la cabeza de salida) y `AR=64` (procesamiento en bloques de 64 tokens, 256,2 MB). La model card no detalla el dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal en esta variante.

## Capacidades

- Generacion de texto en ingles y soporte multilingue declarado en las etiquetas del repositorio.
- Razonamiento basico y respuesta a preguntas de conocimiento general (el ejemplo de uso de la model card es "What is the capital of France?").
- Inferencia local en NPU Hexagon mediante `onnxruntime-qnn`, sin dependencia de GPU.
- Ejecucion en dos modos de atencion: autoregresivo (`AR=1`) y por bloques de 64 tokens (`AR=64`).
- Contexto de hasta 1024 tokens, adecuado para prompts cortos y tareas de una sola pasada.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes en dispositivo para moviles y wearables con Snapdragon: el modelo cabe en 149 MB de RSS y se ejecuta sobre la NPU Hexagon, lo que permite respuestas locales sin enviar datos a la nube en un contexto de 1024 tokens.
- Clasificacion y extraccion de informacion en el borde: con 29,97 tokens/s en generacion y 424,73 tokens/s en prefill, es viable procesar lotes de prompts cortos para etiquetado, resumen de una frase o extraccion de campos en formularios.
- Autocompletado y sugerencias de texto en aplicaciones de escritorio o moviles: la variante `AR=64` reduce el tamano del binario a 256,2 MB y permite procesar bloques de tokens con menor huella de memoria.
- Prototipado de pipelines de inferencia en NPU: el repositorio incluye `run_qnn_llm.py` y un `BENCHMARKS.md`, lo que lo convierte en una base reproducible para medir latencia y throughput en hardware Qualcomm antes de escalar a modelos mayores.
- Filtrado y moderacion de contenido en local: un modelo de 350 millones con contexto de 1024 tokens puede puntuar o reescribir textos breves en el propio dispositivo, evitando latencia de red.
- Educacion y demos de IA en el borde: por su licencia Apache-2.0 y su tamano reducido, es adecuado para talleres y demostraciones de despliegue de LLMs en NPU Hexagon (HTP v68) sin infraestructura de servidor.
- Traduccion y reescritura de frases cortas en aplicaciones multilingues: el etiquetado declara soporte multilingue, aunque la model card no detalla la cobertura por idioma.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 + UINT8 KV | 356,9 MB (`AR=1` + head) / 256,2 MB (`AR=64`) | 424,73 | 29,97 | 149 MB / 47,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a `BENCHMARKS.md` para el desglose completo de precision y detalles, pero esos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (medido sobre QCS6490 DragonWing); no se documenta compatibilidad con otras versiones de HTP.
- Memoria: 149 MB de RSS en ejecucion, segun la medicion del autor.
- Almacenamiento: binarios de 356,9 MB (`AR=1` + head) o 256,2 MB (`AR=64`); el repositorio completo ocupa 0,8 GB.
- No requiere GPU: el objetivo es la NPU integrada en el SoC.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers` y `huggingface-hub`.
- Throughput medido: 424,73 tokens/s en prefill de 128 tokens y 29,97 tokens/s en generacion de 32 tokens; la latencia por token en generacion se situa en torno a 33 ms en ese hardware.
- No se dispone de datos de consumo energetico ni de latencia en otros SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.0-350m-QC` | 350 M | 1024 | ONNX / QNN (NPU Hexagon) | Apache-2.0 | Cuantizado W8A16 + UINT8 KV; 29,97 tokens/s en QCS6490 |
| `ibm-granite/granite-4.0-350m` | 350 M | No disponible en esta ficha | Safetensors (modelo base) | Apache-2.0 | Modelo original de IBM; sin cuantizar para NPU |
| Otros modelos de ~350 M en ONNX Runtime | No disponible | No disponible | ONNX | Variable | No se dispone de datos comparables en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (modelos de ~300-400 M para inferencia en el borde) no esta disponible en el material proporcionado. El unico punto de comparacion directo es el modelo base de IBM, del que esta publicacion es una cuantizacion para NPU.

## Limitaciones y advertencias

- El contexto maximo es de 1024 tokens, insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de recuperacion con muchos pasajes.
- Un modelo de 350 millones de parametros tiene capacidad limitada de razonamiento, matematicas y codigo; es propenso a errores factuales y alucinaciones en preguntas que requieran conocimiento especifico.
- La cuantizacion W8A16 con cache KV en UINT8 introduce perdida de precision adicional frente al modelo base; no se publican metricas de degradacion de calidad en la informacion disponible.
- La model card solo declara ingles y multilingue de forma generica, sin detallar cobertura ni calidad por idioma.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm, y las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio y la licencia del modelo base.
- Los benchmarks se han medido en un unico SoC (QCS6490 DragonWing, HTP v68); el rendimiento en otros chips con Hexagon puede diferir y no esta documentado.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido, por lo que no es adecuado para pipelines que dependan de esas funciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-4.0-350m-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m
- Checkpoint base referenciado en la model card: https://huggingface.co/ibm-granite/granite-4.0-350m/tree/bd8a1497065c0d6ba1ef19af6b0d2b14bacf71c2
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card, no incluido en el material proporcionado): `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Aviso de licencia y marcas (referenciado en la model card): `NOTICE` dentro del repositorio de Hugging Face
