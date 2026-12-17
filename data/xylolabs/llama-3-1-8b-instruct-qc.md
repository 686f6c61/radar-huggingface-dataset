# Xylolabs/Llama-3.1-8B-Instruct-QC

## Resumen

Llama-3.1-8B-Instruct-QC es una distribucion cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante binarios de contexto QNN y el backend onnxruntime-qnn. No es un modelo nuevo: mantiene la arquitectura y los pesos del modelo base de Meta, pero los empaqueta en un formato especifico de hardware (QNN context binaries) con cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits) y KV cache en UINT8.

El modelo resuelve el problema de desplegar un LLM de 8B parametros en plataformas edge con NPU Qualcomm (por ejemplo, el SoC QCS6490 DragonWing con Hexagon HTP v68), donde no hay GPU y el presupuesto de memoria y consumo es muy limitado. El repositorio ocupa 8,7 GB e incluye scripts de ejecucion (run_qnn_llm.py) y binarios con longitud de contexto fija de 1024 tokens.

Su relevancia radica en que demuestra inferencia de un modelo de la familia Llama 3.1 en hardware movil/edge con un rendimiento medido de 66,35 tokens/s en prefill (pp128) y 2,57 tokens/s en generacion (tg32) sobre QCS6490, con un consumo de memoria RSS de 499 MB y temperatura de 52,0 C. Es un proyecto comunitario independiente, no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, 32 capas (heredada de Llama-3.1-8B-Instruct) |
| Parametros totales | 8B (modelo base); no se indica el recuento exacto tras cuantizacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko, de, fr (segun metadatos del repo) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |
| Libreria | onnxruntime |
| Tamano del repo | 8,7 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en QCS6490) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit 0e9e39f249a1) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.1-8B-Instruct: un decoder transformer de 32 capas con attention por query agrupada (GQA), entrenado originalmente por Meta con datos web multilingues y ajustado con instrucciones (SFT y RLHF/DPO segun la documentacion publica de Llama 3.1). Xylolabs no ha reentrenado el modelo; su aportacion es la conversion a binarios QNN para la NPU Hexagon con cuantizacion W4A16 y KV cache en UINT8, fijando la longitud de contexto a 1024 tokens.

La innovacion tecnica destacable es el empaquetado como QNN context binaries que se ejecutan con el backend onnxruntime-qnn sobre el Hexagon Tensor Processor (HTP) en modo burst. Esto permite cargar el modelo en memoria de la NPU con un footprint reducido (binarios de 4,06 GB en modo AR=1 y 3,55 GB en AR=64) y ejecutar inferencia sin GPU. El script run_qnn_llm.py actua como runner de referencia.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, aleman y frances.
- Razonamiento y comprension de instrucciones heredados del modelo base Llama-3.1-8B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente en esta cuantizacion).
- Ejecucion local en NPU Qualcomm sin GPU ni acceso a la nube.
- Modo de ejecucion con dos configuraciones de atencion (AR=1 y AR=64), segun los benchmarks publicados.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en esta ficha; dichas capacidades dependen del modelo base y no estan verificadas en la distribucion QNN.
- Contexto limitado a 1024 tokens, lo que restringe tareas de razonamiento multi-paso con ventanas largas.

## Casos de uso

- Asistentes de voz o texto en dispositivos edge con SoC Qualcomm (QCS6490 y similares): el modelo cabe en la NPU con 499 MB de RSS y responde a instrucciones cortas en menos de un segundo por token, adecuado para interfaces conversacionales de turno corto.
- Clasificacion y resumen de documentos cortos en el dispositivo: con 1024 tokens de contexto se pueden procesar correos, mensajes o notas breves sin enviar datos a la nube, util en escenarios de privacidad.
- Generacion de respuestas en aplicaciones industriales o de robotica embebida donde no hay GPU y se requiere un LLM local con bajo consumo energetico (temperatura medida de 52 C en carga).
- Prototipado de pipelines onnxruntime-qnn: sirve como referencia para validar la ejecucion de modelos Llama en Hexagon antes de portar modelos propios.
- Traduccion y generacion multilingue basica (en, ko, de, fr) en dispositivos sin conectividad.
- Evaluacion comparativa de cuantizacion W4A16 + KV UINT8 en hardware edge, usando los binarios AR=1 y AR=64 como configuraciones de referencia.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,06 GB / 3,55 GB | 66,35 | 2,57 | 499 MB / 52,0 C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no aplica GPU; el modelo se ejecuta en NPU Hexagon. Binarios de 4,06 GB (AR=1) o 3,55 GB (AR=64) y RSS de 499 MB durante inferencia.
- GPU recomendadas: no aplica; el formato QNN es especifico de NPU Qualcomm (Hexagon HTP v68 en QCS6490). No hay soporte documentado para A100, H100 ni RTX 4090 en esta distribucion.
- Consumer GPU: no cabe ni esta pensado para GPUs de consumo; requiere NPU Qualcomm compatible con onnxruntime-qnn.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn, con el script run_qnn_llm.py incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66,35 tokens/s en prefill (pp128) y 2,57 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-QC | 8B | 1024 | QNN / Hexagon NPU | llama3.1 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (modelo base) | safetensors / GPU | llama3.1 | Hugging Face (oficial) |
| Otras cuantizaciones GGUF de Llama-3.1-8B | 8B | 128K (segun config) | GGUF / CPU-GPU | llama3.1 | Amplia disponibilidad comunitaria |

La ventaja diferencial de esta distribucion es la ejecucion en NPU Qualcomm con contexto reducido a 1024 tokens; el modelo base ofrece contexto mucho mayor (128K) pero requiere GPU o CPU con mayor consumo. No se dispone de datos de benchmarks comparativos con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto fijo de 1024 tokens: insuficiente para tareas que requieran ventanas largas, documentos extensos o razonamiento multi-paso prolongado.
- Cuantizacion W4A16 y KV UINT8: puede degradar la calidad respecto al modelo base en tareas sensibles a precision (matematicas, codigo, razonamiento complejo); no se aportan metricas de degradacion.
- Hardware muy especifico: solo funciona en NPUs Qualcomm compatibles con onnxruntime-qnn (HTP v68 documentado); no es portable a GPU o CPU sin reconversion.
- Licencia Llama 3.1 Community License: restricciones de uso comercial y obligaciones de atribucion; revisar LICENSE y NOTICE antes de produccion.
- Proyecto comunitario independiente: no afiliado ni respaldado por Qualcomm; 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion externa.
- Riesgo de alucinacion inherente al modelo base Llama-3.1-8B-Instruct, no mitigado en esta distribucion.
- Idiomas declarados limitados a en, ko, de, fr; no se garantiza rendimiento en castellano.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de sesgo en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Repositorio de assets y referencia de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- BENCHMARKS.md (referenciado en la model card, ruta relativa al repo): no disponible como URL absoluta en la informacion proporcionada
