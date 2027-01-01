# Xylolabs/Qwen3-4B-Thinking-2507-QC

## Resumen

Qwen3-4B-Thinking-2507-QC es una cuantizacion del modelo Qwen/Qwen3-4B-Thinking-2507 preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN. Se distribuye como binarios de contexto QNN (no como pesos en safetensors ni GGUF), con pesos en precision W4A16 y KV cache en UINT8, y una longitud de contexto fija de 1024 tokens. El modelo base es un decoder de 36 capas con atencion de tipo GQA orientado a razonamiento, derivado de la familia Qwen3 en su variante Thinking.

La relevancia practica de esta ficha es que permite desplegar un modelo de razonamiento de 4B parametros en hardware de borde con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing), sin GPU dedicada y con un consumo de memoria medido de 386 MB de RSS. El autor publica throughput medido en placa: 80,45 tokens/s en prefill de 128 tokens y 4,08 tokens/s en generacion de 32 tokens, en modo burst y con contexto de 1024.

El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm, y hereda la licencia Apache-2.0 del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de 36 capas con atencion GQA (modelo base Qwen3-4B-Thinking-2507); empaquetado como binarios de contexto QNN |
| Parametros totales | 4B (segun el modelo base Qwen3-4B; no se detalla el recuento exacto tras cuantizacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 fijado en los binarios QNN) |
| Tipos de cuantizacion | Pesos W4A16; KV cache en UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, cargados con onnxruntime-qnn; tamen ficheros ONNX del ecosistema onnxruntime. No hay safetensors ni GGUF |

Otros datos del repositorio: tamano de 5,0 GB, libreria onnxruntime, pipeline text-generation, 345 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B-Thinking-2507, un decoder transformer de 36 capas con atencion de consultas agrupadas (GQA) y modo de razonamiento (Thinking). La ficha de Xylolabs no aporta detalles sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni sobre si se aplicaron etapas de RLHF o DPO; esa informacion corresponderia a la model card del modelo base de Qwen y no esta reproducida aqui.

La innovacion tecnica de esta distribucion es el empaquetado y la cuantizacion para NPU: los pesos se transforman a W4A16 y la cache KV a UINT8, y se compilan a binarios de contexto QNN ejecutables sobre el Hexagon Tensor Processor (HTP) via el execution provider onnxruntime-qnn. El autor indica que los pesos no cambiaron en la actualizacion del 29 de diciembre de 2026, en la que se sustituyeron los scripts `run_qnn_llm.py` y `qnn_multipd.py` para mejorar los mensajes de error cuando la NPU rechaza un fichero de pesos o falta algun fichero.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento propio del modelo base Thinking (la model card de esta distribucion no describe el formato de las etiquetas think).
- Razonamiento aritmetico y de sentido comun de nivel 4B, con ejemplos de uso como calculos del tipo "23 * 17" en el script de arranque rapido.
- Generacion de codigo y texto tecnico, heredada de la familia Qwen3.
- Soporte multilingue limitado a ingles, chino y coreano segun los metadatos declarados.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, con binarios separados para distintas longitudes de atencion (AR=1 y AR=64 en los benchmarks publicados).
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Hexagon: el modelo se ejecuta en placas como QCS6490 DragonWing con 386 MB de RSS, lo que permite razonamiento textual en equipos sin GPU dedicada.
- Asistentes locales con presupuesto de memoria muy ajustado: los binarios de 2,27 GB (AR=1) o 1,89 GB (AR=64) caben en almacenamiento y memoria de plataformas embebidas.
- Automatizacion industrial o IoT con conectividad intermitente: al ejecutarse en local, no requiere llamadas a la nube y evita dependencias de red para tareas de clasificacion, resumen o respuesta a preguntas breves.
- Evaluacion de pipelines de razonamiento en modo Thinking en prototipos de robotica o vision por computador embebida donde se necesita un LLM pequeno junto a otros procesos en la misma SoC.
- Pruebas de rendimiento y caracterizacion de NPUs: el repositorio XylolabsInc/npu-benchmarks y el script provisto permiten medir pp128 y tg32 sobre hardware concreto.
- Generacion de codigo o texto tecnico en herramientas de escritorio con aceleracion NPU, siempre que las consultas quepan en el contexto de 1024 tokens.
- Educacion e investigacion sobre cuantizacion W4A16 y despliegue ONNX Runtime QNN, usando el modelo como caso de estudio reproducible con instrucciones de instalacion y ejecucion.

## Benchmarks y rendimiento

Datos medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,27 GB / 1,89 GB | 80,45 | 4,08 | 386 MB / 52,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los unicos numeros provienen de mediciones de throughput y memoria en la placa indicada. El autor remite a BENCHMARKS.md para el desglose completo de precisiones.

## Requisitos de hardware

- NPU Qualcomm Hexagon con soporte QNN (HTP v68 en las mediciones publicadas; plataforma QCS6490 DragonWing).
- Memoria: 386 MB de RSS medidos en ejecucion con `ctx_len=1024`; el repositorio ocupa 5,0 GB y los binarios de pesos 2,27 GB (AR=1) o 1,89 GB (AR=64).
- No esta pensado para GPU consumer: el formato de pesos son binarios de contexto QNN, no safetensors ni GGUF, por lo que no se puede cargar directamente en llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_qnn_llm.py` incluido en el repositorio. En la placa se recomienda `fastrpc` 1.0.7 y el paquete `sudo apt install fastrpc-dev`.
- Dependencias de Python: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y throughput: 80,45 tokens/s en prefill de 128 tokens y 4,08 tokens/s en generacion de 32 tokens, medidos en QCS6490 con modo burst.
- No se dispone de datos de consumo energetico ni de latencia por token individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-QC | 4B | 1024 | Binarios QNN, onnxruntime-qnn | Apache-2.0 | Cuantizado W4A16, orientado a NPU Hexagon |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | No disponible en esta ficha | Pesos del modelo base de Qwen | Apache-2.0 | Modelo original sin cuantizar para NPU |
| Alternativas cuantizadas para NPU de otros autores | No disponible | No disponible | No disponible | No disponible | No se han encontrado datos comparables en la informacion proporcionada |

No se dispone de benchmarks de calidad del modelo cuantizado frente al base ni frente a otras distribuciones, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, lo que restringe conversaciones multi-turno largas, documentos extensos y razonamientos con cadenas de pensamiento largas.
- La cuantizacion W4A16 y la cache KV en UINT8 pueden degradar la precision respecto al modelo base; no se publican evaluaciones de calidad que cuantifiquen esa perdida.
- Riesgo de alucinacion propio de un modelo de 4B en modo razonamiento, especialmente en tareas de conocimiento factual y matematicas complejas.
- Cobertura idiomatica reducida a ingles, chino y coreano; no se declara soporte de castellano.
- El modelo esta empaquetado exclusivamente para NPU Hexagon con ONNX Runtime QNN; no es portable a GPU ni a runtimes habituales de servidor sin reconvertir los pesos.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE del proyecto.
- El script de ejecucion se actualizo el 29 de diciembre de 2026; conviene fijar versiones para reproducibilidad en produccion.
- No se declara soporte de tool calling ni de integracion con frameworks de agentes, por lo que no es adecuado como backend de pipelines de function calling sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
