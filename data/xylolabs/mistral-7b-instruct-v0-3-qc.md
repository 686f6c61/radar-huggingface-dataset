# Xylolabs/Mistral-7B-Instruct-v0.3-QC

## Resumen

Mistral-7B-Instruct-v0.3-QC es una distribucion cuantizada y empaquetada para NPU de Qualcomm Hexagon del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. El paquete contiene binarios de contexto QNN (Qualcomm Neural Network) que se ejecutan mediante ONNX Runtime con el backend onnxruntime-qnn sobre aceleradores Hexagon HTP, en lugar de los pesos habituales en formato safetensors o GGUF.

El modelo subyacente es un decoder transformer de 7.000 millones de parametros con atencion de consulta agrupada (GQA) y 32 capas, cuantizado en el esquema W4A16 con cache KV en UINT8 y una longitud de contexto de 1024 tokens. Resuelve el problema de desplegar un modelo de lenguaje de tamano 7B en hardware embebido de Qualcomm (por ejemplo, el SoC QCS6490) sin necesidad de GPU dedicada, a costa de reducir la ventana de contexto y la fidelidad numerica respecto al modelo original.

Su relevancia es doble: por un lado, demuestra el flujo de trabajo de cuantizacion y compilacion para NPU con ONNX Runtime QNN; por otro, el propio autor advierte de un problema conocido y grave de calidad numerica en el QCS6490 (respuestas incorrectas y perdida de coherencia), lo que lo convierte en una referencia util pero todavia no apta para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA (32 capas), formato QNN context binary |
| Parametros totales | 7.000 millones (modelo base Mistral-7B-Instruct-v0.3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos de 4 bits, activaciones de 16 bits), cache KV en UINT8 |
| Idiomas soportados | Ingles, frances, aleman, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (libreria onnxruntime; repo de 7,6 GB) |
| Tamano de binario | 3,73 GB (AR=1) / 3,61 GB (AR=64) |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 (commit `c170c708c41d`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base: un transformer decoder de 32 capas con atencion de consulta agrupada (GQA), derivado de Mistral-7B-Instruct-v0.3 con commit fijado `c170c708c41d`. Sobre ese modelo, Xylolabs aplica cuantizacion W4A16 (pesos de 4 bits y activaciones de 16 bits), almacena la cache KV en UINT8 y compila los grafos a binarios de contexto QNN para el Hexagon HTP con una ventana fija de 1024 tokens.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni la existencia de fases de RLHF o DPO, ni tampoco de innovaciones adicionales aplicadas en el proceso de cuantizacion. El changelog del 2026-12-29 indica que se reemplazaron los scripts `run_qnn_llm.py` y `qnn_multipd.py` sin modificar los pesos: si el NPU rechaza un fichero de pesos, los nuevos scripts terminan con error en lugar de bloquear la placa.

## Capacidades

- Generacion de texto autoregresiva (prefill y decodificacion) en cuatro idiomas: ingles, frances, aleman y coreano.
- Instrucciones conversacionales heredadas de Mistral-7B-Instruct-v0.3.
- Ejecucion sobre acelerador Hexagon HTP mediante ONNX Runtime QNN, con soporte de modos de atencion AR=1 y AR=64.
- Cuantizado a pesos de 4 bits para reducir la huella de memoria en SoC embebidos.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, uso de agentes ni modo de razonamiento extendido para este paquete.

## Casos de uso

- **Asistentes de voz o texto en dispositivos embebidos**: con un binario de 3,6-3,7 GB y 391 MB de RSS, el paquete permite generacion de texto local en placas con QCS6490 sin GPU dedicada, util para interfaces en kioscos o dispositivos industriales.
- **Prototipado de pipelines ONNX Runtime QNN**: sirve como referencia para validar el flujo completo de `onnxruntime-qnn`, con prompts cortos y contexto reducido de 1024 tokens, antes de compilar modelos propios.
- **Clasificacion y extraccion corta de texto en el borde**: para tareas de una o dos frases (etiquetado, respuesta a preguntas simples) donde no se requiere coherencia en conversaciones largas.
- **Evaluacion comparativa de precision en NPU**: util para medir el impacto de cuantizaciones W4A16 frente al modelo original en hardware Qualcomm, usando la infraestructura de `XylolabsInc/npu-benchmarks`.
- **Generacion multilingue embebida (en/fr/de/ko)**: para aplicaciones de traduccion o redaccion breve en dispositivos con NPU Hexagon, con la limitacion de 1024 tokens de contexto.
- **Investigacion sobre fallos numericos en cuantizacion NPU**: dado el problema notificado de respuestas incorrectas y perdida de hilo, el paquete permite reproducir y diagnosticar este tipo de defectos, comparando los scripts antiguos y nuevos frente al modelo base.

## Benchmarks y rendimiento

Resultados medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temperatura |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3,73 GB / 3,61 GB | 66,26 | 2,73 | 391 MB / 53,2 °C |

Calidad: en una prueba del autor sobre 8 preguntas cortas, el modelo acerto 3 con el runner actual y 4 con el anterior, frente a 8 del modelo original. El autor no ha publicado aun la causa. No hay otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **Acelerador objetivo**: Qualcomm Hexagon NPU (HTP v68), en placas como QCS6490 DragonWing. Los binarios QNN son especificos de arquitectura.
- **Memoria**: binarios de 3,73 GB (AR=1) y 3,61 GB (AR=64); consumo residente medido de 391 MB.
- **GPU**: no aplica; el paquete esta compilado para NPU Hexagon, no para CUDA.
- **GPU de consumo**: no compatible con GPU NVIDIA ni AMD en su formato actual.
- **Opciones de despliegue**: ONNX Runtime con `onnxruntime-qnn`, scripts incluidos `run_qnn_llm.py` y `qnn_multipd.py`. No hay soporte documentado para vLLM, TGI, llama.cpp u Ollama con estos binarios.
- **Rendimiento medido**: 66,26 tokens/s en prefill de 128 tokens (`pp128`) y 2,73 tokens/s en generacion de 32 tokens (`tg32`).
- **Instalacion**: `pip install onnxruntime onnxruntime-qnn numpy "tokenizers<1" huggingface-hub` y descarga con `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Perfil |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-QC | 7B | 1024 tokens | ONNX/QNN, W4A16, KV UINT8 | Apache-2.0 | NPU Qualcomm Hexagon |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | no disponible en la informacion proporcionada | safetensors (BRAMA, no verificado en la fuente) | Apache-2.0 | GPU/CPU, referencia de calidad (8/8 en la prueba del autor) |
| Alternativas cuantizadas para CPU/GPU (GGUF, AWQ, GPTQ) de Mistral-7B | 7B | depende de la implementacion | GGUF / safetensors | Apache-2.0 | GPU o CPU, no NPU Hexagon |

No se dispone de datos de rendimiento de terceros en la informacion proporcionada para construir una comparativa numerica fiable; solo se conoce la comparacion de calidad del autor (3-4 aciertos frente a 8 del modelo original en 8 preguntas cortas).

## Limitaciones y advertencias

- **Problema conocido de calidad**: en el QCS6490 el paquete suele producir numeros incorrectos y perder el hilo; el autor recomienda investigar antes de usarlo en produccion.
- **Contexto muy reducido**: 1024 tokens, insuficiente para documentos largos, conversaciones extensas o few-shot con ejemplos amplios.
- **Idiomas limitados**: solo en, fr, de y ko; sin soporte declarado de espanol.
- **Fuente de licencia**: hereda Apache-2.0 de Mistral-7B-Instruct-v0.3; consultar LICENSE y NOTICE del repositorio.
- **Dependencia de hardware**: los binarios QNN estan compilados para Hexagon HTP v68 (QCS6490); no son portables a otras NPU ni a GPU sin recompilacion.
- **Herramientas**: requiere versiones concretas de `onnxruntime-qnn` y `tokenizers<1`; los scripts cambiaron el 2026-12-29 para evitar bloqueos de la placa.
- **Proyecto de comunidad**: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated.
- **Riesgo de alucinacion**: propio de un modelo de 7B cuantizado a 4 bits con cache KV en UINT8, agravado por la degradacion numerica reportada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-QC
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3 (commit `c170c708c41dac9275d15a8fff4eca08d52bab71`)
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-qc/
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio relacionado del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
