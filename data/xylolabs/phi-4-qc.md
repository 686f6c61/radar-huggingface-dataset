# Xylolabs/phi-4-QC

## Resumen

phi-4-QC es una distribucion cuantizada del modelo microsoft/phi-4 orientada a la inferencia sobre la NPU Hexagon de Qualcomm mediante el runtime QNN de ONNX Runtime. El repositorio, publicado por Xylolabs, no contiene pesos en safetensors ni GGUF, sino context binaries de QNN listos para ejecutarse en hardware Qualcomm con el backend onnxruntime-qnn. El modelo base es un decoder GQA de 40 capas y 14.7B parametros, cuantizado en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) con KV cache en UINT8 y una longitud de contexto configurada de 1024 tokens.

La relevancia de esta ficha radica en que cubre un nicho muy concreto: llevar un modelo de 14.7B a dispositivos con NPU Qualcomm (el benchmark publicado se ha medido en un QCS6490 DragonWing con Hexagon HTP v68) con un consumo de memoria RSS de 668 MB y temperaturas de 52 C en modo burst. Frente a las distribuciones habituales para GPU o CPU, phi-4-QC prioriza el despliegue en el borde (edge) con un contexto corto y un throughput de generacion moderado.

El proyecto es independiente y no esta afiliado a Qualcomm. La licencia declarada es MIT, heredada de microsoft/phi-4, y los idiomas etiquetados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GQA de 40 capas (base microsoft/phi-4) |
| Parametros totales | 14.7B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles, coreano |
| Licencia | MIT |
| Formato de pesos | Context binaries QNN (ONNX Runtime, backend onnxruntime-qnn); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

phi-4-QC hereda la arquitectura del modelo base microsoft/phi-4: un transformer decoder de 40 capas con atencion por grupos de consultas (GQA) y 14.7B parametros. Sobre esa base, Xylolabs ha generado context binaries especificos para la NPU Hexagon de Qualcomm, con cuantizacion W4A16 y KV cache en UINT8, y una ventana de contexto fijada en 1024 tokens. La configuracion de ejecucion incluye 6-PD Multi-PD (particionado en multiples dominios de proceso) y un modo burst en la HTP.

No se proporcionan en la informacion disponible datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) ni sobre el procedimiento exacto de cuantizacion aplicado por Xylolabs. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El repositorio incluye un script de ejecucion (run_qnn_llm.py) y un archivo BENCHMARKS.md con el desglose de precisiones.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y respuesta a preguntas de proposito general, heredados del modelo base phi-4.
- Generacion de codigo y matematicas (capacidades tipicas de la familia phi-4, no verificadas de forma independiente en esta distribucion cuantizada).
- Ejecucion sobre NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN.
- Soporte de contexto de hasta 1024 tokens, adecuado para prompts cortos y conversaciones acotadas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos con NPU Qualcomm: el modelo se ejecuta en el QCS6490 DragonWing con 668 MB de RSS, lo que permite integrar un LLM de 14.7B en equipos de borde con memoria limitada sin depender de la nube.
- Clasificacion y resumen de textos cortos en ingles o coreano: con 1024 tokens de contexto, es adecuado para tareas de extraccion de informacion, etiquetado y resumenes breves en dispositivos empotrados.
- Generacion de respuestas en aplicaciones de campo (industria, logistica, IoT): el bajo consumo de memoria y la temperatura controlada (52 C) facilitan su despliegue en entornos sin refrigeracion activa.
- Prototipado de pipelines de IA en el borde con ONNX Runtime: el repositorio incluye run_qnn_llm.py y dependencias estandar (onnxruntime-qnn, tokenizers, huggingface-hub), lo que simplifica la integracion en flujos existentes de ONNX.
- Evaluacion de cuantizacion W4A16 en NPU: util para investigadores que comparan precision y throughput de modelos cuantizados en hardware Qualcomm frente a ejecuciones en GPU o CPU.
- Generacion de codigo asistida en entornos de desarrollo embebidos: aunque no se documenta tool calling, el modelo puede usarse para autocompletado y explicacion de fragmentos de codigo en herramientas locales con contexto corto.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7.41 GB / 6.91 GB | 36.74 | 1.42 | 668 MB / 52.0 C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el benchmark reporta un RSS de 668 MB en ejecucion sobre QCS6490; los binarios ocupan 7.41 GB (AR=1) y 6.91 GB (AR=64) en disco.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing) es el hardware de referencia. No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CPU generica en esta distribucion.
- Cabe en hardware consumer: si, en plataformas Qualcomm con NPU Hexagon compatibles; no esta pensado para GPUs de consumo convencionales.
- Opciones de despliegue: ONNX Runtime con el proveedor onnxruntime-qnn, mediante el script run_qnn_llm.py incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp128 de 36.74 tokens/s y tg32 de 1.42 tokens/s en el hardware de referencia; no se proporcionan datos de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-QC | 14.7B (base) | 1024 tokens | Context binaries QNN (W4A16) | MIT | Hugging Face (0 descargas) |
| microsoft/phi-4 | 14.7B | 16K tokens (segun model card original) | Safetensors | MIT | Hugging Face |
| Distribuciones GGUF de phi-4 (p. ej. cuantizaciones Q4_K_M) | 14.7B | 16K tokens | GGUF | MIT | Hugging Face / llama.cpp |

No se dispone de datos de rendimiento de las alternativas en el mismo hardware Qualcomm, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens, inferior a la ventana original de phi-4, lo que limita tareas que requieran documentos largos o conversaciones extensas.
- Idiomas: solo ingles y coreano etiquetados; no se garantiza un rendimiento adecuado en castellano.
- Cuantizacion agresiva: W4A16 y KV cache UINT8 pueden degradar la precision respecto al modelo base en tareas de razonamiento y matematicas; no se publican evaluaciones de calidad tras la cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mecanismos de mitigacion especificos en esta distribucion.
- Dependencia de hardware: los binarios QNN solo son ejecutables en NPU Hexagon compatibles con onnxruntime-qnn; no hay portabilidad a GPU o CPU documentada.
- Licencia MIT heredada de microsoft/phi-4; se recomienda revisar el archivo NOTICE del repositorio para obligaciones adicionales.
- Proyecto comunitario sin afiliacion con Qualcomm; el soporte y mantenimiento dependen del autor (Xylolabs).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-QC
- Modelo base: https://huggingface.co/microsoft/phi-4/tree/2db69c1c3e91a05d2c64a3185acfbaf36f744e25
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
- Licencia: LICENSE (MIT) y NOTICE, dentro del repositorio de Hugging Face
