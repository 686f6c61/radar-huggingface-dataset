# Xylolabs/Qwen3-1.7B-QCS6490

## Resumen

Xylolabs/Qwen3-1.7B-QCS6490 es una cuantizacion y conversion a formato ONNX Runtime QNN del modelo Qwen/Qwen3-1.7B, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm en el SoC QCS6490 (plataforma DragonWing). El resultado son binarios de contexto QNN con pesos en W4A16 y KV cache en UINT8, pensados para despliegue en dispositivos edge con aceleracion NPU en lugar de GPU o CPU.

El modelo conserva la arquitectura del Qwen3-1.7B original: un decoder transformer de 28 capas con atencion GQA, pero con la longitud de contexto recortada a 1024 tokens en esta compilacion. Es relevante porque demuestra una ruta practica para llevar LLMs de ~1.7B parametros a hardware Qualcomm de bajo consumo (mediciones reportadas de 6.73 tokens/s en generacion y 190.69 tokens/s en prefill con unos 207 MB de RSS).

El proyecto es independiente y no esta afiliado a Qualcomm; hereda la licencia Apache-2.0 del modelo base. El repo ocupa 2.5 GB e incluye scripts de ejecucion (`run_qnn_llm.py`) para ONNX Runtime QNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 28 capas con GQA (Grouped Query Attention) |
| Parametros totales | 1.7B (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, zh, ko, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN / ONNX (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3-1.7B, un transformer decoder denso de 28 capas con atencion GQA. Sobre esa base, Xylolabs aplica cuantizacion a pesos de 4 bits con activaciones en 16 bits (W4A16) y compila el grafo a binarios de contexto QNN para la NPU Hexagon HTP v68 del QCS6490. La KV cache se almacena en UINT8, lo que reduce el consumo de memoria durante la generacion.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO). Tampoco se documenta el procedimiento exacto de cuantizacion (calibracion, algoritmos) mas alla del esquema W4A16 y la compilacion QNN. El contexto se limita a 1024 tokens en esta compilacion, muy por debajo del contexto nativo del Qwen3-1.7B.

## Capacidades

- Generacion de texto autoregresiva en la NPU Hexagon del QCS6490.
- Razonamiento y generacion de codigo heredados del Qwen3-1.7B (capacidades del modelo base).
- Soporte multilingue limitado a ingles, chino, coreano y japones segun los metadatos.
- Ejecucion mediante ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`).
- Inferencia en dispositivo edge con bajo consumo de memoria (unos 207 MB de RSS medidos).
- El modelo base Qwen3 soporta modo de razonamiento con etiquetas think; no se confirma en la informacion disponible que esta compilacion QNN exponga dicha funcionalidad.

## Casos de uso

- Asistentes de voz o chat en dispositivos edge con SoC QCS6490: el modelo cabe en memoria y se ejecuta en la NPU con 6.73 tokens/s en generacion, suficiente para interacciones breves con contexto de hasta 1024 tokens.
- Clasificacion y resumen de texto corto en el dispositivo: con 1024 tokens de ventana se pueden procesar entradas acotadas sin salir del dispositivo, evitando latencia de red y problemas de privacidad.
- Autocompletado y generacion de codigo en herramientas embebidas: hereda la capacidad de codigo del Qwen3-1.7B y puede integrarse en flujos de desarrollo en hardware Qualcomm.
- Procesamiento de comandos y extraccion de intenciones en asistentes locales: la baja huella de memoria (207 MB RSS) permite coexistir con otras aplicaciones en el SoC.
- Generacion de respuestas multilingues (en, zh, ko, ja) en dispositivos de mercados asiaticos que usan plataformas Qualcomm.
- Pruebas de concepto de despliegue NPU para equipos de IA embebida: el repo incluye `run_qnn_llm.py` y benchmarks para validar la ruta ONNX Runtime QNN antes de escalar a modelos mayores.
- Evaluacion comparativa de rendimiento NPU frente a CPU/GPU en QCS6490 usando los binarios `AR=1` y `AR=64` documentados.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.09 GB / 781.5 MB | 190.69 | 6.73 | 207 MB / 50.4 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 (plataforma DragonWing) con NPU Hexagon HTP v68.
- Memoria: los binarios AR=1 / AR=64 ocupan 1.09 GB y 781.5 MB respectivamente; el RSS medido en ejecucion es de 207 MB.
- Aceleracion: requiere la NPU Hexagon mediante el proveedor QNN de ONNX Runtime; no esta pensado para GPU generica.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers<1` y `huggingface-hub`.
- No cabe en GPU consumer convencional en este formato; esta dirigido exclusivamente a la NPU Qualcomm.
- Latencia y throughput medidos: 190.69 tokens/s en prefill (`pp128`) y 6.73 tokens/s en generacion (`tg32`), con temperatura de 50.4 °C.
- Opciones de servido como vLLM, llama.cpp o TGI no son aplicables a este formato QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-QCS6490 | 1.7B | 1024 | ONNX/QNN | Apache-2.0 | NPU Hexagon QCS6490 |
| Qwen/Qwen3-1.7B (base) | 1.7B | Contexto nativo mayor (no disponible en la informacion) | safetensors | Apache-2.0 | GPU/CPU generica |
| Alternativas ONNX de Qwen3-1.7B | 1.7B | Variable | ONNX | Apache-2.0 | CPU/GPU |

No se dispone de datos de rendimiento comparativos con otras compilaciones QNN en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas de contexto largo o conversaciones extensas.
- Idiomas restringidos a en, zh, ko y ja; no se garantiza un buen rendimiento en castellano.
- Dependencia de hardware muy especifico (QCS6490 / Hexagon HTP v68); no es portable a otras plataformas sin recompilacion.
- No se confirma el soporte de modo de razonamiento (etiquetas think) en esta compilacion QNN.
- Modelo de 1.7B parametros: riesgo de alucinacion y menor precision que modelos mayores, especialmente en tareas complejas.
- Cuantizacion W4A16 puede introducir degradacion respecto al modelo base en precision numerica.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es independiente y no cuenta con el respaldo de Qualcomm; el uso de marcas registradas requiere respetar los terminos de Qualcomm.
- Solo 287 descargas y 0 likes en el momento de la consulta; proyecto joven sin amplia validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
