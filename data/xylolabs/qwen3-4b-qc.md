# Xylolabs/Qwen3-4B-QC

## Resumen
Qwen3-4B-QC es una version cuantizada de Qwen/Qwen3-4B empaquetada como binarios de contexto QNN por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El modelo base es un decodificador de 36 capas con atencion grouped-query (GQA) de 4.000 millones de parametros, y esta distribucion lo convierte en artefacto ejecutable para aceleradores Hexagon HTP (como el de la plataforma QCS6490 DragonWing).

La relevancia de este paquete esta en el despliegue: expone un runner (`run_qnn_llm.py`) y pesos QNN con cuantizacion W4A16, KV cache en UINT8 y una longitud de contexto de 1.024 tokens, con un consumo medido de 379 MB de RSS sobre QCS6490. No es un modelo nuevo: hereda el conocimiento y la licencia Apache-2.0 de Qwen3-4B y anade una ruta practica para inferencia local en hardware Qualcomm.

Idiomas declarados en la model card: ingles, chino y coreano. El repositorio ocupa 5,0 GB y se publico el 17 de diciembre de 2026, con actualizacion el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 36 capas (modelo base Qwen3-4B) |
| Parametros totales | ~4.000 millones (heredados de Qwen3-4B; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en los binarios QNN (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con KV cache en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN para ONNX Runtime QNN (compatible con `onnxruntime-qnn`), distinguidos en AR=1 y AR=64 |
| Libreria | onnxruntime / onnxruntime-qnn |
| Hardware objetivo | Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) |
| Tamano de binarios | 2,27 GB (AR=1) / 1,89 GB (AR=64) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-4B, un decodificador denso de 36 capas con atencion grouped-query (GQA). La distribucion de Xylolabs no retrena ni modifica los pesos, sino que los cuantiza y los compila en binarios de contexto QNN para la NPU Hexagon de Qualcomm, con precision W4A16 y KV cache en UINT8. Los binarios se han exportado en dos variantes (AR=1 y AR=64), segun consigna la propia documentacion del repositorio.

La model card no detalla el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF/DPO; tampoco innovaciones arquitectonicas adicionales sobre Qwen3-4B. La informacion disponible se centra en el proceso de cuantizacion y despliegue, reservando los benchmarks al hardware QCS6490 DragonWing en modo `burst`.

## Capacidades
- Generacion de texto autoregresiva en ingles, chino y coreano.
- Ejecucion local en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, sin GPU dedicada.
- Runner incluido (`run_qnn_llm.py`) que orquesta la inferencia sobre el grafo QNN.
- Dos variantes de contexto: AR=1 (2,27 GB) y AR=64 (1,89 GB).
- Soporte de KV cache en UINT8 con 1.024 tokens de ventana activa.
- Modo `burst` del HTP v68 soportado por el runtime.
- No se documentan tool calling, agentes, vision, audio ni otros modos especiales en la informacion disponible; el pipeline es `text-generation`.

## Casos de uso
- Atencion al cliente en ingles, chino o coreano en dispositivos con NPU Qualcomm: con 1.024 tokens de contexto se pueden gestionar conversaciones multi-turno acotadas y ejecutarse en local sin GPU, lo que reduce latencia y coste de nube en terminales compatibles.
- Asistentes embebidos en dispositivos DragonWing/QCS6490: el modelo ocupa 379 MB de RSS en ejecucion y entrega 4,25 tokens/s de generacion, suficiente para avisos, resumenes y respuestas cortas en un NLP de terminal.
- Generacion asistida de codigo breve offline en el borde: aunque no se documenta tool calling, el runner permite completar fragmentos y explicar funciones pequenas en ingles con memoria local, sin salida a red.
- Clasificacion o etiquetado de texto en el borde: con prompts cortos (por debajo de 1.024 tokens) se puede etiquetar en lote sobre hardware Qualcomm mediante script, obteniendo throughput de prefill de aproximadamente 79 tokens/s (`pp128`).
- Pruebas de migracion de cargas de NLP a NPU: como benchmark reproducible con cifras publicadas sobre QCS6490, sirve para comparar el ratio de tokens/s frente a inferencia en CPU antes de comercializar un dispositivo.
- Despliegue en prototipos IoT multilingues: la combinacion de ingles, chino y coreano encaja en dispositivos que atienden usuarios de esas tres lenguas y no tienen GPU disponible.
- Educacion y demostraciones pasivas: al ser un paquete auto-contenido con aviso de "community project" y dependencias sencillas (`onnxruntime-qnn`, `fastrpc`), permite que un investigador reproduzca una inferencia real en NPU con apenas un comando.

## Benchmarks y rendimiento
Resultados publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,27 GB / 1,89 GB | 79,00 | 4,25 | 379 MB / 51,2 °C |

No hay datos publicados de benchmarks standard (MMLU, HumanEval, GSM8K) para esta version cuantizada en la informacion disponible; las cifras anteriores son las unicas reportadas por el autor.

## Requisitos de hardware
- Ejecucion sobre NPU Qualcomm Hexagon HTP v68; el hardware de referencia es QCS6490 DragonWing.
- Memoria observada: 379 MB de RSS en ejecucion con `ctx_len=1024`, segun la model card.
- Tamano de los binarios en disco: 2,27 GB (AR=1) y 1,89 GB (AR=64).
- No es ejecutable en GPU consumer (RTX, A100, H100) con la ruta documentada: los binarios son QNN para Hexagon. El modelo base Qwen3-4B si seria ejecutable por otras vias, pero no es el objeto de este paquete.
- Software requerido: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub` y, con `fastrpc` 1.0.7, `fastrpc-dev` en la placa.
- Latencia y throughput: 79 tokens/s en prefill (pp128) y 4,25 tokens/s en generacion (tg32) sobre QCS6490 DragonWing.
- Opciones de despliegue: runner incluido `run_qnn_llm.py` y `qnn_multipd.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta distribucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / Formato | Hardware objetivo | Licencia | Rendimiento publicado |
|---|---:|---:|---|---|---|---|
| Xylolabs/Qwen3-4B-QC | ~4.000 M | 1.024 tokens | W4A16, KV UINT8, QNN | Hexagon HTP v68 / QCS6490 | Apache-2.0 | pp128 79,00; tg32 4,25 en QCS6490 |
| Qwen/Qwen3-4B (original) | ~4.000 M | longitud nativa extensa (no especificada en este material) | safetensors/bf16 | GPU/CPU | Apache-2.0 | no disponible en esta ficha |
| Alternativas QNN de terceros | no disponible | no disponible | QNN | Hexagon | no disponible | no disponible |

Nota: la model card no propone comparativas frente a otros paquetes QNN; las filas anteriores recogen unicamente el modelo base referenciado (Qwen/Qwen3-4B) y se dejan explicitamente como no disponibles las alternativas no documentadas.

## Limitaciones y advertencias
- Ventana de contexto reducida a 1.024 tokens en esta distribucion QNN: prompts largos o conversaciones extensas se degradaran o se truncaran.
- Solo se declaran ingles, chino y coreano; el castellano no esta soportado oficialmente y su calidad quedara por evaluar.
- Cuantizacion W4A16 y KV en UINT8: aunque no hay datos publicados de perdida de calidad en la model card, es esperable una degradacion frente al modelo base en tareas que exijan precision numerica o razonamiento largo.
- Riesgo de alucinacion inherente a los modelos de 4.000 millones en tareas abiertas; no hay evaluaciones de benchmarking standard publicadas en la informacion disponible.
- Dependencia de hardware Qualcomm Hexagon: requiere NPU HTP v68 y el stack `onnxruntime-qnn`; no funciona en GPU o CPU convencionales.
- Aviso del autor: es un proyecto comunitario e independiente, no afiliado, patrocinado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- Consumo termico observado de 51,2 °C en QCS6490 con RSS de 379 MB; en cargas sostenidas habria que validar margen en dispositivos sin ventilacion.
- Cambio reciente del runner (`run_qnn_llm.py` y `qnn_multipd.py` reemplazados el 2026-12-29): si falta un fichero de pesos, los scripts terminan con error en lugar de continuar; revisar compatibilidad en despliegues ya existentes.
- No se documentan politicas de uso seguro, filtros de contenido ni garantias de soporte; la licencia Apache-2.0 permite uso comercial sin restricciones adicionales documentadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-qc/
- Benchmarks NPU del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion (assets/logotipo): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, mismo repo)
- Aviso legal/marca: NOTICE (referenciado en la model card)
