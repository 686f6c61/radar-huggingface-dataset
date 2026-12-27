# Xylolabs/Llama-3.2-1B-Instruct-QC

## Resumen

Llama-3.2-1B-Instruct-QC es una build cuantizada del modelo meta-llama/Llama-3.2-1B-Instruct de Meta, publicada por Xylolabs y empaquetada como binarios de contexto QNN de ONNX Runtime para la NPU Hexagon de Qualcomm. Con 1.000 millones de parametros, esta orientada a inferencia de texto generativo en dispositivos con acelerador Hexagon (HTP) y no en GPU de servidor.

El modelo se distribuye en formato ONNX para el backend onnxruntime-qnn, con pesos cuantizados en W4A16, cabeza LM de 8 bits y cache KV de 8 bits con `ctx_len=1024`. Resuelve el problema de ejecutar un LLM instructivo de 1B en hardware de bajo consumo (por ejemplo, la plataforma QCS6490 DragonWing) sin depender de la nube.

Es relevante ahora porque permite validar en local un pipeline de generacion de texto con un modelo Llama 3.2 sobre NPU Hexagon, si bien el autor advierte de que esta build responde con menos precision que el original (69 de 96 preguntas correctas frente a 83) y sera sustituida por una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct), cuantizada a QNN |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 con cabeza LM de 8 bits y cache KV de 8 bits (UINT8) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | ONNX / binarios de contexto QNN (repo de 1,8 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Llama 3.2 1B Instruct, un transformer decoder-only de Meta. Esta build no entrena un modelo nuevo: parte del checkpoint `meta-llama/Llama-3.2-1B-Instruct` (revision `9213176726f5`) y aplica cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits), cabeza LM de 8 bits y cache KV de 8 bits, empaquetando el resultado como binarios de contexto del QNN SDK de Qualcomm para ejecutarse sobre Hexagon HTP.

El autor indica que la build se genero con la herramienta tensix-bfp-gptq de Xylolabs. No se proporcionan datos sobre el conjunto de entrenamiento original, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO, ya que corresponden al modelo base de Meta y no se detallan en la model card.

## Capacidades

- Generacion de texto conversacional e instruccional en modo instruct.
- Razonamiento basico, respuesta a preguntas y generacion de codigo sencillo, propio de un modelo de 1B.
- Soporte multilingue declarado para en, de, fr, it, pt, hi, es y th.
- Inferencia en dispositivo mediante ONNX Runtime con el ejecutor QNN.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Contexto limitado a 1024 tokens, adecuado para prompts y respuestas cortas.

## Casos de uso

- Asistente conversacional offline en dispositivos con NPU Hexagon: el modelo responde a preguntas sencillas en local con `ctx_len=1024` y un consumo de memoria de unos 228 MB en RSS, lo que lo hace apto para hardware embebido.
- Pruebas de pipeline de generacion de texto en plataformas QCS6490 DragonWing: sirve para validar la integracion de `onnxruntime-qnn` y medir throughput antes de desplegar modelos mayores.
- Clasificacion y resumen de textos cortos en el borde: dado el limite de 1024 tokens, es util para tramos breves en lugar de documentos largos.
- Prototipos de asistentes multilingues embebidos: cubre los 8 idiomas declarados para pruebas de soporte linguistico, aunque la calidad puede degradarse fuera del ingles.
- Evaluaciones comparativas de cuantizacion: al estar publicada la comparativa 69/96 frente a 83/96, sirve como referencia para medir el impacto de W4A16 y KV de 8 bits.
- Demostraciones de inferencia en NPU con fines academicos o de I+D: permite reproducir el arranque documentado con `run_qnn_llm.py` y experimentar con prompts controlados.

## Benchmarks y rendimiento

Resultados de ejecucion publicados por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 764,1 MB / 504,8 MB | 294,65 | 14,52 | 228 MB / 47,3 °C |

Calidad reportada por el autor: 69 de 96 preguntas correctas en esta build frente a 83 de 96 del original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing); no se menciona soporte en GPU.
- Tamano de binario de contexto: 764,1 MB con `AR=1` y 504,8 MB con `AR=64`.
- Memoria residente reportada: 228 MB (RSS) y temperatura de 47,3 °C en la plataforma de referencia.
- No cabe en GPUs de consumo por la ruta de ejecucion: el backend es `onnxruntime-qnn`, orientado a NPU, no a CUDA ni similares.
- Despliegue mediante ONNX Runtime con el paquete `onnxruntime-qnn`, Python, numpy y `tokenizers<1`; se usa el script incluido `run_qnn_llm.py`.
- Throughput medido: 294,65 tokens/s en prefill de 128 tokens y 14,52 tokens/s en generacion de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Llama-3.2-1B-Instruct-QC (esta build) | 1B | 1024 | ONNX / QNN (Hexagon) | Llama 3.2 Community | Hugging Face (repo de 1,8 GB) |
| meta-llama/Llama-3.2-1B-Instruct | 1B | hasta 128K en el base (no detallado aqui) | PyTorch safetensors | Llama 3.2 Community | Hugging Face |
| Modelos 1B cuantizados con llama.cpp (por ejemplo GGUF Q4) | 1B | segun ajuste del usuario | GGUF | segun modelo base | amplia |

La comparativa concreta frente a otros portales QNN de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que esta build responde con menor precision que el original (69 frente a 83 aciertos de 96) y que sera reemplazada por una version corregida.
- Riesgo de alucinacion propio de un modelo de 1B con cuantizacion agresiva (W4A16 y KV de 8 bits).
- Ventana de contexto muy reducida (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- No se ha verificado el rendimiento fuera de la plataforma QCS6490 DragonWing y del HTP v68.
- Restricciones de la Llama 3.2 Community License: exige cumplimiento de la politica de uso y condiciones de atribucion; el uso comercial queda sujeto a dicha licencia.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- No se documentan capacidades de tool calling ni de agentes, por lo que no se recomienda su uso en flujos con llamadas a herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (dentro del repositorio de Hugging Face)
- Licencia y politica de uso: LICENSE.txt y USE_POLICY.md (dentro del repositorio)
