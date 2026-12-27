# Xylolabs/MiniCPM5-1B-QC

## Resumen

MiniCPM5-1B-QC es una compilacion cuantizada en binarios de contexto QNN de Qualcomm para el modelo base openbmb/MiniCPM5-1B, empaquetada por Xylolabs para ejecutarse en la NPU Hexagon mediante ONNX Runtime QNN. Resuelve un problema muy concreto: permitir la inferencia en local de un LLM de 1.000 millones de parametros sobre el acelerador neuronal de plataformas Qualcomm (por ejemplo, el QCS6490 DragonWing con Hexagon HTP v68), con un peso en disco de entre 350 y 550 MB segun el modo de ejecucion.

El paquete no es un modelo nuevo: es una cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) con cabeza LM en 8 bits y cache KV en 8 bits, con una longitud de contexto configurada de 1024 tokens. Su relevancia actual es practica: cubre el nicho de "LLM en el borde" para dispositivos con NPU Qualcomm, un segmento donde apenas existen ejecuciones maduras frente a las opciones para GPU o CPU.

La distribucion es independiente y no esta afiliada a Qualcomm. La model card registra un fallo abierto (24 de diciembre de 2026) sobre el QCS6490: errores aritmeticos (23 x 17 devuelto como 371 en lugar de 391) y una respuesta en coreano atascada repitiendo la misma palabra hasta el limite de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de openbmb/MiniCPM5-1B); el paquete contiene binarios de contexto QNN, no pesos en safetensors |
| Parametros totales | 1.000 millones (modelo base MiniCPM5-1B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 en pesos, LM head en 8 bits (W8), cache KV en 8 bits (UINT8) |
| Idiomas soportados | Ingles, chino y coreano |
| Licencia | Apache-2.0 (heredada de openbmb/MiniCPM5-1B) |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU; ejecucion con ONNX Runtime QNN (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1.000 millones de parametros desarrollado por OpenBMB (serie MiniCPM). Onnx Runtime QNN ejecuta una version compilada para la NPU Hexagon de Qualcomm: el repositorio contiene binarios de contexto QNN, no pesos en formato abierto, de ahi que no se publiquen detalles de entrenamiento propios. El autor del paquete indica que los binarios se generan a partir de la revision `ac83f813ba7d` del repositorio de openbmb/MiniCPM5-1B.

El proceso de cuantizacion emplea pesos en 4 bits con activaciones en 16 bits, cabeza de salida en 8 bits y cache KV en 8 bits, lo que permite encajar el modelo en un presupuesto de memoria de 176 MB de RSS en ejecucion sobre HTP v68. Los binarios publicados miden 549,6 MB con `AR=1` y 350,4 MB con `AR=64`. El ejecutable se invoca con `run_qnn_llm.py` y depende de `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers` (version menor que 1) y `huggingface-hub`.

No se dispone informacion en la model card sobre el dataset de entrenamiento del modelo base, sobre RLHF o DPO, ni sobre innovaciones del autor del paquete (por ejemplo, decodificacion especulativa o atencion lineal). La card no las detalla.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano mediante `text-generation`.
- Ejecucion en la NPU Hexagon de Qualcomm a traves de ONNX Runtime QNN, con soporte para el perfil `burst` del HTP v68.
- Aritmetica y razonamiento basico: la card documenta un fallo en el QCS6490 al calcular 23 x 17 (devuelve 371 en lugar de 391), por lo que no debe confiarse en tareas de calculo.
- Soporte de conversaciones de un solo giro o de contexto corto (1024 tokens), con una cache KV en 8 bits.
- El paquete no anuncia soporte de tool calling, function calling, agentes, vision ni audio; no esta disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en dispositivos con NPU Qualcomm: inferencia a 22,04 tokens/s en QCS6490 permite respuestas conversacionales breves sin salir del dispositivo, util para entornos con requisitos de privacidad.
- Autocompletado y generacion de texto en aplicaciones embebidas: el paquete cuesta 350-550 MB de disco y 176 MB de RSS, apto para hubs domesticos o paneles industriales con QCS6490.
- Clasificacion y etiquetado de texto en el borde: respuestas a preguntas en ingles, chino o coreano con una ventana de 1024 tokens, suficiente para prompts cortos y resumen de mensajes.
- Enrutado y filtrado previo de consultas: comprobar si una entrada cumple ciertas condiciones antes de reenviarla a un modelo mayor; la latencia de prefill de 611,27 tokens/s permite procesar lotes pequenos de prompts.
- Prototipos de IA en vehiculos o equipos industriales: el empaquetado para ONNX Runtime QNN evita adaptar el modelo a cada plataforma y se integra con el flujo de despliegue de ONNX Runtime.
- Evaluacion de modelos en plataformas Qualcomm: el repositorio asociado XylolabsInc/npu-benchmarks documenta la medicion de throughput y latencia en NPU, util para comparar configuraciones.
- Educacion y pruebas de cuantizacion: como caso de estudio de un modelo de 1B cuantizado a W4A16 sobre Hexagon, con binarios y guia de ejecucion reproducibles.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden al modelo cuantizado ejecutado en un QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 549,6 MB / 350,4 MB | 611,27 | 22,04 | 176 MB / 59,8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La precision citada en la card muestra errores aritmeticos; no es posible evaluar la calidad del cuantizado con datos reproducidos.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm con soporte ONNX Runtime QNN; la card cita de forma concreta el QCS6490 DragonWing (Hexagon HTP v68) en modo `burst`.
- VRAM estimada para inferencia: no aplica VRAM de GPU convencional; el paquete ocupa 350,4 MB (configuracion `AR=64`) y 549,6 MB (`AR=1`) en disco, y 176 MB de RSS en ejecucion.
- GPU recomendadas: no aplica; el codigo usa `onnxruntime-qnn` y binarios QNN, no CUDA. Otras GPU o CPU no se contemplan en la card.
- Cabe en GPU de consumo: no aplica; el objetivo es la NPU, no la GPU. No se proporciona soporte para RTX 4090, A100, H100 u otras.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime` + `onnxruntime-qnn`), mediante `run_qnn_llm.py`; el flujo se instala con `pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub` y la descarga con `hf download Xylolabs/MiniCPM5-1B-QC`.
- Latencia y throughput: 611,27 tokens/s en prefill (`pp128`) y 22,04 tokens/s en generacion (`tg32`) en QCS6490 en modo `burst`; temperatura de 59,8 °C y 176 MB de RSS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad / objetivo |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-QC | 1B | 1024 tokens | Binarios QNN, ONNX Runtime QNN | Apache-2.0 | Hugging Face (356 descargas); NPU Hexagon de Qualcomm |
| openbmb/MiniCPM5-1B | 1B | No disponible en la informacion proporcionada | Pesos de Hugging Face (revision `ac83f813ba7d`) | Apache-2.0 | Modelo base en Hugging Face; uso general |
| Alternativas de 1B para dispositivos de borde (por ejemplo, series TinyLlama, Qwen2.5-1.5B o SmolLM2-1.7B) | 1-2B | No disponible en la informacion proporcionada | Generalmente GGUF, safetensors o GPU | Mixta | No se han encontrado en la informacion disponible datos concretos de comparacion; no procede mezclar cifras ajenas al material revisado |

No se dispone de datos en la model card sobre otros empaquetados QNN comparables para Hexagon, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- Fallo abierto en el QCS6490 (card del 24 de diciembre de 2026): errores aritmeticos (23 x 17 devuelto como 371 frente a 391 en el modelo original) y respuestas en coreano que pueden quedarse repitiendo la misma palabra hasta el limite de tokens. El autor indica que investiga la causa.
- La ventana de contexto de 1024 tokens limita el historial de conversacion y el tamaño de los documentos; el uso en tareas de contexto largo no es viable sin cambiar la configuracion.
- El empaquetado solo funciona con el proveedor QNN de ONNX Runtime y NPU Hexagon; no es portable a otras plataformas sin volver a compilar. No hay versiones GGUF ni safetensors en este repositorio.
- La cuantizacion W4A16 con cache KV en 8 bits puede degradar la precision numerica, como muestran los errores aritmeticos documentados.
- Idiomas soportados: ingles, chino y coreano; no se documenta castellano.
- La licencia Apache-2.0 se hereda de openbmb/MiniCPM5-1B; se debe consultar el aviso (NOTICE) del repositorio antes de redistribuir.
- El proyecto es independiente y no esta afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Sessiones multiusuario: el paquete se ejecuta con `run_qnn_llm.py`, por lo que no se documenta un servidor con concurrencia; el RSS medido de 176 MB es para una instancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/minicpm5-1b-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la herramienta de cuantizacion (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks del paquete: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia y aviso: LICENSE y NOTICE en el repositorio de Hugging Face
