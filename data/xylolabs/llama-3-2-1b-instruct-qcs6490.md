# Xylolabs/Llama-3.2-1B-Instruct-QCS6490

## Resumen

Llama-3.2-1B-Instruct-QCS6490 es una distribucion cuantizada del modelo base meta-llama/Llama-3.2-1B-Instruct preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm, en concreto sobre el SoC QCS6490 (HTP v68). No es un modelo entrenado desde cero, sino una conversion a binarios de contexto QNN (ONNX Runtime QNN) con pesos cuantizados W4A16, cabezal LM de 8 bits y cache KV en UINT8, con una longitud de contexto limitada a 1024 tokens.

El problema que resuelve es la inferencia local de un LLM en hardware edge de Qualcomm sin depender de GPU dedicada ni de servidores externos: el paquete completo ocupa 1,3 GB en el repositorio y el binario de ejecucion ronda los 771,2 MB en un unico fichero que cubre los modos autorregresivo simple (AR=1) y AR=64. Es relevante porque permite desplegar generacion de texto en dispositivos integrados (robots, kioscos, gateways industriales, placas DragonWing) con un consumo de memoria medido de 246 MB de RSS y temperaturas en torno a 54,3 grados.

El proyecto es una iniciativa comunitaria independiente, sin afiliacion ni respaldo de Qualcomm. La model card reporta una actualizacion de pesos el 29 de diciembre de 2026, calibrada con mas texto y con las propias respuestas del modelo, que eleva del 70 al 77 de 92 las preguntas de test respondidas correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct), cuantizado con QNN para NPU Hexagon |
| Parametros totales | 1,0 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 configurado en la conversion) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cabezal LM en 8 bits, cache KV en UINT8 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | ONNX / QNN context binaries (ONNX Runtime QNN); el paquete pesa 1,3 GB y el binario operativo 771,2 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct de Meta: un transformer decoder-only denso de aproximadamente 1000 millones de parametros. Sobre esa base, Xylolabs ha generado binarios de contexto QNN para Qualcomm Hexagon (HTP v68) mediante cuantizacion de punto fijo: W4A16 con cabezal de vocabulario en 8 bits y cache KV en UINT8, con el objetivo de reducir la huella de memoria y encajar el modelo en la memoria local de la NPU del QCS6490.

No se dispone en la informacion proporcionada de detalles sobre el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La cuantizacion se ha calibrado con texto adicional y con respuestas generadas por el propio modelo, lo que segun la nota de cambios del 29 de diciembre de 2026 mejora la exactitud de 70 a 77 respuestas correctas sobre 92 preguntas de test. Como innovacion practica destaca la unificacion de los modos AR=1 y AR=64 en un mismo fichero de 771,2 MB, asi como la exportacion de la capa de salida en dos ficheros tras la ultima actualizacion.

## Capacidades

- Generacion de texto y conversacion de un solo turno o varios turnos, con la ventana de 1024 tokens de contexto.
- Comprension y generacion en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes segun los idiomas declarados por el modelo base.
- Ejecucion en NPU Hexagon mediante el backend onnxruntime-qnn, con precision reducida W4A16.
- Modos de ejecucion autorregresiva sencilla (AR=1) y en bloque (AR=64) combinados en un unico binario.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso extendido, vision, audio ni modo thinking en la informacion disponible.
- Capacidad de uso local en dispositivos edge sin conexion a red, a partir del script run_qnn_llm.py incluido en el repositorio.

## Casos de uso

- Asistentes conversacionales embebidos en dispositivos QCS6490: el modelo se carga en la NPU y atiende consultas de turno corto con 1024 tokens de contexto, adecuado para busqueda de informacion local o preguntas frecuentes en quioscos y terminales.
- Generacion de texto sin conexion en gateways industriales: con un binario de 771,2 MB y 246 MB de RSS, cabe en placas con memoria limitada donde no es viable un LLM servicio en la nube.
- Prototipado rapido de inferencia ONNX Runtime QNN: el script run_qnn_llm.py permite lanzar varias consultas en una sola ejecucion, util para validar pipelines de cuantizacion antes de llevarlos a produccion.
- Resumenes cortos de texto en placas DragonWing: con un rendimiento medido de 15,98 tokens/s en generacion (tg32), se pueden producir resumenes breves de menos de 1024 tokens de entrada en tiempos de segundos.
- Procesamiento por lotes en modo AR=64: el binario unificado soporta prefill y decodificacion en bloque, apropiado para tareas de clasificacion o extraccion de texto por fragmentos en un router de edge computing.
- Evaluacion comparativa de cuantizaciones: el repositorio publica desglose de precision y resultados sobre 92 preguntas, lo que sirve para medir el impacto de W4A16 + KV UINT8 frente al modelo en precision original.
- Aplicaciones multilingues intermitentes en castellano, frances, aleman o portugues, siempre que las interacciones queden dentro de la ventana de 1024 tokens.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp | Aciertos test / original |
| --- | --- | ---: | ---: | ---: | --- | ---: |
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 771,2 MB (un fichero para ambos) | 310,40 | 15,98 | 246 MB / 54,3 °C | 77 de 92 / 80 de 92 |

Cuatro de las 96 preguntas se excluyeron porque los prompts de calibracion contenian su contenido. La tabla refleja una perdida de 3 aciertos (77 frente a 80) respecto al modelo original sobre el conjunto de 92 preguntas.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68; no esta previsto para GPU de escritorio ni servidores sin ese backend.
- Memoria: binario de 771,2 MB y 246 MB de RSS en ejecucion medida, lo que deja margen en equipos edge con 2 GB o mas de RAM.
- Consumo termico: 54,3 grados medidos en el modo burst, sin refrigeracion activa documentada.
- Despliegue: onnxruntime y onnxruntime-qnn, con dependencias numpy, tokenizers<1 y huggingface-hub; se descarga con hf download.
- Requisito adicional: fastrpc 1.0.7 en la placa y, si procede, el paquete fastrpc-dev.
- Rendimiento: 310,40 tokens/s en prefill de 128 tokens (pp128) y 15,98 tokens/s en generacion de 32 tokens (tg32).
- No cabe en GPU consumer convencional porque el formato es especifico de NPU QNN y no se publican pesos GGUF ni safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-1B-Instruct-QCS6490 | 1B (W4A16) | 1024 tokens en la conversion | 77/92 en test interno; 15,98 tok/s tg32 en QCS6490 | Llama 3.2 Community | ONNX / QNN en Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1B | 128K segun el modelo original | 80/92 en el mismo test interno | Llama 3.2 Community | Safetensors en Hugging Face |
| Otros modelos de 1B para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el propio modelo base: misma arquitectura y licencia, pero el original conserva precision completa y contexto original mucho mayor, mientras que la version QCS6490 prioriza ejecucion en NPU con perdida medida de 3 aciertos sobre 92 y una ventana restringida a 1024 tokens. No hay en la informacion disponible datos de calidad ni de throughput para otros modelos de 1B orientados a NPU con los que comparar directamente.

## Limitaciones y advertencias

- Ventana de contexto reducida a 1024 tokens en la conversion, muy inferior a la del modelo base, lo que limita conversaciones largas y documentos extensos.
- Perdida de exactitud frente al modelo original: 77 de 92 frente a 80 de 92 en el conjunto de prueba interno; no sustituye al modelo sin cuantizar en tareas de razonamiento estricto.
- Evaluacion limitada a 92 preguntas de un test propio y a un unico dispositivo QCS6490; no hay resultados en MMLU, HumanEval, GSM8K ni en hardware distinto.
- Riesgo de alucinacion propio de un modelo de 1B en un contexto sin mecanismos de fuerza de respuesta documentados.
- Idiomas declarados (8) no garantizan calidad uniforme; sin datos de evaluacion por idioma, el rendimiento en hindi, tailandes o espanol puede degradarse frente al ingles.
- Licencia Llama 3.2 Community: restricciones de uso comercial segun el texto de licencia y la politica de uso; revisar LICENSE.txt y USE_POLICY.md antes de integrar en producto.
- Dependencia de hardware Qualcomm Hexagon HTP v68 y de fastrpc 1.0.7: no portable a GPU consumer ni a CPU sin reexportar.
- Proyecto comunitario independiente, sin respaldo de Qualcomm, Meta ni Xylolabs global; marcas como Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La salida se reparte en dos ficheros tras la actualizacion del 29 de diciembre de 2026; descargas antiguas pueden no ser compatibles con los scripts actuales.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QCS6490
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de referencia internos del repositorio: BENCHMARKS.md, LICENSE.txt, USE_POLICY.md, NOTICE y run_qnn_llm.py
