# Xylolabs/SmolLM-135M-Instruct-QC

## Resumen

SmolLM-135M-Instruct-QC es una version cuantizada y empaquetada como binarios de contexto QNN del modelo HuggingFaceTB/SmolLM-135M-Instruct, publicada por Xylolabs. El objetivo no es ofrecer un modelo nuevo, sino proporcionar artefactos listos para ejecutar el modelo base sobre la NPU Hexagon de Qualcomm mediante el backend onnxruntime-qnn. Los pesos emplean cuantizacion W8A16 con cache KV en UINT8 y una longitud de contexto de 1024 tokens.

El modelo base es un transformer decoder-only de 135 millones de parametros, orientado a generacion de texto en ingles y disenado para entornos con recursos muy limitados. Esta variante es relevante para desarrolladores que quieren desplegar inferencia local en dispositivos con SoC Qualcomm (por ejemplo, QCS6490 DragonWing) sin depender de GPU ni de la nube, aprovechando la aceleracion del Hexagon HTP.

La ficha se centra en los datos disponibles en la model card y en los metadatos del repositorio; cualquier aspecto no documentado se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM-135M-Instruct) |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 con cache KV en UINT8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`); repo de 0.3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base SmolLM-135M-Instruct, un transformer decoder-only de 135 millones de parametros. Esta publicacion no reentrena el modelo: aplica cuantizacion y compilacion a binarios de contexto QNN para la NPU Hexagon de Qualcomm, con pesos en W8A16 y cache KV en UINT8, y una ventana de contexto fijada en 1024 tokens.

La model card no proporciona detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio proceso de cuantizacion y empaquetado para QNN. Los binarios incluidos tienen tamanos de 138.0 MB (`AR=1` mas head) y 110.8 MB (`AR=64`), segun la tabla de benchmarks publicada.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base SmolLM-135M-Instruct.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Ejecucion local en dispositivos con SoC Qualcomm compatibles (por ejemplo, QCS6490 DragonWing).
- Modo de ejecucion con `AR=1` y `AR=64` (autoregresivo con distintos tamanos de bloque), segun los binarios publicados.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistentes locales en dispositivos embebidos con SoC Qualcomm: el modelo puede ejecutarse sobre la NPU Hexagon con un consumo de memoria de aproximadamente 130 MB (RSS medido), lo que permite integrar generacion de texto en equipos con recursos restringidos.
- Clasificacion y etiquetado de texto en el borde: con 1024 tokens de contexto y generacion en ingles, es adecuado para tareas cortas como resumen de titulares, extraccion de entidades o categorizacion de mensajes en dispositivos sin GPU.
- Prototipado de pipelines de inferencia en ONNX Runtime: al estar empaquetado como binarios QNN con un script de ejemplo (`run_qnn_llm.py`), sirve para validar flujos de despliegue onnxruntime-qnn antes de escalar a modelos mayores.
- Generacion de respuestas cortas en interfaces de voz o IoT: la velocidad medida de 53.43 tokens/s en `tg32` sobre QCS6490 permite respuestas interactivas de baja latencia en escenarios de dialogo breve.
- Evaluacion de cuantizacion W8A16 con cache KV UINT8: util para investigadores que comparan precision y rendimiento de esquemas de cuantizacion en NPU frente a CPU o GPU.
- Educacion y experimentacion: el reducido tamano (135M) y la licencia Apache-2.0 facilitan su uso en cursos y pruebas de concepto sobre inferencia en el borde.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 138.0 MB (`AR=1` + head) / 110.8 MB (`AR=64`) | 524.36 | 53.43 | 130 MB / 45.7 °C |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo esta orientado a NPU Hexagon. La model card reporta un RSS de 130 MB durante la ejecucion en QCS6490.
- GPU recomendadas: no disponible; el despliegue documentado es sobre NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con GPU de consumo: no disponible para esta variante QNN; para el modelo base habria que consultar la documentacion de HuggingFaceTB/SmolLM-135M-Instruct.
- Opciones de despliegue: onnxruntime con el backend onnxruntime-qnn, segun el ejemplo de uso (`pip install onnxruntime onnxruntime-qnn numpy tokenizers huggingface-hub` y ejecucion de `run_qnn_llm.py`).
- Latencia y throughput: 524.36 tokens/s en prefill (`pp128`) y 53.43 tokens/s en generacion (`tg32`) sobre QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM-135M-Instruct-QC | 135M | 1024 | Binarios QNN (onnxruntime-qnn) | Apache-2.0 | Cuantizado W8A16 + UINT8 KV para NPU Hexagon |
| HuggingFaceTB/SmolLM-135M-Instruct | 135M | No disponible en esta ficha | Pesos originales (modelo base) | Apache-2.0 | Modelo base sin cuantizar; referencia directa |
| Otras alternativas de ~135M | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo de 135M entrenado principalmente en ingles, es esperable un sesgo hacia ese idioma y dominio.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el tamano reducido del modelo base limita su fiabilidad en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: contexto fijado en 1024 tokens y soporte exclusivo de ingles segun los metadatos.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, heredada del modelo base; consultar el archivo NOTICE del repositorio.
- Caveats para produccion: esta variante depende de onnxruntime-qnn y de hardware Qualcomm Hexagon; no es portable a GPU o CPU sin usar el modelo base. La cuantizacion W8A16 y la cache KV UINT8 pueden degradar la calidad respecto al modelo original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa. Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SmolLM-135M-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M-Instruct
- Revision del modelo base referenciada: https://huggingface.co/HuggingFaceTB/SmolLM-135M-Instruct/tree/b5f4b394abe60fe0e4d666139e57bfce520302a9
- Repositorio del proyecto (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: archivo `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia y avisos: archivo `NOTICE` dentro del repositorio de Hugging Face
