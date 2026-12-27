# Xylolabs/Llama-3.2-1B-Instruct-QCS6490

## Resumen
Llama-3.2-1B-Instruct-QCS6490 es una distribucion cuantizada y empaquetada en ONNX Runtime con el backend QNN de Qualcomm, preparada para ejecutar el modelo base Llama-3.2-1B-Instruct de Meta sobre la NPU Hexagon de la plataforma QCS6490. El autor no es Meta, sino Xylolabs, que publica el artefacto como proyecto comunitario independiente, sin afiliacion ni patrocinio de Qualcomm.

El modelo resuelve un problema concreto de despliegue en el borde: llevar un instructivo de 1.000 millones de parametros a binarios ejecutables en la unidad de proceso neuronal de Hexagon, con cuantizacion W4A16, cabeza de salida de 8 bits y cache KV de 8 bits para una longitud de contexto de 1024 tokens. El repositorio ocupa 1,8 GB y las pruebas publicadas usan un dispositivo DragonWing con Hexagon HTP v68.

Su relevancia actual esta en dos puntos. En primer lugar, permite ejecutar un modelo conversacional multilingue en hardware con presupuesto termico y de memoria muy ajustado, midiendo 228 MB de RSS y 47,3 C en el banco del autor. En segundo lugar, la propia model card advierte de que este empaquetado responde con menos precision que el original: 69 de 96 preguntas correctas frente a 83 del base, y anuncia una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama 3.2 1B Instruct), empaquetado como contexto QNN/ONNX Runtime |
| Parametros totales | 1.000 millones en el modelo base |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 en pesos, LM head de 8 bits, cache KV UINT8 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo deriva de `meta-llama/Llama-3.2-1B-Instruct` en la revision `9213176726f5`, un transformer decoder-only con atencion causal y 1.000 millones de parametros, ajustado para instrucciones por Meta. Esta distribucion no reentrena el modelo: convierte los pesos a un grafo ONNX ejecutable mediante el proveedor QNN de ONNX Runtime y genera binarios de contexto especificos para la NPU Hexagon.

La configuracion tecnica es W4A16, con la cabeza de prediccion de tokens en 8 bits y una cache KV tambien en 8 bits, limitada a 1024 tokens de contexto. El autor ofrece dos binarios segun la ventana de atencion del flujo autoregresivo: uno con `AR=1` de 764,1 MB y otro con `AR=64` de 504,8 MB. La model card no detalla el corpus de entrenamiento ni si hubo RLHF, DPO u otras fases de alineamiento; esa informacion corresponde al modelo base de Meta y no se reproduce aqui.

## Capacidades
- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento basico, respuesta a preguntas y resumen, con la precision reducida que el propio autor documenta.
- Generacion de codigo y asistencia puntual de programacion, limitada por el tamano del modelo.
- Soporte multilingue en ocho idiomas: en, de, fr, it, pt, hi, es y th.
- Ejecucion local en NPU Qualcomm Hexagon via ONNX Runtime QNN.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Asistentes conversacionales en dispositivos de borde: permite mantener dialogos en el propio dispositivo sin enviar datos a la nube, con 1024 tokens de contexto y 228 MB de RSS medidos.
- Automatizacion de chat en kioscos y paneles industriales: integra un modelo instructivo en equipos con thermico muy limitado, en los que se midieron 47,3 C sobre la placa DragonWing.
- Traduccion y atencion al cliente multilingue: cubre ocho idiomas, incluidos hindi y tailandes, con clasificacion de intenciones y respuestas guiadas.
- Resumen y extraccion de informacion en local: convierte notas o transcripciones breves en resumenes estructurados dentro del limite de 1024 tokens.
- Prototipos de robos o sistemas empotrados con NPU: sirve para validar el flujo ONNX Runtime QNN antes de portar modelos mayores a la misma plataforma.
- Generacion de codigo asistida offline: util para autocompletado de fragmentos cortos y explicacion de funciones en estaciones de trabajo sin conexion.
- Evaluacion comparativa de herramientas: el repositorio `npu-benchmarks` del autor permite reproducir mediciones de prefill y generacion sobre la misma NPU.

## Benchmarks y rendimiento
Datos publicados en la model card, medidos en QCS6490 DragonWing con Hexagon HTP v68 en modo `burst` y `ctx_len=1024`:

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / temperatura |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 764,1 MB / 504,8 MB | 294,65 | 14,52 | 228 MB / 47,3 C |

| Prueba | Este empaquetado | Llama-3.2-1B-Instruct original |
|---|---:|---:|
| Aciertos sobre 96 preguntas | 69 | 83 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM/NPU: disenado para la NPU Hexagon HTP v68 de Qualcomm en QCS6490; el binario ocupa 764,1 MB (`AR=1`) o 504,8 MB (`AR=64`) y el proceso consume 228 MB de RSS.
- GPU recomendadas: no es un artefacto para GPU; el soporte objetivo es `onnxruntime-qnn` sobre Hexagon. No se documenta ejecucion en A100, H100 ni RTX 4090 con este empaquetado.
- No cabe ni esta pensado para GPUs de consumo: la ruta prevista es el SoC QCS6490.
- Opciones de despliegue: script `run_qnn_llm.py` incluido en el repositorio, con `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y rendimiento: 294,65 tokens/s en prefill de 128 tokens (`pp128`) y 14,52 tokens/s en generacion de 32 tokens (`tg32`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision/empaquetado | Licencia | Estado |
|---|---|---|---:|---|---|
| Xylolabs Llama-3.2-1B-Instruct-QCS6490 | 1B | 1024 | W4A16, KV UINT8, QNN | Llama 3.2 Community | Version con precision reducida y reemplazo anunciado |
| meta-llama/Llama-3.2-1B-Instruct | 1B | El contexto propio del base no se detalla aqui | Original sin esta cuantizacion | Llama 3.2 Community | Referencia de calidad: 83/96 frente a 69/96 |
| Alternativas cuantizadas equivalentes en la misma NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Precision reducida documentada: 69 aciertos de 96 frente a 83 del modelo original. El autor indica que publicara una version corregida; no se recomienda produccion sin reevaluar.
- Contexto muy corto: 1024 tokens, insuficiente para documentos largos, historiales extensos o agentes multi-paso.
- Riesgo de alucinacion propio de un modelo de 1B, agravado por la cuantizacion W4A16.
- La cache KV UINT8 puede degradar la fidelidad en secuencias proximas al limite de contexto.
- Licencia Llama 3.2 Community: requiere aceptar la politica de uso de Meta; existen restricciones para empresas con mas de 700 millones de usuarios mensuales y obligaciones de atribucion, y la marca "Built with Llama" debe mantenerse.
- Empaquetado especifico de plataforma: no es portable a GPU ni a CPU convencional sin convertir de nuevo los pesos.
- Proyecto comunitario independiente, sin soporte ni patrocinio de Qualcomm ni de Meta.
- El repositorio se actualizo el 24 de diciembre de 2026 y acumula 405 descargas y 0 likes; la validacion externa es reducida.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QCS6490
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
