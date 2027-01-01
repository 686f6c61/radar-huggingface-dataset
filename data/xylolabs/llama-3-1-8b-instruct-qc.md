# Xylolabs/Llama-3.1-8B-Instruct-QC

## Resumen

Llama-3.1-8B-Instruct-QC es una version cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN. Se distribuye como binarios de contexto QNN precompilados, no como pesos en safetensors o GGUF, lo que la convierte en una opcion orientada a despliegue en hardware Qualcomm (por ejemplo, QCS6490 DragonWing, HTP v68) mas que a inferencia en GPU.

El paquete pesa 5,2 GB en el repositorio de Hugging Face y corresponde a un decoder de 32 capas con atencion GQA, cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) y KV cache en UINT8. La longitud de contexto declarada en la model card es de 1024 tokens (`ctx_len=1024`), muy por debajo de los 128K tokens del modelo base sin cuantizar.

Es relevante porque demuestra un flujo de cuantizacion y calibracion especifico para NPU Qualcomm, con benchmarks publicados (82,59 tokens/s de prefill y 2,85 tokens/s de generacion en QCS6490, y 91 de 92 respuestas correctas frente a 91 de 92 del original), lo que permite evaluar la perdida de calidad de forma cuantitativa en un escenario de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (según model card) |
| Parametros totales | 8B (modelo base); no disponible el recuento exacto tras cuantizacion |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko, de, fr (declarados en la model card) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (`onnxruntime-qnn`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Llama 3.1 8B Instruct de Meta: un decoder transformer autorregresivo de 32 capas con Grouped Query Attention (GQA), tal como se indica en la model card. Xylolabs no modifica la arquitectura, sino que convierte el modelo a ONNX Runtime con backend QNN y lo cuantiza con formato W4A16 y KV cache en UINT8, generando binarios de contexto especificos para la NPU Hexagon de Qualcomm.

No se detallan en la informacion disponible el numero de tokens de entrenamiento original ni la composicion del dataset del modelo base, ni si hubo RLHF o DPO adicional por parte de Xylolabs. El changelog del 29 de diciembre de 2026 indica que los pesos actuales se calibraron con mas texto y con las propias respuestas del modelo, lo que mejoro la tasa de acierto en el set de pruebas de 67 a 91 respuestas correctas sobre 92 preguntas. No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, aleman y frances (idiomas declarados en la model card).
- Razonamiento y respuesta a preguntas generales, evaluado en un set de 92 preguntas tipo QA.
- Conversacion por turnos dentro de la ventana efectiva de 1024 tokens.
- No se declara soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se declara modo thinking ni capacidades de vision o audio.
- Compatibilidad con el script de arranque `run_qnn_llm.py` incluido en el repositorio para inferencia local en el dispositivo.

## Casos de uso

- Asistente en dispositivo con NPU Qualcomm: preguntas y respuestas de uso general en un dispositivo con QCS6490 u otra NPU Hexagon compatible, usando los binarios QNN y el script `run_qnn_llm.py`; adecuado por el bajo consumo (543 MB RSS, 51,9 °C en el benchmark publicado).
- Prototipado de pipelines de cuantizacion: sirve como referencia para validar un flujo W4A16 + UINT8 KV y medir la degradacion de calidad frente al modelo original, gracias a los benchmarks comparativos publicados.
- Aplicaciones offline con restricciones termicas y de memoria: escenarios donde no hay GPU y el presupuesto de memoria es reducido; el paquete completo ocupa 4,1 GB en disco y requiere 543 MB de RSS en ejecucion.
- Investigacion en inferencia en borde: analisis de throughput de prefill (82,59 tok/s) y generacion (2,85 tok/s) con `AR=1` y `AR=64` en el hardware de referencia.
- Evaluacion de calidad de cuantizacion: replicar el test de 92 preguntas para comparar el modelo cuantizado con el original y decidir si la perdida es aceptable para un producto concreto.
- Integracion en aplicaciones existentes con ONNX Runtime: si la aplicacion ya usa `onnxruntime-qnn`, el modelo se puede cargar mediante el script y el flujo de quickstart documentado.

## Benchmarks y rendimiento

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temperatura | Respuestas correctas cuantizado / original |
|---|---|---:|---:|---:|---|---:|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4.097,5 MB, un archivo para ambos | 82,59 | 2,85 | 543 MB / 51,9 °C | 91 de 92 / 91 de 92 |

No se publican otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El test de calidad publicado corresponde a 92 preguntas (de 96, con 4 excluidas porque el contenido de los prompts de calibracion coincide con ellas), ambas variantes evaluadas con el turno de sistema predeterminado.

## Requisitos de hardware

- Requiere NPU Qualcomm Hexagon (HTP v68 en QCS6490; probado en QCS6490 DragonWing) con soporte de `onnxruntime-qnn` y, segun la model card, `fastrpc` 1.0.7 con `fastrpc-dev` en la placa.
- Almacenamiento: repositorio de 5,2 GB; binario de contexto de 4.097,5 MB, un unico archivo para `AR=1` y `AR=64`.
- Memoria en ejecucion: 543 MB de RSS medidos en QCS6490.
- No depende de GPU grafique al estar orientado a NPU; no se publican requisitos para A100, H100 ni RTX 4090, y el formato QNN no es directamente despliegebale con vLLM, llama.cpp ni Ollama.
- Opcion de despliegue documentada: ONNX Runtime con backend QNN y el script `run_qnn_llm.py`, instalando `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Latencia y throughput medidos en QCS6490: 82,59 tokens/s de prefill (`pp128`) y 2,85 tokens/s de generacion (`tg32`) con `ctx_len=1024` y modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-QC | 8B (base) | 1024 tokens | Binarios QNN | Llama 3.1 | 402 descargas, 0 likes en HF |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K tokens (segun model card base) | safetensors | Llama 3.1 | Modelo base en HF |
| Otras cuantizaciones del mismo base (GGUF/AWQ, p. ej.) | 8B | depende de la implementacion | GGUF / safetensors | Llama 3.1 | no disponible en esta busqueda |

No se dispone de datos comparativos de rendimiento frente a otras cuantizaciones del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- La longitud de contexto efectiva es de 1024 tokens, frente a los 128K del modelo base; cualquier aplicacion que necesite contexto largo debera rediseñarse o usar otro formato.
- Solo se soportan los idiomas declarados (en, ko, de, fr); no se declara soporte en castellano.
- La calidad se evalua en un set de 92 preguntas; no se publican benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar con otras cuantizaciones.
- No se declaran capacidades de tool calling, agentes ni vision; la cuantizacion W4A16 puede degradar estas capacidades si el modelo base las tuviera.
- La licencia Llama 3.1 Community License impone condiciones de uso comercial y una politica de uso aceptable; revisar LICENSE y USE_POLICY.md antes de desplegar en produccion.
- El modelo esta vinculado a hardware Qualcomm Hexagon y al runtime QNN; no es portable a GPU sin reconvertir la cuantizacion.
- Proyecto comunitario independiente no afiliado a Qualcomm; los nombres Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Riesgo de alucinacion inherente a un modelo de 8B; en el benchmark de QA se acerto 91 de 92, pero el margen de error no es cero.
- El repositorio se actualizo el 29 de diciembre de 2026 con nuevos pesos calibrados; conviene redescargar el paquete para usar la version actual.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-QC
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Revision del modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
