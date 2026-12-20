# Xylolabs/Hermes-3-Llama-3.2-3B-QC

## Resumen

Hermes-3-Llama-3.2-3B-QC es una version cuantizada del modelo NousResearch/Hermes-3-Llama-3.2-3B, un decoder de 28 capas con atencion GQA derivado de Llama 3.2 3B y ajustado por NousResearch. El trabajo de cuantizacion y empaquetado lo realiza Xylolabs, que distribuye el modelo como binarios de contexto QNN (Qualcomm Neural Network) para ejecucion en la NPU Hexagon de Qualcomm.

La particularidad de esta ficha es que no se trata de un checkpoint en safetensors o GGUF, sino de artefactos ONNX/QNN compilados especificamente para el acelerador Hexagon (HTP v68) con cuantizacion W4A16 y KV cache en UINT8. El contexto maximo esta fijado en 1024 tokens y se emplea un esquema Multi-PD de 2 particiones. El modelo esta pensado para inferencia en el borde (edge), no en servidores GPU.

Su relevancia radica en habilitar un modelo de 3B parametros en hardware movil/embebido Qualcomm con un consumo de memoria reducido (binarios de 1,46-1,84 GB y RSS de 410 MB) y una licencia Llama 3.2 Community. No obstante, el contexto de 1024 tokens y el throughput de generacion (~4,7 tokens/s) lo limitan a tareas acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 28 capas, GQA (Grouped Query Attention) |
| Parametros totales | 3B (heredados de Llama 3.2 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (fijada en la compilacion QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); KV cache UINT8 |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base es Hermes-3-Llama-3.2-3B, un ajuste de NousResearch sobre Llama 3.2 3B. La arquitectura es un transformer decoder de 28 capas con Grouped Query Attention, el esquema estandar de la familia Llama 3.x. El ajuste de NousResearch se orienta a seguir instrucciones y a un estilo de asistente conversacional, con datos de entrenamiento propios del proyecto Hermes (no detallados en la informacion disponible).

Sobre esa base, Xylolabs aplica una cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) y compila el grafo a binarios de contexto QNN para la NPU Hexagon (HTP v68). La KV cache se almacena en UINT8 y el contexto se fija en 1024 tokens. Se usa un esquema "2-PD Multi-PD", es decir, dos particiones de pipeline para repartir la carga entre unidades de procesamiento. No se documentan en la informacion disponible detalles sobre el algoritmo exacto de cuantizacion (GPTQ, AWQ, etc.), aunque el repositorio de origen de Xylolabs se denomina "tensix-bfp-gptq".

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento conversacional y seguimiento de instrucciones (herencia del ajuste Hermes-3).
- Generacion de codigo basica, limitada por el contexto de 1024 tokens.
- Inferencia en NPU Hexagon de Qualcomm via onnxruntime-qnn.
- No se documenta soporte de tool calling, function calling ni modo agente en la informacion disponible.
- No se documenta soporte de vision, audio ni modo "thinking" en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).

## Casos de uso

- Asistente conversacional en dispositivo movil o embebido Qualcomm: el modelo cabe en 1,46-1,84 GB y usa ~410 MB de RSS, lo que permite ejecutarlo en un QCS6490 DragonWing sin GPU dedicada, gestionando dialogos cortos de hasta 1024 tokens.
- Clasificacion y extraccion de informacion en el borde: para tareas de resumen corto, etiquetado o extraccion de campos en textos breves, el throughput de ~4,7 tokens/s es suficiente en escenarios no interactivos por lotes.
- Prototipado de pipelines onnxruntime-qnn: sirve como referencia para validar la integracion de modelos LLM en la NPU Hexagon antes de portar modelos mayores o propios.
- Generacion de respuestas en ingles y coreano en aplicaciones de kiosco o terminal: el soporte de ambos idiomas permite atender interfaces bilingues en hardware empotrado.
- Evaluacion de cuantizacion W4A16 en NPU: util para investigadores que comparan la calidad de la cuantizacion frente al modelo base en tareas de generacion corta.
- Inferencia offline en dispositivos sin conectividad: al ejecutarse localmente en la NPU, permite escenarios de privacidad donde los datos no salen del dispositivo.
- Demo educativa de despliegue QNN: el script run_qnn_llm.py incluido facilita reproducir el flujo completo de descarga y ejecucion.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.84 GB / 1.46 GB | 110.98 | 4.68 | 410 MB / 52.0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: los binarios QNN ocupan 1,46 GB (AR=64) o 1,84 GB (AR=1); el RSS medido es de 410 MB en ejecucion.
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, probado en QCS6490 DragonWing.
- No esta disenado para GPU consumer (RTX 4090, etc.) ni para A100/H100: los binarios QNN son especificos de Hexagon y no son portables a CUDA.
- Despliegue: onnxruntime + onnxruntime-qnn, con el script run_qnn_llm.py incluido en el repo.
- Latencia/throughput: 110,98 tokens/s en prefill (pp128) y 4,68 tokens/s en generacion (tg32) en QCS6490.
- Temperatura medida: 52,0 °C en el escenario de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes-3-Llama-3.2-3B-QC (este) | 3B | 1024 | ONNX/QNN (Hexagon) | Llama 3.2 Community | Hugging Face (Xylolabs) |
| NousResearch/Hermes-3-Llama-3.2-3B | 3B | 131072 (Llama 3.2) | safetensors | Llama 3.2 Community | Hugging Face (NousResearch) |
| Llama-3.2-3B-Instruct | 3B | 131072 | safetensors, GGUF | Llama 3.2 Community | Hugging Face (Meta) |

La diferencia clave frente al modelo base es el contexto (1024 frente a 131072 tokens) y el formato (binarios QNN especificos de Hexagon frente a safetensors/GGUF). No se dispone de comparativas de calidad (benchmarks) en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens) frente a los 131072 del modelo base, lo que limita tareas de contexto largo.
- Throughput de generacion bajo (~4,7 tokens/s), adecuado solo para escenarios no interactivos o de baja demanda.
- Los binarios QNN son especificos de la NPU Hexagon HTP v68; no son portables a GPU ni a CPU generica.
- Cuantizacion W4A16: puede degradar la calidad respecto al modelo base en tareas de razonamiento y codigo; no se publican benchmarks de calidad.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano.
- Licencia Llama 3.2 Community: restricciones para uso comercial y obligaciones de atribucion; revisar el acuerdo antes de produccion.
- Riesgo de alucinacion inherente a un modelo de 3B cuantizado, especialmente en contexto corto.
- Proyecto comunitario no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son de Qualcomm Incorporated.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hermes-3-Llama-3.2-3B-QC
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.2-3B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de origen de Xylolabs (referenciado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en el README, dentro del repo de Hugging Face): https://huggingface.co/Xylolabs/Hermes-3-Llama-3.2-3B-QC/blob/main/BENCHMARKS.md
