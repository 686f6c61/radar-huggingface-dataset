# Xylolabs/Llama-3.2-1B-Instruct-QC

## Resumen

Llama-3.2-1B-Instruct-QC es una version cuantizada y empaquetada para NPU Qualcomm Hexagon del modelo meta-llama/Llama-3.2-1B-Instruct, publicada por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversion a binarios de contexto QNN (Qualcomm Neural Network) pensada para ejecutarse en aceleradores Hexagon HTP mediante onnxruntime-qnn, con pesos en W4A16, cabeza LM en 8 bits y cache KV en 8 bits.

El interes practico reside en que permite ejecutar un modelo instructivo de 1.000 millones de parametros en hardware movil o de borde con NPU Qualcomm (por ejemplo, el SoC QCS6490 DragonWing) con un consumo de memoria muy bajo: 228 MB de RSS y 764,1 MB de binario en modo AR=1, o 504,8 MB en AR=64. El modelo hereda el soporte multilingue de Llama 3.2 (ocho idiomas, incluido el espanol) y la licencia Llama 3.2 Community License.

La relevancia actual es acotada pero especifica: cubre el nicho de inferencia local en NPU Qualcomm para asistentes conversacionales ligeros, con un contexto limitado a 1024 tokens y un rendimiento medido de 294,65 tokens/s en prefill (pp128) y 14,52 tokens/s en generacion (tg32) sobre QCS6490.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado a W4A16 con cabeza LM en 8 bits y cache KV en 8 bits |
| Parametros totales | 1.000 millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), LM head UINT8, KV cache UINT8 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon NPU), cargados via onnxruntime-qnn; repo de 1,8 GB |
| Libreria | onnxruntime |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en QCS6490 DragonWing) |
| Modo de ejecucion | AR=1 (autoregresivo token a token) y AR=64 (procesamiento en bloque) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint meta-llama/Llama-3.2-1B-Instruct (revision 9213176726f5). La arquitectura subyacente es un transformer decoder-only de 1.000 millones de parametros con atencion causal estandar y RoPE, propio de la familia Llama 3.2. Xylolabs no ha entrenado el modelo: ha realizado la conversion a binarios QNN para el Hexagon Tensor Processor (HTP) de Qualcomm, aplicando cuantizacion W4A16 en pesos, UINT8 en la cabeza de lenguaje y UINT8 en la cache KV.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card de Meta para Llama-3.2-1B-Instruct y no se reproducen en esta ficha. La innovacion tecnica de esta version es el empaquetado para NPU: binarios de contexto QNN optimizados para HTP v68, con dos variantes de ejecucion (AR=1 y AR=64) que reducen el peso en memoria de 764,1 MB a 504,8 MB respectivamente.

## Capacidades

- Generacion de texto conversacional e instructiva en ocho idiomas (en, de, fr, it, pt, hi, es, th).
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves.
- Soporte de conversaciones multi-turno dentro de la ventana de 1024 tokens.
- Ejecucion en NPU Qualcomm Hexagon via onnxruntime-qnn, con modos AR=1 y AR=64.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivo movil o de borde: el modelo cabe en 228 MB de RSS y se ejecuta en la NPU Hexagon de un SoC como QCS6490, lo que permite asistentes locales sin conexion a la nube con contexto de hasta 1024 tokens.
- Clasificacion y enrutado de intenciones en aplicaciones de voz: con 294,65 tokens/s en prefill (pp128), el modelo procesa prompts cortos con baja latencia y puede decidir la accion siguiente en un pipeline de comandos de voz.
- Generacion de respuestas cortas en kioscos o terminales industriales: la generacion a 14,52 tokens/s (tg32) es suficiente para respuestas de una o dos frases en pantallas tactiles o interfaces de campo.
- Resumen de notas o mensajes breves en aplicaciones de productividad local: la ventana de 1024 tokens permite resumir correos, avisos o transcripciones cortas sin salir del dispositivo.
- Traduccion y reformulacion entre los ocho idiomas soportados en escenarios de atencion al cliente presencial, aprovechando el soporte multilingue heredado de Llama 3.2.
- Prototipado de pipelines de IA en NPU Qualcomm: el repositorio XylolabsInc/npu-benchmarks y el script run_qnn_llm.py permiten validar latencia, memoria y temperatura (47,3 °C medidos) antes de desplegar en produccion.
- Educacion y demostraciones de inferencia en hardware de bajo consumo: el modelo sirve como referencia para mostrar cuantizacion W4A16 y ejecucion QNN en placas DragonWing.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 764,1 MB / 504,8 MB | 294,65 | 14,52 | 228 MB / 47,3 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 228 MB de RSS en ejecucion sobre QCS6490; binario de 764,1 MB (AR=1) o 504,8 MB (AR=64); repo completo de 1,8 GB.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para GPU de consumo.
- Cabe en hardware de borde de bajo consumo, no en el sentido habitual de "consumer GPU": esta disenado para NPU integrada en SoC Qualcomm.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; script run_qnn_llm.py incluido en el repo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 294,65 tokens/s en prefill (pp128) y 14,52 tokens/s en generacion (tg32) en QCS6490 con `ctx_len=1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-1B-Instruct-QC | 1B | 1024 | QNN / Hexagon NPU | llama3.2 | Hugging Face (137 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128K (segun model card de Meta) | safetensors / GPU, CPU | llama3.2 | Hugging Face |
| Llama-3.2-1B-Instruct en GGUF (comunidad) | 1B | 128K | GGUF / llama.cpp, CPU | llama3.2 | Hugging Face |

La comparativa se limita al modelo base y a sus cuantizaciones GGUF de comunidad, ya que no se dispone de datos de otros modelos QNN comparables en la informacion proporcionada. Frente al modelo base, esta version reduce el contexto de 128K a 1024 tokens y restringe el hardware a NPU Qualcomm, a cambio de un consumo de memoria muy bajo (228 MB de RSS).

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens): no apto para documentos largos, RAG con muchos fragmentos ni conversaciones extensas.
- Tamano de 1B parametros: capacidad de razonamiento y conocimiento limitada; mayor riesgo de alucinacion que modelos de mayor escala.
- Cuantizacion agresiva (W4A16, KV en UINT8): puede degradar la calidad respecto al modelo base en tareas sensibles a precision.
- Dependencia exclusiva de hardware Qualcomm Hexagon: no se documenta ejecucion en GPU NVIDIA, CPU generica ni otros aceleradores.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (politica de uso aceptable, atribucion "Built with Llama"); revisar USE_POLICY.md y NOTICE antes de produccion.
- Proyecto comunitario independiente: no afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- No se documentan capacidades de tool calling, agentes ni vision; no asumir su disponibilidad.
- Los benchmarks publicados corresponden a un unico hardware (QCS6490 DragonWing) y a un unico modo (`burst`); el rendimiento en otros SoC puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
