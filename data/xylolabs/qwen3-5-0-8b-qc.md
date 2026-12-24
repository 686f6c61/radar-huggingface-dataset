# Xylolabs/Qwen3.5-0.8B-QC

## Resumen

Qwen3.5-0.8B-QC es la version cuantizada y empaquetada para NPU de Qualcomm Hexagon del modelo causal Qwen3.5-0.8B, elaborada por Xylolabs (proyecto comunitario independiente no afiliado a Qualcomm). No es un modelo nuevo: es una conversion a binarios de contexto QNN (`onnxruntime-qnn`) para ejecutar inferencia local sobre aceleradores Hexagon HTP, en concreto validada en la plataforma QCS6490 DragonWing (HTP v68).

El modelo base tiene 0,8 mil millones de parametros, 1024 de dimension oculta, 24 capas y una arquitectura hibrida: 18 capas de Gated DeltaNet (atencion lineal con estado recurrente) combinadas con 6 capas de atencion GQA con RoPE parcial. Su contexto nativo es de 262.144 tokens, aunque los binarios publicados en esta conversion se han compilado para `ctx_len=1024`.

Su relevancia actual radica en que demuestra el despliegue de un modelo reciente de Qwen con arquitectura hibrida sobre hardware de borde Qualcomm, con un consumo medido de 394 MB de RSS y 774,1 MB de binarios, lo que habilita generacion de texto en dispositivos embebidos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) y Gated Attention (GQA con RoPE parcial); 24 capas (disposicion 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN))) |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos en el modelo base; 1024 tokens en los binarios QNN publicados (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 (pesos UINT8, activaciones 16 bits); estado recurrente UINT16; KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano y multilingue (el modelo base declara cobertura de 201 idiomas y dialectos) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`); no se publican safetensors ni GGUF en este repositorio |

Detalles adicionales del modelo base: dimension oculta 1024, embedding de tokens 24.8320 (con relleno), FFN con dimension intermedia 3584, Gated DeltaNet con 16 cabezas para V y 16 para QK (dimension 128), Gated Attention con 8 cabezas Q y 2 KV (dimension 256, RoPE parcial de 64), LM head con pesos ligados al embedding y MTP entrenado con multiples pasos.

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de secuencia en un patron repetido seis veces: tres bloques de Gated DeltaNet seguidos de un bloque de Gated Attention. Gated DeltaNet aplica atencion lineal con estado recurrente, lo que reduce el coste de inferencia a memoria constante en secuencias largas; las capas de atencion clasica emplean GQA con 2 cabezas KV y RoPE en solo 64 dimensiones, lo que reduce el coste de cache de clave-valor. El modelo base incorpora cabeceras de prediccion multi-token (MTP) entrenadas con varios pasos, utiles para decodificacion especulativa.

El entrenamiento del modelo base, segun la model card de Qwen, se divide en pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales (vision-lenguaje) y aprendizaje por refuerzo escalado a entornos con millones de agentes. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se empleo RLHF o DPO de forma explicita.

La conversion de Xylolabs particiona el decodificador en dos binarios de contexto con pesos compartidos, en configuraciones `AR=8` y `AR=1`, mas una LM head, todos en W8A16, repartidos en dos dominios de proteccion FastRPC. En total, los binarios suman 774,1 MB. No se detalla la metodologia de cuantizacion (calibracion, algoritmo) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles, chino, coreano y multilingue.
- Razonamiento y comprension de lenguaje natural con contexto nativo de hasta 262.144 tokens en el modelo base (limitado a 1024 en los binarios QNN publicados).
- Capacidad de vision en el modelo base (fundacion vision-lenguaje unificada); no consta que los binarios QNN publicados expongan la torre de vision.
- Soporte de agentes y razonamiento multi-paso en el modelo base (entrenado con RL en entornos de agentes), sujeto a la ventana de 1024 tokens de la version QNN.
- Inferencia acelerada sobre NPU Qualcomm Hexagon HTP mediante ejecucion con `AR=8` (8 tokens por paso) y `AR=1`, con pesos compartidos entre ambos.
- Decodificacion multi-token (MTP) entrenada en el modelo base.
- No se documenta soporte explicito de tool calling, function calling, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Asistentes de voz o texto en dispositivos de borde con SoC Qualcomm (por ejemplo, QCS6490): el modelo cabe en 774,1 MB de binarios y 394 MB de RSS, por lo que puede ejecutarse en dispositivos sin GPU dedicada y con bajo consumo termico (48,1 grados C medidos).
- Clasificacion y etiquetado de texto en local: con 1024 tokens de contexto y 9,31 tok/s de decodificacion en QCS6490, es adecuado para tareas como enrutado de intenciones, deteccion de spam o moderacion en dispositivos embebidos donde no se desea enviar datos a la nube.
- Sistemas de autocompletado o generacion de respuestas cortas en aplicaciones industriales o de automocion con NPU Hexagon: el modelo puede integrarse via ONNX Runtime QNN en pipelines existentes de vision o sensores.
- Prototipado de agentes y flujos multi-paso en entornos de desarrollo: el modelo base admite RL de agentes y contexto largo; para pruebas en dispositivo se limita a 1024 tokens, suficiente para flujos cortos de razonamiento.
- Investigacion en cuantizacion y despliegue NPU: sirve como referencia reproducible para estudiar particionado de arquitecturas hibridas (DeltaNet mas GQA) en binarios QNN con dominios FastRPC.
- Fine-tuning y prototipado sobre el modelo base: la model card de Qwen indica que el uso previsto para esta escala es prototipado e investigacion; el modelo cuantizado se orienta a inferencia, no a entrenamiento.
- Traduccion y generacion multilingue de baja latencia en dispositivos: el modelo base cubre 201 idiomas y dialectos, y la version QNN permite ejecutar generacion en local para dominios como ingles, chino y coreano.

## Benchmarks y rendimiento

Rendimiento medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `pp128`/`tg32`, `ctx_len=1024`, configuracion 2-PD con pesos compartidos `AR=8`/`AR=1`):

| Hardware | Precision | Binarios (fragmentos + head) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temperatura |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 774,1 MB | 10,88 tok/s (`AR=1`) / 47,94 tok/s (`AR=8`) | 9,31 tok/s | 394 MB / 48,1 grados C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card de Qwen3.5-0.8B incluye una seccion de resultados de lenguaje en el modelo base, pero el contenido detallado no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM o memoria: no requiere GPU; la inferencia se ejecuta sobre NPU Qualcomm Hexagon. Los binarios ocupan 774,1 MB y el RSS medido es de 394 MB en QCS6490.
- Hardware validado: QCS6490 DragonWing con Hexagon HTP v68 (dominios de proteccion FastRPC). No se han publicado pruebas en otras plataformas.
- GPU de consumo: no aplica; los binarios QNN no se ejecutan en GPU NVIDIA o AMD sin reconversion al formato original.
- Opciones de despliegue: `onnxruntime` y `onnxruntime-qnn` con `tokenizers<1` y `huggingface-hub`, segun las instrucciones del repositorio (`run_qwen3_5_qcs6490.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos binarios; el modelo base Qwen3.5-0.8B si es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: prefill 10,88 tok/s (`AR=1`) y 47,94 tok/s (`AR=8`), decode 9,31 tok/s (`tg32`) en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Rendimiento en dispositivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-QC | 0,8B | 1024 en binarios QNN; 262.144 nativos | QNN / Hexagon NPU | Apache-2.0 | 9,31 tok/s decode en QCS6490 |
| Qwen/Qwen3.5-0.8B | 0,8B | 262.144 | Hugging Face Transformers, vLLM, SGLang, KTransformers | Apache-2.0 | no disponible |
| Modelos de borde similares (0,5B-1B, por ejemplo Llama 3.2 1B o Gemma) | no disponible en la informacion | no disponible en la informacion | GGUF, ONNX | variable | no disponible |

No se han proporcionado datos comparativos con modelos equivalentes en la informacion disponible; la comparativa mas directa es frente al modelo base Qwen3.5-0.8B, que conserva el contexto completo y la torre de vision, mientras que la version QC prioriza ejecucion en NPU a costa de reducir el contexto a 1024 tokens.

## Limitaciones y advertencias

- El contexto de los binarios publicados es de 1024 tokens, muy inferior a los 262.144 nativos del modelo base; aplicaciones que requieran contexto largo deben usar el modelo original o recompilar los binarios con otro `ctx_len`.
- La cuantizacion W8A16 puede introducir degradacion de calidad respecto al modelo base; no se publican evaluaciones de calidad (MMLU, HumanEval) para esta version cuantizada.
- Riesgo de alucinacion inherente a un modelo de 0,8B, mayor que en modelos de mayor escala; no apto para tareas criticas sin validacion.
- Restricciones de plataforma: los binarios estan compilados para Hexagon HTP v68 (QCS6490); no son portables a otras NPU o GPU sin recompilacion.
- Ausencia de datos sobre soporte de tool calling, function calling y modo de pensamiento en esta conversion.
- Sesgos linguisticos: el modelo base declara 201 idiomas, pero los usos previstos y los benchmarks del repositorio se centran en ingles, chino y coreano; el rendimiento en espanol no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el archivo LICENSE y NOTICE; el proyecto es independiente y no esta respaldado por Qualcomm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-5-0-8b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
