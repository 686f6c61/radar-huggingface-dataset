# Xylolabs/Qwen3-8B-QC

## Resumen

Qwen3-8B-QC es una distribucion cuantizada de Qwen/Qwen3-8B (commit `b968826d9c46`) publicada por Xylolabs en formato de binarios de contexto QNN para la NPU Qualcomm Hexagon. No es un modelo nuevo: es un decodificador de 36 capas con atencion GQA cuantizado en W4A16 (pesos de 4 bits, activaciones de 16 bits) con cache KV en UINT8 y una longitud de contexto configurada de 1024 tokens, empaquetado para ejecutarse con ONNX Runtime y el proveedor de ejecucion `onnxruntime-qnn`.

Su relevancia es de despliegue en el borde: permite correr un modelo de aproximadamente 8.000 millones de parametros sobre placas con NPU Hexagon (por ejemplo, QCS6490 DragonWing con HTP v68), algo inviable en ese hardware con pesos en precision completa. El repositorio ocupa 9,2 GB y se acompania de scripts (`run_qnn_llm.py`, `qnn_multipd.py`) para inferencia local.

Se publica bajo Apache-2.0, heredada del modelo base, y declara soporte de ingles, chino y coreano. Es un proyecto comunitario independiente, sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer de 36 capas con atencion GQA (Qwen3-8B) |
| Parametros totales | ~8.000 millones (heredados de Qwen/Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | ingles, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (formato Hexagon) cargados via ONNX Runtime QNN; 4,27 GB (AR=1) y 3,66 GB (AR=64) |
| Libreria | onnxruntime / onnxruntime-qnn |
| Tamano del repositorio | 9,2 GB |
| Modelo base | Qwen/Qwen3-8B (commit `b968826d9c46`) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-8B original: un decodificador transformer de 36 capas con atencion por grupos de consultas (GQA). Sobre esa base, Xylolabs no entrena ni hace ajuste fino: aplica cuantizacion de pesos a 4 bits con activaciones de 16 bits y compila la grafica a binarios de contexto QNN optimizados para el Hexagon Tensor Processor (HTP).

Los binarios se generan en dos variantes segun el factor de autoregresion: `AR=1` (decodificacion token a token, 4,27 GB) y `AR=64` (procesado de hasta 64 tokens por paso, 3,66 GB), lo que tradea tamano de binario por throughput en prefill. La cache KV se almacena en UINT8. La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO, ya que corresponden al modelo base y no se reproducen en esta ficha.

## Capacidades

- Generacion de texto autoregresiva con un modelo de ~8.000 millones de parametros.
- Razonamiento y respuesta a instrucciones heredados de Qwen3-8B (etiquetas think propias de la familia Qwen3, aunque no se documenta su gestion en este paquete QNN).
- Capacidad multilingue limitada a ingles, chino y coreano segun los metadatos declarados.
- Inferencia en NPU Hexagon mediante ONNX Runtime con el proveedor `onnxruntime-qnn`.
- Ejecucion local en dispositivos de borde con memoria RAM reducida (RSS medido de 530 MB en la prueba publicada).
- Soporte de dos modos de ejecucion (`AR=1` y `AR=64`) para equilibrar latencia y throughput.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistentes locales en placas de borde: integracion en dispositivos con Qualcomm QCS6490 o similares para generar respuestas de texto sin salir del dispositivo, usando los binarios QNN y `onnxruntime-qnn`.
- Clasificacion y resumen de textos cortos en el dispositivo: con 1024 tokens de contexto, el modelo es adecuado para entradas de hasta unas 700-800 palabras, por ejemplo titulares, mensajes de chat o campos de formulario.
- Generacion de respuestas en asistentes de voz/chat de dispositivos empotrados (ingles, chino o coreano), donde la privacidad y la ausencia de red son requisitos.
- Evaluacion de modelos cuantizados en NPU: el paquete incluye `run_qnn_llm.py` y benchmark documentado (pp128 = 57,12 tokens/s, tg32 = 2,54 tokens/s), lo que permite reproducir mediciones en nuevas placas Hexagon para comparar configuraciones `AR=1` frente a `AR=64`.
- Prototipado en pipelines de ONNX Runtime: al exponerse via `onnxruntime-qnn`, se puede encadenar con otros operadores ONNX en una aplicacion C++ o Python de inferencia local.
- Analisis de mensajes de entrada cortos en robots o equipos industriales con NPU: preguntas-respuesta sobre el estado del dispositivo, comandos en lenguaje natural y generacion de etiquetas o descripciones breves.
- Pruebas de despliegue en CI/hardware de laboratorio: los scripts permiten comprobar que un binario compila y ejecuta correctamente en un SoC Hexagon concreto antes de llevarlo a produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,27 GB / 3,66 GB | 57,12 | 2,54 | 530 MB / 52,0 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP (probado en HTP v68 / QCS6490 DragonWing); el paquete depende de `onnxruntime-qnn`.
- VRAM/RAM: no se mide VRAM porque la ejecucion es en NPU. El consumo de RAM del proceso medido es de 530 MB en la prueba del autor; los binarios de pesos ocupan 4,27 GB (`AR=1`) o 3,66 GB (`AR=64`) y el repositorio completo 9,2 GB en disco.
- No es compatible con GPU NVIDIA o AMD: los pesos son binarios QNN especificos de Hexagon, no tensores PyTorch ni GGUF.
- Despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn`; los scripts incluidos `run_qnn_llm.py` y `qnn_multipd.py` controlan la carga de pesos y la generacion.
- Dependencias declaradas: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`.
- Throughput medido en QCS6490: 57,12 tokens/s en prefill (prompt de 128 tokens) y 2,54 tokens/s en generacion (32 tokens). La latencia no se publica de forma desglosada.
- No cabe en GPU de consumo ni en CPU generica en este formato; es exclusivo de NPU Hexagon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-QC | ~8.000 M | 1024 | W4A16, KV UINT8 | NPU Qualcomm Hexagon | Apache-2.0 |
| Qwen/Qwen3-8B (base) | ~8.000 M | no disponible en la informacion proporcionada | BF16/FP16 (original) | GPU/CPU | Apache-2.0 |
| Otras cuantizaciones GGUF de Qwen3-8B | ~8.000 M | segun configuracion | Q4/Q5/Q8 GGUF | CPU/GPU/Apple Silicon | Apache-2.0 |
| Packagings ONNX para NPU de otros fabricantes | no disponible | no disponible | no disponible | NPU de terceros | no disponible |

La comparativa con otros modelos cuantizados para dispositivos concretos no esta documentada en la informacion disponible; el unico punto solido de comparacion es Qwen3-8B original, del que este paquete hereda pesos, licencia e idiomas pero reduce contexto a 1024 tokens y restringe el ejecutor a Hexagon.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens frentea la ventana nativa de Qwen3-8B, con impacto directo en tareas de documentos largos o conversaciones multi-turno extensas.
- La cuantizacion W4A16 y la cache KV en UINT8 degradan la calidad respecto al modelo original en BF16/FP16; no hay evaluacion de divergencia de perplexity publicada.
- Solo ejecuta en NPU Hexagon: no sirve para GPU, CPU ni entornos sin `onnxruntime-qnn`; el despliegue queda atado a hardware Qualcomm.
- Riesgo de alucinacion inherente a modelos de 8B; en contextos de 1024 tokens la probabilidad de perder informacion relevante aumenta.
- Idiomas declarados: solo ingles, chino y coreano; no hay soporte documentado de castellano.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto no esta afiliado ni respaldado por Qualcomm; el autor advierte de que los nombres Hexagon, Dragonwing y Qualcomm son marcas registradas.
- Nota del changelog (2026-12-29): los scripts `run_qnn_llm.py` y `qnn_multipd.py` se sustituyeron para reportar errores si la NPU rechaza un fichero de pesos; las versiones antiguas podian colgar la placa. Conviene actualizar los scripts antes de usar en produccion.
- Dependencia de `tokenizers<1`; versiones superiores pueden romper el entorno.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido en este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks: BENCHMARKS.md (en el propio repositorio)
- Aviso de licencia y marcas: NOTICE y LICENSE (en el propio repositorio)
